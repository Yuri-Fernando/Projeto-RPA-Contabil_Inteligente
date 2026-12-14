import pandas as pd

def gerar_insights(df_feat: pd.DataFrame, df_anom: pd.DataFrame = None):
    """
    Gera insights simples e robustos com base nas features (com suporte a anomalias, se houver).
    """
    insights = []

    # ✅ Filtra apenas colunas numéricas (evita erro com Timestamp e strings)
    df_num = df_feat.select_dtypes(include=["number"])

    # Insight 1: Total de registros
    total_registros = len(df_feat)
    insights.append({
        "titulo": "Total de registros processados",
        "valor": total_registros,
        "descricao": f"Foram processados {total_registros} registros no dataset."
    })

    # Insight 2: Quantidade de colunas numéricas
    num_cols = df_num.shape[1]
    insights.append({
        "titulo": "Colunas numéricas detectadas",
        "valor": num_cols,
        "descricao": f"Foram identificadas {num_cols} colunas numéricas para análise estatística."
    })

    # Se não houver colunas numéricas, encerra
    if df_num.empty:
        insights.append({
            "titulo": "Sem variáveis numéricas",
            "valor": None,
            "descricao": "Nenhuma feature numérica encontrada para cálculo estatístico."
        })
        return insights

    # Insight 3: Média global (somente numéricas)
    stats = df_num.describe().T
    media_global = stats["mean"].mean()
    insights.append({
        "titulo": "Média global das variáveis numéricas",
        "valor": round(media_global, 3),
        "descricao": "Valor médio considerando todas as features numéricas do conjunto."
    })

    # Insight 4: Colunas mais variáveis
    variancia = stats["std"].sort_values(ascending=False).head(3)
    for col, val in variancia.items():
        insights.append({
            "titulo": f"Alta variabilidade em '{col}'",
            "valor": round(val, 3),
            "descricao": f"A coluna '{col}' apresenta grande dispersão nos dados."
        })

    # Insight 5: Coluna com maior média
    col_maior_media = stats["mean"].idxmax()
    insights.append({
        "titulo": f"Maior média: {col_maior_media}",
        "valor": round(stats.loc[col_maior_media, 'mean'], 3),
        "descricao": f"A variável '{col_maior_media}' tem a maior média do dataset."
    })

    # Insight 6: Integração com anomalias (se existir)
    if df_anom is not None and "anomalia" in df_anom.columns:
        taxa_anom = df_anom["anomalia"].mean() * 100
        insights.append({
            "titulo": "Taxa de anomalias detectadas",
            "valor": f"{taxa_anom:.2f}%",
            "descricao": "Percentual de registros marcados como anômalos no dataset."
        })

    # Insight final
    insights.append({
        "titulo": "Resumo final",
        "valor": "OK",
        "descricao": "Pipeline executado com sucesso e insights prontos para uso."
    })

    return insights
