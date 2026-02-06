class StudentManagementApp {
    constructor() {
        this.apiUrl = '/api/chat';
        this.chatMessages = document.getElementById('chatMessages');
        this.messageInput = document.getElementById('messageInput');
        this.sendBtn = document.getElementById('sendBtn');
        
        this.init();
    }

    init() {
        this.sendBtn.addEventListener('click', () => this.sendMessage());
        this.messageInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.sendMessage();
        });

        document.querySelectorAll('.action-btn').forEach(btn => {
            btn.addEventListener('click', (e) => this.handleQuickAction(e.target.dataset.action));
        });

        document.querySelectorAll('.example-card').forEach(card => {
            card.addEventListener('click', (e) => {
                const example = e.currentTarget.dataset.example;
                this.messageInput.value = example;
                this.sendMessage();
            });
        });

        this.addWelcomeMessage();
    }

    addWelcomeMessage() {
        this.addMessage('Hello! I\'m your AI assistant for student management. You can ask me to add, update, delete, or find students. Try clicking on the example commands below!', 'bot');
    }

    async sendMessage() {
        const message = this.messageInput.value.trim();
        if (!message) return;

        this.addMessage(message, 'user');
        this.messageInput.value = '';
        
        const loadingId = this.addLoadingMessage();
        
        try {
            const response = await this.callAPI(message);
            this.removeMessage(loadingId);
            this.addMessage(response, 'bot');
        } catch (error) {
            this.removeMessage(loadingId);
            this.addMessage('Error: ' + error.message, 'bot');
            console.error('Chat error:', error);
        }
    }

    async callAPI(query) {
        try {
            const response = await fetch(this.apiUrl, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ query })
            });

            if (!response.ok) {
                throw new Error(`HTTP ${response.status}`);
            }

            const data = await response.json();
            return data.response;
        } catch (error) {
            throw error;
        }
    }

    addMessage(content, type) {
        const messageId = 'msg-' + Date.now();
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${type}-message`;
        messageDiv.id = messageId;
        
        messageDiv.innerHTML = `
            <div class="message-content">${content}</div>
        `;
        
        this.chatMessages.appendChild(messageDiv);
        this.scrollToBottom();
        
        return messageId;
    }

    addLoadingMessage() {
        const messageId = 'loading-' + Date.now();
        const messageDiv = document.createElement('div');
        messageDiv.className = 'message bot-message';
        messageDiv.id = messageId;
        
        messageDiv.innerHTML = `
            <div class="message-content">
                <div class="loading"></div>
            </div>
        `;
        
        this.chatMessages.appendChild(messageDiv);
        this.scrollToBottom();
        
        return messageId;
    }

    removeMessage(messageId) {
        const message = document.getElementById(messageId);
        if (message) {
            message.remove();
        }
    }

    scrollToBottom() {
        this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
    }

    handleQuickAction(action) {
        const actions = {
            add: 'Add a new student to the database',
            count: 'How many students are in the database?',
            search: 'Find a student by email or ID'
        };

        if (actions[action]) {
            this.messageInput.value = actions[action];
            this.sendMessage();
        }
    }
}

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new StudentManagementApp();
});