
function ChatWindow({
    messages,
    input,
    setInput,
    onSend,
    loading
}) {

    function handleSubmit(event) {

        event.preventDefault();

        onSend();

    }

    return (

        <div className="chat-window">

            <div className="chat-header">

                <div>
                    <h2>CommerceIQ Assistant</h2>

                    <p>Your AI-powered shopping assistant</p>
                </div>

                <span className="online-indicator">
                    ● Online
                </span>

            </div>


            <div className="messages-container">

                {messages.map((message, index) => (

                    <div
                        key={index}
                        className={`message ${message.role}`}
                    >

                        <span className="message-label">
                            {message.role === "user"
                                ? "You"
                                : "CommerceIQ"}
                        </span>

                        <p>{message.text}</p>

                    </div>

                ))}

                {loading && (

                    <div className="message assistant">
                        <p>CommerceIQ is thinking...</p>
                    </div>

                )}

            </div>


            <form
                className="chat-input-area"
                onSubmit={handleSubmit}
            >

                <input
                    type="text"
                    placeholder="Ask about your order or return..."
                    value={input}
                    onChange={(event) =>
                        setInput(event.target.value)
                    }
                />

                <button
                    type="submit"
                    disabled={!input.trim() || loading}
                >
                    Send
                </button>

            </form>

        </div>

    );

}

export default ChatWindow;
