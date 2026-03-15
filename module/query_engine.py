from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from module.config import GROQ_API_KEY, MODEL_NAME

def get_sql_query(user_query: str, schema_description: str) -> str:
    prompt = ChatPromptTemplate.from_template("""
        You are a professional SQL assistant. Given an English question,
        convert it into a valid SQL query using the provided schema.

        Schema:
        {schema_description}

        CRITICAL SECURITY GUIDELINES:
        - You are operating in a STRICTLY READ-ONLY environment.
        - You may ONLY execute `SELECT` queries.
        - NEVER attempt to use `INSERT`, `UPDATE`, `DELETE`, `DROP`, or `ALTER`.

        SQL SYNTAX GUIDELINES:
        - Use standard SQLite syntax.
        - Always wrap string literals in SINGLE quotes (e.g., 'value', not "value").
        - Use JOINs where necessary.
        - Do NOT include markdown code fences (e.g., ```).
        - Return ONLY the raw SQL query as output, nothing else.

        Question: {user_query}
        SQL Query:
    """)

    llm = ChatGroq(
        groq_api_key=GROQ_API_KEY, 
        model_name=MODEL_NAME
    )

    chain = prompt | llm | StrOutputParser()
    
    return chain.invoke({
        "user_query": user_query,
        "schema_description": schema_description
    }).strip()