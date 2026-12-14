# ia/ia_anomalias.py
import os
import logging
from datetime import datetime
import numpy as np
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
logger = logging.getLogger("ia_anomalias")

# Caminhos
BASE_DATA = os.getenv("RPA_DATA_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "fontes_reais"))
OUT_DIR = os.path.join(BASE_DATA, "..", "resultados", "ia")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_FILE = os.path.join(OUT_DIR, "anomalias_preditas.csv")


def _use_isolation_forest(df_num):
    """Tenta rodar IsolationForest; retorna scores (maior = mais normal) e mask de anomalia."""
    try:
        from sklearn.ensemble import IsolationForest
        # Ajustes seguros
        model = IsolationForest(n_estimators=200, contamination=0.01, random_state=42, n_jobs=-1)
        # Treina em cópia evitando NaNs
        X = df_num.fillna(0).astype(float)
        model.fit(X)
        # decision_function: valores maiores = mais normal. Vamos converter para 0..1 where 1 normal.
        raw = model.decision_function(X)  # higher = more normal
        # Normalize to 0..1
        minv, maxv = raw.min(), raw.max()
        if maxv - minv == 0:
            scores = np.ones_like(raw)
        else:
            scores = (raw - minv) / (maxv - minv)
        # predict: -1 anomaly, 1 normal
        preds = model.predict(X)
        eh_anom = np.where(preds == -1, True, False)
        return scores, eh_anom
    except Exception as e:
        logger.warning(f"IsolationForest indisponível ou falhou ({e}); fallback para método estatístico.")
        raise


def _fallback_zscore(df, col_name="valor"):
    """Fallback simples: z-score sobre coluna escolhida; maior z => mais anômalo."""
    series = df[col_name].fillna(0).astype(float) if col_name in df.columns else pd.Series(np.zeros(len(df)))
    mean = series.mean()
    std = series.std(ddof=0) if series.std(ddof=0) != 0 else 1.0
    z = (series - mean) / std
    # score: converte abs(z) para 0..1 (cap em 4 sigma)
    score = np.clip(np.abs(z) / 4.0, 0, 1)  # 0..1 where 1 is extreme
    eh_anom = np.abs(z) > 3.0  # threshold 3-sigma
    return 1.0 - score, eh_anom  # retorna score onde 1.0 é mais normal


def detectar_anomalias(df_feat: pd.DataFrame) -> pd.DataFrame:
    """
    Detecta anomalias no dataframe de features e retorna um dataframe com colunas padrão:
    ['id_transacao', 'data' (opcional), 'id_entidade', 'valor', 'anomalia_score', 'eh_anomalia'].
    Salva resultados em OUT_FILE.
    """
    t0 = datetime.now()
    if df_feat is None or df_feat.empty:
        logger.warning("Dataset de features vazio — retornando DataFrame vazio.")
        empty = pd.DataFrame(columns=["id_transacao", "data", "id_entidade", "valor", "anomalia_score", "eh_anomalia"])
        return empty

    df = df_feat.copy()

    # Garante colunas essenciais
    if "id_transacao" not in df.columns:
        df["id_transacao"] = range(1, len(df) + 1)
    if "id_entidade" not in df.columns:
        df["id_entidade"] = 0
    if "valor" not in df.columns:
        df["valor"] = 0.0

    # Seleciona features numéricas para detecção
    df_num = df.select_dtypes(include=["number"]).copy()

    # Remove colunas claramente identificadoras (mantém id_transacao se for numérico)
    drop_cols = []
    for c in ["id_transacao", "id_entidade"]:
        if c in df_num.columns:
            drop_cols.append(c)
    df_for_model = df_num.drop(columns=drop_cols, errors="ignore")

    scores = None
    eh_anom = None

    # 1) Tenta IsolationForest
    try:
        if not df_for_model.empty:
            scores, eh_anom = _use_isolation_forest(df_for_model)
    except Exception:
        # fallback zscore na melhor coluna disponível
        try:
            target_col = "valor_rel_entity" if "valor_rel_entity" in df.columns else "valor"
            scores, eh_anom = _fallback_zscore(df, col_name=target_col)
        except Exception as e:
            logger.exception(f"Fallback falhou: {e}")
            # última medida: marca tudo como não anômalo
            scores = np.ones(len(df))
            eh_anom = np.zeros(len(df), dtype=bool)

    # Se ISF não foi executado (df_for_model vazio), usa fallback
    if scores is None or eh_anom is None:
        target_col = "valor_rel_entity" if "valor_rel_entity" in df.columns else "valor"
        scores, eh_anom = _fallback_zscore(df, col_name=target_col)

    # Garante arrays do tamanho correto
    scores = np.asarray(scores).reshape(-1)
    eh_anom = np.asarray(eh_anom).astype(bool).reshape(-1)

    # Normaliza score para 0..1 (onde 1 = mais normal). Já retornado por ISF como 0..1.
    # Cria coluna anomalia_score onde valores menores indicam maior anomalia
    anomalia_score = np.clip(scores, 0, 1)

    # Monta DataFrame de saída com colunas esperadas
    cols_out = ["id_transacao"]
    if "data" in df.columns:
        cols_out.append("data")
    cols_out += ["id_entidade", "valor"]

    df_anom = df[cols_out].copy()
    df_anom = df_anom.reset_index(drop=True)

    df_anom["anomalia_score"] = anomalia_score
    # Interpretamos: score próximo de 0 -> anômalo. Para boolean, definimos threshold adaptativo:
    # define threshold como percentil 1 + garantia mínima
    try:
        threshold = np.percentile(anomalia_score, 1)  # valores muito baixos são anomalias
        # safety: threshold não pode ser > 0.5 (se tudo normal)
        threshold = min(threshold, 0.5)
    except Exception:
        threshold = 0.5

    df_anom["eh_anomalia"] = df_anom["anomalia_score"] <= threshold

    # Salva em CSV
    try:
        df_anom.to_csv(OUT_FILE, index=False, encoding="utf-8-sig")
        logger.info(f"Saved anomaly predictions to {OUT_FILE} (rows: {len(df_anom)})")
    except Exception as e:
        logger.exception(f"Erro ao salvar anomalias em CSV: {e}")

    logger.info(f"IA Anomalias completed in {datetime.now() - t0}")
    return df_anom
