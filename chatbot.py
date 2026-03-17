from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import requests


OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"
PROJECT_ROOT = Path(__file__).resolve().parent
PROMPTS_DIR = PROJECT_ROOT / "prompts"
EVAL_DIR = PROJECT_ROOT / "eval"
RESULTS_PATH = EVAL_DIR / "results.md"


@dataclass(frozen=True)
class QueryExample:
    original_support_issue: str
    ecommerce_query: str


ADAPTED_QUERIES: list[QueryExample] = [
    QueryExample("My wifi driver is not working after the latest update.", "My discount code is not working at checkout after your latest sale update."),
    QueryExample("How do I check the logs for the apache server?", "How do I track the shipping status of my recent order?"),
    QueryExample("I forgot my root password and cannot log in.", "I forgot my account password and cannot sign in to view my orders."),
    QueryExample("The package manager says there are broken dependencies.", "My cart says there is an error and will not let me complete checkout."),
    QueryExample("How can I install a printer driver on Ubuntu?", "How can I add a new shipping address to my account before I place an order?"),
    QueryExample("My system freezes every time I wake it from sleep.", "Your app freezes every time I open my saved wishlist."),
    QueryExample("The update downloaded, but the install keeps failing.", "My payment goes through verification, but the order placement keeps failing."),
    QueryExample("How do I remove an old kernel safely?", "How do I cancel an old order that has not shipped yet?"),
    QueryExample("I plugged in my webcam but it is not detected.", "I received a gift card, but it is not being detected when I enter the code."),
    QueryExample("The screen resolution changed and now everything looks wrong.", "The product photos on your site look distorted and I cannot tell which color I am ordering."),
    QueryExample("How do I mount an external drive?", "How do I save items for later instead of buying them right now?"),
    QueryExample("I need help connecting to a shared network printer.", "I need help sending part of my order to a different address as a gift."),
    QueryExample("Audio works on speakers but not on my headset.", "I can receive order emails, but I am not getting shipping updates by text message."),
    QueryExample("The application crashes as soon as I open it.", "The checkout page closes as soon as I try to apply store credit."),
    QueryExample("How do I roll back to the previous version after an update?", "How do I switch back to the previous size or color after I already updated my order?"),
    QueryExample("The terminal says permission denied when I run the script.", "The site says payment denied when I try to use my card, but my bank says the card is fine."),
    QueryExample("Where can I find the system settings for language and region?", "Where can I update the language and region settings for my shopping account?"),
    QueryExample("The backup completed, but I cannot restore the files.", "My return was marked received, but I still cannot see my refund in the account."),
    QueryExample("My Bluetooth mouse disconnects every few minutes.", "My subscription box order disappears from my account every few minutes when I refresh the page."),
    QueryExample("How do I see which processes are using the most memory?", "How do I see which items in my cart are causing the total price to increase the most?"),
]


def load_template(template_name: str) -> str:
    template_path = PROMPTS_DIR / template_name
    return template_path.read_text(encoding="utf-8")


def query_ollama(prompt: str, timeout_seconds: int = 180) -> str:
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
    }

    response = requests.post(OLLAMA_ENDPOINT, json=payload, timeout=timeout_seconds)
    response.raise_for_status()
    return response.json().get("response", "").strip()


def format_markdown_cell(text: str) -> str:
    escaped = text.replace("|", "\\|").replace("\r\n", "\n").replace("\n", "<br>")
    return escaped


def build_results_markdown(rows: Iterable[dict[str, str]]) -> str:
    header = """# Offline Customer Support Chatbot Evaluation\n\n## Scoring Rubric\n\n- Relevance (1-5): How well the response addresses the customer's question.\n- Coherence (1-5): How clear, grammatical, and easy the response is to understand.\n- Helpfulness (1-5): How actionable and useful the response is for the customer.\n\n## Query Adaptation Notes\n\n| Query # | Ubuntu-Style Support Issue | Adapted E-commerce Query |\n| --- | --- | --- |\n"""
    adaptation_rows = "\n".join(
        f"| {index} | {format_markdown_cell(example.original_support_issue)} | {format_markdown_cell(example.ecommerce_query)} |"
        for index, example in enumerate(ADAPTED_QUERIES, start=1)
    )
    results_header = """\n\n## Results Log\n\n| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n| --- | --- | --- | --- | --- | --- | --- |\n"""
    results_rows = "\n".join(
        f"| {row['query_number']} | {format_markdown_cell(row['customer_query'])} | {row['prompting_method']} | {format_markdown_cell(row['response'])} | {row['relevance']} | {row['coherence']} | {row['helpfulness']} |"
        for row in rows
    )
    return header + adaptation_rows + results_header + results_rows + "\n"


def run_evaluation(limit: int | None = None) -> list[dict[str, str]]:
    zero_shot_template = load_template("zero_shot_template.txt")
    one_shot_template = load_template("one_shot_template.txt")
    selected_queries = ADAPTED_QUERIES[:limit] if limit else ADAPTED_QUERIES

    rows: list[dict[str, str]] = []
    for index, example in enumerate(selected_queries, start=1):
        print(f"Processing query {index}/{len(selected_queries)}")

        zero_shot_prompt = zero_shot_template.format(query=example.ecommerce_query)
        zero_shot_response = query_ollama(zero_shot_prompt)
        rows.append(
            {
                "query_number": str(index),
                "customer_query": example.ecommerce_query,
                "prompting_method": "Zero-Shot",
                "response": zero_shot_response,
                "relevance": "TBD",
                "coherence": "TBD",
                "helpfulness": "TBD",
            }
        )

        one_shot_prompt = one_shot_template.format(query=example.ecommerce_query)
        one_shot_response = query_ollama(one_shot_prompt)
        rows.append(
            {
                "query_number": str(index),
                "customer_query": example.ecommerce_query,
                "prompting_method": "One-Shot",
                "response": one_shot_response,
                "relevance": "TBD",
                "coherence": "TBD",
                "helpfulness": "TBD",
            }
        )

    return rows


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Evaluate zero-shot and one-shot prompting with Ollama.")
    parser.add_argument("--limit", type=int, default=None, help="Optional number of adapted queries to process.")
    parser.add_argument(
        "--output",
        type=Path,
        default=RESULTS_PATH,
        help="Path to the markdown file that will store the evaluation results.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)

    try:
        rows = run_evaluation(limit=args.limit)
    except requests.RequestException as exc:
        error_message = {
            "error": "Failed to query Ollama.",
            "details": str(exc),
            "endpoint": OLLAMA_ENDPOINT,
            "model": MODEL_NAME,
        }
        print(json.dumps(error_message, indent=2))
        raise SystemExit(1) from exc

    markdown_output = build_results_markdown(rows)
    args.output.write_text(markdown_output, encoding="utf-8")
    print(f"Saved results to {args.output}")


if __name__ == "__main__":
    main()