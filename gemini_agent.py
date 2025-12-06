import os
import asyncio
import google.generativeai as genai
from playwright_tools import PlaywrightTool
from PIL import Image
import json

# Configure your API key
genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))

async def main():
    if not os.environ.get("GOOGLE_API_KEY"):
        print("Please set the GOOGLE_API_KEY environment variable.")
        return

    # Initialize PlaywrightTool
    playwright_tool_instance = PlaywrightTool()
    await playwright_tool_instance.initialize(headless=False)

    # --- Define tools using the proper structure for Google Generative AI SDK ---
    tools = [
        {
            "function_declarations": [
                {
                    "name": "navigate_url",
                    "description": "Navigates the browser to a specified URL.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "url": {"type": "string", "description": "The URL to navigate to."}
                        },
                        "required": ["url"]
                    }
                },
                {
                    "name": "take_screenshot",
                    "description": "Takes a screenshot of the current page and saves it to a file.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "path": {"type": "string", "description": "The file path to save the screenshot."}
                        },
                        "required": ["path"]
                    }
                },
                {
                    "name": "get_console_logs",
                    "description": "Retrieves the console logs from the current page.",
                    "parameters": {
                        "type": "object",
                        "properties": {}
                    }
                },
                {
                    "name": "execute_js",
                    "description": "Executes a JavaScript snippet in the browser and returns the result.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "code": {"type": "string", "description": "The JavaScript code to execute."}
                        },
                        "required": ["code"]
                    }
                },
                {
                    "name": "write_html_css",
                    "description": "Writes HTML and CSS code to a specified file.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "file_path": {"type": "string", "description": "The path to the file to write."},
                            "content": {"type": "string", "description": "The HTML/CSS content to write."}
                        },
                        "required": ["file_path", "content"]
                    }
                },
                {
                    "name": "get_dom",
                    "description": "Gets the DOM content of the current page.",
                    "parameters": {
                        "type": "object",
                        "properties": {}
                    }
                },
                {
                    "name": "click_element",
                    "description": "Clicks an element on the page identified by a selector.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "selector": {"type": "string", "description": "The CSS selector of the element to click."}
                        },
                        "required": ["selector"]
                    }
                }
            ]
        }
    ]

    # Initialize the Gemini model
    model = genai.GenerativeModel(
        model_name="gemini-1.5-pro-latest",
        tools=tools
    )

    chat = model.start_chat(enable_automatic_function_calling=False)

    print("Gemini Agent (Playwright) initialized. Type 'exit' to quit.")
    print("You can now instruct the agent to perform web-related tasks.")

    try:
        while True:
            user_input = input("You: ")
            if user_input.lower() == 'exit':
                break

            # Send user input to the model
            response = await chat.send_message(user_input)

            # Manual agentic loop
            while response.parts and response.parts[0].function_call:
                function_call = response.parts[0].function_call
                function_name = function_call.name
                function_args = {k: v for k, v in function_call.args.items()}

                print(f"Gemini wants to call tool: {function_name} with args: {function_args}")

                # Dynamically call the function
                if hasattr(playwright_tool_instance, function_name):
                    tool_function = getattr(playwright_tool_instance, function_name)
                    if asyncio.iscoroutinefunction(tool_function):
                        result = await tool_function(**function_args)
                    else:
                        result = tool_function(**function_args)
                    print(f"Tool result: {result}")

                    # --- LÓGICA MULTIMODAL (Paso 3) ---
                    multimodal_parts = []
                    if function_name == 'take_screenshot':
                        path = function_args.get('path', 'screenshot.png')
                        if os.path.exists(path):
                            image = Image.open(path)
                            multimodal_parts.append(image)
                            print(f"Gemini now has visual context: {path}")

                    # Send the tool result AND visual data (if it exists)
                    response = await chat.send_message(
                        [
                            {
                                "function_response": {
                                    "name": function_name,
                                    "response": {"result": result}
                                }
                            },
                            *multimodal_parts
                        ]
                    )
                else:
                    print(f"Error: Tool function '{function_name}' not found.")
                    break

            # Process final text response
            for part in response.parts:
                if part.text:
                    print(f"Gemini: {part.text}")

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        await playwright_tool_instance.close()
        print("Gemini Agent (Playwright) shut down.")

if __name__ == "__main__":
    asyncio.run(main())