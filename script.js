const API_BASE_URL = 'http://localhost:8001/api/v1';

const youtubeUrlInput = document.getElementById('youtube-url');
const initBtn = document.getElementById('init-btn');
const statusMessage = document.getElementById('status-message');
const chatHistory = document.getElementById('chat-history');
const userMessageInput = document.getElementById('user-message');
const sendBtn = document.getElementById('send-btn');

let isInitialized = false;

function setStatus(message, type) {
    statusMessage.textContent = message;
    statusMessage.className = `status ${type}`;
}

function appendMessage(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}`;
    messageDiv.textContent = text;
    chatHistory.appendChild(messageDiv);
    chatHistory.scrollTop = chatHistory.scrollHeight;
}

async function initializeChat() {
    const url = youtubeUrlInput.value.trim();
    if (!url) {
        setStatus('Please enter a YouTube URL', 'error');
        return;
    }

    setStatus('Initializing knowledge base... This may take a moment.', 'loading');
    initBtn.disabled = true;

    try {
        const response = await fetch(`${API_BASE_URL}/init`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ url: url }),
        });

        if (!response.ok) {
            throw new Error('Failed to initialize chat');
        }

        const data = await response.json();
        setStatus(data.message || 'Ready to chat!', 'success');
        isInitialized = true;
        userMessageInput.disabled = false;
        sendBtn.disabled = false;

        // Clear previous chat
        chatHistory.innerHTML = '';
        appendMessage('Knowledge base initialized. You can now ask questions about the video.', 'system');

    } catch (error) {
        setStatus(`Error: ${error.message}`, 'error');
    } finally {
        initBtn.disabled = false;
    }
}

async function sendMessage() {
    if (!isInitialized) return;

    const text = userMessageInput.value.trim();
    if (!text) return;

    appendMessage(text, 'user');
    userMessageInput.value = '';
    userMessageInput.disabled = true;
    sendBtn.disabled = true;

    try {
        const response = await fetch(`${API_BASE_URL}/message`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message: text }),
        });

        if (!response.ok) {
            throw new Error('Failed to send message');
        }

        const data = await response.json();
        // Assuming the API returns { answer: "..." } or similar. 
        // Adjust based on actual API response structure.
        // Looking at send_message_controller, it returns the result of the graph invocation.
        // We might need to inspect the response structure.
        // For now, let's assume it returns a JSON object and we'll try to find the answer.

        console.log('API Response:', data);

        let botResponse = "I couldn't understand the response.";
        if (typeof data === 'string') {
            botResponse = data;
        } else if (data.answer) {
            botResponse = data.answer;
        } else if (data.response) {
            botResponse = data.response;
        } else if (data.content) {
            botResponse = data.content;
        } else {
            // Fallback: try to dump the object
            botResponse = JSON.stringify(data);
        }

        appendMessage(botResponse, 'bot');

    } catch (error) {
        appendMessage(`Error: ${error.message}`, 'error');
    } finally {
        userMessageInput.disabled = false;
        sendBtn.disabled = false;
        userMessageInput.focus();
    }
}

initBtn.addEventListener('click', initializeChat);

sendBtn.addEventListener('click', sendMessage);

userMessageInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendMessage();
    }
});
