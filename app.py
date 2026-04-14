from flask import Flask, abort, render_template, request, redirect, url_for
from acesso_url import cardapio_dos_restaurantes

app = Flask(__name__)

cardapio_criado_na_web = {}

def cardapio_ou_erro():
    cardapio = cardapio_dos_restaurantes()
    if not cardapio:
        abort(503, description="Não foi possível carregar os dados dos restaurantes.")
    return cardapio

def cardapio_completo():
    base = cardapio_ou_erro()
    completo = {}
    completo.update(base)

    for restaurante, itens in cardapio_criado_na_web.items():
        if restaurante not in completo:
            completo[restaurante] = []
        completo[restaurante].extend(itens)

    return completo


@app.route('/', methods=['GET', 'POST'])
def inicio():
    if request.method == 'POST':
        restaurante = request.form.get('restaurante_nome', '').strip()
        prato = request.form.get('prato_nome', '').strip()
        preco = request.form.get('preco_nome', '').strip()
        descricao = request.form.get('descricao_nome', '').strip()

        if restaurante and prato:
            if restaurante not in cardapio_criado_na_web:
                cardapio_criado_na_web[restaurante] = []

            cardapio_criado_na_web[restaurante].append({
                "item": prato,
                "price": preco,
                "description": descricao
            })

        return redirect(url_for('inicio'))

    cardapio = cardapio_completo()
    restaurantes = sorted(cardapio.keys())

    selecionado = request.args.get('restaurante')

    itens = []

    if selecionado and selecionado in cardapio:
        itens = cardapio[selecionado]

    return render_template(
        'lista.html',
        restaurantes=restaurantes,
        itens=itens,
        selecionado=selecionado,
        titulo="Cardápio",
        subtitulo=selecionado if selecionado else "Escolha um restaurante"
    )


if __name__ == '__main__':
    app.run(debug=True)
    
    