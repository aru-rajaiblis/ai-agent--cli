# Setup
from call_function import available_functions, call_function
from prompts import system_prompt
from dotenv import load_dotenv
from openai import OpenAI
import sys
import os
import argparse
import json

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
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]

MAX_ITERS = 20

for _ in range(MAX_ITERS):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )

    if args.verbose:
        prompt_tokens = response.usage.prompt_tokens
        completion_tokens = response.usage.completion_tokens
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {completion_tokens}")

    # 1. Ambil pesan dari asisten dan masukkan ke riwayat percakapan
    message = response.choices[0].message
    messages.append(message)

    # 2. Jika tidak ada tool_calls, berarti model sudah punya jawaban akhir
    if not message.tool_calls:
        print("Final response:")
        print(message.content)
        break

    # 3. Jika ada tool_calls, eksekusi satu per satu dan kirim hasilnya ke messages
    for tool_call in message.tool_calls:
        result_message = call_function(tool_call, verbose=args.verbose)
        if not result_message.get("content"):
            raise RuntimeError(f"Empty tool response for {tool_call.function.name}")

        if args.verbose:
            print(f"-> {result_message['content']}")

        messages.append(result_message)
else:
    # Blok `else` pada `for` hanya jalan jika loop tidak pernah terkena `break`
    print(f"Error: Maximum iterations ({MAX_ITERS}) reached without a final response.")
    sys.exit(1)