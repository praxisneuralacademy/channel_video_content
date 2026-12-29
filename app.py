
import streamlit as st
import ollama

st.set_page_config(
    page_title="PraxisNeural AI",
    page_icon="🤖"
)

st.title("🤖 PraxisNeural AI Chatbot")
st.caption("Powered by Python, Ollama and Streamlit")

MODEL = "llama3.2:1b"

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("Clear Conversation"):
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask me anything...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                response = ollama.chat(
                    model=MODEL,
                    messages=st.session_state.messages
                )

            answer = response.message.content
            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:
            st.error(f"Ollama error: {error}")
