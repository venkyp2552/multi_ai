import gradio as gr
from logic.summarizer import summarize_text
from logic.generator import generate_ideas
from logic.chatbot import chat_response

# Define a custom dark-friendly theme
theme = gr.themes.Soft(
    primary_hue="cyan",
    secondary_hue="slate",
    neutral_hue="slate",
    font=[gr.themes.GoogleFont("Inter"), "ui-sans-serif", "system-ui", "sans-serif"],
).set(
    body_background_fill="*neutral_950",
    block_background_fill="*neutral_900",
    block_border_width="1px",
    block_border_color="*neutral_800",
    button_primary_background_fill="*primary_600",
    button_primary_background_fill_hover="*primary_500",
    button_primary_text_color="white",
    block_title_text_weight="600",
    block_label_text_size="*text_md",
    input_background_fill="*neutral_800",
    input_border_color="*neutral_700",
)

# Custom CSS for Dark Mode & Animations
custom_css = """
/* Force Dark Backgrounds */
body, .gradio-container {
    background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
    color: #e2e8f0;
}

/* Animations */
@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes pulse {
    0% { box-shadow: 0 0 0 0 rgba(6, 182, 212, 0.7); }
    70% { box-shadow: 0 0 0 10px rgba(6, 182, 212, 0); }
    100% { box-shadow: 0 0 0 0 rgba(6, 182, 212, 0); }
}

.container {
    max-width: 1200px; 
    margin: auto; 
    animation: fadeIn 1s ease-out;
}

/* Button Styling */
button.primary {
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    background: linear-gradient(90deg, #0891b2, #2563eb) !important;
    border: none !important;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
}

button.primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 15px -3px rgba(37, 99, 235, 0.3), 0 4px 6px -2px rgba(37, 99, 235, 0.1);
}

/* Tab Styling */
.tabs {
    border-bottom: 1px solid #334155;
}

/* Input/Output Areas */
textarea, input {
    background-color: #1e293b !important;
    border: 1px solid #334155 !important;
    color: #f1f5f9 !important;
    transition: border-color 0.2s;
}

textarea:focus, input:focus {
    border-color: #06b6d4 !important;
    box-shadow: 0 0 0 2px rgba(6, 182, 212, 0.2) !important;
}

/* Chatbot Bubbles */
.message.user {
    background: #0891b2 !important;
    color: white !important;
    border-radius: 12px 12px 0 12px !important;
}
.message.bot {
    background: #334155 !important;
    color: white !important;
    border-radius: 12px 12px 12px 0 !important;
}
"""

# Define the interface using Blocks
with gr.Blocks(title="Multi-Tool AI") as demo:
    with gr.Row(elem_classes=["container"]):
        gr.Markdown(
            """
            # 🚀 Multi-Tool AI Suite
            ### Your intelligent workspace for Summarization, Ideation, and Chat.
            """
        )

    with gr.Tabs():
        # --- Tool 1: Text Summarizer ---
        with gr.TabItem("📝 Summarizer"):
            with gr.Row():
                with gr.Column(scale=1):
                    t1_input = gr.Textbox(
                        label="📄 Input Text",
                        placeholder="Paste your article or content here...",
                        lines=12,
                        elem_id="t1-input"
                    )
                    t1_button = gr.Button("✨ Summarize Text", variant="primary", size="lg")
                with gr.Column(scale=1):
                    t1_output = gr.Textbox(
                        label="📋 Key Takeaways",
                        placeholder="Summary will appear here...",
                        lines=12,
                        interactive=False
                    )
            t1_button.click(fn=summarize_text, inputs=t1_input, outputs=t1_output)

        # --- Tool 2: Idea Generator ---
        with gr.TabItem("💡 Idea Studio"):
            with gr.Row():
                with gr.Column(scale=1):
                    t2_input = gr.Textbox(
                        label="🎯 Topic or Keyword",
                        placeholder="e.g., Future of AI, Eco-friendly startups...",
                        lines=2
                    )
                    t2_button = gr.Button("🚀 Generate Concepts", variant="primary", size="lg")
                with gr.Column(scale=2):
                    t2_output = gr.Markdown(
                        value="### 🧠 Ideas will load here..."
                    )
            t2_button.click(fn=generate_ideas, inputs=t2_input, outputs=t2_output)

        # --- Tool 3: Simple Chatbot ---
        with gr.TabItem("💬 AI Chat Assistant"):
            # Using type="messages" to support the new list-of-dicts format
            chatbot = gr.Chatbot(
                label="Conversation", 
                height=450, 
                avatar_images=(None, "https://www.shareicon.net/data/128x128/2016/09/15/829452_user_512x512.png") # Example avatar for bot
            )
            msg = gr.Textbox(label="Your Message", placeholder="Type your question here...", lines=1)
            with gr.Row():
                submit_btn = gr.Button("Send ➤", variant="primary", scale=4)
                clear = gr.Button("🗑️ Clear", variant="secondary", scale=1)

            def user_msg(user_message, history):
                # Ensure history is a list
                if history is None:
                    history = []
                # Append user message in correct format
                history.append({"role": "user", "content": user_message})
                return "", history

            def bot_response(history):
                # Get the last user message
                if not history:
                    return history
                
                last_msg_data = history[-1]
                user_content = last_msg_data.get("content", "")
                
                # Robustly handle list (multimodal) or string
                if isinstance(user_content, list):
                    # Join text parts
                    user_message = " ".join([str(x) for x in user_content if x])
                else:
                    user_message = str(user_content)
                
                # Call logic
                response_text = chat_response(user_message)
                
                # Append bot response
                history.append({"role": "assistant", "content": response_text})
                return history

            # Set up event triggers
            msg.submit(user_msg, [msg, chatbot], [msg, chatbot], queue=False).then(
                bot_response, chatbot, chatbot
            )
            submit_btn.click(user_msg, [msg, chatbot], [msg, chatbot], queue=False).then(
                bot_response, chatbot, chatbot
            )
            clear.click(lambda: [], None, chatbot, queue=False)

    gr.Markdown("--- \n*Powered by Transformer Models & Gradio*")

if __name__ == "__main__":
    # Pass theme and css here for Gradio 6.x compatibility
    demo.launch(theme=theme, css=custom_css)
