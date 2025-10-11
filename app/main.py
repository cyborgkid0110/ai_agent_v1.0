"""Interactive CLI for AI Agent with continuous chat and help command."""
import argparse
from ingest import ingest_pdf, ingest_url, list_collected
from retriever import retrieve, build_prompt
from llm_client import ask_system_user
from memory import save_memory, recall_similar
from rich.console import Console
from rich.markdown import Markdown

SYSTEM_PROMPT = (
    "You are an assistant specialized in Python coding. Use retrieved documents as primary source. "
    "Be concise and provide runnable code when appropriate."
)

console = Console()


def cmd_ingest_pdf(path):
    n = ingest_pdf(path)
    console.print(f"[green]Ingested {n} chunks from {path}[/green]")


def cmd_ingest_url(url):
    n = ingest_url(url)
    console.print(f"[green]Ingested {n} chunks from {url}[/green]")


def ask_agent(query):
    retrieved = retrieve(query)
    prompt = build_prompt(SYSTEM_PROMPT, query, retrieved)
    resp = ask_system_user(SYSTEM_PROMPT, prompt, temperature=0.0, max_tokens=1024)
    console.print("\n[bold cyan]--- AGENT RESPONSE ---[/bold cyan]")
    console.print(Markdown(resp))
    save_memory(key=str(hash(query)), text=f"Q: {query}\nA: {resp[:1500]}")


def show_memory(query):
    res = recall_similar(query)
    console.print("[bold yellow]Similar memories:[/bold yellow]")
    for r in res:
        console.print(r)


def interactive_mode():
    console.print("[bold magenta]Entering interactive mode. Type your question below.[/bold magenta]")
    console.print("Type [green]help[/green] for usage or [red]exit[/red] to quit.\n")
    while True:
        try:
            query = console.input("[bold blue]You> [/bold blue]").strip()
            if not query:
                continue
            if query.lower() in {"exit", "quit"}:
                console.print("[red]Goodbye![/red]")
                break
            elif query.lower() == "help":
                console.print(Markdown(
                    """### Available Commands
                    - **ask <question>** — Ask the agent a question (default mode).
                    - **ingest-pdf <path>** — Add a PDF document to the knowledge base.
                    - **ingest-url <url>** — Add a webpage to the knowledge base.
                    - **mem <query>** — Retrieve related memories.
                    - **exit** — Quit the CLI.
                    """
                ))
                continue
            elif query.startswith("ingest-pdf "):
                path = query.split("ingest-pdf ", 1)[1].strip()
                cmd_ingest_pdf(path)
            elif query.startswith("ingest-url "):
                url = query.split("ingest-url ", 1)[1].strip()
                cmd_ingest_url(url)
            elif query.startswith("mem "):
                q = query.split("mem ", 1)[1].strip()
                show_memory(q)
            else:
                ask_agent(query)
        except KeyboardInterrupt:
            console.print("\n[red]Interrupted. Type 'exit' to quit.[/red]")
        except Exception as e:
            console.print(f"[red]Error:[/red] {e}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="AI Agent CLI (Interactive Mode)")
    parser.add_argument("--interactive", action="store_true", help="Start interactive chat mode")
    args = parser.parse_args()

    if args.interactive:
        interactive_mode()
    else:
        console.print(Markdown(
            """### Usage
            Run with `--interactive` to start chat mode:

            ```bash
            python app/main.py --interactive
            ```

            Or use one-shot commands (deprecated):
            - `python app/main.py ingest-pdf <path>`
            - `python app/main.py ingest-url <url>`
            - `python app/main.py mem <query>`
            - `python app/main.py ask <question>`
            """
        ))
