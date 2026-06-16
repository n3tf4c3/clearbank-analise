# ClearBank — Análise Financeira com Python

Projeto final do módulo de Python aplicado a análise de dados. Lê um arquivo de transações
bancárias (`transacoes.csv`), valida e limpa os dados, gera métricas financeiras mensais,
sinaliza transações suspeitas, exibe um relatório formatado no terminal e exporta o
resultado em `relatorio.json`.

## Conteúdo do repositório

| Arquivo               | Descrição                                                                    |
| --------------------- | ---------------------------------------------------------------------------- |
| `desafio-final.ipynb` | Notebook principal (solução nativa, sem pandas).                             |
| `transacoes.csv`      | Dados de entrada de exemplo (16 válidos, 5 inválidos, 2 acima de R$ 10.000). |
| `analise_pandas.py`   | Requisito opcional RO1 — versão alternativa com pandas.                      |
| `relatorio.json`      | Saída gerada ao executar o notebook.                                         |
| `grafico.png`         | Requisito opcional RO2 — gráfico gerado pelo notebook.                       |

## Como executar

1. Abra `desafio-final.ipynb` no **Google Colab** (Python 3.10+).
2. Mantenha o `transacoes.csv` na mesma pasta. Caso ele não exista, a célula de preparação
   recria um arquivo de exemplo automaticamente.
3. Execute **todas as células em ordem** (no Colab: `Runtime → Run all`).
4. No Colab, salve o notebook com as saídas (`File → Save`) antes de enviar.

Para rodar localmente são necessárias as bibliotecas dos requisitos opcionais:

```bash
pip install pandas matplotlib
```

(No Google Colab elas já vêm instaladas.)

### Versão pandas (opcional)

```bash
python analise_pandas.py
```

Os valores das métricas mensais devem coincidir com os da solução nativa do notebook.

## O que o notebook gera como saída

- **`relatorio.json`** com: data de geração, total de transações válidas e inválidas, resumo
  mensal (quantidade, total crédito, total débito, saldo, média, maior e menor valor) e a
  lista de transações suspeitas.
- **Relatório formatado no terminal**, com separadores, valores em formato monetário
  brasileiro (`R$ 1.234,56`), período analisado e totais.
- **`grafico.png`** — barras de crédito e débito por mês com a linha do saldo.

## Regras de validação

Uma transação é descartada (silenciosamente) quando:

- `id` está vazio ou não é numérico;
- `cliente_id` está vazio;
- `data` não está no formato `AAAA-MM-DD`;
- `tipo` é diferente de `credito` ou `debito`;
- `valor` não é numérico ou é menor ou igual a zero.

Transações com valor acima de `LIMITE_SUSPEITO` (R$ 10.000,00) são sinalizadas como suspeitas.
