# FastAPI Strategy+Factory Pattern Skeleton

A boilerplate / skeleton repository implementing the **Strategy + Factory design pattern** in a FastAPI application.  
This demonstration project shows how to dynamically select different “providers” (strategies) at runtime using a factory, making your API modular, extensible, and testable.

---

## 🔧 Features

- Strategy pattern to inject different behavior (e.g. “Rock”, “Paper”, “Scissors” strategies)  
- Factory to create the correct strategy based on configuration 
- FastAPI integration using dependencies  
- Clear separation of concerns: context, strategies, factory, and API endpoints  

---

## Getting Started

Follow these steps to set up and run the project locally:

1. **Clone the repository**  
   ```bash
   git clone https://github.com/SnehaShelar/strategy-pattern.git  
   cd strategy-pattern  
   ```
2. **Create a virtual environment**
   ```bash
    python -m venv venv  
    source venv/bin/activate    
    # On Windows: `venv\Scripts\activate`  
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the FastAPI server**
    ```bash
   uvicorn app.main:app --reload
   ```
5. **Explore the API**
   ```bash
   http://127.0.0.1:8000/docs
   ```
   
---

## Approach Diagram
This class-diagram shows how the Registry-Driven Strategy pattern handles strategy registration, 
the Context delegates work to the chosen Strategy, and how the API client depends on this setup.

![Architecture Diagram](docs/architecture.png)






