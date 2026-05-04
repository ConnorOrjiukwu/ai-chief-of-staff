# AI Chief of Staff (Prototype)

## Overview
This project is a minimal prototype of an AI “Chief of Staff” system designed to support executive decision-making. It retrieves relevant information from documents, generates structured briefings, and validates outputs to reduce unsupported claims.

## Problem
Large Language Models can generate useful summaries, but they often lack grounding, structure, and reliability. In decision-support contexts, outputs must be:
- grounded in source material
- structured for clarity
- verifiable

## Approach

The system is designed as a simple pipeline:

1. **Document Processing**
   - Load and chunk text documents

2. **Retrieval**
   - Use sentence embeddings (MiniLM) to find relevant text chunks

3. **Brief Generation**
   - Generate structured outputs:
     - Summary
     - Key Insights
     - Risks
     - Recommendations

4. **Validation**
   - A second LLM pass critiques the output:
     - identifies supported vs unsupported claims
     - suggests improvements

5. **Traceability**
   - Displays source chunks used in generation

## Example Output

=== EXECUTIVE BRIEF ===

Summary:
...

Key Insights:

...

Risks:

...

Recommendations:

...

## Technologies Used
- Python
- OpenAI API
- sentence-transformers (MiniLM)
- NumPy

## How to Run

1. Clone the repository:


2. Create virtual environment:
python -m venv venv
venv\Scripts\activate # Windows


3. Install dependencies:
pip install -r requirements.txt


4. Add your API key:
Create a `.env` file:
OPENAI_API_KEY=your_key_here


5. Run:
python main.py


## Limitations
- Simple retrieval (no advanced ranking)
- Small document set
- No UI (CLI only)

## Future Improvements
- Better retrieval ranking (e.g. hybrid search)
- UI dashboard
- Persistent document storage
- Evaluation metrics for output quality

## Author
Connor Orjiukwu