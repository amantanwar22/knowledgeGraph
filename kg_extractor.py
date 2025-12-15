import json
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

def build_extraction_chain(llm):
    prompt = ChatPromptTemplate.from_template("""
Extract entities and relationships from the text below.
Return output ONLY in this JSON structure:

{{
  "entities": ["entity1", "entity2"],
  "relationships": [
    {{"source": "entity1", "relation": "relation_name", "target": "entity2"}}
  ]
}}

Text:
{input_text}
""")

    parser = StrOutputParser()
    chain = RunnableSequence(prompt, llm, parser)
    return chain


def extract_kg(text, llm):
    chain = build_extraction_chain(llm)
    raw_output = chain.invoke({"input_text": text})

    cleaned = raw_output.strip()

    if cleaned.startswith("```"):
        # Remove leading and trailing ```
        cleaned = cleaned.strip("`").strip()

        # Remove the word json if present
        if cleaned.startswith("json"):
            cleaned = cleaned[4:].strip()

    try:
        data = json.loads(cleaned)
        return data
    except json.JSONDecodeError:
        print("Raw model output:")
        print(raw_output)
        print("\nCleaned output:")
        print(cleaned)
        raise ValueError("The model did not return valid JSON.")

