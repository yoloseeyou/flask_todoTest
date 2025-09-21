from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

# 数据文件路径
DATA_FILE = 'todos.json'


def load_todos():
    """加载待办事项列表"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []


def save_todos(todos):
    """保存待办事项列表"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)


@app.route('/')
def index():
    """首页 - 显示所有待办事项"""
    todos = load_todos()
    return render_template('index.html', todos=todos)


@app.route('/add', methods=['POST'])
def add_todo():
    """添加新的待办事项"""
    title = request.form.get('title')
    if title and title.strip():
        todos = load_todos()
        new_todo = {
            'id': len(todos) + 1,
            'title': title.strip(),
            'completed': False,
            'created_at': '2024-01-01'  # 这里可以添加时间戳功能
        }
        todos.append(new_todo)
        save_todos(todos)
    return redirect(url_for('index'))


@app.route('/complete/<int:todo_id>')
def complete_todo(todo_id):
    """标记待办事项为完成状态"""
    todos = load_todos()
    for todo in todos:
        if todo['id'] == todo_id:
            todo['completed'] = not todo['completed']
            break
    save_todos(todos)
    return redirect(url_for('index'))


@app.route('/delete/<int:todo_id>')
def delete_todo(todo_id):
    """删除待办事项"""
    todos = load_todos()
    todos = [todo for todo in todos if todo['id'] != todo_id]
    save_todos(todos)
    return redirect(url_for('index'))


@app.route('/clear')
def clear_completed():
    """清除所有已完成的待办事项"""
    todos = load_todos()
    todos = [todo for todo in todos if not todo['completed']]
    save_todos(todos)
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
