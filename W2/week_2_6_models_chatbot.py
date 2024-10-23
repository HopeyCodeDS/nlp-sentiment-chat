import json
import streamlit as st
from huggingface_hub import InferenceClient
from llamaapi import LlamaAPI

# Initialize the SDK for LLaMA API

# Access the API key from the secrets file
llama_api_key = st.secrets["LLAMA_API_KEY"]

# Initialize the LLaMA API with the key from secrets
llama = LlamaAPI(llama_api_key)

# Set your model and API token for Hugging Face
API_TOKEN = st.secrets["HUGGINGFACE_API_KEY"]

# Initialize Hugging Face clients
phi3_client = InferenceClient(model="microsoft/Phi-3-mini-4k-instruct", token=API_TOKEN)
phi3_5_client = InferenceClient(model="microsoft/Phi-3.5-mini-instruct", token=API_TOKEN)
lama3_8b = InferenceClient(model="meta-llama/Meta-Llama-3-8B-Instruct", token=API_TOKEN)
gemma_2_2b_it = InferenceClient(model="google/gemma-2-2b-it", token=API_TOKEN)
minstral_nemo_instruct = InferenceClient(model="mistralai/Mistral-Nemo-Instruct-2407", token=API_TOKEN)

# Dictionary to map model names to their respective clients
models = {
    "Phi-3-mini-4k-instruct": phi3_client,
    "Phi-3.5-mini-instruct": phi3_5_client,
    "Meta-Llama-3-8B-Instruct": lama3_8b,
    "Gemma-2-2b-it": gemma_2_2b_it,
    "Mistral-Nemo-Instruct-2407": minstral_nemo_instruct,
    "llama3.1-70b": llama
}


# Construct request for LLaMA API
def construct_request(prompt):
    api_request_json = {
        "model": "llama3.1-70b",
        "messages": [
            {"role": "user", "content": prompt},
        ],
        "stream": False
    }
    return api_request_json


# Call Hugging Face models
def call_llm(inference_client, prompt):
    response = inference_client.post(
        json={"inputs": prompt, "parameters": {"max_new_tokens": 500}},
        task="text-generation"
    )
    return json.loads(response.decode())[0]["generated_text"]


# Call LLaMA model
def call_llama(prompt):
    llama_response = llama.run(construct_request(prompt))
    return llama_response.json()['choices'][0]['message']['content']


# Streamlit app main function
def main():
    st.title("LLM API Interface")

    # Dropdown menu to select model
    model_choice = st.selectbox(
        "Select the model to use",
        options=list(models.keys())
    )

    # Text area for user input
    prompt = st.text_area("Enter your prompt")

    # Button to submit the prompt
    if st.button("Submit"):
        if not prompt:
            st.warning("Please enter a prompt!")
        else:
            st.write(f"**Model Selected**: {model_choice}")

            # Call the appropriate model based on the selection
            if model_choice == "llama3.1-70b":  # Call LLaMA
                response = call_llama(prompt)
            else:  # Call Hugging Face models
                response = call_llm(models[model_choice], prompt)

            # Display the model's response
            st.write(f"**Response from {model_choice}**:\n")
            st.write(response)


# Run the app
if __name__ == "__main__":
    main()
