import re
import json
from pathlib import Path
from collections import Counter


import re


def clean_tickets(tickets):
    """
    Remove duplicate and invalid tickets,
    clean whitespace, and remove HTML tags.

    Args:
        tickets (list): List of ticket dictionaries.

    Returns:
        list: Cleaned ticket dictionaries.
    """

    cleaned_tickets = []
    seen_ticket_ids = set()

    for ticket in tickets:

        # 1. Remove duplicate tickets
        ticket_id = ticket.get("ticket_id")

        if ticket_id in seen_ticket_ids:
            continue

        seen_ticket_ids.add(ticket_id)

        # 2. Validate query
        query = ticket.get("query")

        if not isinstance(query, str) or not query.strip():
            continue

        # 3. Remove HTML tags
        query = re.sub(r"<[^>]+>", " ", query)

        # 4. Normalize whitespace
        query = " ".join(query.split())

        # 5. Store cleaned ticket
        cleaned_ticket = ticket.copy()
        cleaned_ticket["query"] = query

        cleaned_tickets.append(cleaned_ticket)

    return cleaned_tickets

# Common English stop words
STOP_WORDS = {
    "the", "is", "on", "and", "do", "i", "my",
    "to", "from", "or", "can", "how", "what",
    "after", "a", "an", "in", "of", "for",
    "it", "this", "that", "are", "was", "were",
    "be", "with", "you", "your", "we", "our",
    "at", "by", "as", "but", "not", "have",
    "has", "had", "will", "would"
}



def stem_word(word):
    """
    Apply basic suffix-based stemming.

    This is a simplified educational stemmer,
    not a full linguistic stemming algorithm.
    """

    # Convert plural forms
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"

    # Remove -ing
    if len(word) > 5 and word.endswith("ing"):
        word = word[:-3]

        # Handle doubled consonants: running -> run
        if (
            len(word) >= 2
            and word[-1] == word[-2]
        ):
            word = word[:-1]

        return word

    # Remove -ed
    if len(word) > 4 and word.endswith("ed"):
        return word[:-2]

    # Remove plural -es
    if len(word) > 4 and word.endswith("es"):
        return word[:-2]

    # Remove plural -s, preserving words ending in ss, us, is
    if (
        len(word) > 3
        and word.endswith("s")
        and not word.endswith(("ss", "us", "is"))
    ):
        return word[:-1]

    return word



def preprocess_text(text):
    """
    Normalize text, tokenize, remove stop words,
    and apply basic stemming.

    Args:
        text (str): Input text.

    Returns:
        list: Processed tokens.
    """

    # 1. Convert to lowercase
    text = text.lower()

    # 2. Extract alphanumeric words
    tokens = re.findall(r"\b[a-z0-9]+\b", text)

    # 3. Remove stop words
    filtered_tokens = [
        word for word in tokens
        if word not in STOP_WORDS
    ]

    # 4. Apply stemming
    stemmed_tokens = [
        stem_word(word)
        for word in filtered_tokens
    ]

    return stemmed_tokens

def analyze_tickets(cleaned_tickets):
    """
    Analyze cleaned tickets and generate summary statistics.

    Args:
        cleaned_tickets (list): List of cleaned ticket dictionaries.

    Returns:
        dict: Category counts and top five keywords.
    """

    # 1. Count tickets per category
    category_counts = Counter(
        ticket["category"] for ticket in cleaned_tickets
    )

    # 2. Preprocess all ticket queries
    tokenized_tickets = []
    all_keywords = []

    for ticket in cleaned_tickets:

        tokens = preprocess_text(ticket["query"])

        # Create a copy and add processed tokens
        tokenized_ticket = ticket.copy()
        tokenized_ticket["tokens"] = tokens

        tokenized_tickets.append(tokenized_ticket)

        # Collect keywords for frequency analysis
        all_keywords.extend(tokens)

    # 3. Calculate the five most frequent keywords
    keyword_counts = Counter(all_keywords)
    top_keywords = keyword_counts.most_common(5)

    # 4. Save cleaned and tokenized records
    project_directory = Path(__file__).resolve().parent
    output_file = project_directory / "data" / "cleaned_tickets.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(tokenized_tickets, file, indent=4, ensure_ascii=False)

    # 5. Display summary statistics
    print("\n========== TICKET ANALYSIS ==========")

    print("\nTickets per category:")

    for category, count in sorted(category_counts.items()):
        print(f"{category}: {count}")

    print("\nTop 5 most frequent keywords:")

    for keyword, frequency in top_keywords:
        print(f"{keyword}: {frequency}")

    print(f"\nTotal valid tickets: {len(cleaned_tickets)}")
    print(f"Saved cleaned data to: {output_file}")

    return {
        "category_counts": dict(category_counts),
        "top_keywords": top_keywords,
        "total_tickets": len(cleaned_tickets)
    }



#test the preprocess_text function


if __name__ == "__main__":

    # Locate project files
    project_directory = Path(__file__).resolve().parent
    input_file = project_directory / "data" / "support_tickets.json"

    # Load original ticket data
    with input_file.open("r", encoding="utf-8") as file:
        tickets = json.load(file)

    print(f"Original tickets loaded: {len(tickets)}")

    # Step 1: Clean tickets
    cleaned_tickets = clean_tickets(tickets)

    print(f"Tickets after cleaning: {len(cleaned_tickets)}")

    # Step 2: Analyze cleaned tickets
    summary = analyze_tickets(cleaned_tickets)

#test

print("\n========== STEMMING TEST ==========")

examples = [
    "connecting",
    "working",
    "flickering",
    "employees",
    "days",
    "running"
]

for word in examples:
    print(f"{word} -> {stem_word(word)}")