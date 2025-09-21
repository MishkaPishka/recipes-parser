# llm_service/llm_analyzer/llm_analyzer.py
import json
import re
from typing import List, Any
from llm_service.llm_conector.llm_client import LLMClient

class LLMAnalyzer:
    def __init__(self, llm_client: LLMClient, system_prompt: str, user_prompt_template: str):
        self.llm_client = llm_client
        self.system_prompt = system_prompt
        self.user_prompt_template = user_prompt_template

    def analyze(self, text: str, prior_knowledge: Any, subset: Any, temperature: float = 0.0, max_tokens: int = 200) -> Any:
        user_prompt = self.user_prompt_template.format(
            prior_knowledge=json.dumps(prior_knowledge),
            text=text[:4000],
            subset=json.dumps(subset)
        )
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        content = self.llm_client.get_response(messages, temperature=temperature, max_tokens=max_tokens)
        try:
            return json.loads(content)
        except json.JSONDecodeError:
            m = re.search(r"\[.*\]", content, re.S)
            if m:
                return json.loads(m.group(0))
            raise