const chatEl=document.getElementById("chat");
const form=document.getElementById("chatForm");
const input=document.getElementById("messageInput");
const sendBtn=document.getElementById("sendBtn");
const welcome=document.getElementById("welcome");
const statusText=document.getElementById("statusText");
const history=[];
let busy=false;

function addMessage(role,text,isError=false){
  welcome.style.display="none";
  const el=document.createElement("div");
  el.className="message "+(role==="user"?"user":"assistant")+(isError?" error":"");
  el.textContent=text;
  chatEl.appendChild(el);
  el.scrollIntoView({behavior:"smooth",block:"end"});
  return el;
}
async function checkStatus(){
  try{
    const r=await fetch("/api/status"); const d=await r.json();
    statusText.textContent=d.configured?"AI ऑनलाइन":"API Key सेट करें";
    document.querySelector(".dot").style.background=d.configured?"#35c982":"#e5a63c";
  }catch{statusText.textContent="सर्वर से कनेक्शन नहीं";}
}
async function sendMessage(text){
  if(busy||!text.trim())return;
  busy=true;sendBtn.disabled=true;
  addMessage("user",text);
  history.push({role:"user",text});
  input.value="";
  const waiting=addMessage("assistant","NTF AI सोच रहा है…");
  try{
    const res=await fetch("/api/chat",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({messages:history})});
    const data=await res.json();
    if(!res.ok)throw new Error(data.error||"कुछ समस्या हुई।");
    waiting.textContent=data.answer;
    history.push({role:"model",text:data.answer});
  }catch(err){waiting.classList.add("error");waiting.textContent="⚠️ "+err.message;history.pop();}
  finally{busy=false;sendBtn.disabled=false;input.focus();}
}
form.addEventListener("submit",e=>{e.preventDefault();sendMessage(input.value);});
input.addEventListener("keydown",e=>{if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();form.requestSubmit();}});
document.querySelectorAll(".suggestion").forEach(b=>b.addEventListener("click",()=>sendMessage(b.textContent)));
document.getElementById("clearBtn").addEventListener("click",()=>{history.length=0;chatEl.innerHTML="";welcome.style.display="block";});

const SpeechRecognition=window.SpeechRecognition||window.webkitSpeechRecognition;
const micBtn=document.getElementById("micBtn");
const voiceHint=document.getElementById("voiceHint");
if(SpeechRecognition){
  const recognition=new SpeechRecognition();recognition.lang="hi-IN";recognition.interimResults=false;
  micBtn.addEventListener("click",()=>{try{recognition.start();voiceHint.textContent="सुन रहा हूँ…";}catch{}});
  recognition.onresult=e=>{input.value+=(input.value?" ":"")+e.results[0][0].transcript;voiceHint.textContent="बोली गई बात लिख दी गई";input.focus();};
  recognition.onerror=()=>voiceHint.textContent="माइक अनुमति/कनेक्शन जांचें";
  recognition.onend=()=>{if(voiceHint.textContent==="सुन रहा हूँ…")voiceHint.textContent="माइक तैयार है";};
}else{micBtn.disabled=true;voiceHint.textContent="इस ब्राउज़र में Speech Recognition उपलब्ध नहीं";}
document.getElementById("micBtn").addEventListener("dblclick",()=>{});
checkStatus();
if("serviceWorker" in navigator){navigator.serviceWorker.register("/static/sw.js").catch(()=>{});}
