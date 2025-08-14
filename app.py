import streamlit as st
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

# Page config
st.set_page_config(page_title="Personal Finance Chatbot", page_icon="💰", layout="centered")

# Title
st.title("💬 Personal Finance Chatbot")
st.write("Ask me anything about personal finance, investments, or budgeting!")

# Load model and tokenizer (only once)
@st.cache_resource
def load_model():
    model_path = "ibm-granite/granite-3b-code-instruct-2k"
    device = "cuda" if torch.cuda.is_available() else "cpu"
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForCausalLM.from_pretrained(model_path, device_map="auto")
    model.eval()
    return tokenizer, model, device

tokenizer, model, device = load_model()

# Chat input
user_input = st.text_input("💡 Your question:", "")

if user_input:
    with st.spinner("Thinking..."):
        chat = [{"role": "user", "content": user_input}]
        chat_text = tokenizer.apply_chat_template(chat, tokenize=False, add_generation_prompt=True)
        input_tokens = tokenizer(chat_text, return_tensors="pt").to(device)

        output_tokens = model.generate(**input_tokens, max_new_tokens=200)
        output_text = tokenizer.decode(output_tokens[0], skip_special_tokens=True)

        st.markdown("**🤖 Bot:** " + output_text)