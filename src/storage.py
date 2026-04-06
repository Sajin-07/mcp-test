store = []

def get_all():
    return store

def add(todo):
    store.append(todo)
    return todo

def update(id, new_title, new_done):
    for todo in store:
        if todo.id == id:
            todo.title = new_title
            todo.done = new_done
            return todo
    return None

def delete(id):
    global store
    store = [todo for todo in store if todo.id != id]
    return True
