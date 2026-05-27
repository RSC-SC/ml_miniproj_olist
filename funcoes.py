# Módulo de funções para processamento e limpeza de dados.
import csv
import re
import urllib.request
from datetime import datetime
from typing import List, Dict, Tuple

# Carrega dados de um arquivo CSV a partir de uma URL, utilizando o módulo nativo urllib.
def carregar_csv_url(url: str) -> List[Dict]:

    try:
        # Faz requisição web (módulo nativo urllib)
        resposta = urllib.request.urlopen(url).read().decode('utf-8')

        # Converte string CSV para lista de dicionários (módulo csv nativo)
        reader = csv.DictReader(resposta.splitlines())
        dados = list(reader)

        return dados
    except Exception as e:
        raise Exception(f"Erro ao carregar dados da URL {url}: {e}")

# Carrega dados de um arquivo CSV local usando gerenciador de contexto.
def carregar_csv_local(caminho: str) -> List[Dict]:

    try:
        # Uso de gerenciador de contexto (with open)
        with open(caminho, 'r', encoding='utf-8') as arquivo:
            reader = csv.DictReader(arquivo)
            dados = list(reader)

        return dados
    except FileNotFoundError:
        raise FileNotFoundError(f"Arquivo '{caminho}' não encontrado.")

# Limpa e padroniza nome de categoria de produto.
def limpar_categoria_produto(categoria: str, regex_pattern) -> str:

    # Converte para minúsculas e remove espaços nas extremidades
    # Verifica se a categoria tem um valor válido (não é None, não é string vazia, etc.)
    if categoria:
        categoria = categoria.lower().strip()
    else:
        categoria = "sem categoria"

    # Remove caracteres especiais usando regex
    categoria = regex_pattern.sub('', categoria)

    return categoria

# Processa e sanitiza dados de produtos.
def processar_produtos(dados_produtos: List[Dict]) -> Tuple[List[Dict], int]:

    # Compilação da expressão regular (mantém apenas letras, números e espaços)
    regex_limpeza = re.compile(r'[^a-zA-Z0-9\s]')

    nulos_corrigidos = 0

    # Laço de repetição para varredura linha a linha
    for produto in dados_produtos:
        # --- Tratamento de Categoria Nula ---
        if not produto.get('product_category_name') or produto.get('product_category_name', '').strip() == '':
            # JUSTIFICATIVA: Preencher com 'Sem Categoria' evita descartar o registro
            # e preserva a observação para análises agregadas e auditoria futura.
            produto['product_category_name'] = 'sem categoria'
            nulos_corrigidos += 1
        else:
            # Padronização de categoria
            produto['product_category_name'] = limpar_categoria_produto(
                produto.get('product_category_name', ''),
                regex_limpeza
            )

        # --- Tratamento de Dimensões Físicas Nulas ---
        # JUSTIFICATIVA: Preencher com '0.0' em vez de descartar o registro garante
        # que dados categóricos importantes não sejam perdidos
        dimensoes = ['product_weight_g', 'product_length_cm',
                     'product_height_cm', 'product_width_cm']
        for dim in dimensoes:
            valor_dim = produto.get(dim, '')
            if not valor_dim or valor_dim.strip() == '':
                produto[dim] = '0.0'
                nulos_corrigidos += 1

    return dados_produtos, nulos_corrigidos

# Converte formato de data usando módulo datetime.
def converter_data_entrega(data_str: str, formato_origem: str = "%Y-%m-%d %H:%M:%S",
                           formato_destino: str = "%d/%m/%Y") -> str:
    if not data_str or data_str.strip() == '':
        return ''

    try:
        # Parse da data usando strptime
        dt_obj = datetime.strptime(data_str, formato_origem)
        # Conversão para formato brasileiro simplificado
        return dt_obj.strftime(formato_destino)
    except ValueError:
        # Retorna vazio em caso de dado corrompido
        return ''

# Processa e sanitiza dados de pedidos, aplicando regras de negócio.
def processar_pedidos(dados_pedidos: List[Dict]) -> Tuple[List[Dict], Dict]:
    
    # Dicionário para armazenar métricas em memória
    metricas = {
        'total_linhas': 0,
        'pedidos_cancelados': 0,
        'datas_entrega_vazias': 0,
        'vazio_e_cancelado': 0,
        'vazio_e_nao_cancelado': 0,
        'nao_vazio_e_cancelado': 0}

    # Laço de repetição para varredura linha a linha
    for pedido in dados_pedidos:
        # Extração e padronização de variáveis
        status_pedido = pedido.get('order_status', '').lower().strip()
        data_entrega = pedido.get('order_delivered_customer_date', '')
        data_aprovacao = pedido.get('order_approved_at', '')

        # --- Conversão de Data de Aprovação ---
        if data_aprovacao and data_aprovacao.strip() != '':
            pedido['order_approved_at'] = converter_data_entrega(
                data_aprovacao)

    
        # --- Contagem de Pedidos Cancelados ---
        if status_pedido == 'canceled':
            metricas['pedidos_cancelados'] += 1
            # --- Contagem de Pedidos Cancelados e com data de entrega ---
            if (data_aprovacao or data_aprovacao.strip() != ''):
                metricas['nao_vazio_e_cancelado'] += 1
            else: 
                # --- Contagem de Pedidos Cancelados e sem data de entrega ---
                metricas['vazio_e_cancelado'] += 1    

        # --- Validação de Hipótese de Negócio ---
        # --- Contagem de Pedidos sem data de entrega ---
        if not data_entrega and data_aprovacao.strip() == '':
            metricas['datas_entrega_vazias'] += 1
            # Pedidos sem data de entrega e cancelados
            if status_pedido != 'canceled':
                metricas['vazio_e_nao_cancelado'] += 1

        metricas['total_linhas'] += 1

    return dados_pedidos, metricas

# Gera relatório formatado de sanitização e validação de hipótese.
def gerar_relatorio(total_linhas_produtos: int, nulos_corrigidos_produtos: int,
                    metricas_pedidos: Dict) -> None:
    
    # Função lambda para formatação consistente de linhas do relatório
    def formatar_linha(label, valor): return f"{label:<40} : {valor:>10}"

    # Cálculo do total processado
    total_processado = total_linhas_produtos + metricas_pedidos['total_linhas']

    # Impressão do relatório
    print("-" * 60)
    print(" 📊 RELATÓRIO DE STATUS DE SANITIZAÇÃO ".center(60))
    print("-" * 60)
    print(formatar_linha("Total de linhas lidas/processadas", total_processado))
    print(formatar_linha("  → Produtos", total_linhas_produtos))
    print(formatar_linha("  → Pedidos", metricas_pedidos['total_linhas']))
    print(formatar_linha("Total de registros nulos corrigidos",
          nulos_corrigidos_produtos))
    print(formatar_linha("Total de pedidos cancelados",
          metricas_pedidos['pedidos_cancelados']))
    print("-" * 60)
    print()

    print(" 🔎 VALIDAÇÃO DE HIPÓTESE DA DIRETORIA".center(60))
    print(formatar_linha("Pedidos com Data de Entrega Vazia",
          metricas_pedidos['datas_entrega_vazias']))
    print(formatar_linha("  → Destes, são 'Canceled'",
          metricas_pedidos['vazio_e_cancelado']))
    print(formatar_linha("  → Destes, possuem outro status",
          metricas_pedidos['vazio_e_nao_cancelado']))
    print(formatar_linha("Pedidos com Data de Entrega e Cancelado",
          metricas_pedidos['nao_vazio_e_cancelado']))
    print("-" * 60)
    print()

    # Conclusão da hipótese da diretoria baseada nas métricas calculadas
    if metricas_pedidos['vazio_e_nao_cancelado'] > 0:
        print("✗ CONCLUSÃO: A hipótese da diretoria está INCORRETA.")
        print("  As datas nulas NÃO ocorrem obrigatoriamente apenas por cancelamento.")
        print("  Muitos pedidos estão nulos porque ainda estão em processamento ou em trânsito.")
    elif metricas_pedidos['datas_entrega_vazias'] > 0 and metricas_pedidos['vazio_e_nao_cancelado'] == 0:
        print("✓ CONCLUSÃO: A hipótese da diretoria está CORRETA.")
        print("  Todos os pedidos sem data de entrega estão com status de cancelados.")
    else:
        print("⚠ CONCLUSÃO: Sem dados suficientes para validar a hipótese.")

    print("-" * 60)
