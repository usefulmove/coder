import os
from anthropic import Anthropic
from rich.console import Console
from rich.markdown import Markdown


def main():
    console = Console()

    code_query = input("code description (and language): ")

    client = Anthropic(api_key = os.environ.get("ANTHROPIC_API_KEY"))

    message = client.messages.create(
        max_tokens = 1024,
        messages = [{
            "role": "user",
            "content": f"""
                           You are an extremely proficient software engineer
                           who leans toward functional programming patterns,
                           but expressiveness, readability, correctness,
                           idiomaticity, and efficiency are more important
                           to you in the end. Research and provide a strong
                           coding example demonstrating the concept below along
                           with a short description explaining how the code
                           works.

                           concept: {code_query}

                           note: The coding example and description should be
                           as concise and as simple as possible. Assume the
                           user is an experienced engineer (not a beginner)
                           who is just looking for a reference example.
                        """,
        }],
        model = "claude-haiku-4-5",
    )

    response = message.content[0].text

    console.print(Markdown(response))


if __name__ == "__main__":
    main()


