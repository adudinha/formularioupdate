from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

LIVROS_DB = [
    {
        "isbn": "978-8595084742",
        "titulo": "O Hobbit",
        "autor": "J.R.R. Tolkien",
        "ano": 1937,
        "genero": "Fantasia"
    },
    {
        "isbn": "978-8580575392",
        "titulo": "O Homem Mais Rico da Babilônia",
        "autor": "George S. Clason",
        "ano": 1926,
        "genero": "Finanças"
    },
    {
        "isbn": "978-8532511010",
        "titulo": "Harry Potter e a Pedra Filosofal",
        "autor": "J.K. Rowling",
        "ano": 1997,
        "genero": "Fantasia"
    }
]

@app.route('/')
def index():
    return render_template('index.html', livros=LIVROS_DB)

@app.route('/editar/<isbn>', methods=['GET', 'POST'])
def editar(isbn):
    livro = next((l for l in LIVROS_DB if l['isbn'] == isbn), None)

    if livro is None:
        return "Livro não encontrado!"

    if request.method == 'POST':
        livro['titulo'] = request.form['titulo']
        livro['autor'] = request.form['autor']
        livro['ano'] = int(request.form['ano'])
        livro['genero'] = request.form['genero']
        return redirect(url_for('index'))

    return render_template('editar.html', livro=livro)

if __name__ == '__main__':
    app.run(debug=True)