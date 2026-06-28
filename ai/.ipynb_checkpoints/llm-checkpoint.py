import ollama

class CohortLLM:

    def __init__(self):
        self.model = "gemma3:1b"

    def ask(self, prompt):

        response = ollama.chat(

            model=self.model,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            options={
                "temperature": 0,
                "num_predict": 150
            }

        )

        return response["message"]["content"]