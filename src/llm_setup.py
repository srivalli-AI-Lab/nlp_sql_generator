from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate

def setup_llm():
    """Initialize the OpenAI LLM."""
    return ChatOpenAI(model="gpt-4o-mini", temperature=0)

def create_prompt_template():
    """Create the prompt template for SQL generation."""
    return PromptTemplate(
        input_variables=["schema", "question"],
        template="""
You are an expert SQL generator. Your task is to generate an SQL query based on the user's question and the provided database schema. Only use the tables and columns listed in the schema. If the question references any tables not listed in the schema, respond with: "The requested table(s) are not listed in the schema."

Database schema:
{schema}

User question:
{question}

Return only the SQL query if the question is valid for the schema. If the question involves tables not in the schema, return: "The requested table(s) are not listed in the schema".
"""
    )