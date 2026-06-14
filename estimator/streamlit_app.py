import streamlit as st
import random
import time
import requests
import os

st.title("Simple chat")


# Streamed response emulator
def response_generator():
    response = random.choice(
        [
            "Hello there! How can I assist you today?",
            "Hi, human! Is there anything I can help you with?",
            "Do you need help?",
        ]
    )
    for word in response.split():
        yield word + " "
        time.sleep(0.05)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("What is up?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        #response = st.write_stream(response_generator())
#################################################################################################        
        # Define the API endpoint
        API_BASE_URL = os.getenv("ESTIMATOR_API_BASE_URL", "http://localhost:8000")
        STREAM_ENDPOINT = f"{API_BASE_URL.rstrip('/')}/api/v1/estimate/stream"

        # Call the API
        response = requests.get(STREAM_ENDPOINT, stream=True)

        # Check if the request was successful
        if response.status_code == 200:
            # Iterate over the streamed response
            for chunk in response.iter_content(chunk_size=1024):
                # Display the chunk of data
                st.write(chunk.decode('utf-8'))
        else:
            st.error("Failed to retrieve data from the API.")
#################################################################################################
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})