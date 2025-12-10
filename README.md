Mini Workflow Engine



It is a simple backend workflow engine inspired by LangGraph. Workflows are defined as a sequence of connected nodes, where each node is a Python function that reads and updates the shared state. Execution of workflows comes through FastAPI APIs, ordered by an incident lightweight graph structure. The emphasis here is on clean back-end design and workflow orchestration, not machine learning or AI modeling.



The project may be executed by installing the dependencies via `pip install -r requirements.txt` and starting the FastAPI server with `uvicorn app.main:app --reload`. Once the server is started, API documentation is available under `http://127.0.0.1:8000/docs`, where workflows can be created and executed interactively.



The Workflow Engine supports defining nodes as simple Python functions, passing a shared state dictionary between nodes, execution of nodes in order of graph definition, and conditional looping depending on runtime values in the state. Each workflow run also keeps an execution log showing the order in which the nodes were executed.



This project might be improved with more time by persisting workflows and runs in a database instead of in-memory storage, having more flexible branching and routing logic, supporting asynchronous execution for long-running steps, streaming execution progress using WebSockets, and providing a simple user interface to visualize workflows.

