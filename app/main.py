import json

from fastapi import FastAPI
from pydantic import BaseModel

from app.groq_client import client
from app.config import MODEL_NAME
from app.prompts import SYSTEM_PROMPT
from app.tools import get_weather, get_current_time

app = FastAPI()


# -----------------------------
# Request Schema
# -----------------------------
class QueryRequest(BaseModel):
    query: str


# -----------------------------
# Tool Definitions
# -----------------------------
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get weather information for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "Name of the city"
                    }
                },
                "required": ["city"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Get current time of a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "Name of the city"
                    }
                },
                "required": ["city"]
            }
        }
    }
]


# -----------------------------
# Chat Endpoint
# -----------------------------
@app.post("/chat")
def chat(request: QueryRequest):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": request.query
        }
    ]

    # --------------------------------
    # First LLM Call
    # --------------------------------
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        tools=TOOLS,
        tool_choice="auto"
    )

    response_message = response.choices[0].message

    print("\nFIRST RESPONSE:\n")
    print(response_message)

    tool_calls = response_message.tool_calls

    # --------------------------------
    # If Tool Call Exists
    # --------------------------------
    if tool_calls:

        available_functions = {
            "get_weather": get_weather,
            "get_current_time": get_current_time
        }

        messages.append(
            {
                "role": "assistant",
                "content": response_message.content,
                "tool_calls": [
                    {
                        "id": tool_call.id,
                        "type": "function",
                        "function": {
                            "name": tool_call.function.name,
                            "arguments": tool_call.function.arguments
                        }
                    }
                    for tool_call in tool_calls
                ]
            }
        )

        # --------------------------------
        # Execute Tool
        # --------------------------------
        for tool_call in tool_calls:

            function_name = tool_call.function.name

            function_to_call = available_functions[function_name]

            function_args = json.loads(
                tool_call.function.arguments
            )

            function_response = function_to_call(
                city=function_args.get("city")
            )

            print("\nTOOL RESPONSE:\n")
            print(function_response)

            messages.append(
                {
                    "tool_call_id": tool_call.id,
                    "role": "tool",
                    "name": function_name,
                    "content": json.dumps(function_response)
                }
            )

        # --------------------------------
        # Second LLM Call
        # --------------------------------
        second_response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages
        )

        final_answer = (
            second_response
            .choices[0]
            .message
            .content
        )

        return {
            "response": final_answer
        }

    # --------------------------------
    # No Tool Call
    # --------------------------------
    return {
        "response": response_message.content
    }