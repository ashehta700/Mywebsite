/* Ahmed Shehta site script: hero map, project visuals, filters, Ask my AI, contact */
(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const AR=document.documentElement.lang==='ar';
const ic={flow:'<path d="M12 3v5 M5 13v-2h14v2 M5 13v3 M19 13v3 M12 8v8" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="3.5" r="2" fill="currentColor"/><circle cx="5" cy="19" r="2.5" fill="currentColor"/><circle cx="12" cy="19" r="2.5" fill="currentColor"/><circle cx="19" cy="19" r="2.5" fill="currentColor"/>',doc:'<path d="M6 2h9l5 5v15H6z M14 2v6h6 M9 13h8 M9 17h6" fill="none" stroke="currentColor" stroke-width="2"/>',chat:'<path d="M4 4h16v12H9l-5 4z M8 9h8 M8 12h5" fill="none" stroke="currentColor" stroke-width="2"/>',mic:'<path d="M12 3a3 3 0 0 1 3 3v6a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3z M5 11a7 7 0 0 0 14 0 M12 18v3" fill="none" stroke="currentColor" stroke-width="2"/>',map:'<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2z M9 4v14 M15 6v14" fill="none" stroke="currentColor" stroke-width="2"/>',flag:'<path d="M5 21V4h11l-2 4 2 4H5" fill="none" stroke="currentColor" stroke-width="2"/>',cap:'<path d="M2 9l10-5 10 5-10 5z M6 11v5c3 2 9 2 12 0v-5" fill="none" stroke="currentColor" stroke-width="2"/>'};

$$('[data-ic]').forEach(e=>{e.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true">'+(ic[e.dataset.ic]||'')+'</svg>'});
const vis={
 erp:'<svg viewBox="0 0 520 300" preserveAspectRatio="xMidYMid meet"><g stroke="var(--ink)" stroke-width="1.6" fill="none" opacity=".55">'+[130,260,390].map(x=>`<path d="M260 58 C260 90 ${x} 90 ${x} 118"/>`).join('')+[70,130,190,230,290,330,390,450].map((x,i)=>{const px=[130,130,130,260,260,260,390,390][i];return `<path d="M${px} 150 C${px} 175 ${x} 175 ${x} 198"/>`}).join('')+[40,70,100,130,160,190,215,245,275,305,330,360,390,420,450,480].map((x,i)=>{const px=[70,70,130,130,190,190,230,230,290,290,330,330,390,390,450,450][i];return `<path d="M${px} 222 L${x} 256"/>`}).join('')+'</g><rect x="200" y="22" width="120" height="36" rx="18" fill="var(--ink)"/><text x="260" y="45" text-anchor="middle" fill="var(--y)" font-size="13" font-family="Inter" font-weight="700">Board</text>'+[[130,"Finance"],[260,"Operations"],[390,"People"]].map(([x,t])=>`<rect x="${x-52}" y="118" width="104" height="32" rx="16" fill="var(--bg)" stroke="var(--ink)" stroke-width="2"/><text x="${x}" y="139" text-anchor="middle" fill="var(--ink)" font-size="12.5" font-family="Inter" font-weight="600">${t}</text>`).join('')+[70,130,190,230,290,330,390,450].map(x=>`<circle cx="${x}" cy="210" r="12" fill="var(--y)" stroke="var(--ink)" stroke-width="2"/><text x="${x}" y="214" text-anchor="middle" font-size="10" font-family="Inter" font-weight="800" fill="#0e0f0d">AI</text>`).join('')+[40,70,100,130,160,190,215,245,275,305,330,360,390,420,450,480].map(x=>`<circle cx="${x}" cy="262" r="6" fill="var(--ink)" opacity=".7"/>`).join('')+'<text x="260" y="292" text-anchor="middle" fill="var(--mut)" font-size="12" font-family="Inter">every employee</text></svg>',
 doc:'<svg viewBox="0 0 400 240" preserveAspectRatio="xMidYMid slice"><g fill="none" stroke="var(--trace)" stroke-width="1.2">'+[...Array(7)].map((_,i)=>`<rect x="${40+i*8}" y="${30+i*8}" width="150" height="190" rx="8" fill="var(--bg)" stroke="var(--line)"/>`).join('')+'</g><g stroke="var(--ink)" stroke-width="5" stroke-linecap="round">'+[0,1,2,3,4,5].map(i=>`<line x1="110" y1="${110+i*18}" x2="${200-(i%3)*20}" y2="${110+i*18}" opacity=".18"/>`).join('')+'</g><rect x="104" y="128" width="110" height="18" fill="var(--y)" rx="3"/><g transform="translate(250 60)"><rect width="130" height="120" rx="14" fill="var(--ink)"/><circle cx="34" cy="40" r="12" fill="var(--y)"/><rect x="54" y="32" width="56" height="7" rx="3" fill="#888"/><rect x="54" y="44" width="40" height="7" rx="3" fill="#555"/><rect x="18" y="72" width="94" height="10" rx="5" fill="#444"/><rect x="18" y="90" width="70" height="10" rx="5" fill="#444"/></g></svg>',
 chat:'<svg viewBox="0 0 400 200" preserveAspectRatio="xMidYMid slice"><rect x="30" y="30" width="200" height="44" rx="14" fill="var(--bg)" stroke="var(--line)"/><rect x="170" y="90" width="200" height="44" rx="14" fill="var(--ink)"/><rect x="190" y="106" width="120" height="10" rx="5" fill="var(--y)"/><rect x="50" y="46" width="130" height="10" rx="5" fill="var(--trace)"/><g fill="var(--ink)">'+[...Array(14)].map((_,i)=>`<circle cx="${40+i*26}" cy="170" r="${4+(i%3)*2}" opacity=".${3+i%6}"/>`).join('')+'</g></svg>',
 voice:'<svg viewBox="0 0 400 200" preserveAspectRatio="none"><g fill="var(--ink)">'+[...Array(46)].map((_,i)=>{const h=10+Math.abs(Math.sin(i*.55)*Math.cos(i*.17))*130;return `<rect x="${8+i*8.5}" y="${100-h/2}" width="4.5" height="${h}" rx="2" ${i>18&&i<27?'fill="var(--y)"':''}/>`}).join('')+'</g></svg>',
 film:'<svg viewBox="0 0 400 200" preserveAspectRatio="xMidYMid slice"><rect width="400" height="200" fill="var(--paper)"/><rect x="20" y="52" width="360" height="96" rx="10" fill="var(--ink)"/>'+[...Array(18)].map((_,i)=>`<rect x="${30+i*20}" y="60" width="10" height="7" rx="2" fill="var(--paper)"/><rect x="${30+i*20}" y="133" width="10" height="7" rx="2" fill="var(--paper)"/>`).join('')+[0,1,2,3].map(i=>`<rect x="${34+i*86}" y="74" width="76" height="52" rx="5" fill="${i==1?'var(--y)':'#2c3035'}"/>`).join('')+'<path d="M154 88 L154 112 L174 100 Z" fill="var(--ink)"/><text x="200" y="176" text-anchor="middle" font-size="12" font-family="Inter" fill="var(--mut)">clip → transcript → translation → voice → video</text></svg>',
 geo:'<svg viewBox="0 0 400 200" preserveAspectRatio="xMidYMid slice"><rect width="400" height="200" fill="var(--paper)"/>'+[...Array(18)].map((_,i)=>{const x=20+(i%6)*62+(i*7%13),y=18+Math.floor(i/6)*60+(i*5%11),w=34+(i*11%18),h=26+(i*13%14);return `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="var(--trace)"/><rect x="${x-3}" y="${y-3}" width="${w+6}" height="${h+6}" fill="none" stroke="${i%4==0?'var(--y)':'var(--ink)'}" stroke-width="2"/>`}).join('')+'<rect x="12" y="160" width="92" height="26" rx="13" fill="var(--ink)"/><text x="58" y="177" text-anchor="middle" fill="var(--y)" font-size="12" font-family="Inter" font-weight="600">building 0.94</text></svg>',
 map:'<svg viewBox="0 0 400 200" preserveAspectRatio="xMidYMid slice"><g fill="none" stroke="var(--trace)" stroke-width="1.4">'+[...Array(9)].map((_,i)=>`<ellipse cx="200" cy="110" rx="${30+i*24}" ry="${16+i*12}" transform="rotate(${-8+i*2} 200 110)"/>`).join('')+'</g><g fill="var(--ink)"><circle cx="120" cy="80" r="6"/><circle cx="260" cy="70" r="6"/><circle cx="300" cy="140" r="6"/><circle cx="170" cy="150" r="6"/></g><circle cx="200" cy="110" r="11" fill="var(--y)" stroke="var(--ink)" stroke-width="3"/><g stroke="var(--ink)" stroke-dasharray="4 4" stroke-width="1.5"><line x1="200" y1="110" x2="120" y2="80"/><line x1="200" y1="110" x2="260" y2="70"/><line x1="200" y1="110" x2="300" y2="140"/><line x1="200" y1="110" x2="170" y2="150"/></g></svg>'};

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
  if(!d.name||!okEmail(d.email)||!d.message){st.className='err';st.textContent=AR?'من فضلك اكتب اسمك وبريدًا إلكترونيًا صحيحًا ورسالتك.':'Please add your name, a valid email and a message.';return}
  const btn=cf.querySelector('button');btn.disabled=true;st.className='';st.textContent=AR?'جاري الإرسال…':'Sending…';
  ej().then(m=>m.send(EJ.svc,EJ.admin,{...d,message:`Phone: ${d.phone||'N/A'}\n\nMessage:\n${d.message}`}).then(()=>m.send(EJ.svc,EJ.user,{...d,message:`Hi ${d.name},\n\nThanks for reaching out. I received your message and will reply soon.\n\n"${d.message}"`}).catch(()=>{})))
  .then(()=>{st.className='ok';st.textContent=AR?'تم الإرسال، وسيصلك الرد قريبًا.':'Sent. You will hear back soon.';cf.reset()})
  .catch(()=>{st.className='err';st.textContent=AR?'حدثت مشكلة. حاول مرة أخرى أو تواصل عبر واتساب.':'Something went wrong. Please try again or use WhatsApp.'})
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
 [["contact","email","whatsapp","call","meet","reach","تواصل","ايميل","واتساب","مكالمة"],"You can book a 30-minute call on Calendly, send a message from the form at the bottom of this page, or message him on WhatsApp. Leave your email below and he will get back to you.","#contact"],
 [["experience","years","background","career","cv","resume","خبرة","سيرة"],"Ahmed has delivered 15+ AI and GIS projects, with 35+ repositories on GitHub, and 10+ years on national-scale projects in Egypt and Saudi Arabia, across roles from systems officer and full-stack developer to project manager and technical lead.","/about/"],
 [["certificate","certificates","certified","education","degree","master","شهادات","ماجستير"],"He holds the PMP, an Oracle Cloud Infrastructure Associate certification, a Machine Learning and AI diploma from AMIT, an ITI full-stack diploma and several Esri GIS certificates, and is pursuing a Master's in GeoAI.","/about/#certificates"],
 [["ghostshield","ghost","screen","zoom","teams","meet","privacy tool"],"GhostShield is his free screen-share privacy tool for Windows and Chrome. It hides private chats from viewers on Zoom, Meet and Teams while you still see them.","/ghostshield/"],
 [["zilal","makkah","mecca","hajj","umrah","heat","shade","3d","cesium","مكة","ظلال","حج"],"Zilal Makkah 3D is his free 3D navigation app for pilgrims around the Grand Mosque: it tracks the sun minute by minute and suggests shaded walking routes instead of the shortest exposed path. Built with CesiumJS, with a live demo and video.","/projects/zilal-makkah-3d/"],
 [["video","youtube","news","generation","generate","tts","فيديو","يوتيوب"],"His AI video pipeline turns news clips into finished Arabic videos automatically: scraping, transcription, translation, text-to-speech, video composition, thumbnails and upload, run by FastAPI and a daily scheduler.","/projects/ai-video-generation/"],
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
 if(lead)lead.addEventListener('submit',e=>{e.preventDefault();const i=lead.querySelector('input'),v=i.value.trim();if(!okEmail(v)){i.focus();return}const btn=lead.querySelector('button');btn.disabled=true;ej().then(m=>m.send(EJ.svc,EJ.admin,{name:'Ask my AI visitor',email:v,phone:'',subject:'Lead from Ask my AI',message:'A visitor asked to be contacted from the Ask my AI chat.\n\nRecent chat:\n'+[...log.querySelectorAll('.msg.q')].map(x=>'- '+x.textContent).join('\n')})).then(()=>{lead.innerHTML='<span class="ok">Thanks. Ahmed will email you soon.</span>'}).catch(()=>{btn.disabled=false})});
}
// x of the page's circuit trunk (LTR coordinates): just outside the content column
const trunkX=W=>W>=1100?Math.max(24,(W-1180)/2-34):W>=600?12:7;
// Circuit-line hero: traces grow out of the logo badge on the ID card and fan out across the hero
const svg=document.getElementById('topo');if(svg){
const hero=svg.parentElement,badge=hero.querySelector('.hlogo');
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;let drawn=0;
function draw(){const W=svg.clientWidth,H=svg.clientHeight;if(!W||!badge)return;svg.setAttribute('viewBox',`0 0 ${W} ${H}`);
 const rtl=document.dir==='rtl',hr=hero.getBoundingClientRect(),br=badge.getBoundingClientRect();
 let cx=br.left+br.width/2-hr.left;const cy=br.top+br.height/2-hr.top,R=br.width/2+4;if(rtl)cx=W-cx;
 const X=x=>(rtl?W-x:x).toFixed(1),Y=y=>y.toFixed(1),wide=W>=860;
 let seed=11;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
 const lanes=[];
 // left fan: the logo's own circuits leave from the back of the head, so most traces run this way
 const top=wide?H*.05:Math.max(cy-R-30,0),bot=H*.96,nl=wide?18:5;
 for(let i=0;i<nl;i++)lanes.push({side:-1,y:top+(bot-top)*(i+.5)/nl});
 const nr=wide?10:7;for(let i=0;i<nr;i++)lanes.push({side:1,y:(wide?H*.04:cy-R)+((wide?H*.92:H-cy+R)*(i+.5)/nr)});
 let out='',k=0;const paths=[],S=wide?9:8,J=16;
 // group lanes by side and direction; nearer lanes turn further out so no two traces cross
 for(const side of[-1,1])for(const dir of[-1,1]){
  const g=lanes.filter(L=>L.side===side&&Math.sign(L.y-cy||1)===dir).sort((a,b)=>Math.abs(a.y-cy)-Math.abs(b.y-cy));
  g.forEach((L,m)=>{
   const t=(m+1)/(g.length+1),ang=dir*t*Math.PI*.42;
   const x0=cx+side*Math.cos(ang)*R,y0=cy+Math.sin(ang)*R;
   const xv=cx+side*(R+14+(g.length-1-m)*S);
   const yv=Math.abs(L.y-y0)>J?L.y-dir*J:y0;const xd=xv+side*(yv===y0?0:J);
   const reach=side<0?(wide?W*(.02+rnd()*.34):W*rnd()*.12):W*(.86+rnd()*.14);
   const xe=side<0?Math.min(reach,xd-30):Math.max(reach,xd+30);
   const d=`M${X(x0)},${Y(y0)}L${X(xv)},${Y(y0)}L${X(xv)},${Y(yv)}L${X(xd)},${Y(L.y)}L${X(xe)},${Y(L.y)}`;
   const hot=k%6==3;paths.push(d);
   out+=`<path class="tr" d="${d}" pathLength="1" style="--d:${(k*.04).toFixed(2)}s"/>`;
   out+=`<circle class="nd" cx="${X(xe)}" cy="${Y(L.y)}" r="${hot?4.4:3.2}" fill="${hot?'var(--y)':'var(--bg)'}" stroke="${hot?'var(--ink)':'#aeb2aa'}" style="--d:${(k*.04+.9).toFixed(2)}s"/>`;
   if(rnd()<.3)out+=`<circle class="nd" cx="${X(xd+side*(20+rnd()*60))}" cy="${Y(L.y)}" r="2" fill="#aeb2aa" stroke="none" style="--d:${(k*.04+.7).toFixed(2)}s"/>`;
   k++})}
 // one trace leaves the hero at the bottom and becomes the trunk that runs down the page
 {const tx=trunkX(W),xv=cx-R-14-((wide?11:3))*S-8,y0=cy+Math.sin(Math.PI*.46)*R,x0=cx-Math.cos(Math.PI*.46)*R;
  const yb=H-26,d=`M${X(x0)},${Y(y0)}L${X(xv)},${Y(y0)}L${X(xv)},${Y(yb-16)}L${X(xv-16)},${Y(yb)}L${X(tx+16)},${Y(yb)}L${X(tx)},${Y(yb+16)}L${X(tx)},${Y(H+2)}`;
  if(xv-16>tx+16){paths.push(d);out+=`<path class="tr" d="${d}" pathLength="1" style="--d:.2s;stroke:#9da19a"/>`}}
 // a few pulses travel out of the logo along the traces
 if(!still)[2,7,12,20,24].forEach((i,n)=>{if(paths[i])out+=`<circle r="2.6" fill="var(--y)" stroke="var(--ink)" stroke-width="1"><animateMotion dur="${3.2+n*.7}s" begin="${1.6+n*.9}s" repeatCount="indefinite" path="${paths[i]}"/></circle>`});
 svg.innerHTML=out;if(!drawn&&!still){svg.classList.add('anim');drawn=1}}
const ro=new ResizeObserver(draw);ro.observe(svg);if(badge)badge.querySelector('img').addEventListener('load',draw);}
// Trunk: the trace keeps going down with the page and branches into every section heading
(()=>{const ns='http://www.w3.org/2000/svg',foot=document.querySelector('footer');if(!foot)return;
 const sv=document.createElementNS(ns,'svg');sv.id='trunk';sv.setAttribute('aria-hidden','true');document.body.appendChild(sv);
 const still=matchMedia('(prefers-reduced-motion: reduce)').matches;let top=0,h=0,clip=null,tip=null;
 function build(){const W=document.documentElement.clientWidth,rtl=document.dir==='rtl',X=x=>(rtl?W-x:x).toFixed(1);
  const hero=document.querySelector('.hero'),head=document.querySelector('header');
  top=hero?hero.offsetTop+hero.offsetHeight:head.offsetHeight;h=foot.offsetTop-top;if(h<50)return;
  sv.style.top=top+'px';sv.style.height=h+'px';sv.setAttribute('viewBox',`0 0 ${W} ${h}`);
  const tx=trunkX(W);let d=`M${X(tx)},0L${X(tx)},${h-12}`,j='';
  document.querySelectorAll('main .band h2:not(.plain)').forEach(t=>{const r=t.getBoundingClientRect(),y=r.top+scrollY-top+4;if(y<10||y>h-10)return;
   const xh=rtl?W-r.right:r.left;if(xh-tx<20)return;const k=Math.min(18,(xh-tx)/2);
   d+=`M${X(tx)},${(y-k).toFixed(1)}L${X(tx+k)},${y.toFixed(1)}L${X(xh-2)},${y.toFixed(1)}`;
   j+=`<circle class="jn" cx="${X(tx)}" cy="${(y-k).toFixed(1)}" r="2.8"/>`});
  sv.innerHTML=`<defs><clipPath id="tclip"><rect x="0" y="0" width="${W}" height="0"/></clipPath></defs><path class="base" d="${d}"/>${j}<g class="live-g" clip-path="url(#tclip)"><path class="live" d="${d}"/>${j}</g><circle class="tip" cx="${X(tx)}" cy="0" r="4.2"/>`;
  clip=sv.querySelector('#tclip rect');tip=sv.querySelector('.tip');upd()}
 function upd(){if(!clip)return;const y=still?h:Math.max(0,Math.min(h,scrollY+innerHeight*.62-top));clip.setAttribute('height',y);tip.setAttribute('cy',y);tip.style.opacity=y<=0||y>=h?0:1}
 addEventListener('scroll',()=>requestAnimationFrame(upd),{passive:true});
 new ResizeObserver(()=>requestAnimationFrame(build)).observe(document.body);addEventListener('load',build);build()})();
// Live chat (Tawk.to): loaded after the first interaction or 6 s, so it never slows the first paint
window.Tawk_API=window.Tawk_API||{};window.Tawk_LoadStart=new Date();
Tawk_API.customStyle={zIndex:8,visibility:{desktop:{position:AR?'bl':'br',xOffset:18,yOffset:18},mobile:{position:AR?'bl':'br',xOffset:10,yOffset:10}}};
let tk=null;function tawk(){if(tk)return tk;tk=new Promise(res=>{Tawk_API.onLoad=()=>res(Tawk_API);const sc=document.createElement('script');sc.async=true;sc.src='https://embed.tawk.to/6930acaf7d0bf3197dda1595/1jbj253ah';sc.charset='UTF-8';sc.setAttribute('crossorigin','*');document.head.appendChild(sc)});return tk}
['pointerdown','keydown','scroll','touchstart'].forEach(ev=>addEventListener(ev,()=>tawk(),{once:true,passive:true}));setTimeout(tawk,6000);
$$('[data-chat]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();b.setAttribute('aria-busy','true');tawk().then(t=>{b.removeAttribute('aria-busy');t.maximize&&t.maximize()})}));
// YouTube: show a thumbnail and load the player only on click (keeps pages fast)
$$('.yt[data-yt]').forEach(b=>b.addEventListener('click',()=>{const f=document.createElement('iframe');f.src=`https://www.youtube-nocookie.com/embed/${b.dataset.yt}?autoplay=1&rel=0`;f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;f.title=b.getAttribute('aria-label')||'Video';const d=document.createElement('div');d.className='yt';d.append(f);b.replaceWith(d)},{once:true}));
})();

// About: the 3D logo "talks" about Ahmed and tilts toward the pointer
(function(){
  var box=document.getElementById('l3d'),say=document.getElementById('say'),src=document.getElementById('lines');
  if(!box||!say||!src)return;
  var lines=JSON.parse(src.textContent),reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,i=0;
  if(reduce){say.textContent=lines.slice(1,4).join(' ');return}
  function type(t,k){box.classList.add('talking');say.textContent=t.slice(0,k);
    if(k<t.length)setTimeout(function(){type(t,k+1)},28);
    else{box.classList.remove('talking');setTimeout(next,2600)}}
  function next(){i=(i+1)%lines.length;type(lines[i],0)}
  var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){io.disconnect();type(lines[0],0)}});io.observe(box);
  addEventListener('pointermove',function(ev){var r=box.getBoundingClientRect(),x=(ev.clientX-r.left-r.width/2)/innerWidth,y=(ev.clientY-r.top-r.height/2)/innerHeight;
    box.style.transform='rotateY('+(x*40).toFixed(1)+'deg) rotateX('+(-y*30).toFixed(1)+'deg)'},{passive:true});
})();

// GhostShield: copy share link, count downloads
document.querySelectorAll('[data-share]').forEach(function(b){b.addEventListener('click',function(){
  var t=b.textContent;(navigator.clipboard?navigator.clipboard.writeText(b.dataset.share):Promise.reject()).then(function(){b.textContent=b.dataset.done;setTimeout(function(){b.textContent=t},2000)}).catch(function(){prompt('',b.dataset.share)})})});
document.querySelectorAll('[data-dl]').forEach(function(a){a.addEventListener('click',function(){if(window.gtag)gtag('event','file_download',{file_name:'GhostShield_v2.3',link_url:a.href})})});
