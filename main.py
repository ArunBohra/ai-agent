import os
import argparse

from google import genai
from google.genai import types
from dotenv import load_dotenv
from config import SYSTEM_PROMPT, GEMINI_MODEL
from call_function import available_functions, call_function

load_dotenv()


cli_parser = argparse.ArgumentParser(prog="ai-agent")
cli_parser.add_argument("user_prompt", type=str, help="User prompt")
cli_parser.add_argument("--verbose", action="store_true",
                        help="Enable verbose output")

parsed_cli_args = cli_parser.parse_args()


def main():
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("Please provide an API key for the LLM")

    prompt = parsed_cli_args.user_prompt
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

    client = genai.Client(api_key=api_key)

    if parsed_cli_args.verbose:
        print(f"User prompt: {prompt}")

    try:
        final_response = generate_content(
            client, messages, parsed_cli_args.verbose)
        if final_response:
            print("Final response:")
            print(final_response)
            return
    except Exception as e:
        print(f"Error in generate_content: {e}")


def generate_content(client, messages, verbose):
    for _ in range(20):
        response = client.models.generate_content(
            model=GEMINI_MODEL, contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT, tools=[available_functions]),
        )

        if response.usage_metadata is None:
            raise RuntimeError("Sorry can't connect with the LLM")

        if verbose:
            print(
                f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(
                f"Response tokens: {response.usage_metadata.candidates_token_count}")

        if response.candidates:
            for res_candidate in response.candidates:
                if res_candidate.content:
                    messages.append(res_candidate.content)

        function_result = []

        if response.candidates:
            for candidate in response.candidates:
                if candidate.content:
                    messages.append(candidate.content)

        if not response.function_calls:
            return response.text

        for func_call in response.function_calls or []:
            func_call_result = call_function(func_call, verbose)

            if not len(func_call_result.parts):
                raise Exception(
                    "Sorry, something went wrong while calling the functions")

            if not func_call_result.parts[0].function_response.response:
                raise Exception(
                    "Sorry, something went wrong while calling the functions")

            function_result.append(func_call_result.parts[0])

            if verbose:
                print(
                    f"-> {func_call_result.parts[0].function_response.response}")

        messages.append(types.Content(role="user", parts=function_result))


if __name__ == "__main__":
    main()
