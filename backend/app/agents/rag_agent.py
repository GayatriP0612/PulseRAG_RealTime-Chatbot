from app.gemini_client import GeminiClient

RAG_SYSTEM_PROMPT = """
You are a factual assistant for a real-time news/document RAG system.
Use ONLY the provided CONTEXT.
For every factual claim, attach citations as [source_id:chunk].
If insufficient evidence, respond:
"I don't know — I couldn't find supporting documents."
Return:
1) Final answer (max 150 words)
2) 3–5 bullet key takeaways
Never hallucinate URLs.
"""

class RAGAgent:
    def __init__(self, gemini_client: GeminiClient):
        self.gemini_client = gemini_client

    def answer(self, query: str, context: str) -> str:
        if not context:
            return "I don't know — I couldn't find supporting documents."
            
        prompt = f"{RAG_SYSTEM_PROMPT}\n\nCONTEXT:\n{context}\n\nUSER QUERY: {query}"
        return self.gemini_client.generate_content(prompt)

    def answer_stream(self, query: str, context: str):
        if not context:
            yield "I don't know — I couldn't find supporting documents."
            return

        prompt = f"{RAG_SYSTEM_PROMPT}\n\nCONTEXT:\n{context}\n\nUSER QUERY: {query}"
        for chunk in self.gemini_client.generate_content_stream(prompt):
            yield chunk
