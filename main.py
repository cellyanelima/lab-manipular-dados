import pandas as pd
import openpyxl
import numpy as np
from IPython.display import display


def main():
    # 1) Criar um dataframe vazio (ainda não está sendo usado)
    dataframe = pd.DataFrame()

    # 2) Criar um dataframe a partir do dicionário
    vendas = {
        'data': ['15/10/2021', '15/10/2021', '15/10/2021',
                 '16/10/2025', '16/10/2025', '16/10/2025',
                 '17/10/2025', '17/10/2025', '17/10/2025'],
        'valor': [500, 300, 200,
                  500, 300, 200,
                  500, 300, 200],
        'produto': ['Tenis', 'Perfume', 'Bone',
                    'Tenis', 'Perfume', 'Bone',
                    'Tenis', 'Perfume', 'Bone'],
        'qtde': [10, 50, 1,
                 2, 3, 4,
                 9, 10, 11]
    }

    vendas_df = pd.DataFrame(vendas)
    print("=== DataFrame criado em memória (vendas_df) ===")
    print(vendas_df)

    # 3) Ler o arquivo Excel (precisa estar na mesma pasta que o main.py)
    print("\nLendo arquivo Vendas1.xlsx...")
    vendasArq_df = pd.read_excel('Vendas1.xlsx')

    print("\n=== DataFrame lido do Excel (vendasArq_df) ===")
    display(vendasArq_df)       # bom para VS Code Notebook / Interactive
    print(vendasArq_df)         # garante que aparece também no terminal

    # 4) Shape - quantidade de linhas e colunas
    print("\nFormato (linhas, colunas):")
    print(vendasArq_df.shape)

    # 5) Describe
    print("\nResumo estatístico (describe):")
    describe_df = vendasArq_df.describe().round(2)
    display(describe_df)
    print(describe_df)

    # 6) Trabalhar com colunas
    print("\nColuna 'Produto' (Series):")
    display(vendasArq_df['Produto'])
    print(vendasArq_df['Produto'])

    print("\nColunas 'Produto' e 'ID Loja' (DataFrame):")
    display(vendasArq_df[['Produto', 'ID Loja']])
    print(vendasArq_df[['Produto', 'ID Loja']])

    # 7) Trabalhar com linhas
    print("\nLinhas de 0 a 5:")
    display(vendasArq_df.loc[0:5])
    print(vendasArq_df.loc[0:5])

    print("\nLinhas com ID Loja == 'Loja 18':")
    filtro_loja_18 = vendasArq_df.loc[vendasArq_df['ID Loja'] == 'Loja 18']
    display(filtro_loja_18)
    print(filtro_loja_18)

    # 8) Exemplo de formatação com style (funciona melhor em ambiente interativo)
    styled = describe_df.style.format(
        precision=2,
        thousands=".",
        decimal=","
    )
    display(styled)

    # 9) Pegar várias linhas e colunas, somando o valor total da Loja 18
    lojaSelecionada = "Loja 18"

    # Filtrar apenas as linhas da loja selecionada (sem usar .style aqui)
    filtro = vendasArq_df.loc[vendasArq_df["ID Loja"] == lojaSelecionada]

    # Somar a coluna "Valor Final" dessa loja
    valorTotal = filtro["Valor Final"].sum()

    # Mostrar o resultado formatado com 2 casas decimais
    print("\n=== Total vendido por loja ===")
    print(f"Valor vendido pela loja {lojaSelecionada} é de R$ {valorTotal:,.2f}")

    valor_formatado = f"{valorTotal:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    print(f"Valor vendido pela loja, padrão Brasil: {lojaSelecionada} é de R$ {valor_formatado}")


if __name__ == "__main__":
    main()
