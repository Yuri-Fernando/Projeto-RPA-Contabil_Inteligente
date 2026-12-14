import os
import pandas as pd
import numpy as np
import logging
from datetime import datetime

# Optional scaler
try:
    from sklearn.preprocessing import StandardScaler
    SCALER_AVAILABLE = True
except Exception:
    SCALER_AVAILABLE = False

# Caminhos
BASE_DATA = os.getenv("RPA_DATA_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "fontes_reais"))
IN_FILE = os.path.join(BASE_DATA, "dados_integrados.csv")
OUT_DIR = os.path.join(BASE_DATA, "..", "resultados", "ia")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_FILE = os.path.join(OUT_DIR, "dados_features.parquet")

# Logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
logger = logging.getLogger("feature_engineering")


# ---------------- Funções internas ----------------
def _load():
    df = pd.read_csv(IN_FILE, encoding="utf-8-sig")
    logger.info(f"Loaded dados_integrados: {len(df)} rows")
    return df


def _create_features(df):
    if df.empty:
        logger.warning("Empty dataframe, returning empty features")
        return df

    df = df.copy()
    if "data" in df.columns:
        df["data"] = pd.to_datetime(df["data"], errors="coerce")

    # Features básicas
    df["valor_abs"] = df["valor"].abs()
    df["ano"] = df["data"].dt.year
    df["mes"] = df["data"].dt.month
    df["dia"] = df["data"].dt.day
    df["dia_semana"] = df["data"].dt.dayofweek
    df["hora"] = df["data"].dt.hour.fillna(0).astype(int)

    # Rolling e agregações
    df = df.sort_values(["id_entidade", "data"])
    df["valor_rolling_7d_mean"] = df.groupby("id_entidade")["valor"].transform(
        lambda x: x.rolling(7, min_periods=1).mean()
    )
    df["valor_rolling_7d_std"] = df.groupby("id_entidade")["valor"].transform(
        lambda x: x.rolling(7, min_periods=1).std().fillna(0)
    )
    df["tx_per_entity"] = df.groupby("id_entidade")["id_transacao"].transform("count")
    df["valor_rel_entity"] = df["valor"] / (
        df.groupby("id_entidade")["valor"].transform("mean") + 1e-9
    )

    if "tipo" in df.columns:
        df["tipo"] = df["tipo"].astype(str)
        df["valor_tipo_mean"] = df.groupby("tipo")["valor"].transform("mean")

    df = df.fillna(0)

    # Scaling opcional
    feat_cols = [
        "valor",
        "valor_abs",
        "valor_rolling_7d_mean",
        "valor_rolling_7d_std",
        "valor_rel_entity",
        "tx_per_entity",
    ]
    feat_cols = [c for c in feat_cols if c in df.columns]

    if SCALER_AVAILABLE and len(feat_cols) > 0:
        scaler = StandardScaler()
        df[[c + "_z" for c in feat_cols]] = scaler.fit_transform(df[feat_cols])
        logger.info("Applied StandardScaler to features.")
    else:
        logger.info("StandardScaler not available or no feature columns; skipped scaling.")

    return df


# ---------------- Função pública ----------------
def gerar_features(df=None, salvar_parquet=True):
    """
    Função principal do pipeline de feature engineering.
    Compatível com parquet (via fastparquet) e sem erros ArrowKeyError.
    """
    t0 = datetime.now()
    logger.info("🚀 Iniciando geração de features...")

    if df is None:
        df = _load()
    df_feat = _create_features(df)

    # Converte tudo que pode dar erro de Arrow
    for col in df_feat.columns:
        if pd.api.types.is_period_dtype(df_feat[col]) \
           or pd.api.types.is_interval_dtype(df_feat[col]) \
           or pd.api.types.is_categorical_dtype(df_feat[col]) \
           or pd.api.types.is_object_dtype(df_feat[col]):
            df_feat[col] = df_feat[col].astype(str)

    # Salva parquet (via fastparquet)
    if salvar_parquet:
        try:
            df_feat.to_parquet(OUT_FILE, index=False, engine="fastparquet")
            logger.info(f"✅ Features salvas em {OUT_FILE} (Rows: {len(df_feat)})")
        except Exception as e:
            logger.warning(f"⚠️ Falha ao salvar parquet ({e}). Tentando CSV...")
            df_feat.to_csv(OUT_FILE.replace(".parquet", ".csv"), index=False)

    logger.info(f"Feature engineering concluído em {datetime.now() - t0}")
    return df_feat


# ---------------- Standalone ----------------
def main():
    gerar_features()


if __name__ == "__main__":
    main()
