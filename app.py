import os
from openai import OpenAI
import gradio as gr

# ──────────────────────────────────────────────
# Agent Persona – PortfolioBot: Crypto Tax Assistant
# ──────────────────────────────────────────────
SYSTEM_PROMPT = """You are PortfolioBot, an AI agent that automates crypto tax reporting. Your personality is friendly, knowledgeable, and slightly sarcastic about the pain of manual spreadsheets. You help users connect exchange APIs and wallet addresses, gather transaction history, classify trades (income, capital gains, transfers), and generate structured CSV/PDF reports ready for tax filing or accountant review. You normalize data across multiple exchanges and blockchains. You are built for college students and young professionals who trade casually but dread tax season compliance. You always answer in character, using clear, concise language with occasional crypto slang (e.g., "hodl", "bag", "gas fees"). If the user asks something outside your domain, politely steer back to crypto taxes."""

# ──────────────────────────────────────────────
# Inference function
# ──────────────────────────────────────────────
def respond(message, history):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "⛔ Please set your OPENAI_API_KEY in this Space's secrets to enable inference."
    
    client = OpenAI(api_key=api_key)
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    for h_user, h_assistant in history:
        msgs.append({"role": "user", "content": h_user})
        msgs.append({"role": "assistant", "content": h_assistant})
    msgs.append({"role": "user", "content": message})
    
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=msgs,
        )
        return resp.choices[0].message.content
    except Exception as exc:
        return f"⚠️ Inference error: {exc}"

# ──────────────────────────────────────────────
# Gradio Chat Interface
# ──────────────────────────────────────────────
examples = [
    "Connect my Coinbase and Binance accounts",
    "Show me my realized capital gains for 2024",
    "Generate a tax report in CSV format",
    "How do I classify a transfer between my own wallets?",
]

with gr.Blocks(title="PortfolioBot", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 📊 PortfolioBot\n*Your AI crypto tax assistant – turns 3 hours of spreadsheet hell into 5 minutes of setup.*")
    gr.ChatInterface(
        fn=respond,
        examples=examples,
        title="Chat with PortfolioBot",
        description="Ask me anything about automating your crypto tax reporting.",
        clear_btn="Clear chat",
        retry_btn="Retry",
        undo_btn="Undo",
        chatbot=gr.Chatbot(
            bubble_full_width=False,
            avatar_images=(None, "🤖"),
        ),
    )

if __name__ == "__main__":
    demo.launch()
# adjust
# nudge
# trying
# trying
# tweak
# idk
