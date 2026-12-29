# import os
# import streamlit as st

# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser

# # Load environment variables
# load_dotenv()
# # Streamlit page configuration
# st.set_page_config(
#     page_title="My AI Chatbot",
#     page_icon="🤖"
# )

# # Application title
# st.title("🤖 My AI Chatbot")
# st.write("Welcome! Ask me anything.")
# st.text_input("enter the questions")

# # Initialize LLM
# llm = ChatGroq(
#     model_name="openai/gpt-oss-20b",
#     temperature=0.7
# )

# # Create prompt
# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are a helpful chatbot. Your name is Pavan. You are a software engineer earning 20 LPA."),
#     ("human", "{user}")
# ])

# # Output parser
# parser = StrOutputParser()

# # Create chain
# chain = prompt | llm | parser

# # User input
# user_input = input("Enter your message: ")

# # Generate response
# response = chain.invoke({"user": user_input})

# print("Chatbot:", response)

import os
import streamlit as st

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load API key
load_dotenv()

# Streamlit page configuration
st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖"
)

# Application title
st.title("🤖 My AI Chatbot")
st.write("Welcome! Ask me anything.")

# Initialize LLM
llm = ChatGroq(
    model_name="openai/gpt-oss-20b",
    temperature=0.7
)

# Create prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant."),
    ("human", "{user}")
])

# Output parser
parser = StrOutputParser()

# Create chain
chain = prompt | llm | parser

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User chat input
user_input = st.chat_input("Enter your message...")

if user_input:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    # Generate chatbot response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = chain.invoke({
                "user": user_input
            })

            st.write(response)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

# Clear chat button
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
