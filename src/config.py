from __future__ import annotations

from pathlib import Path

OUTPUT_DIR = Path("output")
TRENDING_URL = "https://github.com/trending"
REQUEST_TIMEOUT = 30  # seconds

# User-Agent to avoid being blocked as a bot
REQUEST_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}

# Keywords to identify AI / ML / coding-assistant related projects.
# Matched case-insensitively against: repo name + description.
AI_KEYWORDS: list[str] = [
    # Model families
    "llm",
    "gpt",
    "claude",
    "gemini",
    "llama",
    "mistral",
    "deepseek",
    "qwen",
    "phi",
    "falcon",
    # AI / ML general
    "artificial intelligence",
    "machine learning",
    "deep learning",
    "neural network",
    # Architectures
    "transformer",
    "diffusion",
    "stable diffusion",
    # Frameworks / libraries
    "langchain",
    "llamaindex",
    "openai",
    "anthropic",
    "huggingface",
    "pytorch",
    "tensorflow",
    # Techniques
    "rag",
    "retrieval-augmented",
    "embedding",
    "vector db",
    "vectordb",
    "fine-tuning",
    "finetuning",
    "quantization",
    "multimodal",
    # Applications
    "chatbot",
    "copilot",
    "agentic",
    " agent",
    "nlp",
    "computer vision",
    "text generation",
    "image generation",
    "code generation",
    "speech recognition",
    # Context
    "prompt engineering",
    "context window",
    "mcp",  # Model Context Protocol
]
