import json
import streamlit as st
from llamaapi import LlamaAPI

# Access the API key from the secrets file
llama_api_key = st.secrets["LLAMA_API_KEY"]

# Initialize the LLaMA API with the key from secrets
llama = LlamaAPI(llama_api_key)

def construct_request(prompt):
    # Construct the request payload
    api_request_json = {
        "model": "llama3.1-70b",
        "messages": [
            {"role": "user", "content": prompt},
        ],
        "max_tokens": 1024,
        "stream": False
    }
    return api_request_json

def main():
    st.title("LLaMA API Chatbot 🤖")

    # Initialize the chat history if it doesn't exist
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Get user input from chat input field
    prompt = st.chat_input("Ask me anything...")

    if prompt:
        # Display user message in the chat
        with st.chat_message("user"):
            st.markdown(prompt)
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Construct the request payload for LLaMA API
        request_payload = construct_request(prompt)

        # Call the LLaMA API
        llama_response = llama.run(request_payload)

        # Extract the assistant's response
        assistant_response = llama_response.json()['choices'][0]['message']['content']

        # Display assistant response in the chat
        with st.chat_message("assistant"):
            st.markdown(assistant_response)

        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": assistant_response})

if __name__ == "__main__":
    main()
