import os
import sys
from anthropic import Anthropic
from rich.console import Console
from rich.markdown import Markdown


def main():
    console = Console()

    code_query = (
        sys.argv[1] if len(sys.argv) > 1 else input("code description (and language): ")
    )

    client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

    message = client.beta.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": f"""
                           You are an extremely proficient software engineer
                           who leans toward functional programming patterns,
                           but expressiveness, readability, correctness,
                           idiomaticity, and efficiency are more important
                           to you in the end. Research and provide a strong
                           and concise coding example demonstrating the concept
                           below along with a short description explaining how
                           the code works.

                           concept: {code_query}

                           note: The coding example and description should be
                           as concise and as simple as possible. Assume the
                           user is an experienced engineer (not a beginner)
                           who is just looking for a reference example.
                        """,
            }
        ],
        mcp_servers=[
            {
                "type": "url",
                "url": "https://mcp.context7.com/mcp",
                "name": "context7",
                "authorization_token": "CONTEXT7_API_KEY",
            }
        ],
        tools=[
            {
                "type": "mcp_toolset",
                "mcp_server_name": "context7",
            },
            {
                "type": "web_search_20250305",
                "name": "web_search",
                "max_uses": 5,
            },
        ],
        betas=["mcp-client-2025-11-20"],
    )

    for entry in message.content:
        match entry:
            case e if e.type == "text":
                console.print("\n")
                console.print(Markdown(e.text))
            case _:
                continue


if __name__ == "__main__":
    main()
