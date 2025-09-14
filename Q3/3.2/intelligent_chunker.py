"""
intelligent_chunker.py

Strict document chunking:
- No broken words
- Overlap in words
- If a chunk exceeds max length, drop words from the start until it fits
"""

from typing import List


def chunk_document(text: str, max_chunk_size: int = 80, overlap: int = 5) -> List[str]:
    """
    Splits a document into chunks without broken words,
    strictly enforcing character length.

    Args:
        text (str): The input document.
        max_chunk_size (int): Max characters per chunk.
        overlap (int): Overlap in words between chunks.

    Returns:
        List[str]: List of chunks.
    """
    words = text.strip().split()
    chunks = []
    start = 0

    while start < len(words):
        # Take words until char size limit reached
        end = start
        chunk_words = []
        while end < len(words):
            new_chunk = " ".join(chunk_words + [words[end]])
            if len(new_chunk) > max_chunk_size:
                break
            chunk_words.append(words[end])
            end += 1

        chunk = " ".join(chunk_words)

        # Ensure chunk is <= max_chunk_size (trim from start if needed)
        while len(chunk) > max_chunk_size:
            chunk_words = chunk_words[1:]  # remove first word
            chunk = " ".join(chunk_words)

        if chunk:
            chunks.append(chunk)

        if end >= len(words):
            break

        # Slide window back by overlap words
        start = max(0, end - overlap)

    return chunks


# Example standalone test
if __name__ == "__main__":
    sample_text = (
        "Artificial intelligence is transforming industries. "
        "It enables automation, improves decision-making, "
        "and unlocks new possibilities. However, ethical concerns remain. "
        "We must ensure fairness, transparency, and accountability. "
        "This balance is essential for sustainable progress."
    )

    result = chunk_document(sample_text, max_chunk_size=80, overlap=5)
    for idx, chunk in enumerate(result, 1):
        print(f"--- Chunk {idx} ({len(chunk)} chars) ---\n{chunk}\n")
