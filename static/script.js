
    // Auto-scroll
    function scrollToBottom() {
      const chatBox = document.getElementById('chat-box');
      chatBox.scrollTop = chatBox.scrollHeight;
    }
    window.addEventListener('load', scrollToBottom);

    // quick queries
    document.querySelectorAll('.quick-query').forEach(button => {
      button.addEventListener('click', () => {
        const q = button.textContent;
        document.querySelector('input[name="user_input"]').value = q;
      });
    });

    // AJAX form submission with streaming
    async function sendMessage(event) {
      event.preventDefault();
      const input = document.getElementById('user_input');
      const sendButton = document.getElementById('send_button');
      const message = input.value.trim();
      if (!message) return;

      // Disable input and button
      input.disabled = true;
      sendButton.disabled = true;

      // Append user message to chat box
      const chatBox = document.getElementById('chat-box').querySelector('div.space-y-4');
      const userMsgDiv = document.createElement('div');
      userMsgDiv.className = 'message-animation flex justify-end';
      userMsgDiv.innerHTML = `
        <div class="message-user bg-indigo-500 text-white max-w-[80%] p-4 shadow-sm">
          <p>${message}</p>
        </div>
      `;
      chatBox.appendChild(userMsgDiv);
      scrollToBottom();

      // Clear input
      input.value = '';

      // Create assistant message div
      const assistantMsgDiv = document.createElement('div');
      assistantMsgDiv.className = 'message-animation flex justify-start';
      assistantMsgDiv.innerHTML = `
        <div class="message-assistant bg-white border border-gray-200 max-w-[80%] p-4 shadow-sm">
          <div class="flex items-center mb-1">
            <div class="w-8 h-8 rounded-full bg-indigo-100 flex items-center justify-center mr-2">
              <i class="fas fa-robot text-indigo-500"></i>
            </div>
                      <span class="font-medium text-gray-700">Farmer Advisory Assistant</span>
          </div>
          <p class="text-gray-700"></p>
        </div>
      `;
      chatBox.appendChild(assistantMsgDiv);
      const assistantText = assistantMsgDiv.querySelector('p');

      try {
        const response = await fetch('/farmer_chat', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ user_input: message }),
        });
        if (!response.ok) {
          console.error('Failed to send message');
          assistantText.textContent = 'Sorry, an error occurred.';
          return;
        }

        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        let buffer = '';

        while (true) {
          const { done, value } = await reader.read();
          if (done) break;
          buffer += decoder.decode(value, { stream: true });
          const lines = buffer.split('\n\n');
          buffer = lines.pop(); // Keep incomplete line in buffer
          for (const line of lines) {
            if (line.startsWith('data: ')) {
              const chunk = line.slice(6); // Remove 'data: '
              assistantText.textContent += chunk;
              scrollToBottom();
            }
          }
        }
        // Handle any remaining buffer
        if (buffer.startsWith('data: ')) {
          const chunk = buffer.slice(6);
          assistantText.textContent += chunk;
          scrollToBottom();
        }
      } catch (error) {
        console.error('Error sending message:', error);
        assistantText.textContent = 'Sorry, an error occurred while generating the response.';
      } finally {
        // Re-enable input and button
        input.disabled = false;
        sendButton.disabled = false;
        input.focus();
      }
    }
  document.addEventListener("DOMContentLoaded", () => {
        document.querySelectorAll(".chip").forEach(button => {
            button.addEventListener("click", () => {
                const q = button.textContent.trim();
                document.querySelector("#user_input").value = q;
            });
        });
    });