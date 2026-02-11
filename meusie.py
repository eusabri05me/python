from flask import Flask, jsonify, request, render_template

app = Flask(__name__)
tasks = []
task_id=1
@app.route('/page')
def page():
    return render_template('index.html')
@app.route('/')
def home():
    return jsonify({"message": "API rodando com sucesso"})
@app.route('/tasks', methods=['POST'])
def create_task():
    global task_id
    data = request.get_json()
    task = {
        "id":task_id,
        "title":data["title"],
        "done": False
    }
    tasks.append(task)
    task_id += 1 
    return jsonify(task),201
@app.route('/tasks', methods=['GET'])
def get_taks():
    return jsonify(tasks)
@app.route('/tasks/<int:id>', methods=['PUT'])
def update_task(id):
 for task in tasks:
    if tasks["id"] == id:
        tasks["done"] == True
        return jsonify(task)
 return jsonify({"error":"Tarefa não encontrada"}), 404
@app.route('/taks/<int:id>', methods=['DELETE'])
def delete_taks(id):
    global tasks
    tasks = [task for task in tasks if task["id"]!= id]
    return jsonify ({"message":"tarefa removida com sucesso"})
if __name__ == '__main__':
    app.run(debug=True) 