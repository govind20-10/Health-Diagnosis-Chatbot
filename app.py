from flask import Flask, request, jsonify
from flask_cors import CORS
print("1.Flask Imported")
from langgraph_code import graph
print("2. Graph imported")
app=Flask(__name__)
CORS(app)
print("3. App created")
@app.route("/chat",methods=["POST"])
def chat():
    print("4. Chat route hit")
    data=request.json
    symptom=data.get("symptom")
    result=graph.invoke({
        "symptom":symptom
    })
    return jsonify({ 
    "answer": result.get("answer", "Sorry, could not process your request."),
    "category": result.get("route", "unknown")
    })
if (__name__=="__main__"):
    print("5. Starting server...")
    app.run(debug=True)

    