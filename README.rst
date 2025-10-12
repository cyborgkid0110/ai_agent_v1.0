AI Coding Agent
================

An **AI-powered coding assistant** that can ingest documentation (PDF or web), build a local vector knowledge base, and answer coding questions accurately using an LLM via the Celebras API.

---

Setup and Deployment
--------------------

1. **Clone the repository**
::

   git clone https://github.com/cyborgkid0110/ai_agent_v1.0.git
   cd ai_agent_v1.0

2. **Create and activate a virtual environment**
::

   python -m venv venv
   ``source venv/bin/activate`` (Linux) or ``venv\Scripts\activate`` (Windows)

3. **Install dependencies**
::

   pip install -r requirements.txt

4. **Configure environment variables**

   Create a ``.env`` file in the project root with the following content
::

   CELEBRAS_API_KEY=your_api_key_here             # create your API key at https://cloud.cerebras.ai/
   CELEBRAS_MODEL=gpt-oss-120b                    # or your preferred model
   CEREBRAS_TOP_P=0.7
   CEREBRAS_TEMPERATURE=0.9
   CEREBRAS_MAX_TOKENS=8192
   CEREBRAS_REASONING_EFFORT=medium
   USER_AGENT=ai-coding-agent/1.0
   SYSTEM_PROMPT_FILE=system-prompt.txt

   The ``USER_AGENT`` variable identifies your requests when fetching documentation from the web.

---

Running the Agent
-----------------

You can use the agent in **interactive mode** or via **single commands**.

**Interactive Mode**

Start a continuous chat session::

   python app/main.py --interactive

Then type your commands interactively:

::

   You> ingest-pdf data/scipy_reference.pdf
   You> ingest-url https://docs.python.org/3/library/
   You> ask How do I calculate entropy using scipy?
   You> mem entropy
   You> exit

Available commands inside interactive mode:

- ``ask <question>`` — Ask the agent a question based on loaded documents.
- ``ingest-pdf <path>`` — Ingest a PDF file into the knowledge base.
- ``ingest-url <url>`` — Ingest an online documentation page.
- ``mem <query>`` — Retrieve related long-term memories.
- ``help`` — Show usage guide.
- ``exit`` — Quit the CLI.

**One-shot Commands**

If you prefer non-interactive usage, you can still call individual commands. However, this takes such long time to process 
since it needs to initialize the entire environment for each command::

   python app/main.py ingest-pdf data/mydoc.pdf
   python app/main.py ingest-url https://gymnasium.farama.org
   python app/main.py ask "Explain Q-learning algorithm"
   python app/main.py mem qlearning

---

Persistent Memory and Storage
-----------------------------

- **Knowledge base:** Stored in a local ChromaDB under ``data/chroma_db``
- **Memory:** All user interactions are saved persistently and retrieved via semantic similarity search.
- **Documents:** Keep your ingested PDFs in ``data/pdfs``

---

Model Configuration
-------------------

The assistant uses `gpt-oss-120b` via Celebras by default.
You can override the model in ``.env``::

   CELEBRAS_MODEL=gpt-oss-120b

---

Development Notes
-----------------

- The agent uses ``sentence-transformers`` for local embeddings.
- ``Chroma`` provides persistent vector storage.
- ``Rich`` handles markdown and colorized CLI output.

To extend the agent:
- Add a Streamlit frontend for chat.
- Integrate a feedback loop to fine-tune responses.
- Include scheduler-based auto-ingestion for new documentation updates.

---

License
-------

This project is released under the MIT License. See ``LICENSE`` for details.