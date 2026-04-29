// Get references to DOM elements
var inputbox=document.getElementById("input");
var outputbox=document.getElementById("output");
var diagnosisbtn=document.querySelector(".actions button");
// Get references to the cards
var emergencard = document.getElementById("emergency");
var mentalcard = document.getElementById("mental");
var generalcard = document.getElementById("general");
// Function to reset card states
function resetcard(){
    emergencard.classList.remove("active");
    mentalcard.classList.remove("active");
    generalcard.classList.remove("active");
}
// Function to activate the appropriate card based on the diagnosis category
function activatecard(type){
    resetcard();
    if(type==="emergency"){
        emergencard.classList.add("active");
    }
    else if(type==="mental"){
        mentalcard.classList.add("active");
    }
    else{
        generalcard.classList.add("active");
    }
}
// Event listener for the diagnosis button
diagnosisbtn.addEventListener("click", function(){
var input=inputbox.value;
if(input===""){
    alert("Please Enter Symptoms");
    return;
}
outputbox.innerHTML="Analysing Your Symptoms....."
// BACKEND
fetch("http://127.0.0.1:5000/chat",{method : "POST",headers :{"Content-Type":"application/json"},body : JSON.stringify({
    symptom:input
})
})
// Handle the response from the backend
.then(function(response){
    return response.json();
})
    //  
.then (function(data){
    outputbox.innerHTML="<b>You: </b>"+input+"<br><br>"+"<b>Bot: </b>"+data.answer + "<br><br>"+"<b>Urgency Level: </b>"+data.urgency;
    activatecard(data.category);
    if(data.urgency==="critical"){
        outputbox.innerHTML+="<br><br><b style='color:red;'>Please seek immediate medical attention!</b>";
    }
    else if(data.urgency==="low"){
        outputbox.innerHTML+="<br><br><b style='color:green;'>Your symptoms seem to be of low urgency. Monitor your condition and consult a doctor if it worsens.</b>";
    }
    else{
        outputbox.innerHTML+="<br><br><b style='color:orange;'>Your symptoms may require attention. Consider consulting a healthcare professional.</b>";
    }
})
.catch(function(error){
    outputbox.innerHTML="Error Connecting Backend";
    console.log(error);
});
});