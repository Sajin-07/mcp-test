#!/usr/bin/env python3

from flask import Flask, request, jsonify, make_response
from datetime import datetime
import validators


class Todo:
    def __init__(self, id=None, title='', done=False, priority=0, created_at=None):
        self.id = id
        self.title = title
        self.done = done
        self.priority = priority
        self.created_at = created_at or datetime.now()


todos = {}

def get_todo(id):
    return todos.get(id)

def add_todo(todo):
    todo.id = str(len(todos) + 1)
    todos[todo.id] = todo


def update_todo(id, **updates):
    todo = get_todo(id)
    if not todo:
        return None
    for key, value in updates.items():
        setattr(todo, key, value)
    return todo

def delete_todo(id):
    todo = todos.get(id)
    if todo:
        del todos[id]
        return todo
    return None


def validate_input(title, priority, done=False):
    if not title or not isinstance(title, str) or len(title.strip()) < 1:
        return False, 'Invalid title'
    if not isinstance(priority, int) or priority not in [0, 1, 2, 3]:
        return False, 'Invalid priority (values: 0-3)'
    if not isinstance(done, bool):
        return False, 'Invalid done value'
    return True, None


app = Flask(__name__)


@app.route('/healthcheck', methods=['GET'])
def health_check():
    return make_response(jsonify({'status': 'OK'}), 200)


@app.route('/todos', methods=['POST'])
def create_todo():
    try:
        title = request.json.get('title')
        priority = request.json.get('priority')
        done = request.json.get('done', False)

        is_valid, error = validate_input(title, priority, done)
        if not is_valid:
            return make_response(jsonify({'error': error}), 400)

        todo = Todo(title=title, priority=priority, done=done)
        add_todo(todo)
        return make_response(jsonify({'id': todo.id}), 201)
    except Exception as e:
        return make_response(jsonify({'error': 'Invalid JSON'}), 400)


@app.route('/todos', methods=['GET'])
def get_todos():
    todos_list = [todo.__dict__ for todo in todos.values()]
    return make_response(jsonify(todos_list), 200)


@app.route('/todos/<id>', methods=['GET'])
def get_todo_by_id(id):
    todo = get_todo(id)
    if not todo:
        return make_response(jsonify({'error': 'Todo not found'}), 404)
    return make_response(jsonify(todo.__dict__), 200)


@app.route('/todos/<id>', methods=['PUT'])
def update_todo_by_id(id):
    todo = get_todo(id)
    if not todo:
        return make_response(jsonify({'error': 'Todo not found'}), 404)

    try:
        title = request.json.get('title')
        priority = request.json.get('priority')
        done = request.json.get('done')

        # If any field is provided, validate it
        if title is not None or priority is not None or done is not None:
            # Use existing values if not provided
            validate_title = title if title is not None else todo.title
            validate_priority = priority if priority is not None else todo.priority
            validate_done = done if done is not None else todo.done

            is_valid, error = validate_input(validate_title, validate_priority, validate_done)
            if not is_valid:
                return make_response(jsonify({'error': error}), 400)

        # Update fields if provided
        if title is not None:
            todo.title = title
        if priority is not None:
            todo.priority = priority
        if done is not None:
            todo.done = done

        return make_response(jsonify(todo.__dict__), 200)
    except Exception as e:
        return make_response(jsonify({'error': 'Invalid JSON'}), 400)


@app.route('/todos/<id>', methods=['DELETE'])
def delete_todo_by_id(id):
    todo = get_todo(id)
    if not todo:
        return make_response(jsonify({'error': 'Todo not found'}), 404)

    deleted_todo = delete_todo(id)
    return make_response(jsonify({'id': deleted_todo.id}), 200)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
