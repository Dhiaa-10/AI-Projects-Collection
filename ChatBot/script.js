document.addEventListener('DOMContentLoaded', () => {
    const messageForm = document.getElementById('message-form');
    const messageInput = document.getElementById('message-input');
    const chatBox = document.getElementById('chat-box');

    let chatHistory = [];

    messageForm.addEventListener('submit', async (event) => {
        event.preventDefault();

        const userMessage = messageInput.value.trim();
        if (userMessage === '') {
            return;
        }

        appendMessage(userMessage, 'user');
        messageInput.value = '';

        try {
            const response = await fetch('http://127.0.0.1:8000/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    user_message: userMessage,
                    history: chatHistory
                })
            });

            if (!response.ok) {
                throw new Error('Network response was not ok');
            }

            const data = await response.json();
            const assistantResponse = data.response;

            chatHistory.push({ "parts": [{"text": userMessage}], "role": "user" });
            chatHistory.push({ "parts": [{"text": assistantResponse}], "role": "model" });

            appendMessage(assistantResponse, 'assistant');
        } catch (error) {
            console.error('Error:', error);
            appendMessage('حدث خطأ. الرجاء المحاولة مرة أخرى.', 'assistant');
        }
    });

    function appendMessage(text, sender) {
        const messageElement = document.createElement('div');
        messageElement.classList.add('message', sender);

        const avatarIconClass = sender === 'user' ? 'fa-user' : 'fa-robot';

        messageElement.innerHTML = `
            <div class="avatar">
                <i class="fas ${avatarIconClass}"></i>
            </div>
            <div class="text">${text}</div>
        `;

        chatBox.appendChild(messageElement);
        chatBox.scrollTop = chatBox.scrollHeight;
    }
});