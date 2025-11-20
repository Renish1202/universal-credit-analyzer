from transformers import pipeline

def summarize_clean_text(text):
    summarizer = pipeline(
        "summarization",
        model="facebook/bart-large-cnn"
    )

    # If text is long, summarize in chunks
    chunk_size = 1000
    overlap = 200

    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap

    summary_parts = []
    for chunk in chunks:
        result = summarizer(
            chunk,
            max_length=180,
            min_length=60,
            do_sample=False
        )
        summary_parts.append(result[0]['summary_text'])

    return "\n".join(summary_parts)


if __name__ == "__main__":
    print("Summarizing clean text...")

    text = open("outputs/clean.txt", "r", encoding="utf-8").read()
    summary = summarize_clean_text(text)

    open("outputs/summary.txt", "w", encoding="utf-8").write(summary)

    print("Summary saved → outputs/summary.txt")
