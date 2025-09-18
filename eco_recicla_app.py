
from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

# HTML templates
home_template = """
<!DOCTYPE html>
<html>
<head>
    <title>EcoRecicla</title>
    <style>
        body { font-family: Arial, sans-serif; background-color: #f4f4f4; margin: 0; padding: 0; }
        header { background-color: #2e7d32; color: white; padding: 20px; text-align: center; }
        nav a { margin: 10px; color: white; text-decoration: none; }
        .container { padding: 20px; }
        .btn { background-color: #a0522d; color: white; padding: 10px 20px; border: none; cursor: pointer; }
        .btn:hover { background-color: #8b4513; }
    </style>
</head>
<body>
    <header>
        <h1>EcoRecicla</h1>
        <nav>
            <a href="{{ url_for('home') }}">Início</a>
            <a href="{{ url_for('cadastro') }}">Cadastro</a>
            <a href="{{ url_for('classificacao') }}">Classificação</a>
            <a href="{{ url_for('recompensas') }}">Recompensas</a>
        </nav>
    </header>
    <div class="container">
        <h2>Bem-vindo ao EcoRecicla</h2>
        <p>Ganhe pontos e créditos de carbono ao descartar corretamente seus resíduos de obra.</p>
    </div>
</body>
</html>
"""

cadastro_template = """
<!DOCTYPE html>
<html>
<head>
    <title>Cadastro - EcoRecicla</title>
</head>
<body>
    <h2>Cadastro de Usuário</h2>
    <form method="post">
        Nome: <input type="text" name="nome"><br>
        CPF/CNPJ: <input type="text" name="documento"><br>
        Tipo de perfil:
        <select name="perfil">
            <option value="Pessoa Física">Pessoa Física</option>
            <option value="Empresa">Empresa</option>
            <option value="Obra">Obra</option>
            <option value="Condomínio">Condomínio</option>
        </select><br>
        <input type="submit" value="Cadastrar" class="btn">
    </form>
</body>
</html>
"""

classificacao_template = """
<!DOCTYPE html>
<html>
<head>
    <title>Classificação de Resíduo - EcoRecicla</title>
</head>
<body>
    <h2>Classificação de Resíduo</h2>
    <form method="post">
        Tipo de resíduo:
        <select name="material">
            <option value="Concreto">Concreto</option>
            <option value="Cerâmica">Cerâmica</option>
            <option value="Madeira">Madeira</option>
            <option value="Gesso">Gesso</option>
            <option value="Solo">Solo</option>
        </select><br>
        Quantidade (kg): <input type="number" name="quantidade"><br>
        <input type="submit" value="Calcular Crédito de Carbono" class="btn">
    </form>
    {% if resultado %}
        <h3>Resultado:</h3>
        <p>Material: {{ resultado.material }}</p>
        <p>Quantidade: {{ resultado.quantidade }} kg</p>
        <p>Crédito de carbono estimado: {{ resultado.credito }} kg CO₂</p>
    {% endif %}
</body>
</html>
"""

recompensas_template = """
<!DOCTYPE html>
<html>
<head>
    <title>Recompensas - EcoRecicla</title>
</head>
<body>
    <h2>Recompensas Disponíveis</h2>
    <ul>
        <li>Kit de Jardinagem - 500 pontos</li>
        <li>Desconto em loja parceira - 1000 pontos</li>
        <li>Pavers ecológicos - 1500 pontos</li>
        <li>Certificado de impacto ambiental - 2000 pontos</li>
    </ul>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(home_template)

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        nome = request.form['nome']
        documento = request.form['documento']
        perfil = request.form['perfil']
        return redirect(url_for('home'))
    return render_template_string(cadastro_template)

@app.route('/classificacao', methods=['GET', 'POST'])
def classificacao():
    resultado = None
    if request.method == 'POST':
        material = request.form['material']
        quantidade = float(request.form['quantidade'])
        fator_emissao = {
            'Concreto': 75,
            'Cerâmica': 100,
            'Madeira': 225,
            'Gesso': 150,
            'Solo': 45
        }
        credito = quantidade * fator_emissao.get(material, 0)
        resultado = {
            'material': material,
            'quantidade': quantidade,
            'credito': round(credito, 2)
        }
    return render_template_string(classificacao_template, resultado=resultado)

@app.route('/recompensas')
def recompensas():
    return render_template_string(recompensas_template)

if __name__ == '__main__':
    app.run(debug=True)
