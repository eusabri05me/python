from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

# Banco de dados temporário
tasks = []
task_id = 1

@app.route('/page')
def page():
    return render_template('index.html')

@app.route('/')
def home():
    return jsonify({"message": "API rodando com sucesso"})

# Criar Tarefa
@app.route('/tasks', methods=['POST'])
def create_task():
    global task_id
    data = request.get_json()
    
    # Verifica se o título foi enviado
    if not data or "title" not in data:
        return jsonify({"error": "O campo 'title' é obrigatório"}), 400

    task = {
        "id": task_id,
        "title": data["title"],
        "done": False
    }
    tasks.append(task)
    task_id += 1 
    return jsonify(task), 201

# Listar todas as tarefas
@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

# Atualizar uma tarefa (Marcar como feita)
@app.route('/tasks/<int:id>', methods=['PUT'])
def update_task(id):
    for task in tasks:
        if task["id"] == id:
            task["done"] = True  # Use '=' para atribuir valor, não '=='
            return jsonify(task)
    return jsonify({"error": "Tarefa não encontrada"}), 404

# Deletar uma tarefa
@app.route('/tasks/<int:id>', methods=['DELETE'])
def delete_task(id):
    global tasks
    # Filtra a lista removendo o ID especificado
    tasks = [t for t in tasks if t["id"] != id]
    return jsonify({"message": "Tarefa removida com sucesso"})

if __name__ == '__main__':
    app.run(debug=True)