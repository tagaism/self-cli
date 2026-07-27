import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI



def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()
    responce = client.chat.completions.create(
        model="openrouter/free",
        messages=[{
            "role": "user",
            "content": args.user_prompt,
        }]
    )
    print(f"Prompt tokens: {responce.usage.prompt_tokens}")
    print(f"Response tokens: {responce.usage.completion_tokens}")
    print(f"Response: {responce.choices[0].message.content}")


if __name__ == "__main__":
    main()
