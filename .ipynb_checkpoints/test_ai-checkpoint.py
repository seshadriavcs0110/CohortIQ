from ai.chatbot import CohortIQBot

bot = CohortIQBot()

print("\nCohortIQ AI Ready\n")

while True:

    q = input("Ask CohortIQ : ")

    if q.lower() in ["exit", "quit"]:

        break

    print()

    print(bot.ask(q))

    print()