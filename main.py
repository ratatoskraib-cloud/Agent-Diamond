import os
import argparse
import sys
from dotenv import load_dotenv
from google.genai import types
from google import genai
from prompts import system_prompt
from call_function import *


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    if api_key == None:
        raise RuntimeError("The API key is empty.")

    client = genai.Client(api_key=api_key)

    for _ in range(20):
        response = client.models.generate_content(
        model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0)
        )
        if response.usage_metadata == None:
            raise RuntimeError('Failed API request')
        
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        if args.verbose == True:
            print(f'User prompt: {args.user_prompt}')
            print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
            print(f'Response tokens: {response.usage_metadata.candidates_token_count}')
        if response.function_calls:
            function_result = []
            for function_call in response.function_calls:
                call_function_result = call_function(function_call, args.verbose)
                if call_function_result.parts == []:
                    raise Exception("Missing parts list.")
                if call_function_result.parts[0].function_response is None:
                    raise Exception("Missing FunctionResponse object.")
                if call_function_result.parts[0].function_response.response is None:
                    raise Exception("Missing response.")          
                function_result.append(call_function_result.parts[0])
                messages.append(types.Content(role="user", parts=function_result))
                if args.verbose:
                    print(f"-> {call_function_result.parts[0].function_response.response}")
                
        else:
            print(response.text)
            return
    
    if _ == 20:
        print("Max number of iterations reached")
        sys.exit(1)



if __name__ == "__main__":
    main()
