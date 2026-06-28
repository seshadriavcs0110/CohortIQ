from ai.llm import CohortLLM
from ai.sql_engine import SQLEngine
from ai.prompts import SQL_PROMPT, ANSWER_PROMPT
from ai.schema import DATABASE_SCHEMA


class CohortIQBot:

    def __init__(self):

        self.llm = CohortLLM()
        self.db = SQLEngine()

    def ask(self, question):

        # ---------- STEP 1 : Generate SQL ----------

        sql_prompt = SQL_PROMPT.format(

            schema=DATABASE_SCHEMA,

            question=question

        )

        sql = self.llm.ask(sql_prompt)

        sql = sql.strip()

        
        return sql

        # ---------- Safety ----------

        sql_upper = sql.upper()

        if not sql_upper.startswith("SELECT"):

            return "Only SELECT queries are allowed."

        # ---------- STEP 2 : Execute SQL ----------

        try:

            df = self.db.execute(sql)

        except Exception as e:

            return f"SQL Error\n\n{e}"

        result = df.to_markdown(index=False)

        # ---------- STEP 3 : Generate Executive Answer ----------

        answer_prompt = ANSWER_PROMPT.format(

            question=question,

            sql=sql,

            result=result

        )

        answer = self.llm.ask(answer_prompt)

        return answer