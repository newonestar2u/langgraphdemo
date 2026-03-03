from typing import TypedDict
from langgraph.graph import END, START, StateGraph
from util.langgraph_util import display


class HelloWorldState(TypedDict):
    message: str

def hello(state: HelloWorldState):
    print(f"Hello node: {state['message']}")
    return {"message": "hello " + state['message']}

def bye(state: HelloWorldState):
    print(f"Bye node: {state['message']}")
    return {"message": "bye " + state['message']}

def conclusion(state: HelloWorldState):
    print(f"Conclusion node: {state['message']}")
    return {"message": "conclusion " + state['message']}

graph = StateGraph(HelloWorldState)
graph.add_node("hello", hello)
graph.add_node("bye", bye)
graph.add_node("conclusion", conclusion)

graph.add_edge(START, "hello")
graph.add_edge("hello", "bye")
graph.add_edge("bye", "conclusion")
graph.add_edge("conclusion", END)   

engine = graph.compile()
result = engine.invoke({"message": "Anand"})
print(result["message"])