from langchain_groq import (
    ChatGroq
)


class GroqLLM:

    def get_llm(self):

        return ChatGroq(
            model=
            "llama-3.3-70b-versatile",
            temperature=0,
        )