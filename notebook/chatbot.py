"""
Simple langChain Streamlit App with Groq
A beginner-friendly version focusing on core concepts
"""

import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

# Page Config
st.set_page_config(page_title="Simple langChain Chatbot with Groq", page_icon="🛜")

# title
st.title("🚀 Simple langChain Chat with Groq")
st.markdown("Learn LangChain Basics with Groq's ultra-fast inference!")

with st.sidebar:
    st.header("Settings")

    #API Key
    api_key = st.text_input("GROQ API KEY", type="password", help="Get Free API Key at console.groq.com")

    # Model Selection
    model_name = st.selectbox(
        "Model",
        [
            "llama-3.1-8b-instant",
            "llama-3.3-70b-versatile",
            "meta-llama/llama-4-scout-17b-16e-instruct",
            "qwen/qwen3-32b",
            "openai/gpt-oss-20b",
            "openai/gpt-oss-120b",
            "allam-2-7b",
            "groq/compound-mini",
            "groq/compound",
        ],
        index=0
    )

    # Clear button
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

#Initialize LLM
@st.cache_resource
def get_chain(api_key,model_name):
    if not api_key:
        return None
    
    # Initialize the  GROQ Model
    llm = ChatGroq(groq_api_key=api_key, model_name = model_name, temperature=0.7, streaming= True)

    # Create prompt template
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant powered by Groq. Answer questions clearly and concisely."),
        ("user", "{question}")
    ])

    # Create Chain
    chain = prompt | llm | StrOutputParser()
    return chain

chain = get_chain(api_key, model_name)

if not chain:
    st.warning(" Please enter your Groq API key in the sidebar to start chatting")
    st.markdown("[Get your free Api Key here](https://console.groq.com)")

else:
    # Display the chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # Chat input
    if question:= st.chat_input("Ask me anything"):
        # add user message to session state
        st.session_state.messages.append({"role":"user","content": question})
        with st.chat_message("user"):
            st.write(question)

        # generate response
        with st.chat_message("assistant"):
            full_response = ""
            message_placeholder = st.empty()

            try:
                #stream response from Groq
                for chunk in chain.stream({"question": question}):
                    full_response += chunk
                    message_placeholder.markdown(full_response + "|")
                
                message_placeholder.markdown(full_response)

                # add to history
                st.session_state.messages.append({"role": "assistant", "content": full_response})

            except Exception as e:
                st.error(f"Error: {str(e)}")

# Exapmles
if len(st.session_state.messages) == 0:
    st.markdown("---")
    st.markdown("### 💡Try these examples:")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("-What is a chatbot?")
        st.markdown("-Explain LangChain in simple words")

    with col2:
        st.markdown("-Give me 5 Python practice ideas")
        st.markdown("-Write a short poem about technology")

#Footer
st.markdown("---")
st.markdown("Build with LangChain & Groq | Experience the speed")
