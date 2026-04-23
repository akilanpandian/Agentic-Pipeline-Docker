import os
import logging
import requests

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("summarizer")

INPUT_FILE = "/data/ingested.txt"
OUTPUT_FILE = "/data/summary.txt"

def summarize_locally(text):
    """Call a local Ollama instance from inside a Docker container."""
    # host.docker.internal allows the container to talk to Ollama running on Windows
    url = "http://host.docker.internal:11434/api/generate"
    payload = {
        "model": "llama3",
        "prompt": (
            "Summarize the following text into key "
            f"bullet points:\n\n{text}"
        ),
        "stream": False
    }
    try:
        logger.info("Sending request to Ollama...")
        resp = requests.post(url, json=payload, timeout=120)
        resp.raise_for_status()
        return resp.json().get('response', 'No response')
    except requests.exceptions.RequestException as e:
        logger.error(f"Ollama connection error: {e}")
        return f"Error: Could not connect to local LLM. {e}"

def main():
    # 1. Check if input file exists
    if not os.path.exists(INPUT_FILE):
        logger.error(f"Input file {INPUT_FILE} not found!")
        # Create an empty output so downstream agents don't crash
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            f.write("Error: Ingested file missing.")
        return

    # 2. Read the ingested text
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        raw_text = f.read()

    # 3. Process the text
    if not raw_text.strip():
        logger.warning("Empty input text found.")
        summary = "No content was provided to summarize."
    else:
        logger.info(f"Summarizing {len(raw_text)} characters via Ollama...")
        summary = summarize_locally(raw_text)

    # 4. ALWAYS write the output file (Safety for Prioritizer)
    if not summary:
        summary = "Summarization process failed to return text."

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(summary)
    
    logger.info(f"Successfully wrote summary to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()