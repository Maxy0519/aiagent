import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [
    {"role": "user", "content": args.user_prompt},
]

response = client.chat.completions.create(model="openrouter/free", messages=messages)

if api_key == None:
    raise RuntimeError("API key was not found.")
if response.usage == None:
    raise RuntimeError("Unable to extract usage information.")

def has_verbose(tf):
    if tf:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens} \n Response tokens: {response.usage.completion_tokens}")

def main():
    has_verbose(args.verbose)
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()
