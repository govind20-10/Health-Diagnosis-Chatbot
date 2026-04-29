from flask import Flask, request, jsonify
from flask_cors import CORS
# Initialize the Flask app
print("1.Flask Imported")
# Import the graph from langgraph_code.py
from langgraph_code import graph
print("2. Graph imported")
# Set up the Flask app and enable CORS
app=Flask(__name__)
CORS(app)
print("3. App created")
@app.route("/chat",methods=["POST"])
# Chat route to handle user input and generate responses based on the graph
def chat():
    print("4. Chat route hit")
    data=request.json
    symptom=data.get("symptom")
    result=graph.invoke({
        "symptom":symptom
    })
    return jsonify({ 
    "answer": result.get("answer","Something Went Wrong"),
    "category": result.get("route", "unknown"),
    "urgency": result.get("urgency", "unknown")
    })
# Run the Flask app
if (__name__=="__main__"):
    print("5. Starting server...")
    app.run(debug=True)

    