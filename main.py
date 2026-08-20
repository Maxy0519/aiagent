import os
import argparse
import json
import sys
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

def agent_loop():
    for i in range(20):
        response = client.chat.completions.create(
            model="openrouter/free", 
            messages=messages, 
            tools=available_functions, 
            temperature=0, 
        )
        message = response.choices[0].message
        messages.append(message)
        if message.tool_calls != None:
            for tool_call in message.tool_calls:
                tool_name = tool_call.function.name
                tool_args = json.loads(tool_call.function.arguments or "{}")
                result_message = call_function(tool_call, args.verbose)
                messages.append(result_message)
                if len(result_message["content"]) == 0:
                    raise Exception(f"Function {tool_name} returned an empty result.")
                if args.verbose:
                    print(f"-> {result_message['content']}")
        else:
            print(message.content)
            return response
    print("Max iterations reached. The agent did not finish.")
    sys.exit(1)

def has_verbose(tf, response):
    if tf:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens} \n Response tokens: {response.usage.completion_tokens}")

def main():
    response = agent_loop()
    if api_key == None:
        raise RuntimeError("API key was not found.")
    if response.usage == None:
        raise RuntimeError("Unable to extract usage information.")
    has_verbose(args.verbose, response)

if __name__ == "__main__":
    main()
