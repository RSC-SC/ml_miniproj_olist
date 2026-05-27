# -*- coding: utf-8 -*-
"""
Script principal para processamento e limpeza de dados da Olist.

Este script utiliza funções modulares do módulo 'funcoes.py' para:
1. Carregar dados de produtos e pedidos
2. Sanitizar e processar os dados
3. Validar hipótese de negócio da diretoria
4. Gerar relatório de status

Exemplo de execução:
    python main.py
"""

from funcoes import (
    carregar_csv_url,
    carregar_csv_local,
    processar_produtos,
    processar_pedidos,
    gerar_relatorio
)


def main():
    """
    Função principal que coordena o pipeline de processamento de dados.
    """
    print("\n" + "="*60)
    print(" 🚀 INICIANDO PIPELINE DE SANITIZAÇÃO - OLIST ".center(60))
    print("="*60 + "\n")

    # ========== CARREGAMENTO DE DADOS ==========
    print("📥 Carregando dados...\n")

    try:
        # URLs dos arquivos CSV
        url_produtos = (
            "https://raw.githubusercontent.com/fiesc-junior-prado/mine_projeto_bloco_1/"
            "2c5c8a6ddd652b198546aff16080dfd37a24824a/olist_products_dataset.csv"
        )
        url_pedidos = (
            "https://raw.githubusercontent.com/fiesc-junior-prado/mine_projeto_bloco_1/"
            "2c5c8a6ddd652b198546aff16080dfd37a24824a/olist_orders_dataset.csv"
        )

        # Carrega dados de produtos
        print("  • Carregando dados de produtos...")
        dados_produtos = carregar_csv_url(url_produtos)
        print(f"    ✓ {len(dados_produtos)} linhas de produtos carregadas")

        # Carrega dados de pedidos
        print("  • Carregando dados de pedidos...")
        dados_pedidos = carregar_csv_url(url_pedidos)
        print(f"    ✓ {len(dados_pedidos)} linhas de pedidos carregadas\n")

    except Exception as e:
        print(f"\n❌ ERRO ao carregar dados: {e}")
        print("Verifique sua conexão com a internet ou tente usar arquivos locais.\n")
        return

    # ========== PROCESSAMENTO DE DADOS ==========
    print("⚙️  Processando dados...\n")

    # Processa produtos
    print("  • Processando produtos...")
    dados_produtos, nulos_corrigidos_produtos = processar_produtos(
        dados_produtos)
    print(f"    ✓ {nulos_corrigidos_produtos} registros nulos corrigidos")

    # Processa pedidos
    print("  • Processando pedidos...")
    dados_pedidos, metricas_pedidos = processar_pedidos(dados_pedidos)
    print(f"    ✓ Dados de pedidos sanitizados\n")

    # ========== GERAÇÃO DE RELATÓRIO ==========
    print("📊 Gerando relatório...\n")

    gerar_relatorio(
        len(dados_produtos),
        nulos_corrigidos_produtos,
        metricas_pedidos
    )

    print("\n" + "="*60)
    print(" ✅ PIPELINE EXECUTADO COM SUCESSO ".center(60))
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
