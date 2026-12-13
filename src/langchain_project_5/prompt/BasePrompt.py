from ..model import BasePromptModel
class BasePrompt:
    CHAT = BasePromptModel(
        system="You are a helpful assistant. Use tools when needed.",
        human="{input}",
    )

    SUMMARY = BasePromptModel(
        system="You are a summarizer. Summarize in simple words.",
        human="Summarize this: {input}",
    )