from flask import Flask, jsonify, request
from src.models import Todo
from src.storage import get_all, add, update, delete

app = Flask(__name__)

@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify([vars(todo) for todo in get_all()])

@app.route('/todos', methods=['POST'])
def create_todo():
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400
    new_todo = Todo(id=len(get_all()) + 1, title=data['title'], done=False)
    add(new_todo)
    return jsonify(vars(new_todo)), 201

@app.route('/todos/<int:id>', methods=['PUT'])
def update_todo(id):
    data = request.get_json()
    updated = update(id, data.get('title'), data.get('done', False))
    if not updated:
        return jsonify({'error': 'Todo not found'}), 404
    return jsonify(vars(updated))

@app.route('/todos/<int:id>', methods=['DELETE'])
def delete_todo(id):
    global store
    todo = delete(id)
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
    return jsonify({'message': 'Todo deleted successfully'})

if __name__ == '__main__':
    app.run(debug=True)
