from langchain.chains import LLMChain

def create_sql_chain(llm, prompt_template, schema):
    """Create the LangChain for SQL generation."""
    chain = LLMChain(llm=llm, prompt=prompt_template)
    return chain

def generate_sql(chain, schema, question):
    """Generate an SQL query based on the user question."""
    return chain.run({"schema": schema, "question": question})