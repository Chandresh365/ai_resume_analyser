function analyze(){

let role = document.getElementById("role").value;
let file = document.getElementById("resume").files[0];

if(!file){
alert("Please upload your resume!");
return;
}

let formData = new FormData();
formData.append("role", role);
formData.append("resume", file);

fetch("/analyze", {
method: "POST",
body: formData
})
.then(response => response.json())
.then(data => {

if(data.error){
alert(data.error);
return;
}

displayResult(data.score, data.matched, data.missing);

})
.catch(error => {
console.log(error);
alert("Backend not running!");
});

}


function displayResult(score, matched, missing){

let resultDiv = document.getElementById("result");

let matchedList = "";
matched.forEach(skill => {
matchedList += `<li style="color:green;">✔ ${skill}</li>`;
});

let missingList = "";
missing.forEach(skill => {
missingList += `<li style="color:red;">✘ ${skill}</li>`;
});

resultDiv.innerHTML = `
<div class="result-box">

<h2>Match Score: ${score}%</h2>

<h3>Matched Skills</h3>
<ul>
${matchedList}
</ul>

<h3>Missing Skills</h3>
<ul>
${missingList}
</ul>

</div>
`;

}