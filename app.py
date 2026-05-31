from flask import Flask, jsonify, request

app = Flask(__name__)

pacientes = []
contador = 1

# GET - listar todos
@app.route('/pacientes', methods=['GET'])
def listar_pacientes():
    return jsonify(pacientes)

# GET - buscar por ID
@app.route('/pacientes/<int:id>', methods=['GET'])
def buscar_paciente(id):
    for paciente in pacientes:
        if paciente['id'] == id:
            return jsonify(paciente)

    return jsonify({'erro': 'Paciente não encontrado'}), 404

# POST - criar
@app.route('/pacientes', methods=['POST'])
def criar_paciente():
    global contador

    dados = request.json

    paciente = {
        'id': contador,
        'nome': dados['nome'],
        'email': dados['email'],
        'telefone': dados['telefone']
    }

    pacientes.append(paciente)
    contador += 1

    return jsonify(paciente), 201

# PUT - atualizar
@app.route('/pacientes/<int:id>', methods=['PUT'])
def atualizar_paciente(id):
    dados = request.json

    for paciente in pacientes:
        if paciente['id'] == id:
            paciente['nome'] = dados['nome']
            paciente['email'] = dados['email']
            paciente['telefone'] = dados['telefone']
            return jsonify(paciente)

    return jsonify({'erro': 'Paciente não encontrado'}), 404

# DELETE - excluir
@app.route('/pacientes/<int:id>', methods=['DELETE'])
def excluir_paciente(id):
    for paciente in pacientes:
        if paciente['id'] == id:
            pacientes.remove(paciente)
            return jsonify({'mensagem': 'Paciente removido com sucesso'})

    return jsonify({'erro': 'Paciente não encontrado'}), 404

if __name__ == '__main__':
    app.run(debug=True)
