"""
Session Manager — ADK Runner + Session Management

Manages interactive tutoring sessions using Google ADK's Runner and SessionService.
Includes robust error handling for Groq tool_use_failed errors.
"""

import re
import json
import uuid
import asyncio
import sys
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from agent_definition import root_agent

APP_NAME = "dsa_tutor_gradio"
USER_ID = "student"

MAX_RETRIES = 3
RETRY_DELAYS = [5, 15, 30]

session_service = InMemorySessionService()

runner = Runner(
    agent=root_agent,
    app_name=APP_NAME,
    session_service=session_service,
)


async def create_session() -> str:
    """Create a new tutoring session and return its ID."""
    session_id = str(uuid.uuid4())
    session = await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=session_id,
    )
    return session.id


def _extract_failed_generation(error_msg: str) -> str:
    """
    Extract usable text from Groq's tool_use_failed error.
    When Groq fails a tool call, the 'failed_generation' field often
    contains the actual response the LLM was trying to send.
    """
    # Try to extract from JSON error structure
    try:
        # Find JSON in the error message
        json_match = re.search(r'\{.*"failed_generation".*\}', error_msg, re.DOTALL)
        if json_match:
            error_data = json.loads(json_match.group())
            if "error" in error_data and "failed_generation" in error_data["error"]:
                text = error_data["error"]["failed_generation"]
            elif "failed_generation" in error_data:
                text = error_data["failed_generation"]
            else:
                text = ""

            if text:
                # Clean up: remove XML-style function tags that Groq sometimes adds
                text = re.sub(r'<function=\w+,\{[^}]*\}[^>]*>', '', text)
                text = re.sub(r'</function>', '', text)
                text = re.sub(r'<function=[^>]*>', '', text)
                text = text.strip()
                if text:
                    return text
    except (json.JSONDecodeError, KeyError, AttributeError):
        pass

    # Fallback: try to extract failed_generation as plain text
    match = re.search(r'"failed_generation"\s*:\s*"(.*?)"', error_msg, re.DOTALL)
    if match:
        text = match.group(1)
        # Unescape JSON string
        text = text.replace('\\n', '\n').replace('\\"', '"').replace('\\/', '/')
        # Clean function tags
        text = re.sub(r'<function=\w+,\{[^}]*\}[^>]*>', '', text)
        text = re.sub(r'</function>', '', text)
        text = re.sub(r'<function=[^>]*>', '', text)
        text = text.strip()
        if text:
            return text

    return ""


async def _run_agent(session_id: str, content: types.Content) -> tuple:
    """Execute agent with error recovery for Groq tool failures."""
    response_text = ""

    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=session_id,
        new_message=content,
    ):
        if event.is_final_response():
            if event.content and event.content.parts:
                for part in event.content.parts:
                    if part.text:
                        response_text += part.text

    return response_text


async def send_message(session_id: str, user_message: str) -> dict:
    """
    Send a user message to the agent and get a response.
    Handles Groq tool_use_failed errors by extracting the usable response.
    """
    content = types.Content(
        role="user",
        parts=[types.Part.from_text(text=user_message)],
    )

    last_error = None
    for attempt in range(MAX_RETRIES):
        try:
            response_text = await _run_agent(session_id, content)
            return {
                "response": response_text,
                "session_id": session_id,
            }
        except Exception as e:
            last_error = e
            error_str = str(e)

            # Handle tool_use_failed — extract the LLM's actual response
            if "tool_use_failed" in error_str or "Failed to call a function" in error_str:
                extracted = _extract_failed_generation(error_str)
                if extracted:
                    print(f"[RECOVERED] Extracted response from tool_use_failed error", file=sys.stderr)
                    return {
                        "response": extracted,
                        "session_id": session_id,
                    }
                # If extraction failed, retry with delay
                print(f"[RETRY] tool_use_failed, could not extract. Retrying...", file=sys.stderr)
                await asyncio.sleep(2)
                continue

            # Handle rate limits
            if "429" in error_str or "resource_exhausted" in error_str.lower() or "rate" in error_str.lower():
                delay = RETRY_DELAYS[min(attempt, len(RETRY_DELAYS) - 1)]
                print(f"[RETRY] Rate limit. Waiting {delay}s (attempt {attempt + 1}/{MAX_RETRIES})...", file=sys.stderr)
                await asyncio.sleep(delay)
                continue

            # Other errors — raise immediately
            raise

    # All retries exhausted
    raise last_error
