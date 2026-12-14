import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)
if not logger.handlers:
    handler = logging.StreamHandler()
    formatter = logging.Formatter('%(asctime)s | %(levelname)s | %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)

def gerar_recomendacoes(df: pd.DataFrame) -> pd.DataFrame:
    """
    Gera recomendações automáticas com base em padrões simples.
    Exemplo: identificar onde otimizar custos, corrigir valores altos ou ajustar entradas.
    """

    logger.info("💡 Iniciando geração de recomendações...")

    df = df.copy()

    # Cria coluna de recomendação com base em regras simples
    df["recomendacao"] = np.select(
        [
            df["valor"] > df["valor"].mean() * 1.2,
            df["valor"] < df["valor"].mean() * 0.8
        ],
        ["Reduzir custo / revisar valor alto", "Rever valor muito baixo"],
        default="OK"
    )

    logger.info("✅ Recomendações geradas com sucesso")
    return df[["id_entidade", "valor", "recomendacao"]]
