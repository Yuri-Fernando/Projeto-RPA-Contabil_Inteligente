import pandas as pd
import numpy as np
import logging

# Configuração básica de log
logger = logging.getLogger(__name__)
if not logger.handlers:
    handler = logging.StreamHandler()
    formatter = logging.Formatter('%(asctime)s | %(levelname)s | %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)

def reconciliar_dados(df: pd.DataFrame) -> pd.DataFrame:
    """
    Realiza uma reconciliação simples entre valores esperados e registrados.
    Cria colunas auxiliares para indicar divergências, duplicidades e status final.
    """

    logger.info("🔗 Iniciando reconciliação dos dados...")

    df = df.copy()

    # Verifica colunas obrigatórias
    required_cols = {"valor", "id_entidade"}
    if not required_cols.issubset(df.columns):
        missing = required_cols - set(df.columns)
        raise ValueError(f"Colunas obrigatórias ausentes: {missing}")

    # Agrupar por entidade e somar valores
    soma_por_entidade = df.groupby("id_entidade")["valor"].sum().reset_index()
    soma_por_entidade.rename(columns={"valor": "valor_total_entidade"}, inplace=True)

    # Mescla com o original
    df = df.merge(soma_por_entidade, on="id_entidade", how="left")

    # Cria coluna de divergência
    df["divergencia_valor"] = np.where(
        np.abs(df["valor"] - (df["valor_total_entidade"] / len(df))) > 0.05 * df["valor"],
        True,
        False
    )

    # Marca duplicidades
    df["duplicado"] = df.duplicated(subset=["id_entidade", "valor"], keep=False)

    # Define status final
    df["status_reconciliacao"] = np.select(
        [
            df["duplicado"] & df["divergencia_valor"],
            df["duplicado"],
            df["divergencia_valor"]
        ],
        ["Duplicado com divergência", "Duplicado", "Divergente"],
        default="OK"
    )

    logger.info("✅ Reconciliação concluída com sucesso")
    return df
