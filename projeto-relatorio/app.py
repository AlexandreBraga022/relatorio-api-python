from flask import Flask, jsonify, render_template

app = Flask(__name__)

# --- Dados Mockados ---
MOCK_CLIENTES = [
    {"id": 1, "nome": "Ana Silva", "email": "ana.silva@email.com", "empresa": "Tech Solutions"},
    {"id": 2, "nome": "Carlos Souza", "email": "carlos.souza@email.com", "empresa": "Inova Finance"},
    {"id": 3, "nome": "Mariana Santos", "email": "mariana.santos@email.com", "empresa": "Design & Co."},
    {"id": 4, "nome": "Roberto Costa", "email": "roberto.costa@email.com", "empresa": "Logística Express"}
]

MOCK_FUNCIONARIOS = [
    {"id": 101, "nome": "Fernanda Oliveira", "cargo": "Desenvolvedora Backend", "departamento": "Tecnologia"},
    {"id": 102, "nome": "Lucas Almeida", "cargo": "Designer UI/UX", "departamento": "Produto"},
    {"id": 103, "nome": "Juliana Mendes", "cargo": "Analista de RH", "departamento": "Recursos Humanos"},
    {"id": 104, "nome": "Pedro Rocha", "cargo": "Gerente de Projetos", "departamento": "Operações"}
]

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/clientes', methods=['GET'])
def get_clientes():
    return jsonify(MOCK_CLIENTES)


@app.route('/api/funcionarios', methods=['GET'])
def get_funcionarios():
    return jsonify(MOCK_FUNCIONARIOS)

if __name__ == '__main__':
    
    app.run(debug=True, port=5000)