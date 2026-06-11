const languages = {
"en":"English",
"te":"Telugu",
"hi":"Hindi",
"ta":"Tamil",
"kn":"Kannada",
"ml":"Malayalam",
"mr":"Marathi",
"gu":"Gujarati",
"pa":"Punjabi",
"bn":"Bengali",
"ur":"Urdu",
"fr":"French",
"de":"German",
"es":"Spanish",
"it":"Italian",
"pt":"Portuguese",
"ru":"Russian",
"ja":"Japanese",
"ko":"Korean",
"zh-CN":"Chinese",
"ar":"Arabic"
};

const source=document.getElementById("source");
const target=document.getElementById("target");

for(let code in languages){

let option1=document.createElement("option");
option1.value=code;
option1.text=languages[code];
source.add(option1);

let option2=document.createElement("option");
option2.value=code;
option2.text=languages[code];
target.add(option2);

}

target.value="te";

async function translateText(){

const text=document.getElementById("text").value;

const response=await fetch('/translate',{

method:'POST',

headers:{
'Content-Type':'application/json'
},

body:JSON.stringify({

text:text,

source:source.value,

target:target.value

})
});

const data=await response.json();

document.getElementById("output").value=
data.translation;
}

function copyText(){

navigator.clipboard.writeText(
document.getElementById("output").value
);

alert("Copied!");
}

function swapLanguages(){

let temp=source.value;

source.value=target.value;

target.value=temp;
}