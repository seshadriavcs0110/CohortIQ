from ai.llm import CohortLLM

llm = CohortLLM()

response = llm.ask("Introduce yourself in two sentences.")

print(response)