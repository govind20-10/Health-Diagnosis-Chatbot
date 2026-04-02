var inputbox=document.getElementById("input");
var outputbox=document.getElementById("output");
var diagnosisbtn=document.querySelector(".actions button");

var emergencard = document.getElementById("emergency");
var mentalcard = document.getElementById("mental");
var generalcard = document.getElementById("general");
function resetcard(){
    emergencard.classList.remove("active");
    mentalcard.classList.remove("active");
    generalcard.classList.remove("active");
}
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
.then(function(response){
    return response.json();
})
.then (function(data){
    outputbox.innerHTML="<b>You: </b>"+input+"<br><br>"+"<b>Bot: </b>"+data.answer;
    activatecard(data.category);
})
.catch(function(error){
    outputbox.innerHTML="Error Connecting Backend";
    console.log(error);
});
});