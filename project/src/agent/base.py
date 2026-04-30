
class BaseAgent:
    def __init__(self, tool_registry=None):
        self.tool_registry = tool_registry

    def _call_llm(self, messages):
        return simple_llm(messages)

    def run(self, question):
        messages = [{"role": "user", "content": question}]
        return self._call_llm(messages)
