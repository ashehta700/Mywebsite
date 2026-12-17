/* Ahmed Shehta site script: hero map, project visuals, filters, Ask my AI, contact */
(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const AR=document.documentElement.lang==='ar';
const ic={flow:'<path d="M12 3v5 M5 13v-2h14v2 M5 13v3 M19 13v3 M12 8v8" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="3.5" r="2" fill="currentColor"/><circle cx="5" cy="19" r="2.5" fill="currentColor"/><circle cx="12" cy="19" r="2.5" fill="currentColor"/><circle cx="19" cy="19" r="2.5" fill="currentColor"/>',doc:'<path d="M6 2h9l5 5v15H6z M14 2v6h6 M9 13h8 M9 17h6" fill="none" stroke="currentColor" stroke-width="2"/>',chat:'<path d="M4 4h16v12H9l-5 4z M8 9h8 M8 12h5" fill="none" stroke="currentColor" stroke-width="2"/>',mic:'<path d="M12 3a3 3 0 0 1 3 3v6a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3z M5 11a7 7 0 0 0 14 0 M12 18v3" fill="none" stroke="currentColor" stroke-width="2"/>',map:'<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2z M9 4v14 M15 6v14" fill="none" stroke="currentColor" stroke-width="2"/>',flag:'<path d="M5 21V4h11l-2 4 2 4H5" fill="none" stroke="currentColor" stroke-width="2"/>',cap:'<path d="M2 9l10-5 10 5-10 5z M6 11v5c3 2 9 2 12 0v-5" fill="none" stroke="currentColor" stroke-width="2"/>'};

$$('[data-ic]').forEach(e=>{e.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true">'+(ic[e.dataset.ic]||'')+'</svg>'});
const vis={
 erp:'<svg viewBox="0 0 520 300" preserveAspectRatio="xMidYMid meet"><g stroke="var(--ink)" stroke-width="1.6" fill="none" opacity=".55">'+[130,260,390].map(x=>`<path d="M260 58 C260 90 ${x} 90 ${x} 118"/>`).join('')+[70,130,190,230,290,330,390,450].map((x,i)=>{const px=[130,130,130,260,260,260,390,390][i];return `<path d="M${px} 150 C${px} 175 ${x} 175 ${x} 198"/>`}).join('')+[40,70,100,130,160,190,215,245,275,305,330,360,390,420,450,480].map((x,i)=>{const px=[70,70,130,130,190,190,230,230,290,290,330,330,390,390,450,450][i];return `<path d="M${px} 222 L${x} 256"/>`}).join('')+'</g><rect x="200" y="22" width="120" height="36" rx="18" fill="var(--ink)"/><text x="260" y="45" text-anchor="middle" fill="var(--y)" font-size="13" font-family="Inter" font-weight="700">Board</text>'+[[130,"Finance"],[260,"Operations"],[390,"People"]].map(([x,t])=>`<rect x="${x-52}" y="118" width="104" height="32" rx="16" fill="var(--bg)" stroke="var(--ink)" stroke-width="2"/><text x="${x}" y="139" text-anchor="middle" fill="var(--ink)" font-size="12.5" font-family="Inter" font-weight="600">${t}</text>`).join('')+[70,130,190,230,290,330,390,450].map(x=>`<circle cx="${x}" cy="210" r="12" fill="var(--y)" stroke="var(--ink)" stroke-width="2"/><text x="${x}" y="214" text-anchor="middle" font-size="10" font-family="Inter" font-weight="800" fill="#0e0f0d">AI</text>`).join('')+[40,70,100,130,160,190,215,245,275,305,330,360,390,420,450,480].map(x=>`<circle cx="${x}" cy="262" r="6" fill="var(--ink)" opacity=".7"/>`).join('')+'<text x="260" y="292" text-anchor="middle" fill="var(--mut)" font-size="12" font-family="Inter">every employee</text></svg>',
 doc:'<svg viewBox="0 0 400 240" preserveAspectRatio="xMidYMid slice"><g fill="none" stroke="var(--topo)" stroke-width="1.2">'+[...Array(7)].map((_,i)=>`<rect x="${40+i*8}" y="${30+i*8}" width="150" height="190" rx="8" fill="var(--bg)" stroke="var(--line)"/>`).join('')+'</g><g stroke="var(--ink)" stroke-width="5" stroke-linecap="round">'+[0,1,2,3,4,5].map(i=>`<line x1="110" y1="${110+i*18}" x2="${200-(i%3)*20}" y2="${110+i*18}" opacity=".18"/>`).join('')+'</g><rect x="104" y="128" width="110" height="18" fill="var(--y)" rx="3"/><g transform="translate(250 60)"><rect width="130" height="120" rx="14" fill="var(--ink)"/><circle cx="34" cy="40" r="12" fill="var(--y)"/><rect x="54" y="32" width="56" height="7" rx="3" fill="#888"/><rect x="54" y="44" width="40" height="7" rx="3" fill="#555"/><rect x="18" y="72" width="94" height="10" rx="5" fill="#444"/><rect x="18" y="90" width="70" height="10" rx="5" fill="#444"/></g></svg>',
 chat:'<svg viewBox="0 0 400 200" preserveAspectRatio="xMidYMid slice"><rect x="30" y="30" width="200" height="44" rx="14" fill="var(--bg)" stroke="var(--line)"/><rect x="170" y="90" width="200" height="44" rx="14" fill="var(--ink)"/><rect x="190" y="106" width="120" height="10" rx="5" fill="var(--y)"/><rect x="50" y="46" width="130" height="10" rx="5" fill="var(--topo)"/><g fill="var(--ink)">'+[...Array(14)].map((_,i)=>`<circle cx="${40+i*26}" cy="170" r="${4+(i%3)*2}" opacity=".${3+i%6}"/>`).join('')+'</g></svg>',
 voice:'<svg viewBox="0 0 400 200" preserveAspectRatio="none"><g fill="var(--ink)">'+[...Array(46)].map((_,i)=>{const h=10+Math.abs(Math.sin(i*.55)*Math.cos(i*.17))*130;return `<rect x="${8+i*8.5}" y="${100-h/2}" width="4.5" height="${h}" rx="2" ${i>18&&i<27?'fill="var(--y)"':''}/>`}).join('')+'</g></svg>',
 geo:'<svg viewBox="0 0 400 200" preserveAspectRatio="xMidYMid slice"><rect width="400" height="200" fill="var(--paper)"/>'+[...Array(18)].map((_,i)=>{const x=20+(i%6)*62+(i*7%13),y=18+Math.floor(i/6)*60+(i*5%11),w=34+(i*11%18),h=26+(i*13%14);return `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="var(--topo)"/><rect x="${x-3}" y="${y-3}" width="${w+6}" height="${h+6}" fill="none" stroke="${i%4==0?'var(--y)':'var(--ink)'}" stroke-width="2"/>`}).join('')+'<rect x="12" y="160" width="92" height="26" rx="13" fill="var(--ink)"/><text x="58" y="177" text-anchor="middle" fill="var(--y)" font-size="12" font-family="Inter" font-weight="600">building 0.94</text></svg>',
 map:'<svg viewBox="0 0 400 200" preserveAspectRatio="xMidYMid slice"><g fill="none" stroke="var(--topo)" stroke-width="1.4">'+[...Array(9)].map((_,i)=>`<ellipse cx="200" cy="110" rx="${30+i*24}" ry="${16+i*12}" transform="rotate(${-8+i*2} 200 110)"/>`).join('')+'</g><g fill="var(--ink)"><circle cx="120" cy="80" r="6"/><circle cx="260" cy="70" r="6"/><circle cx="300" cy="140" r="6"/><circle cx="170" cy="150" r="6"/></g><circle cx="200" cy="110" r="11" fill="var(--y)" stroke="var(--ink)" stroke-width="3"/><g stroke="var(--ink)" stroke-dasharray="4 4" stroke-width="1.5"><line x1="200" y1="110" x2="120" y2="80"/><line x1="200" y1="110" x2="260" y2="70"/><line x1="200" y1="110" x2="300" y2="140"/><line x1="200" y1="110" x2="170" y2="150"/></g></svg>'};

$$('.vis[data-vis]').forEach(e=>{e.innerHTML=vis[e.dataset.vis]||''});

/* project filters */
const filt=$('#filt'),pl=$('#plist');
if(filt&&pl)filt.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;filt.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));const f=b.dataset.f;pl.querySelectorAll('li').forEach(li=>li.hidden=!(f==='all'||li.dataset.c.split(' ').includes(f)))});

/* copy buttons */
$$('[data-copy]').forEach(b=>b.addEventListener('click',()=>{const t=document.getElementById(b.dataset.copy);if(!t)return;navigator.clipboard.writeText(t.innerText.trim()).then(()=>{const o=b.textContent;b.textContent=AR?'تم النسخ':'Copied';setTimeout(()=>b.textContent=o,1500)}).catch(()=>{})}));

/* EmailJS, loaded only when needed */
const EJ={key:'3lz9yN1Vp0rHCWaff',svc:'service_1c52e4w',admin:'template_z8n4llf',user:'template_jpz9f6h'};
let ejp=null;
function ej(){if(window.emailjs)return Promise.resolve(window.emailjs);if(ejp)return ejp;ejp=new Promise((res,rej)=>{const s=document.createElement('script');s.src='https://cdn.jsdelivr.net/npm/@emailjs/browser@4/dist/email.min.js';s.async=true;s.onload=()=>{window.emailjs.init(EJ.key);res(window.emailjs)};s.onerror=rej;document.head.appendChild(s)});return ejp}
const okEmail=v=>/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);

const cf=$('#cf');
if(cf){
 cf.addEventListener('focusin',()=>{ej().catch(()=>{})},{once:true});
 cf.addEventListener('submit',e=>{e.preventDefault();
  const g=n=>(cf.elements[n]?.value||'').trim(),st=$('#cs');
  const d={name:g('name'),email:g('email'),phone:g('phone'),subject:g('subject')||'Website enquiry',message:g('message')};
  if(!d.name||!okEmail(d.email)||!d.message){st.className='err';st.textContent=AR?'من فضلك اكتب اسمك وإيميل صحيح ورسالتك.':'Please add your name, a valid email and a message.';return}
  const btn=cf.querySelector('button');btn.disabled=true;st.className='';st.textContent=AR?'جاري الإرسال…':'Sending…';
  ej().then(m=>m.send(EJ.svc,EJ.admin,{...d,message:`Phone: ${d.phone||'N/A'}\n\nMessage:\n${d.message}`}).then(()=>m.send(EJ.svc,EJ.user,{...d,message:`Hi ${d.name},\n\nThanks for reaching out. I received your message and will reply soon.\n\n"${d.message}"`}).catch(()=>{})))
  .then(()=>{st.className='ok';st.textContent=AR?'تم الإرسال. هيوصلك رد قريب.':'Sent. You will hear back soon.';cf.reset()})
  .catch(()=>{st.className='err';st.textContent=AR?'حصلت مشكلة. جرّب تاني أو كلّمني على واتساب.':'Something went wrong. Please try again or use WhatsApp.'})
  .finally(()=>{btn.disabled=false})});
}

/* Ask my AI: answers from a small knowledge base about Ahmed's work */
const KB=[
 [["now","current","currently","building","erp","agentic","holding","agents","الحالي","دلوقتي","erp","وكلاء"],"Right now Ahmed is building an agentic ERP for a holding group: AI agents that support everyone from the board of directors to each employee across its companies, handling approvals, reporting and daily work with people in the loop.","/projects/agentic-erp/"],
 [["llm","llms","gpt","rag","chatbot","chat","language","شات","بوت"],"With LLMs he has built a smart archiving system that searches legacy documents in natural language, a fully offline enterprise RAG chatbot with Weaviate and local LLMs, and a drive-thru voice agent that combines speech recognition, text-to-speech and an LLM with POS systems.","/projects/"],
 [["archive","archiving","ocr","document","documents","paper","أرشيف","أرشفة","مستندات"],"The Smart Archive System uses OCR, embeddings and LLMs so staff can search large paper archives in plain language, with full-text and semantic search built on FastAPI.","/projects/smart-archive-system/"],
 [["offline","private","privacy","weaviate","local","sovereign","خصوصية","اوفلاين"],"For organisations that cannot send data outside, he built an offline enterprise RAG assistant: web scraping, a Weaviate vector database and local LLMs, all running on-premise.","/projects/offline-enterprise-rag-chatbot/"],
 [["voice","speech","asr","tts","drive","restaurant","pos","صوت","مطاعم"],"The Drive-Thru AI Agent takes voice orders end to end: speech recognition, text-to-speech and LLM orchestration, integrated with the point-of-sale system.","/projects/drive-thru-ai-agent/"],
 [["geoai","gis","map","maps","satellite","building","buildings","yolo","vision","خرائط","خرايط","اقمار","مباني"],"His GeoAI work includes a YOLOv8 pipeline that detects buildings in aerial and satellite imagery and feeds them into GIS, street-level object detection mapped to real coordinates, and a Master's degree in GeoAI at Zagazig University.","/projects/ai-building-detection/"],
 [["national","government","nsdi","egypt","spatial","infrastructure","حكومي","حكومة","البنية","مصر"],"He was project manager and Scrum Master for Egypt's National Spatial Data Infrastructure (NSDI) portal, and has delivered national e-government and GIS projects across Egypt and Saudi Arabia.","/projects/nsdi-geo-portal/"],
 [["pmp","manage","management","lead","leader","deliver","delivery","project","إدارة","مدير","مشروع"],"Yes. He is a PMP-certified Technical Project Lead who runs cross-functional teams under Agile and Waterfall, from scope and stakeholders to on-premise deployment with Docker and Kubernetes.","/about/"],
 [["services","hire","help","consult","price","cost","offer","خدمات","تعاون","سعر"],"He helps organisations with agentic systems and AI-powered ERP, Document AI, private RAG assistants, voice agents, GeoAI and end-to-end AI project delivery. The fastest way to start is a short call.","/services/"],
 [["contact","email","whatsapp","call","meet","reach","تواصل","ايميل","واتساب","مكالمة"],"You can send a message from the form at the bottom of this page or message him on WhatsApp. Leave your email below and he will get back to you.","#contact"],
 [["experience","years","background","career","cv","resume","خبرة","سيرة"],"Ahmed has 4+ years building AI and 10+ years delivering national-scale projects in Egypt and Saudi Arabia, across roles from systems officer and full-stack developer to project manager and technical lead.","/about/"],
 [["certificate","certificates","certified","education","degree","master","شهادات","ماجستير"],"He holds the PMP, an Oracle Cloud Infrastructure Associate certification, a Machine Learning and AI diploma from AMIT, an ITI full-stack diploma and several Esri GIS certificates, and is pursuing a Master's in GeoAI.","/about/#certificates"],
 [["ghostshield","ghost","screen","zoom","teams","meet","privacy tool"],"GhostShield is his free screen-share privacy tool for Windows and Chrome. It hides private chats from viewers on Zoom, Meet and Teams while you still see them.","/ghostshield/"],
 [["where","location","based","jeddah","saudi","جدة","السعودية","فين"],"He is based in Jeddah, Saudi Arabia, and works with teams in Saudi Arabia, the GCC and Egypt.","/about/"]
];
const norm=t=>t.toLowerCase().replace(/[^\p{L}\p{N}\s]/gu,' ').split(/\s+/).filter(Boolean);
function answer(q){const w=norm(q);let best=null,bs=0;for(const k of KB){let sc=0;for(const x of k[0])if(w.some(y=>y===x||(x.length>3&&y.startsWith(x))))sc++;if(sc>bs){bs=sc;best=k}}return best||[[],"I can only answer questions about Ahmed's work, projects and services. Try one of the suggestions, or leave your email and he will reply himself.","#contact"]}
const log=$('#log'),chips=$('#chips'),qf=$('#f');
if(log&&qf){
 const sugg=["What is he building now?","What has he built with LLMs?","Which national projects?","Can he lead an AI project end to end?","How can I contact him?"];
 chips.innerHTML=sugg.map(s=>`<button type="button">${s}</button>`).join('');
 const lead=$('#lead');
 function add(q){const a=answer(q);const qd=document.createElement('div');qd.className='msg q';qd.textContent=q;const ad=document.createElement('div');ad.className='msg a';const b=document.createElement('b');b.textContent='AI · ';ad.append(b,a[1]+' ');if(a[2]){const l=document.createElement('a');l.href=a[2];l.textContent='More →';l.style.color='var(--y)';ad.append(l)}log.append(qd,ad);while(log.children.length>6)log.firstElementChild.remove();if(a[2]==='#contact'&&lead)lead.classList.add('on');log.scrollTop=log.scrollHeight}
 chips.addEventListener('click',e=>{const b=e.target.closest('button');if(b)add(b.textContent)});
 qf.addEventListener('submit',e=>{e.preventDefault();const i=$('#qin'),v=i.value.trim();if(v){add(v);i.value=''}});
 if(lead)lead.addEventListener('submit',e=>{e.preventDefault();const i=lead.querySelector('input'),v=i.value.trim();if(!okEmail(v)){i.focus();return}const btn=lead.querySelector('button');btn.disabled=true;ej().then(m=>m.send(EJ.svc,EJ.admin,{name:'Ask my AI visitor',email:v,phone:'',subject:'Lead from Ask my AI',message:'A visitor asked to be contacted from the Ask my AI chat.\n\nRecent chat:\n'+[...log.querySelectorAll('.msg.q')].map(x=>'- '+x.textContent).join('\n')})).then(()=>{lead.innerHTML='<span style="color:var(--y)">Thanks. Ahmed will email you soon.</span>'}).catch(()=>{btn.disabled=false})});
}
// Topographic hero
const svg=document.getElementById('topo');if(svg){
function noise(a,s){return Math.sin(a*3+s)*.5+Math.sin(a*5+s*1.7)*.28+Math.sin(a*9+s*2.3)*.12}
function draw(){const W=svg.clientWidth,H=svg.clientHeight;if(!W)return;svg.setAttribute('viewBox',`0 0 ${W} ${H}`);let out='';
 const peaks=[[W*.78,H*.3,1.0,4.2],[W*.18,H*.92,.8,1.3],[W*.58,H*1.02,.7,2.8]];
 for(const[cx,cy,sc,seed]of peaks){for(let r=1;r<=14;r++){const R=r*Math.min(W,900)*.045*sc;let d='';for(let k=0;k<=96;k++){const a=k/96*Math.PI*2,rr=R*(1+noise(a,seed+r*.35)*.18);d+=(k?'L':'M')+(cx+Math.cos(a)*rr*1.25).toFixed(1)+','+(cy+Math.sin(a)*rr*.82).toFixed(1)}out+=`<path d="${d}Z" fill="none" stroke="var(--topo)" stroke-width="${r%5==0?1.8:1}"/>`}}
 // route Cairo -> Riyadh -> Jeddah (stylised); desktop LTR only, it crosses the text elsewhere
 if(W>=960&&document.dir!=='rtl'){
 const pts=[[W*.52,H*.16,'Cairo'],[W*.93,H*.5,'Riyadh'],[W*.66,H*.86,'Jeddah']];
 out+=`<path d="M${pts[0][0]},${pts[0][1]} Q${W*.86},${H*.18} ${pts[1][0]},${pts[1][1]} T${pts[2][0]},${pts[2][1]}" fill="none" stroke="var(--ink)" stroke-width="2" stroke-dasharray="6 7" opacity=".55"/>`;
 pts.forEach((p,i)=>{out+=`<circle cx="${p[0]}" cy="${p[1]}" r="${i==2?8:5}" fill="${i==2?'var(--y)':'var(--ink)'}" stroke="var(--ink)" stroke-width="2"/><text x="${i==1?p[0]-12:p[0]+12}" text-anchor="${i==1?'end':'start'}" y="${p[1]+4}" font-size="12" font-family="Inter" font-weight="600" fill="var(--mut)">${p[2]}</text>`});}
 // small neural mesh over the peak (same rule)
 if(W>=960&&document.dir!=='rtl'){const nodes=[...Array(9)].map((_,i)=>[W*.78+Math.cos(i*.7)*(60+i*9),H*.3+Math.sin(i*1.3)*(40+i*7)]);
 nodes.forEach((a,i)=>nodes.slice(i+1,i+3).forEach(b=>{out+=`<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="var(--ink)" stroke-opacity=".25"/>`}));
 nodes.forEach(n=>{out+=`<circle cx="${n[0]}" cy="${n[1]}" r="3.5" fill="var(--ink)" opacity=".5"/>`});}
 svg.innerHTML=out}
const ro=new ResizeObserver(draw);ro.observe(svg);}
})();
