import argparse
import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from call_function import available_functions
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    # Add argument name is verbose as in thats what its reference point is then add an action, not sure what that does yet and help text // THE action store_true makes it be read as a boolean value

    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    user_message_content = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=user_message_content,
        tools=available_functions,  # type: ignore
        temperature=0,  # what dors thet emp mean
    )

    if response.usage is None:
        raise RuntimeError("API unavailable at the moment please try again later!")
    else:
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
            print({response.choices[0].message.content})
        else:
            print({response.choices[0].message.content})
            message = response.choices[0].message
            if message.tool_calls:
                for tool_call in message.tool_calls:  # type: ignore
                    function_args = json.loads(tool_call.function.arguments or "{}")
                    print(
                        f"Calling function: {tool_call.function.name}({function_args})"
                    )
            else:
                print({response.choices[0].message.content})


if __name__ == "__main__":
    main()
