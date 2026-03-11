from langgraph.graph import StateGraph, END

# Coder Agent
def coder(state):
    task = state["task"]
    print("\nCoder is writing code...\n")

    code = f"""
# Python code for: {task}

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)

print(factorial(5))
"""
    return {"code": code}


# Reviewer Agent
def reviewer(state):
    code = state["code"]
    print("\nReviewer is checking the code...\n")

    if "factorial" in code:
        print("Reviewer: Code looks good.")
        return {"status": "approved"}
    else:
        print("Reviewer: Issue found.")
        return {"status": "fix"}


workflow = StateGraph(dict)

workflow.add_node("coder", coder)
workflow.add_node("reviewer", reviewer)

workflow.set_entry_point("coder")

workflow.add_edge("coder", "reviewer")

workflow.add_conditional_edges(
    "reviewer",
    lambda state: "end" if state["status"] == "approved" else "coder",
    {
        "end": END,
        "coder": "coder"
    }
)

app = workflow.compile()

result = app.invoke({"task": "write python factorial program"})

print("\nFinal Output:\n")
print(result)