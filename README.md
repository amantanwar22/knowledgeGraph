# Knowledge Graph Generator (Python + LangChain + Gemini)

This project takes any input text, extracts the key entities and the relationships between them, and builds a simple directed knowledge graph. The goal is to demonstrate a working end-to-end pipeline using Python, LangChain, Gemini, and NetworkX.

## What This Project Does

1. Accepts a piece of text.

2. Sends it to Gemini through LangChain.

3. Extracts two things:

Entities

Relationships between those entities

4. Returns the extraction as structured JSON.

5. Builds a directed graph using NetworkX.

6. Prints the nodes and edges so the graph can be inspected or extended.

## Workflow

This project has a simple flow. Each part does one job, and everything is kept modular.

### 1. Load the Gemini Model

The project uses a small helper function to initialize Gemini using the API key in .env.

What happens here:

.env is loaded

The API key is validated

A Gemini model instance is created

The instance is returned to the caller


### 2. Extract Entities and Relationships

This is the core step where LangChain is used.

Key things happening:

a) A prompt template is created

It tells the model exactly what format we want:

A list of entities

A list of relationships

Strict JSON output

The template includes a variable ({input_text}) that gets replaced at runtime.

b) A LangChain sequence is created

The sequence does:

prompt --> model --> text parser

This ensures the model produces a clean text response.

c) The model returns structured information

Gemini extracts:

"who" or "what" exists in the text

how those things are connected

Example:

entities: ["Sundar Pichai", "Google"]
relationships: [{"source": "Sundar Pichai", "relation": "is CEO of", "target": "Google"}]

d) Cleaning the model output

Large language models often return results inside:

(```json
{ ... }
)

This is not valid JSON for Python so we remove:

- backticks 

- optional “json” tag  

- extra whitespace  

Then we safely parse it into a Python dictionary.


### 3. Build the Knowledge Graph

Once the JSON is ready, it is converted into a directed graph using NetworkX.

Steps happening here:

- Every entity becomes a node 

- Every relationship becomes a directed edge 

- The relationship type is stored as an edge attribute

Example:

Sundar Pichai --(is CEO of)--> Google

Using a directed graph helps represent sentences like:

- "A works for B"  
- "C is located in D"  

### 4. Run the main script

main.py brings everything together:

1. Loads the model

2. Calls the extraction function 

3. Builds the graph 

4. Prints all nodes 

5. Prints all edges  

Now we have a full view of the extracted knowledge.

## How to run the project

Install dependencies:

pip install langchain-google-genai langchain-core python-dotenv networkx

then 

python main.py


### Output:

![Output](./out41.png)
