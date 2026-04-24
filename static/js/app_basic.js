// AI Team Pro - Frontend JavaScript

const socket = io();

// Состояние
let isTaskRunning = false;
let currentIteration = 0;
let currentQuality = 0;

// Элементы
const taskInput = document.getElementById('taskInput');
const startButton = document.getElementById('startButton');
const stopButton = document.getElementById('stopButton');
const chatMessages = document.getElementById('chatMessages');
const systemStatus = document.getElementById('systemStatus');
const currentIterationEl = document.getElementById('currentIteration');
const currentQualityEl = document.getElementById('currentQuality');
const projectStatusEl = document.getElementById('projectStatus');

// Агенты
const agents = {
    planner: document.getElementById('agent-planner'),
    architect: document.getElementById('agent-architect'),
    developer: document.getElementById('agent-developer'),
    reviewer: document.getElementById('agent-reviewer'),
    tester: document.getElementById('agent-tester')
};

// ============================================
// WEBSOCKET СОБЫТИЯ
// ============================================

socket.on('connect', () => {
    console.log('Connected to server');
    addSystemMessage('✅ Подключено к серверу');
});

socket.on('disconnect', () => {
    console.log('Disconnected from server');
    addSystemMessage('⚠️ Отключено от сервера');
});

socket.on('project_start', (data) => {
    console.log('Project started:', data);
    addSystemMessage(`🚀 ${data.message}`);
    projectStatusEl.textContent = 'В работе';
    currentIteration = 0;
    currentQuality = 0;
    updateStats();
});

socket.on('agent_start', (data) => {
    console.log('Agent started:', data);
    const agent = data.agent;

    // Активируем агента
    setAgentActive(agent, true);
    setAgentStatus(agent, 'Работает...');

    // Добавляем сообщение в чат
    addAgentMessage(agent, data.message);
});

socket.on('agent_complete', (data) => {
    console.log('Agent completed:', data);
    const agent = data.agent;

    // Деактивируем агента
    setAgentActive(agent, false);
    setAgentStatus(agent, 'Завершено');
    setAgentProgress(agent, 100);

    // Добавляем сообщение с превью
    addAgentMessage(agent, data.message, data.preview);

    // Сбрасываем прогресс через секунду
    setTimeout(() => {
        setAgentProgress(agent, 0);
        setAgentStatus(agent, 'Ожидает');
    }, 1000);
});

socket.on('iteration_start', (data) => {
    console.log('Iteration started:', data);
    currentIteration = data.iteration;
    updateStats();
    addSystemMessage(`🔄 ${data.message}`);
});

socket.on('iteration_complete', (data) => {
    console.log('Iteration completed:', data);

    const message = `✅ Итерация ${data.iteration} завершена\n` +
                   `Качество: ${(data.quality * 100).toFixed(1)}%\n` +
                   `${data.continue ? '▶️ Продолжаем работу' : '⏹️ Работа завершена'}\n` +
                   `Причина: ${data.reason}`;

    addSystemMessage(message);
});

socket.on('quality_update', (data) => {
    console.log('Quality update:', data);
    currentQuality = data.score;
    updateStats();

    // Обновляем статус
    projectStatusEl.textContent = data.status;
});

socket.on('project_complete', (data) => {
    console.log('Project completed:', data);

    const message = `🎉 ${data.message}\n\n` +
                   `📊 Статистика:\n` +
                   `- Итераций: ${data.iterations}\n` +
                   `- Финальное качество: ${(data.quality * 100).toFixed(1)}%\n` +
                   `- Улучшение: +${(data.summary.improvement * 100).toFixed(1)}%`;

    addSystemMessage(message);

    projectStatusEl.textContent = 'Завершено';
    isTaskRunning = false;
    updateButtons();
});

socket.on('project_error', (data) => {
    console.error('Project error:', data);
    addSystemMessage(`❌ Ошибка: ${data.error}`);

    projectStatusEl.textContent = 'Ошибка';
    isTaskRunning = false;
    updateButtons();
});

socket.on('task_started', (data) => {
    console.log('Task started:', data);
    isTaskRunning = true;
    updateButtons();
});

socket.on('task_complete', (data) => {
    console.log('Task complete:', data);
    isTaskRunning = false;
    updateButtons();
});

socket.on('task_error', (data) => {
    console.error('Task error:', data);
    isTaskRunning = false;
    updateButtons();
});

// ============================================
// UI ФУНКЦИИ
// ============================================

function addSystemMessage(text) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'system-message';
    messageDiv.innerHTML = `
        <div class="message-icon">🤖</div>
        <div class="message-content">
            <div class="message-text">${text.replace(/\n/g, '<br>')}</div>
        </div>
    `;
    chatMessages.appendChild(messageDiv);
    scrollToBottom();
}

function addAgentMessage(agent, text, preview = null) {
    const agentIcons = {
        planner: '🧠',
        architect: '🏗️',
        developer: '💻',
        reviewer: '🔍',
        tester: '🧪'
    };

    const messageDiv = document.createElement('div');
    messageDiv.className = 'message';

    let html = `
        <div class="message-icon">${agentIcons[agent] || '🤖'}</div>
        <div class="message-content ${agent}">
            <div class="message-text">${text}</div>
    `;

    if (preview) {
        html += `<div class="message-preview">${escapeHtml(preview)}</div>`;
    }

    html += `</div>`;
    messageDiv.innerHTML = html;

    chatMessages.appendChild(messageDiv);
    scrollToBottom();
}

function setAgentActive(agent, active) {
    const agentEl = agents[agent];
    if (!agentEl) return;

    if (active) {
        agentEl.classList.add('active', 'working');
    } else {
        agentEl.classList.remove('active', 'working');
    }
}

function setAgentStatus(agent, status) {
    const agentEl = agents[agent];
    if (!agentEl) return;

    const statusEl = agentEl.querySelector('.agent-status');
    if (statusEl) {
        statusEl.textContent = status;
    }
}

function setAgentProgress(agent, percent) {
    const agentEl = agents[agent];
    if (!agentEl) return;

    const progressBar = agentEl.querySelector('.progress-bar');
    if (progressBar) {
        progressBar.style.width = `${percent}%`;
    }
}

function updateStats() {
    currentIterationEl.textContent = currentIteration;
    currentQualityEl.textContent = `${(currentQuality * 100).toFixed(1)}%`;
}

function updateButtons() {
    startButton.disabled = isTaskRunning;
    startButton.style.display = isTaskRunning ? 'none' : 'block';
    stopButton.style.display = isTaskRunning ? 'block' : 'none';
}

function scrollToBottom() {
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// ============================================
// ОБРАБОТЧИКИ СОБЫТИЙ
// ============================================

startButton.addEventListener('click', () => {
    const task = taskInput.value.trim();

    if (!task) {
        alert('Пожалуйста, опишите задачу');
        return;
    }

    if (task.length < 50) {
        alert('Опишите задачу более детально (минимум 50 символов)');
        return;
    }

    // Отправляем задачу
    socket.emit('start_task', { task });

    // Очищаем поле
    taskInput.value = '';

    // Добавляем сообщение пользователя
    addSystemMessage(`👤 Задача: ${task}`);
});

stopButton.addEventListener('click', () => {
    if (confirm('Вы уверены, что хотите остановить работу команды?')) {
        socket.emit('stop_task');
    }
});

// Enter для отправки (Ctrl+Enter для новой строки)
taskInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.ctrlKey && !e.shiftKey) {
        e.preventDefault();
        startButton.click();
    }
});

// ============================================
// ИНИЦИАЛИЗАЦИЯ
// ============================================

console.log('AI Team Pro initialized');
updateButtons();
