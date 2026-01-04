import gradio as gr
from src.schema_loader import load_schema
from src.llm_setup import setup_llm, create_prompt_template
from src.sql_generator import create_sql_chain, generate_sql

def build_app():
    """Build and return the Gradio application."""
    # Load schema
    schema = load_schema()

    # Initialize LLM and prompt
    llm = setup_llm()
    prompt_template = create_prompt_template()

    # Create SQL generation chain
    chain = create_sql_chain(llm, prompt_template, schema)

    # Define Gradio UI
    with gr.Blocks() as demo:
        gr.Markdown("## 🏦 Mortgage Database SQL Generator")
        gr.Markdown("Ask a question in plain English, and get an SQL query based on the mortgage schema.")

        with gr.Row():
            user_input = gr.Textbox(label="Enter your question", placeholder="e.g. Show all borrowers with late fees")
        with gr.Row():
            output = gr.Textbox(label="Generated SQL Query", lines=10)

        btn = gr.Button("Generate SQL")
        btn.click(
            fn=lambda question: generate_sql(chain, schema, question),
            inputs=user_input,
            outputs=output
        )

    return demo