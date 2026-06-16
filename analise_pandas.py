"""Analise com pandas (requisito opcional RO1).

Versao alternativa da leitura e do agrupamento mensal usando pandas, para
comparar com a solucao nativa do notebook `desafio-final.ipynb`. Os valores
das metricas mensais devem coincidir com os da solucao nativa.

Uso:
    python analise_pandas.py
"""

import pandas as pd

ARQUIVO_CSV = "transacoes.csv"
LIMITE_SUSPEITO = 10000.00
TIPOS_VALIDOS = {"credito", "debito"}


def carregar_dados(caminho):
    """Le o CSV com pandas e aplica a mesma limpeza da solucao nativa."""
    try:
        df = pd.read_csv(caminho, dtype=str)
    except FileNotFoundError:
        print(f"ERRO: arquivo '{caminho}' nao encontrado.")
        return pd.DataFrame()

    # id numerico
    df["id"] = pd.to_numeric(df["id"], errors="coerce")
    # cliente_id nao vazio
    df["cliente_id"] = df["cliente_id"].fillna("").str.strip()
    # data valida no formato AAAA-MM-DD
    df["data"] = pd.to_datetime(df["data"], format="%Y-%m-%d", errors="coerce")
    # tipo valido
    df["tipo"] = df["tipo"].fillna("").str.strip().str.lower()
    # valor numerico e > 0
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")

    valido = (
        df["id"].notna()
        & (df["cliente_id"] != "")
        & df["data"].notna()
        & df["tipo"].isin(TIPOS_VALIDOS)
        & df["valor"].notna()
        & (df["valor"] > 0)
    )
    return df[valido].copy()


def agrupar_por_mes(df):
    """Agrupa por mes (AAAA-MM) e calcula as metricas financeiras."""
    df["mes"] = df["data"].dt.strftime("%Y-%m")

    credito = df[df["tipo"] == "credito"].groupby("mes")["valor"].sum()
    debito = df[df["tipo"] == "debito"].groupby("mes")["valor"].sum()

    resumo = df.groupby("mes").agg(
        quantidade=("valor", "count"),
        media=("valor", "mean"),
        maior_valor=("valor", "max"),
        menor_valor=("valor", "min"),
    )
    resumo["total_credito"] = credito.reindex(resumo.index).fillna(0.0)
    resumo["total_debito"] = debito.reindex(resumo.index).fillna(0.0)
    resumo["saldo"] = resumo["total_credito"] - resumo["total_debito"]

    colunas = [
        "quantidade",
        "total_credito",
        "total_debito",
        "saldo",
        "media",
        "maior_valor",
        "menor_valor",
    ]
    return resumo[colunas].round(2).sort_index()


def main():
    df = carregar_dados(ARQUIVO_CSV)
    if df.empty:
        print("Nenhuma transacao valida para analisar.")
        return

    print(f"Linhas validas: {len(df)}")
    print("\n===== RESUMO MENSAL (pandas) =====")
    print(agrupar_por_mes(df).to_string())

    suspeitas = df[df["valor"] > LIMITE_SUSPEITO]
    print("\n===== TRANSACOES SUSPEITAS (pandas) =====")
    if suspeitas.empty:
        print("Nenhuma transacao suspeita encontrada.")
    else:
        for _, t in suspeitas.iterrows():
            print(
                f"ID: {int(t['id'])} | Cliente: {t['cliente_id']} | "
                f"Data: {t['data'].strftime('%Y-%m-%d')} | Valor: R$ {t['valor']:.2f}"
            )


if __name__ == "__main__":
    main()
