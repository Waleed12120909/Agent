import sys
import os
from dotenv import load_dotenv
load_dotenv()

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), ".")))

from agent.orchestration import OrchestratorAgent
from tools.registry import ToolRegistry
from tools.search_tool import search_web, read_webpage

def simple_llm(messages):
    import litellm
    api_key = os.getenv("OPENROUTER_API_KEY")
    response = litellm.completion(
        model="openrouter/tencent/hy3-preview:free",
        api_key=api_key,
        messages=messages
    )
    return response["choices"][0]["message"]["content"]

def build_tool_registry() -> ToolRegistry:
    registry = ToolRegistry()
    registry.register("search_web", search_web)
    registry.register("read_webpage", read_webpage)
    return registry

def main():
    if len(sys.argv) < 2:
        print("اكتب سؤالك بعد اسم الملف")
        return
    question = " ".join(sys.argv[1:])
    registry = build_tool_registry()
    agent = OrchestratorAgent(llm=simple_llm, tool_registry=registry)
    answer = agent.run(question)
    print(answer)

if __name__ == "__main__":
    main()
