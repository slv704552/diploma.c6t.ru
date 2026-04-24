"""
Flask Web Server с WebSocket для реального времени
"""

from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit
from flask_cors import CORS
import threading
import logging
import os

# Загрузка переменных окружения из .env
from dotenv import load_dotenv
load_dotenv()

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from backend.engine_final import AITeamEngineFinal
from config import *

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Определяем корневую директорию проекта
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

app = Flask(__name__,
            static_folder=os.path.join(BASE_DIR, 'static'),
            template_folder=os.path.join(BASE_DIR, 'templates'))
app.config['SECRET_KEY'] = 'ai-team-pro-secret-key'
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# Глобальный engine
engine = None
current_task_thread = None


def websocket_callback(event: str, data: dict):
    """Callback для отправки событий в WebSocket"""
    socketio.emit(event, data)


@app.route('/')
def index():
    """Главная страница"""
    return render_template('index.html')


@app.route('/api/status')
def status():
    """Статус системы"""
    return jsonify({
        "status": "running",
        "current_project": engine.current_project if engine else None,
        "config": {
            "min_iterations": MIN_ITERATIONS,
            "max_iterations": MAX_ITERATIONS,
            "quality_threshold": QUALITY_THRESHOLD
        }
    })


@app.route('/api/projects')
def list_projects():
    """Список проектов"""
    projects = []

    if os.path.exists(PROJECTS_PATH):
        for project_dir in os.listdir(PROJECTS_PATH):
            project_path = os.path.join(PROJECTS_PATH, project_dir)
            meta_path = os.path.join(project_path, 'metadata.json')

            if os.path.exists(meta_path):
                import json
                with open(meta_path, 'r', encoding='utf-8') as f:
                    metadata = json.load(f)
                    projects.append(metadata)

    return jsonify({"projects": projects})


@app.route('/api/project/<project_id>')
def get_project(project_id):
    """Получить детали проекта"""
    project_path = os.path.join(PROJECTS_PATH, project_id)

    if not os.path.exists(project_path):
        return jsonify({"error": "Project not found"}), 404

    # Читаем метаданные
    meta_path = os.path.join(project_path, 'metadata.json')
    import json
    with open(meta_path, 'r', encoding='utf-8') as f:
        metadata = json.load(f)

    # Читаем артефакты
    artifacts = {}
    for file in os.listdir(project_path):
        if file.endswith('.txt'):
            file_path = os.path.join(project_path, file)
            with open(file_path, 'r', encoding='utf-8') as f:
                artifacts[file] = f.read()

    return jsonify({
        "metadata": metadata,
        "artifacts": artifacts
    })


@socketio.on('connect')
def handle_connect():
    """Клиент подключился"""
    logger.info("Client connected")
    emit('connected', {'message': 'Connected to AI Team Pro'})


@socketio.on('disconnect')
def handle_disconnect():
    """Клиент отключился"""
    logger.info("Client disconnected")


@socketio.on('start_task')
def handle_start_task(data):
    """Запуск новой задачи"""
    global current_task_thread, engine

    task = data.get('task', '')

    if not task:
        emit('error', {'message': 'Task is required'})
        return

    if current_task_thread and current_task_thread.is_alive():
        emit('error', {'message': 'Task already running'})
        return

    logger.info(f"Starting task: {task}")

    # Создаём engine с callback
    engine = AITeamEngineFinal(websocket_callback=websocket_callback)

    # Запускаем в отдельном потоке
    def run_task():
        try:
            result = engine.run_project(task)
            socketio.emit('task_complete', result)
        except Exception as e:
            logger.error(f"Task error: {str(e)}", exc_info=True)
            socketio.emit('task_error', {'error': str(e)})

    current_task_thread = threading.Thread(target=run_task)
    current_task_thread.start()

    emit('task_started', {'message': 'Task started', 'task': task})


@socketio.on('stop_task')
def handle_stop_task():
    """Остановка текущей задачи"""
    # TODO: реализовать graceful stop
    emit('task_stopped', {'message': 'Task stop requested'})


def run_server():
    """Запуск сервера"""
    logger.info(f"Starting server on {WEB_HOST}:{WEB_PORT}")
    socketio.run(app, host=WEB_HOST, port=WEB_PORT, debug=False, allow_unsafe_werkzeug=True)


if __name__ == '__main__':
    run_server()
