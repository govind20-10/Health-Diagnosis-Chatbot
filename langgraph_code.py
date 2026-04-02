import os
import getpass
from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
os.environ['GOOGLE_API_KEY']='AIzaSyCiJCd06zkZfxWjVY6LE2v8PToNQ3yVY4A'
llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.2)
def get_symp(state:dict)->dict:
    return state
def classify_symptom(state:dict)->dict:
    prompt=( 
    "You are a medical assistant.\n"
    "Based on the symptom, return EXACTLY in this format:\n\n"
    "Condition: <max 3 words>\n"
    "Category: <General / Emergency / Mental>\n\n"
    "DO NOT write anything else.\n\n"
    f"Symptom: {state['symptom']}"
    )
    response=llm.invoke([HumanMessage(content=prompt)])
    text=response.content.lower()
    print("LLM Response :", text)
    if "condition:" in text:
        condition=text.split("condition:")[1].split("\n")[0].strip() 
    else:
        condition="Unknown"          
    state["condition"]=condition
    state["category"]=text
    return state
def symptom_router(state:dict)->str:
    cat=state["category"].lower()
    if "emergency" in cat:
        return "Emergency Ward"
    elif "mental" in cat:
        return "Mental Health Ward"
    else:
        return "General Health Ward"
def generalnode(state:dict)->dict:
    state["answer"]=f"You may have {state['condition']}. Directing you to the General Ward for consulting the doctor" 
    state["route"]="general"
    return state
def emergencynode(state:dict)->dict:
    state["answer"]=f"You may have {state['condition']}. This is Medical Emergency! Seeking Help Immediately"
    state["route"]="emergency"
    return state
def mentalnode(state:dict)->dict:
    f"You may have {state['condition']}. Directing you towards Psychiatrist/Counsellor"
    state["route"]="mental"
    return state
builder=StateGraph(dict)
builder.set_entry_point("get_symptom")
builder.add_node("get_symptom",get_symp)
builder.add_node("classify",classify_symptom)
builder.add_node("General Health Ward",generalnode)
builder.add_node("Emergency Ward",emergencynode)
builder.add_node("Mental Health Ward",mentalnode)
builder.add_edge("get_symptom","classify")
builder.add_conditional_edges(
    "classify", symptom_router,{
        "General Health Ward":"General Health Ward",
        "Emergency Ward":"Emergency Ward",
        "Mental Health Ward":"Mental Health Ward"
    }
)
builder.add_edge("General Health Ward", END)
builder.add_edge("Emergency Ward", END)
builder.add_edge("Mental Health Ward", END)
graph=builder.compile()
