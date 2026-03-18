document.addEventListener('DOMContentLoaded', () => {
    const chatInput = document.getElementById('chat-input');
    const sendBtn = document.getElementById('send-btn');
    const chatMessages = document.getElementById('chat-messages');
    const typingContainer = document.getElementById('typing-container');
    const themeToggle = document.getElementById('theme-toggle');
    
    // API endpoint for backend. Hardcoded locally to FastAPI port 8000
    const API_URL = 'http://localhost:8000/api/chat';

    // Theme logic
    let isDarkTheme = true;
    themeToggle.addEventListener('click', () => {
        isDarkTheme = !isDarkTheme;
        if (isDarkTheme) {
            document.body.classList.remove('light-theme');
            themeToggle.innerHTML = '<i class="fa-solid fa-moon"></i>';
        } else {
            document.body.classList.add('light-theme');
            themeToggle.innerHTML = '<i class="fa-solid fa-sun"></i>';
        }
    });

    // Send Message Event
    sendBtn.addEventListener('click', handleSend);
    chatInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') handleSend();
    });

    function handleSend() {
        const message = chatInput.value.trim();
        if (!message) return;

        // Add user message to UI
        appendMessage(message, 'user');
        chatInput.value = '';
        
        // Show typing indicator
        showTypingIndicator();

        // Send to backend
        fetchBackendResponse(message);
    }

    function appendMessage(text, sender, intent = null) {
        const msgDiv = document.createElement('div');
        msgDiv.className = `message ${sender}-message`;
        
        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        
        // Optional intent badge for bot
        if (intent && sender === 'bot') {
            const badge = document.createElement('div');
            badge.className = 'intent-badge';
            badge.innerText = `Matched Intent: ${intent}`;
            contentDiv.appendChild(badge);
        }

        const p = document.createElement('p');
        p.innerText = text;
        contentDiv.appendChild(p);

        const timeSpan = document.createElement('span');
        timeSpan.className = 'timestamp';
        // Add artificial delay logic visually, but actually just show current time
        const now = new Date();
        timeSpan.innerText = `${now.getHours().toString().padStart(2, '0')}:${now.getMinutes().toString().padStart(2, '0')}`;
        contentDiv.appendChild(timeSpan);

        msgDiv.appendChild(contentDiv);
        chatMessages.appendChild(msgDiv);
        
        scrollToBottom();
    }

    function showTypingIndicator() {
        typingContainer.classList.remove('hidden');
        scrollToBottom();
    }

    function hideTypingIndicator() {
        typingContainer.classList.add('hidden');
    }

    function scrollToBottom() {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    // Call backend API
    async function fetchBackendResponse(message) {
        try {
            // Simulated delay for realism (1 second) before making fast API call
            await new Promise(r => setTimeout(r, 600));

            const response = await fetch(API_URL, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ message: message })
            });

            if (!response.ok) {
                throw new Error('Network response was not ok');
            }

            const data = await response.json();
            hideTypingIndicator();
            appendMessage(data.response, 'bot', data.intent);
            
        } catch (error) {
            console.error('Error connecting to backend:', error);
            hideTypingIndicator();
            appendMessage("Sorry, I'm having trouble connecting to the backend right now. Is the FastAPI server running?", "bot");
        }
    }
});
