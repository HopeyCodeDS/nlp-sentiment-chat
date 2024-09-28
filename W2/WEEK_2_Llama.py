import json
from llamaapi import LlamaAPI

# Initialize the SDK
llama = LlamaAPI("LA-3112e0ebaca74e73a5a93d7f72039827118088e94de94c99a574355b419cb414")


def construct_request(prompt):
    # Construct the request payload without any function call or functions
    api_request_json = {
        "model": "llama3.1-70b",  # Ensure the model name matches your available model
        "messages": [
            {"role": "user", "content": prompt},
        ],
        "stream": False
    }

    return api_request_json



def main():
    print("Welcome to the LLaMA API Interface. Type 'quit' to exit.")

    while True:
        user_input = input("Enter your prompt: ")

        if user_input.lower() == 'quit':
            print("Exiting...")
            break

        # Call LLaMA API with user input
        llama_response = llama.run(construct_request(user_input))

        print(llama_response.json()['choices'][0]['message']['content'])


if __name__ == "__main__":
    main()