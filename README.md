# Projeto: Manipular Dados com Pandas

Este projeto é um exercício de manipulação de dados em **Python**, usando as bibliotecas, que foi realizado no site colab, mas resolvi fazer no visual studio code:

- `pandas`
- `openpyxl`
- `numpy`
- `IPython.display` (para `display` em modo interativo)

O script principal lê um arquivo **Excel** (`Vendas1.xlsx`), cria DataFrames, explora colunas, linhas e gera um resumo estatístico dos dados.

---

## 1. Estrutura do Projeto

```text
manipular-dados/
├── .venv/                # ambiente virtual (será criado)
├── images/               # imagens usadas neste README
│   ├── 1-validacao_dados
│   ├── 2-Importantando_arquivos
│   ├── 3-head-15
│   ├── 4-visualização_dados
│   ├── 5-uma_coluna
│   ├── 6-duas_colunas
|   ├── 7-usando_loc
|   ├── 8-loc_range
|   ├── 9-pegar_linhas_condicao
|   ├── 10-formatacao
│   └── 11-pegar_somando
├── main.py               # script principal
├── README.md             # este arquivo
└── Vendas1.xlsx          # base de dados Excel

```

## 2. Pré-requisitos

Python instalado (3.10 ou superior recomendado)

Visual Studio Code instalado

Extensão Python instalada no VS Code

## 3. Criando o Ambiente Virtual (venv)

Abra o terminal na pasta do projeto manipular-dados.

No macOS / Linux:

cd /caminho/para/manipular-dados

```text
python3 -m venv .venv
```

Após esse comando, a pasta .venv será criada.

## 4. Ativando o Ambiente Virtual

macOS / Linux

```text
source .venv/bin/activate
```

Você deve ver algo como:

```bash
(.venv) usuario@computador manipular-dados %
```

Quando a venv estiver ativa, tudo que você instalar com pip ficará isolado apenas nesse projeto.

## 5. Instalando as Dependências

Com a venv ativada (repare no (.venv) no terminal), rode:

```text
pip install pandas openpyxl numpy ipython jinja2
```

Esses pacotes são usados pelo main.py:

- pandas – manipulação de dados

- openpyxl – leitura do arquivo Excel

- numpy – suporte numérico

- ipython – fornece o display em ambientes interativos

- jinja2 – necessário para o recurso .style do pandas

## 6. Script Principal (main.py)

O arquivo main.py contém, em resumo, os seguintes passos:

- Criação de um DataFrame em memória a partir de um dicionário (vendas_df)

- Leitura do arquivo Vendas1.xlsx em um DataFrame (vendasArq_df)

- Exibição do DataFrame completo e de um resumo com describe()

- Seleção de colunas (ex.: Produto, ID Loja)

- Seleção de linhas por intervalo e por condição (ex.: ID Loja == 'Loja 18')

Exemplo de formatação com .style (para uso em modo interativo)

## 7. Executando o Script no Terminal

Com a venv ativada e na pasta correta (manipular-dados):

```text
python3 main.py
```

Você verá saídas no terminal como:

✔️ 1. Validação dos dados iniciais
![Validação dos dados iniciais](images/1-validacao_dados.png)

✔️ 2. Importando arquivo Excel 
![VImportando arquivo Excel ](images/2-Importantando_arquivos.png)

✔️ 3. Visualizando as primeiras 15 linhas
![Visualizando as primeiras 15 linhas](images/3-head-15.png)

✔️ 4. Visualização geral do DataFrame
![Visualização geral do DataFrame](images/4-visualização_dados.png)

✔️ 5. Seleção de uma única coluna (Produto)
![VSeleção de uma única coluna](images/5-uma_coluna.png)

✔️ 6. Seleção de duas colunas (Produto, ID Loja)
![Seleção de duas colunas](images/6-duas_colunas.png)

✔️ 7. Usando .loc para selecionar linhas específicas
![Usando .loc para selecionar linhas específicas](images/7-usando_loc.png)

✔️ 8. Usando .loc com intervalo (0:5)
![Validação dos dados iniciais](images/8-loc_range.png)

✔️ 9. Filtrando linhas com condição (ID Loja == 'Loja 18')
![Validação dos dados iniciais](images/9-pegar_linhas_condicao.png)

✔️ 10. Formatação com .style.format()
![Validação dos dados iniciais](images/10-formatacao.png)

✔️ 11. Soma total da Loja 18
![Validação dos dados iniciais](images/11-pegar_somando.png)

## 8. Executando de Forma Interativa no VS Code (Opcional)

Como o código usa from IPython.display import display, ele também pode ser executado como se fosse um notebook:

### 1. Abra o main.py no VS Code

### 2. Use o comando

Run > Run Current File in Interactive Window
ou clique no botão de “Run in Interactive Window” no topo do arquivo.

**As chamadas a display() aparecerão em uma janela interativa, com tabelas formatadas.**