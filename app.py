import streamlit as st
import wikipedia
from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")  # much smaller, works on CPU

# 🎨 Streamlit UI
st.set_page_config(page_title="Learning Assistant Agent", page_icon="🎓", layout="wide")
st.title("🎓 Learning Assistant Agent")
st.write("Ask me anything and I'll explain it in simple words!")

# User input
query = st.text_input("🔍 Enter your question here:")

if st.button("Get Answer") and query:
    try:
        # Step 1: Wikipedia summary
        summary = wikipedia.summary(query, sentences=2)
        st.info(f"📘 **Wikipedia Summary:** {summary}")
    except Exception:
        summary = "I couldn't find info on Wikipedia. Let me try generating an answer."
        st.warning("⚠️ Wikipedia search failed. Falling back to AI.")

    # Step 2: AI response
    with st.spinner("🤖 Thinking..."):
        prompt = f"Explain this in simple words for a student: {summary if summary else query}"
        response = generator(prompt, max_length=150, num_return_sequences=1)[0]["generated_text"]

    st.success("✅ Here's the explanation:")
    st.write(response)
