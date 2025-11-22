# -*- coding: utf-8 -*-
"""
SISTEMA DE GERENCIAMENTO DE ESTOQUE
===================================

Desenvolvido por: [SEU NOME AQUI]
Disciplina: Gerenciamento de Projetos e Lógica de Programação
Data: 2024
"""

# ==================== CONFIGURAÇÃO INICIAL ====================
produtos = {}
proximo_id = 1

# ==================== FUNÇÕES DE APRESENTAÇÃO ====================
def mostrar_cabecalho(titulo):
    print("\n" + "="*60)
    print(f"🏪 {titulo}")
    print("="*60)

def limpar_tela():
    print("\n" * 3)

def pausar():
    input("\n⏎ Pressione Enter para continuar...")

# ==================== FUNÇÕES DE PRODUTO ====================
def cadastrar_produto():
    global proximo_id
    limpar_tela()
    mostrar_cabecalho("CADASTRAR NOVO PRODUTO")
    
    try:
        nome = input("📝 Nome do produto: ").strip()
        if not nome:
            print("❌ Erro: Nome é obrigatório!")
            pausar()
            return
        
        descricao = input("📋 Descrição (opcional): ").strip()
        preco = float(input("💰 Preço de custo R$: ").replace(',', '.'))
        preco_venda = float(input("🏷️  Preço de venda R$: ").replace(',', '.'))
        quantidade = int(input("📦 Quantidade inicial: "))
        quantidade_minima = int(input("⚠️  Estoque mínimo: ") or "5")
        
        if preco < 0 or preco_venda < 0 or quantidade < 0 or quantidade_minima < 0:
            print("❌ Erro: Valores não podem ser negativos!")
            pausar()
            return
            
    except ValueError:
        print("❌ Erro: Valores numéricos inválidos!")
        pausar()
        return
    
    produto = {
        'id': proximo_id,
        'nome': nome,
        'descricao': descricao,
        'preco_custo': preco,
        'preco_venda': preco_venda,
        'quantidade': quantidade,
        'quantidade_minima': quantidade_minima,
        'ativo': True,
        'data_cadastro': '2024'
    }
    
    produtos[proximo_id] = produto
    proximo_id += 1
    
    print(f"\n✅ SUCESSO: Produto '{nome}' cadastrado com ID {produto['id']}!")
    pausar()

def listar_produtos():
    limpar_tela()
    mostrar_cabecalho("LISTA COMPLETA DE PRODUTOS")
    
    if not produtos:
        print("📭 Nenhum produto cadastrado no sistema")
        pausar()
        return
    
    total_produtos = len(produtos)
    produtos_baixo_estoque = sum(1 for p in produtos.values() if p['quantidade'] <= p['quantidade_minima'])
    
    print(f"📊 ESTATÍSTICAS: {total_produtos} produtos | {produtos_baixo_estoque} com estoque baixo")
    print("-" * 80)
    print(f"{'ID':<4} {'NOME':<20} {'PREÇO':<12} {'ESTOQUE':<10} {'STATUS':<12}")
    print("-" * 80)
    
    for produto_id, produto in produtos.items():
        if not produto['ativo']:
            continue
            
        if produto['quantidade'] == 0:
            status = "❌ ESGOTADO"
        elif produto['quantidade'] <= produto['quantidade_minima']:
            status = "⚠️  BAIXO"
        else:
            status = "✅ NORMAL"
        
        print(f"{produto_id:<4} {produto['nome']:<20} R$ {produto['preco_venda']:<10.2f} "
              f"{produto['quantidade']:<10} {status:<12}")
    
    print("-" * 80)
    pausar()

def buscar_produto():
    limpar_tela()
    mostrar_cabecalho("BUSCAR PRODUTOS")
    print("1. 🔍 Buscar por ID")
    print("2. 🔎 Buscar por nome")
    
    try:
        opcao = input("\n🎯 Escolha a opção de busca: ").strip()
        
        if opcao == "1":
            produto_id = int(input("🔢 ID do produto: "))
            produto = produtos.get(produto_id)
            
            if produto:
                mostrar_detalhes_produto(produto)
            else:
                print("❌ Produto não encontrado!")
                pausar()
        
        elif opcao == "2":
            termo = input("🔤 Nome do produto: ").strip().lower()
            encontrados = []
            
            for produto in produtos.values():
                if termo in produto['nome'].lower():
                    encontrados.append(produto)
            
            if encontrados:
                print(f"\n🔍 Encontrados {len(encontrados)} produtos:")
                for produto in encontrados:
                    mostrar_detalhes_produto(produto)
            else:
                print("❌ Nenhum produto encontrado!")
                pausar()
        
        else:
            print("❌ Opção inválida!")
            pausar()
            
    except ValueError:
        print("❌ Erro: ID deve ser um número!")
        pausar()

def mostrar_detalhes_produto(produto):
    print(f"\n" + "="*50)
    print(f"📦 DETALHES COMPLETOS DO PRODUTO")
    print("="*50)
    print(f"   🔢 ID: {produto['id']}")
    print(f"   📝 Nome: {produto['nome']}")
    print(f"   📋 Descrição: {produto['descricao'] or 'Nenhuma'}")
    print(f"   💰 Preço de custo: R$ {produto['preco_custo']:.2f}")
    print(f"   🏷️  Preço de venda: R$ {produto['preco_venda']:.2f}")
    print(f"   📦 Estoque atual: {produto['quantidade']} unidades")
    print(f"   ⚠️  Estoque mínimo: {produto['quantidade_minima']} unidades")
    
    if produto['quantidade'] == 0:
        print("   🚨 PRODUTO ESGOTADO!")
    elif produto['quantidade'] <= produto['quantidade_minima']:
        falta = produto['quantidade_minima'] - produto['quantidade']
        print(f"   ⚠️  ALERTA: Estoque baixo! Faltam {falta} unidades")
    else:
        print("   ✅ Estoque dentro do normal")
    
    print("="*50)
    pausar()

def atualizar_produto():
    limpar_tela()
    mostrar_cabecalho("ATUALIZAR PRODUTO")
    
    try:
        produto_id = int(input("🔢 ID do produto a ser atualizado: "))
        produto = produtos.get(produto_id)
        
        if not produto:
            print("❌ Produto não encontrado!")
            pausar()
            return
        
        print(f"\n✏️  Atualizando: {produto['nome']} (ID: {produto['id']})")
        print("💡 Dica: Deixe em branco para manter o valor atual")
        
        novo_nome = input(f"📝 Nome [{produto['nome']}]: ").strip()
        if novo_nome:
            produto['nome'] = novo_nome
        
        nova_descricao = input(f"📋 Descrição [{produto['descricao']}]: ").strip()
        if nova_descricao:
            produto['descricao'] = nova_descricao
        
        novo_preco_custo = input(f"💰 Preço custo [R$ {produto['preco_custo']:.2f}]: ").strip()
        if novo_preco_custo:
            try:
                produto['preco_custo'] = float(novo_preco_custo.replace(',', '.'))
            except ValueError:
                print("❌ Valor de preço inválido! Mantido o anterior.")
        
        novo_preco_venda = input(f"🏷️  Preço venda [R$ {produto['preco_venda']:.2f}]: ").strip()
        if novo_preco_venda:
            try:
                produto['preco_venda'] = float(novo_preco_venda.replace(',', '.'))
            except ValueError:
                print("❌ Valor de preço inválido! Mantido o anterior.")
        
        nova_minima = input(f"⚠️  Estoque mínimo [{produto['quantidade_minima']}]: ").strip()
        if nova_minima:
            try:
                produto['quantidade_minima'] = int(nova_minima)
            except ValueError:
                print("❌ Valor de estoque mínimo inválido! Mantido o anterior.")
        
        print("\n✅ Produto atualizado com sucesso!")
        mostrar_detalhes_produto(produto)
        
    except ValueError:
        print("❌ Erro: ID deve ser um número!")
        pausar()

def entrada_estoque():
    limpar_tela()
    mostrar_cabecalho("ENTRADA NO ESTOQUE")
    
    try:
        produto_id = int(input("🔢 ID do produto: "))
        produto = produtos.get(produto_id)
        
        if not produto:
            print("❌ Produto não encontrado!")
            pausar()
            return
        
        quantidade = int(input("📥 Quantidade a adicionar: "))
        
        if quantidade <= 0:
            print("❌ Erro: Quantidade deve ser positiva!")
            pausar()
            return
        
        estoque_anterior = produto['quantidade']
        produto['quantidade'] += quantidade
        
        print(f"\n✅ SUCESSO: Entrada registrada!")
        print(f"   📦 Produto: {produto['nome']}")
        print(f"   📥 Quantidade adicionada: {quantidade} unidades")
        print(f"   📊 Estoque anterior: {estoque_anterior}")
        print(f"   📈 Estoque atual: {produto['quantidade']}")
        pausar()
        
    except ValueError:
        print("❌ Erro: Valores numéricos inválidos!")
        pausar()

def saida_estoque():
    limpar_tela()
    mostrar_cabecalho("SAÍDA DO ESTOQUE")
    
    try:
        produto_id = int(input("🔢 ID do produto: "))
        produto = produtos.get(produto_id)
        
        if not produto:
            print("❌ Produto não encontrado!")
            pausar()
            return
        
        quantidade = int(input("📤 Quantidade a remover: "))
        
        if quantidade <= 0:
            print("❌ Erro: Quantidade deve ser positiva!")
            pausar()
            return
        
        if produto['quantidade'] < quantidade:
            print(f"❌ Erro: Estoque insuficiente!")
            print(f"   📦 Disponível: {produto['quantidade']} unidades")
            pausar()
            return
        
        estoque_anterior = produto['quantidade']
        produto['quantidade'] -= quantidade
        
        print(f"\n✅ SUCESSO: Saída registrada!")
        print(f"   📦 Produto: {produto['nome']}")
        print(f"   📤 Quantidade removida: {quantidade} unidades")
        print(f"   📊 Estoque anterior: {estoque_anterior}")
        print(f"   📉 Estoque atual: {produto['quantidade']}")
        pausar()
        
    except ValueError:
        print("❌ Erro: Valores numéricos inválidos!")
        pausar()

def relatorio_estoque_baixo():
    limpar_tela()
    mostrar_cabecalho("RELATÓRIO - ESTOQUE BAIXO")
    
    produtos_baixos = []
    produtos_esgotados = []
    
    for produto in produtos.values():
        if not produto['ativo']:
            continue
            
        if produto['quantidade'] == 0:
            produtos_esgotados.append(produto)
        elif produto['quantidade'] <= produto['quantidade_minima']:
            produtos_baixos.append(produto)
    
    if produtos_esgotados:
        print(f"\n🚨 URGENTE: {len(produtos_esgotados)} PRODUTOS ESGOTADOS!")
        print("-" * 60)
        for produto in produtos_esgotados:
            print(f"❌ {produto['nome']} (ID: {produto['id']})")
    else:
        print("✅ Nenhum produto esgotado!")
    
    if produtos_baixos:
        print(f"\n⚠️  ALERTA: {len(produtos_baixos)} PRODUTOS COM ESTOQUE BAIXO!")
        print("-" * 60)
        for produto in produtos_baixos:
            falta = produto['quantidade_minima'] - produto['quantidade']
            print(f"📦 {produto['nome']} (ID: {produto['id']}) - Faltam: {falta} unidades")
    else:
        print("✅ Nenhum produto com estoque baixo!")
    
    pausar()

def carregar_dados_exemplo():
    global produtos, proximo_id
    
    exemplos = [
        {"nome": "Notebook Dell i5", "descricao": "Notebook Dell com processador i5", "preco_custo": 2500.00, "preco_venda": 3200.00, "quantidade": 2, "quantidade_minima": 3},
        {"nome": "Mouse Wireless", "descricao": "Mouse sem fio com receptor USB", "preco_custo": 45.00, "preco_venda": 89.90, "quantidade": 5, "quantidade_minima": 5},
        {"nome": "Teclado Mecânico", "descricao": "Teclado mecânico com iluminação RGB", "preco_custo": 180.00, "preco_venda": 250.00, "quantidade": 8, "quantidade_minima": 4},
        {"nome": "Monitor 24\" Full HD", "descricao": "Monitor LED 24 polegadas", "preco_custo": 650.00, "preco_venda": 899.00, "quantidade": 0, "quantidade_minima": 2},
        {"nome": "Headphone Bluetooth", "descricao": "Fone de ouvido sem fio", "preco_custo": 120.00, "preco_venda": 199.00, "quantidade": 1, "quantidade_minima": 3},
    ]
    
    for exemplo in exemplos:
        produtos[proximo_id] = {
            'id': proximo_id,
            'nome': exemplo['nome'],
            'descricao': exemplo['descricao'],
            'preco_custo': exemplo['preco_custo'],
            'preco_venda': exemplo['preco_venda'],
            'quantidade': exemplo['quantidade'],
            'quantidade_minima': exemplo['quantidade_minima'],
            'ativo': True,
            'data_cadastro': '2024'
        }
        proximo_id += 1
    
    print("✅ Dados de exemplo carregados com sucesso!")
    print(f"📦 {len(exemplos)} produtos adicionados ao sistema")
    pausar()

def menu_principal():
    while True:
        limpar_tela()
        mostrar_cabecalho("SISTEMA DE GERENCIAMENTO DE ESTOQUE")
        
        total_produtos = len([p for p in produtos.values() if p['ativo']])
        produtos_baixo_estoque = len([p for p in produtos.values() if p['ativo'] and p['quantidade'] <= p['quantidade_minima']])
        
        print(f"📊 RESUMO: {total_produtos} produtos | {produtos_baixo_estoque} estoque baixo")
        print("="*60)
        
        print("1. 📦 CADASTRAR PRODUTO")
        print("2. 📋 LISTAR PRODUTOS") 
        print("3. 🔍 BUSCAR PRODUTO")
        print("4. ✏️  ATUALIZAR PRODUTO")
        print("5. 📥 ENTRADA NO ESTOQUE")
        print("6. 📤 SAÍDA DO ESTOQUE")
        print("7. 📊 RELATÓRIO ESTOQUE BAIXO")
        print("0. 🎮 CARREGAR DADOS EXEMPLO")
        print("X. 🚪 SAIR DO SISTEMA")
        print("="*60)
        
        opcao = input("🎯 Escolha uma opção: ").strip().upper()
        
        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            buscar_produto()
        elif opcao == "4":
            atualizar_produto()
        elif opcao == "5":
            entrada_estoque()
        elif opcao == "6":
            saida_estoque()
        elif opcao == "7":
            relatorio_estoque_baixo()
        elif opcao == "0":
            carregar_dados_exemplo()
        elif opcao == "X":
            print("\n👋 Obrigado por usar o Sistema de Estoque!")
            print(f"💾 Total de produtos cadastrados: {len(produtos)}")
            print("🚪 Saindo do sistema...")
            break
        else:
            print("❌ Opção inválida! Tente novamente.")
            pausar()

def main():
    print("🚀 INICIANDO SISTEMA DE GERENCIAMENTO DE ESTOQUE")
    print("="*50)
    print("👨‍💻 Desenvolvedor: [SEU NOME AQUI]")
    print("📅 Disciplina: Gerenciamento de Projetos e Lógica de Programação")
    print("💡 Dica: Use a opção '0' para carregar dados de exemplo")
    print("="*50)
    
    input("⏎ Pressione Enter para continuar...")
    menu_principal()

if __name__ == "__main__":
    main()
