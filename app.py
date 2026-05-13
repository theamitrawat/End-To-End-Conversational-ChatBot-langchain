import os

import streamlit as st
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq


load_dotenv()

GROQ_MODELS = [
    "llama-3.1-8b-instant",
    "llama-3.3-70b-versatile",
    "meta-llama/llama-4-scout-17b-16e-instruct",
    "qwen/qwen3-32b",
    "openai/gpt-oss-20b",
    "openai/gpt-oss-120b",
    "allam-2-7b",
    "groq/compound-mini",
    "groq/compound",
]


def get_default_api_key() -> str:
    try:
        return st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        return os.getenv("GROQ_API_KEY", "")


@st.cache_resource
def get_chain(api_key: str, model_name: str):
    if not api_key:
        return None

    llm = ChatGroq(
        groq_api_key=api_key,
        model_name=model_name,
        temperature=0.7,
        streaming=True,
    )

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a helpful assistant powered by Groq. Answer questions clearly and concisely.",
            ),
            ("user", "{question}"),
        ]
    )

    return prompt | llm | StrOutputParser()


def main():
    st.set_page_config(page_title="LangChain Chatbot with Groq", page_icon=":material/chat:")

    st.title("LangChain Chatbot with Groq")
    st.markdown("A simple conversational chatbot powered by LangChain and Groq.")

    with st.sidebar:
        st.header("Settings")

        api_key = st.text_input(
            "Groq API key",
            value=get_default_api_key(),
            type="password",
            help="Add GROQ_API_KEY in Streamlit secrets or paste it here.",
        )

        model_name = st.selectbox("Model", GROQ_MODELS, index=0)

        if st.button("Clear chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    chain = get_chain(api_key, model_name)

    if not chain:
        st.warning("Enter your Groq API key in the sidebar to start chatting.")
        st.markdown("[Get a free Groq API key](https://console.groq.com)")
    else:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.write(message["content"])

        if question := st.chat_input("Ask me anything"):
            st.session_state.messages.append({"role": "user", "content": question})
            with st.chat_message("user"):
                st.write(question)

            with st.chat_message("assistant"):
                full_response = ""
                message_placeholder = st.empty()

                try:
                    for chunk in chain.stream({"question": question}):
                        full_response += chunk
                        message_placeholder.markdown(full_response + "|")

                    message_placeholder.markdown(full_response)
                    st.session_state.messages.append(
                        {"role": "assistant", "content": full_response}
                    )
                except Exception as exc:
                    st.error(f"Error: {exc}")

    if len(st.session_state.messages) == 0:
        st.markdown("---")
        st.markdown("### Try these examples")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("- What is a chatbot?")
            st.markdown("- Explain LangChain in simple words")
        with col2:
            st.markdown("- Give me 5 Python practice ideas")
            st.markdown("- Write a short poem about technology")

    st.markdown("---")
    st.markdown("Built with LangChain, Streamlit, and Groq.")


if __name__ == "__main__":
    main()
