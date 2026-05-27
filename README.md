# Projeto de Sanitização de Dados Olist

## 1. CONTEXTUALIZAÇÃO

No mercado atual de tecnologia, os dados são a base de qualquer solução inteligente. Olist, uma plataforma de e-commerce consolidada, processa volumes enormes de pedidos e produtos diariamente. Esses dados são usados para painéis de BI, relatórios operacionais e também podem alimentar modelos de Machine Learning.

No entanto, dados do mundo real costumam chegar incompletos, inconsistentes ou mal estruturados. Para um analista de IA e Visão Computacional, trabalhar com dados brutos e saber limpá-los é tão importante quanto construir o modelo. Antes de treinar um algoritmo supervisionado ou extrair insights, é necessário aplicar um fluxo de ETL (Extract, Transform, Load) rigoroso. Caso contrário, vale o princípio do Garbage In, Garbage Out: se inserimos dados ruins no processo, o resultado será um modelo ruim, sujeito a overfitting, underfitting ou viés.

Com a aproximação de grandes eventos de varejo como a Black Friday, a capacidade de tratar dados de forma automática e alinhada às regras de negócio se torna essencial para garantir decisões mais seguras.

## 2. DESAFIO

A equipe de Engenharia de Dados da Olist extraiu arquivos estruturados a partir do banco oficial (`olist_products_dataset.csv` e `olist_orders_dataset.csv`). Contudo, detectou inconsistências que estão bloqueando a geração de relatórios automáticos.

Sua tarefa é construir um pipeline em Python usando apenas bibliotecas nativas (`csv`, `re`, `datetime`, `urllib.request`, operadores padrão do Python e estruturas básicas). O objetivo é demonstrar lógica de programação e processamento de dados, evitando o uso de bibliotecas externas como `pandas`.

## Objetivo deste projeto

Este repositório entrega um script funcional que:
- lê dados CSV de produtos e pedidos
- limpa e padroniza campos problemáticos
- corrige valores vazios ou nulos
- converte datas para formato consistente
- verifica hipóteses de negócio sobre pedidos sem data de entrega
- imprime um relatório resumido do processamento

## Como usar

### Requisitos
- Python 3.8 ou superior
- Conexão com a internet para ler arquivos via URL
- Alternativamente, é possível usar arquivos CSV locais com pequena adaptação no código

### ▶️ Como Executar
1. Certifique-se de ter o Python 3.x instalado
2. Clone o repositório:
   ```bash
   git clone https://github.com/RSC-SC/ml_miniproj_olist.git
   cd ml_miniproj_olist
   ```
3. Execute o script principal:
   ```bash
   python main.py
   ```

### Caso use dados locais

Se quiser rodar com os arquivos baixados localmente, altere `main.py` para utilizar a função `carregar_csv_local()` em vez de `carregar_csv_url()`.

## Estrutura do Projeto
```
ml_miniproj_olist/
│
├── funcoes.py      # Funções de leitura, limpeza, conversão e relatório
├── main.py         # Ponto de entrada do pipeline
└── README.md       # Documentação do projeto
```

## Tecnologias aplicadas

- `csv` para leitura de arquivos CSV
- `re` para tratamento de texto e remoção de caracteres indesejados
- `datetime` para parse e formatação de datas
- `urllib.request` para download de arquivos via URL
- `if` / `elif` / `else`, `for`, `while`, `dict`, `list`
- funções próprias com parâmetros e retornos definidos
- tratamento de exceção com `try` / `except`
- `lambda` para formatação simples de saída

## O que o script faz

1. Carrega os datasets de produtos e pedidos
2. Normaliza categorias de produto e corrige campos vazios
3. Converte datas de aprovação para formato `dd/mm/YYYY`
4. Conta pedidos cancelados e pedidos sem data de entrega
5. Avalia se pedidos sem data de entrega ocorrem apenas quando há cancelamento
6. Exibe relatório de saída com métricas principais

## Importância da limpeza de dados

Dados mal limpos levam a modelos enganosos. Se uma variável estiver preenchida de forma inconsistente, o modelo pode aprender padrões errados, o que aumenta a chance de overfitting ou underfitting. Por isso, faz-se necessário garantir que dados vazios sejam tratados, categorias sejam padronizadas e datas sejam convertidas corretamente antes de alimentar qualquer modelo.

A limpeza cuidadosa também reduz viés. No caso da Olist, validar a relação entre ausência de data de entrega e pedido cancelado evita conclusões precipitadas e impede que regras incorretas sejam incorporadas ao processo.

## Resultado esperado

Ao executar `python main.py`, o usuário verá um resumo com:
- quantidade total de registros processados
- total de correções aplicadas
- volume de pedidos cancelados
- número de pedidos sem data de entrega
- conclusão sobre a hipótese de negócio

## Referências

- Base de dados: https://github.com/fiesc-junior-prado/mine_projeto_bloco_1
- Python standard library

## Atualização

- Versão final: 27 de maio de 2026
