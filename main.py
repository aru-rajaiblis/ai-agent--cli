# Setup
import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

# Setup agar cli bisa menerima sebuah input

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

# Setup https

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key = api_key
)

messages = [
    {"role": "user", "content": args.user_prompt},
]

response = client.chat.completions.create(
    model = "openrouter/free",
    messages = messages
)


reasoning_tokens = response.usage.completion_tokens_details.reasoning_tokens
prompt_token = response.usage.prompt_tokens 
body = response.choices[0].message.content 

if args.verbose:
    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {prompt_token}")
    print(f"Response tokens: {reasoning_tokens}")

from functions.get_files_info import get_files_info

print(get_files_info("calculator", "."))
print(get_files_info("calculator", "/bin"))
print(get_files_info("calculator", "../"))
print(get_files_info("calculator", "main.py"))

print("Response:")
print(body)