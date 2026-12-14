# ia/explicabilidade.py
import os
import pandas as pd
import numpy as np
import logging
from datetime import datetime

BASE_DATA = os.getenv("RPA_DATA_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "fontes_reais"))
FEATURES_FILE = os.path.join(BASE_DATA, "..", "resultados", "ia", "dados_features.parquet")
ANOMALY_FILE = os.path.join(BASE_DATA, "..", "resultados", "ia", "anomalias_preditas.csv")
OUT_DIR = os.path.join(BASE_DATA, "..", "resultados", "ia")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_SHAP = os.path.join(OUT_DIR, "explicabilidade_shap.csv")

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
logger = logging.getLogger("explicabilidade")

# =====================
# DEPENDÊNCIAS OPCIONAIS
# =====================
try:
    import shap
    SHAP_AVAILABLE = True
except Exception:
    SHAP_AVAILABLE = False

try:
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import train_test_split
    from sklearn.inspection import permutation_importance
    SKL_AVAILABLE = True
except Exception:
    SKL_AVAILABLE = False

# =====================
# FUNÇÕES INTERNAS
# =====================
def _load_data():
    """Carrega dados de features e anomalias do disco."""
    if not os.path.exists(FEATURES_FILE) or not os.path.exists(ANOMALY_FILE):
        logger.error("Features ou anomalias não encontradas. Execute as etapas anteriores primeiro.")
        return pd.DataFrame()

    df_feat = pd.read_parquet(FEATURES_FILE)
    df_anom = pd.read_csv(ANOMALY_FILE, encoding='utf-8-sig')

    if "id_transacao" not in df_feat.columns or "id_transacao" not in df_anom.columns:
        logger.error("Coluna 'id_transacao' ausente em algum arquivo.")
        return pd.DataFrame()

    merged = df_feat.merge(df_anom[["id_transacao", "eh_anomalia"]],
                           on="id_transacao", how="left").fillna(False)

    logger.info(f"Loaded features ({len(df_feat)}) and anomalies ({len(df_anom)})")
    return merged


def _compute_importance(merged):
    """Computa importância das features via SHAP ou permutation importance."""
    if merged.empty:
        logger.warning("Nenhum dado disponível para explicabilidade.")
        return pd.DataFrame()

    if "eh_anomalia" not in merged.columns:
        logger.warning("Coluna 'eh_anomalia' ausente — criando com zeros.")
        merged["eh_anomalia"] = 0

    X = merged.select_dtypes(include=["number"]).drop(columns=["eh_anomalia"], errors="ignore").fillna(0)
    y = merged["eh_anomalia"].astype(int)

    if X.empty:
        logger.warning("Nenhuma feature numérica disponível.")
        return pd.DataFrame()

    # Tentativa com SHAP
    if SHAP_AVAILABLE:
        try:
            import lightgbm as lgb
            model = lgb.LGBMClassifier(n_estimators=100, random_state=42)
            model.fit(X, y)
            explainer = shap.TreeExplainer(model)
            shap_values = explainer.shap_values(X)
            shap_mean = pd.DataFrame({
                "feature": X.columns,
                "shap_mean_abs": np.abs(shap_values).mean(axis=0)
            })
            return shap_mean.sort_values("shap_mean_abs", ascending=False)
        except Exception:
            logger.exception("Falha no cálculo SHAP, fallback para permutation importance.")

    # Fallback com sklearn
    if SKL_AVAILABLE:
        Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
        clf = RandomForestClassifier(n_estimators=100, random_state=42)
        clf.fit(Xtr, ytr)
        res = permutation_importance(clf, Xte, yte, n_repeats=10, random_state=42)
        feat_imp = pd.DataFrame({"feature": X.columns, "importance": res.importances_mean})
        return feat_imp.sort_values("importance", ascending=False)

    logger.warning("Nem SHAP nem sklearn disponíveis — não é possível gerar explicabilidade.")
    return pd.DataFrame()


# =====================
# FUNÇÃO PRINCIPAL
# =====================
def explicar_modelo(dados_feat=None):
    """
    Gera explicabilidade do modelo.
    Se `dados_feat` for fornecido (DataFrame), usa direto; senão carrega os dados locais.
    Retorna um DataFrame com as features e suas importâncias médias.
    """
    t0 = datetime.now()

    if dados_feat is not None:
        logger.info(f"Usando DataFrame recebido: {dados_feat.shape}")
        merged = dados_feat.copy()
        if "eh_anomalia" not in merged.columns:
            merged["eh_anomalia"] = 0
    else:
        logger.info("Carregando dados de disco...")
        merged = _load_data()

    if merged.empty:
        logger.warning("Sem dados para explicar. Retornando vazio.")
        return pd.DataFrame()

    df_exp = _compute_importance(merged)

    if not df_exp.empty:
        df_exp.to_csv(OUT_SHAP, index=False, encoding='utf-8-sig')
        logger.info(f"Explicabilidade salva em {OUT_SHAP}")
    else:
        logger.info("Nenhum resultado de explicabilidade gerado.")

    logger.info(f"✅ Explicabilidade concluída em {datetime.now() - t0}")
    return df_exp


# =====================
# EXECUÇÃO STANDALONE
# =====================
def main():
    explicar_modelo()

if __name__ == "__main__":
    main()
