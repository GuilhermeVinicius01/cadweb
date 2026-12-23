from django.apps import apps
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import transaction
from .models import *
from .forms import *


def index(request):
    return render(request, 'index.html')


# ############################## CATEGORIA ##############################
def categoria(request):
    lista = Categoria.objects.all().order_by('id')
    return render(request, 'categoria/lista.html', {'lista': lista})


def form_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Operação realizada com Sucesso')
            return redirect('categoria')
    else:
        form = CategoriaForm()
    return render(request, 'categoria/formulario.html', {'form': form})


def editar_categoria(request, id):
    try:
        categoria = Categoria.objects.get(pk=id)
    except Categoria.DoesNotExist:
        messages.error(request, 'Registro não encontrado')
        return redirect('categoria')

    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, 'Operação realizada com Sucesso')
            return redirect('categoria')
    else:
        form = CategoriaForm(instance=categoria)
    return render(request, 'categoria/formulario.html', {'form': form})


def remover_categoria(request, id):
    try:
        categoria = Categoria.objects.get(pk=id)
    except Categoria.DoesNotExist:
        messages.error(request, 'Registro não encontrado')
        return redirect('categoria')

    if request.method == 'POST':
        categoria.delete()
        messages.success(request, 'Operação realizada com Sucesso')
    return redirect('categoria')


def detalhes_categoria(request, id):
    try:
        categoria = Categoria.objects.get(pk=id)
    except Categoria.DoesNotExist:
        messages.error(request, 'Registro não encontrado')
        return redirect('categoria')
    return render(request, 'categoria/detalhes.html', {'categoria': categoria})


# ############################## CLIENTE ##############################
def cliente(request):
    lista = Cliente.objects.all().order_by('id')
    return render(request, 'cliente/lista.html', {'lista': lista})


def form_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Operação realizada com Sucesso')
            return redirect('cliente')
    else:
        form = ClienteForm()
    return render(request, 'cliente/formulario.html', {'form': form})


def editar_cliente(request, id):
    try:
        cliente = Cliente.objects.get(pk=id)
    except Cliente.DoesNotExist:
        messages.error(request, 'Registro não encontrado')
        return redirect('cliente')

    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            messages.success(request, 'Operação realizada com Sucesso')
            return redirect('cliente')
    else:
        form = ClienteForm(instance=cliente)
    return render(request, 'cliente/formulario.html', {'form': form})


def remover_cliente(request, id):
    try:
        cliente = Cliente.objects.get(pk=id)
    except Cliente.DoesNotExist:
        messages.error(request, 'Registro não encontrado')
        return redirect('cliente')

    if request.method == 'POST':
        cliente.delete()
        messages.success(request, 'Operação realizada com Sucesso')
    return redirect('cliente')


# ############################## PRODUTO ##############################
def produto(request):
    lista = Produto.objects.select_related('categoria').order_by('id')
    return render(request, 'produto/lista.html', {'lista': lista})


def form_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Operação realizada com Sucesso')
            return redirect('produto')
    else:
        form = ProdutoForm()
    return render(request, 'produto/formulario.html', {'form': form})


def editar_produto(request, id):
    try:
        produto = Produto.objects.get(pk=id)
    except Produto.DoesNotExist:
        messages.error(request, 'Registro não encontrado')
        return redirect('produto')

    if request.method == 'POST':
        form = ProdutoForm(request.POST, instance=produto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Operação realizada com Sucesso')
            return redirect('produto')
    else:
        form = ProdutoForm(instance=produto)
    return render(request, 'produto/formulario.html', {'form': form})


def detalhes_produto(request, id):
    try:
        produto = Produto.objects.select_related('categoria').get(pk=id)
    except Produto.DoesNotExist:
        messages.error(request, 'Registro não encontrado')
        return redirect('produto')
    return render(request, 'produto/detalhes.html', {'produto': produto})


def remover_produto(request, id):
    try:
        produto = Produto.objects.get(pk=id)
    except Produto.DoesNotExist:
        messages.error(request, 'Registro não encontrado')
        return redirect('produto')

    if request.method == 'POST':
        produto.delete()
        messages.success(request, 'Operação realizada com Sucesso')
    return redirect('produto')


def ajustar_estoque(request, id):
    try:
        produto = Produto.objects.get(pk=id)
    except Produto.DoesNotExist:
        messages.error(request, 'Registro não encontrado')
        return redirect('produto')

    estoque = produto.estoque  # pega o objeto estoque relacionado ao produto
    if request.method == 'POST':
        form = EstoqueForm(request.POST, instance=estoque)
        if form.is_valid():
            form.save()
            messages.success(request, 'Operação realizada com Sucesso')
            return redirect('produto')
    else:
        form = EstoqueForm(instance=estoque)
    return render(request, 'produto/estoque.html', {'form': form})


# ############################## AUTOCOMPLETE ##############################
def buscar_dados(request, app_modelo):
    termo = request.GET.get('q', '')  # pega o termo digitado
    try:
        # Divide o app e o modelo
        app, modelo = app_modelo.split('.')
        modelo = apps.get_model(app, modelo)
    except (LookupError, ValueError):
        return JsonResponse({'error': 'Modelo não encontrado'}, status=404)

    # Verifica se o modelo possui os campos 'nome' e 'id'
    if not hasattr(modelo, 'nome') or not hasattr(modelo, 'id'):
        return JsonResponse({'error': 'Modelo deve ter campos "id" e "nome"'}, status=400)

    resultados = modelo.objects.filter(nome__icontains=termo)
    dados = [{'id': obj.id, 'nome': obj.nome} for obj in resultados]
    return JsonResponse(dados, safe=False)


# ############################## TESTES ##############################
def teste1(request):
    return render(request, 'testes/teste1.html')


def teste2(request):
    return render(request, 'testes/teste2.html')


# ############################## PEDIDO ##############################
def pedido(request):
    lista = Pedido.objects.select_related('cliente').order_by('-id')  # Obtém todos os registros
    return render(request, 'pedido/lista.html', {'lista': lista})


def novo_pedido(request, id):
    try:
        cliente = Cliente.objects.get(pk=id)
    except Cliente.DoesNotExist:
        # Caso o registro não seja encontrado, exibe a mensagem de erro
        messages.error(request, 'Registro não encontrado')
        return redirect('cliente')  # Redireciona para a listagem

    # cria um novo pedido com o cliente selecionado
    novo = Pedido(cliente=cliente)

    if request.method == 'POST':
        form = PedidoForm(request.POST, instance=novo)
        if form.is_valid():
            novo = form.save()
            messages.success(request, 'Pedido criado. Adicione os produtos.')
            return redirect('detalhes_pedido', id=novo.id)
    else:
        form = PedidoForm(instance=novo)  # cria um formulário com o novo pedido
    return render(request, 'pedido/form.html', {'form': form})


def detalhes_pedido(request, id):
    try:
        pedido = Pedido.objects.get(pk=id)
    except Pedido.DoesNotExist:
        # Caso o registro não seja encontrado, exibe a mensagem de erro
        messages.error(request, 'Registro não encontrado')
        return redirect('pedido')  # Redireciona para a listagem

    item_pedido = ItemPedido(pedido=pedido)

    if request.method == 'POST':
        form = ItemPedidoForm(request.POST)
        if form.is_valid():
            # commit=False retorna o objeto item_pedido vindo do form,
            # para fazermos modificações antes de salvá-lo
            item_pedido = form.save(commit=False)
            item_pedido.pedido = pedido  # garante que o item é deste pedido
            item_pedido.preco = item_pedido.produto.preco  # preço vem do produto

            with transaction.atomic():
                estoque = item_pedido.produto.estoque  # estoque atual do produto
                if estoque.qtde < item_pedido.qtde:
                    # Estoque insuficiente: mensagem de erro e não salva
                    messages.error(
                        request,
                        f'Quantidade em estoque insuficiente. Disponível: {estoque.qtde}')
                else:
                    estoque.qtde -= item_pedido.qtde  # diminui o estoque
                    estoque.save()
                    item_pedido.save()
                    messages.success(request, 'Produto adicionado ao pedido')
                    return redirect('detalhes_pedido', id=pedido.id)
        else:
            messages.error(request, 'Erro ao adicionar produto')
    else:
        form = ItemPedidoForm(instance=item_pedido)

    contexto = {
        'pedido': pedido,
        'form': form,
        'item_pedido': item_pedido,
    }
    return render(request, 'pedido/detalhes.html', contexto)


def editar_item_pedido(request, id):
    try:
        item_pedido = ItemPedido.objects.get(pk=id)
    except ItemPedido.DoesNotExist:
        messages.error(request, 'Registro não encontrado')
        return redirect('pedido')

    pedido = item_pedido.pedido  # Acessa o pedido diretamente do item
    produto = item_pedido.produto
    quantidade_anterior = item_pedido.qtde  # Armazena a quantidade anterior

    if request.method == 'POST':
        form = ItemPedidoForm(request.POST, instance=item_pedido)
        if form.is_valid():
            item_pedido = form.save(commit=False)  # prepara a instância sem persistir ainda
            item_pedido.pedido = pedido    # pedido e produto não podem mudar
            item_pedido.produto = produto

            nova_quantidade = item_pedido.qtde
            diferenca = nova_quantidade - quantidade_anterior

            with transaction.atomic():
                estoque = produto.estoque  # estoque atual do produto
                if diferenca > estoque.qtde:
                    messages.error(
                        request,
                        f'Quantidade em estoque insuficiente para o produto. Disponível: {estoque.qtde}')
                else:
                    estoque.qtde -= diferenca  # ajusta pela diferença (se negativa, devolve ao estoque)
                    estoque.save()
                    item_pedido.save()
                    messages.success(request, 'Operação realizada com Sucesso')
                    return redirect('detalhes_pedido', id=pedido.id)
    else:
        form = ItemPedidoForm(instance=item_pedido)

    contexto = {'form': form, 'item_pedido': item_pedido, 'pedido': pedido}
    return render(request, 'pedido/editar_item.html', contexto)


def remover_item_pedido(request, id):
    try:
        item_pedido = ItemPedido.objects.get(pk=id)
    except ItemPedido.DoesNotExist:
        messages.error(request, 'Registro não encontrado')
        return redirect('pedido')

    pedido_id = item_pedido.pedido_id
    if request.method == 'POST':
        with transaction.atomic():
            # devolve a quantidade do item ao estoque
            estoque = item_pedido.produto.estoque
            estoque.qtde += item_pedido.qtde
            estoque.save()
            item_pedido.delete()
        messages.success(request, 'Operação realizada com Sucesso')
    return redirect('detalhes_pedido', id=pedido_id)


def remover_pedido(request, id):
    try:
        pedido = Pedido.objects.get(pk=id)
    except Pedido.DoesNotExist:
        messages.error(request, 'Registro não encontrado')
        return redirect('pedido')

    if request.method == 'POST':
        with transaction.atomic():
            # devolve ao estoque todos os itens do pedido
            for item in pedido.itempedido_set.select_related('produto'):
                estoque = item.produto.estoque
                estoque.qtde += item.qtde
                estoque.save()
            pedido.delete()
        messages.success(request, 'Operação realizada com Sucesso')
    return redirect('pedido')