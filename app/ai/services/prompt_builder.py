from app.ai.prompts.base_prompt import SYSTEM_PROMPT


class PromptBuilder:

    @staticmethod
    def build(user_message: str) -> list[dict]:

        return [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_message
            }
        ]