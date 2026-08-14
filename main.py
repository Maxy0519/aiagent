import os
import argparse
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function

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
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]

response = client.chat.completions.create(
    model="openrouter/free", 
    messages=messages, 
    tools=available_functions, 
    temperature=0, 
)

message = response.choices[0].message

if message.tool_calls != None:
    for tool_call in message.tool_calls:
        tool_name = tool_call.function.name
        tool_args = json.loads(tool_call.function.arguments or "{}")
        result_message = call_function(tool_call, args.verbose)
        if len(result_message["content"]) == 0:
            raise Exception(f"Function {tool_name} returned an empty result.")
        if args.verbose:
            print(f"-> {result_message['content']}")
else:
    print(message.content)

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

if __name__ == "__main__":
    main()
