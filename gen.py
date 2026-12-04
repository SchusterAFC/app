import re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,'inventar-av.html'),encoding='utf8').read()
CFG='''{
  apiKey: "AIzaSyDmJ30-6Ou-gJgq2_rtwMpYLpYEORvJK-w",
  authDomain: "afcapp-3baeb.firebaseapp.com",
  projectId: "afcapp-3baeb",
  storageBucket: "afcapp-3baeb.firebasestorage.app",
  messagingSenderId: "352798309052",
  appId: "1:352798309052:web:86c20006ac9bb4f00c6eb9"
}'''
def rep(a,b,cnt=1):
    global src
    assert src.count(a)==cnt,(a,src.count(a))
    src=src.replace(a,b)
# 1 SDK + login/import code in head
BOOT='''<script src="https://www.gstatic.com/firebasejs/10.14.1/firebase-app-compat.js"></script>
<script src="https://www.gstatic.com/firebasejs/10.14.1/firebase-auth-compat.js"></script>
<script src="https://www.gstatic.com/firebasejs/10.14.1/firebase-firestore-compat.js"></script>
<style>
#fbl{position:fixed;inset:0;z-index:1000;background:var(--bg,#111);color:var(--tx,#eee);display:flex;align-items:center;justify-content:center;padding:20px;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
#fbl .bx{max-width:360px;width:100%;text-align:center;display:flex;flex-direction:column;gap:14px}
#fbl h2{margin:0;font-size:20px}#fbl p{margin:0;font-size:13px;opacity:.7;line-height:1.5}
#fbl button{border:0;border-radius:10px;padding:11px 16px;font-size:15px;font-weight:600;cursor:pointer;background:var(--ac,#2f5bea);color:#fff}
#fbl button.sec{background:transparent;color:inherit;border:1px solid rgba(127,127,127,.4);font-weight:500}
#fbl .er{color:#e5534b;font-size:13px;min-height:16px}
.esw-x{display:flex;flex-direction:column;gap:6px;margin-top:2px}.esw-x button{border:1px solid var(--bd,#444);background:transparent;color:inherit;border-radius:8px;padding:7px 10px;font-size:13px;cursor:pointer;text-align:left}
</style>
<script>
const FB_CFG=__CFG__;
function fbOverlay(html){let o=document.getElementById("fbl");if(!o){o=document.createElement("div");o.id="fbl";document.body.appendChild(o)}o.innerHTML='<div class="bx">'+html+'</div>';return o}
const GIS_ID="352798309052-59ldn21vo3461brqtgguustrjl4gq964.apps.googleusercontent.com";
async function fbGis(o,auth,ok){
 const ok2=await new Promise(r=>{if(window.google&&google.accounts&&google.accounts.id)return r(true);const sc=document.createElement("script");sc.src="https://accounts.google.com/gsi/client";sc.async=true;sc.onload=()=>r(true);sc.onerror=()=>r(false);document.head.appendChild(sc);setTimeout(()=>r(false),6000)});
 if(!ok2||!window.google||!google.accounts||!google.accounts.id)return;
 try{
  google.accounts.id.initialize({client_id:GIS_ID,use_fedcm_for_prompt:true,callback:async r=>{try{const cr=firebase.auth.GoogleAuthProvider.credential(r.credential);await auth.signInWithCredential(cr);ok(auth.currentUser)}catch(e){o.querySelector("#fber").textContent="Sign-in failed: "+((e&&e.message)||e)}}});
  google.accounts.id.renderButton(o.querySelector("#fbgis"),{type:"standard",theme:"filled_blue",size:"large",text:"signin_with",shape:"pill",width:Math.min(300,Math.max(200,(o.querySelector(".bx")||o).clientWidth-40))});
  o.querySelector("#fbg").style.display="none";const al=o.querySelector("#fbalt");al.style.display="";al.onclick=()=>{o.querySelector("#fbg").style.display="";al.style.display="none";o.querySelector("#fbgis").style.display="none"};
 }catch(e){console.error(e)}
}
async function fbStart(){
 if(!window.firebase){fbOverlay('<h2>Cannot connect</h2><p>The Firebase library could not be loaded. Check your internet connection and reload the page.</p><button id="fbr" type="button">Reload</button>').querySelector("#fbr").onclick=()=>location.reload();await new Promise(()=>{})}
 try{
  firebase.initializeApp(FB_CFG);
  const auth=firebase.auth();
  let rdErr="";
  if(/[#&]id_token=/.test(location.hash)){
   try{const p=new URLSearchParams(location.hash.slice(1)),t=p.get("id_token"),st=p.get("state");
    history.replaceState(null,"",location.pathname+location.search);
    const nn=localStorage.getItem("fb_nonce"),pl=JSON.parse(atob(t.split(".")[1].replace(/-/g,"+").replace(/_/g,"/")));
    if(!nn||pl.nonce!==nn||st!==localStorage.getItem("fb_state"))throw new Error("Sign-in check failed (state/nonce). Try again.");
    localStorage.removeItem("fb_nonce");localStorage.removeItem("fb_state");
    await auth.signInWithCredential(firebase.auth.GoogleAuthProvider.credential(t));
   }catch(e){rdErr=(e&&e.message)||String(e)}
  }
  try{await auth.getRedirectResult()}catch(e){console.error(e)}
  let user=await new Promise(res=>{const u=auth.onAuthStateChanged(x=>{u();res(x)})});
  while(!user){
   await new Promise(done=>{
    const o=fbOverlay('<h2>Schuster AFC Integrated Systems</h2><p>Sign in with your Google account to continue.</p><div id="fbgis" style="display:flex;justify-content:center;margin:12px 0;min-height:44px"></div><button id="fbrd" type="button">Sign in with Google</button><button id="fbg" type="button" class="sec" style="display:none">Sign in with Google (popup)</button><button id="fbalt" type="button" class="sec" style="display:none;margin-top:8px">Trouble signing in? Use popup sign-in</button><div class="er" id="fber"></div>');
    fbGis(o,auth,u=>{user=u;done()});
    {const isIOS=/iPhone|iPad|iPod/i.test(navigator.userAgent)||(navigator.platform==="MacIntel"&&navigator.maxTouchPoints>1);
     const rd=o.querySelector("#fbrd");
     if(!isIOS)rd.style.display="none";
     if(isIOS){o.querySelector("#fbgis").style.display="none"}
     if(rdErr)o.querySelector("#fber").textContent="Sign-in failed: "+rdErr;
     rd.onclick=()=>{const rnd=n=>Array.from(crypto.getRandomValues(new Uint8Array(n)),x=>x.toString(16).padStart(2,"0")).join("");
      const nonce=rnd(16),state=rnd(16);localStorage.setItem("fb_nonce",nonce);localStorage.setItem("fb_state",state);
      const q=new URLSearchParams({client_id:GIS_ID,redirect_uri:location.origin+location.pathname,response_type:"id_token",scope:"openid email profile",nonce,state,prompt:"select_account"});
      location.href="https://accounts.google.com/o/oauth2/v2/auth?"+q}}
    const inApp=/FBAN|FBAV|Instagram|WhatsApp|Line\\/|Snapchat|TikTok|; wv\)|Messenger/i.test(navigator.userAgent);
    if(inApp)o.querySelector("#fber").textContent="This looks like an in-app browser (WhatsApp, Facebook…). If sign-in fails, open this page in Safari or Chrome.";
    o.querySelector("#fbg").onclick=async()=>{const pr=new firebase.auth.GoogleAuthProvider();try{await auth.signInWithPopup(pr);user=auth.currentUser;done()}catch(e){const c=e&&e.code;if(c==="auth/popup-closed-by-user"||c==="auth/cancelled-popup-request"){o.querySelector("#fber").textContent="";return}if(c==="auth/popup-blocked"||c==="auth/operation-not-supported-in-this-environment"){o.querySelector("#fber").textContent="Popup blocked, redirecting to Google…";try{await auth.signInWithRedirect(pr);return}catch(e2){e=e2}}o.querySelector("#fber").textContent="Sign-in failed: "+((e&&e.message)||e)+" — open this page in Safari or Chrome (not inside WhatsApp/other apps)."}}
   });
  }
  const o=document.getElementById("fbl");if(o)o.remove();
  window.fbUser=user;window.CUR_EMAIL=String(user.email||'').toLowerCase();
  const fs=firebase.firestore();
  try{fs.settings({experimentalAutoDetectLongPolling:true,merge:true})}catch(e){console.error(e)}
  try{await fs.enablePersistence({synchronizeTabs:true})}catch(e){}
  setTimeout(()=>{try{fbSeed(fs)}catch(e){}},3000);
  return fs;
 }catch(e){console.error(e);fbOverlay('<h2>Error</h2><p></p><button id="fbr" type="button">Reload</button>').querySelector("p").textContent=String((e&&e.message)||e);document.getElementById("fbr").onclick=()=>location.reload();await new Promise(()=>{})}
}
let fbShown=false;
function fbErr(e,k){
 console.error(e);if(typeof cxErr==="function")cxErr(k,e);
 if(k&&["stock","rental","clients","pay","paid"].includes(k))return;
 if(fbShown||!e||e.code!=="permission-denied")return;fbShown=true;
 const em=(window.fbUser&&window.fbUser.email)||"";
 const o=fbOverlay('<h2>No access</h2><p>The account <b></b> is not allowed to use this app. Ask the owner to add your email, then sign in again.</p><button id="fbo" type="button" class="sec">Sign out</button>');
 o.querySelector("b").textContent=em;
 o.querySelector("#fbo").onclick=async()=>{await firebase.auth().signOut();location.reload()};
}
async function fbDl(){return{save:async({filename,data})=>{const b=data instanceof Blob?data:new Blob([data]);const a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=filename;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1500)}}}
</script>
'''.replace("__CFG__",CFG)
SEED=open(os.path.join(HERE,'yamaha.json'),encoding='utf8').read().replace('<','\\u003c')
SEEDJS="""<script>
const YA=__YA__;
async function fbSeed(fs){
 try{
  const ref=fs.collection("cfg").doc("seed_yamaha");let f;try{f=await ref.get({source:"server"})}catch(e){f=await ref.get()}
  if(f.exists)return;
  const bar=document.createElement("div");bar.style.cssText="position:fixed;left:12px;right:12px;bottom:12px;z-index:900;max-width:520px;background:var(--card,#222);color:var(--tx,#eee);border:1px solid var(--ac,#2f5bea);border-radius:12px;padding:12px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;font:14px system-ui,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.4)";
  bar.innerHTML='<span style="flex:1;min-width:200px">Add 428 Yamaha products (prices in RON) to Products?</span><button type="button" id="ysg" style="border:0;border-radius:8px;padding:8px 14px;background:var(--ac,#2f5bea);color:#fff;font-weight:600;cursor:pointer">Add</button><button type="button" id="ysx" style="border:1px solid rgba(127,127,127,.4);border-radius:8px;padding:8px 12px;background:transparent;color:inherit;cursor:pointer">Later</button>';
  document.body.appendChild(bar);
  const sp=bar.querySelector("span");
  bar.querySelector("#ysx").onclick=()=>bar.remove();
  bar.querySelector("#ysg").onclick=async()=>{
   bar.querySelectorAll("button").forEach(b=>b.disabled=true);sp.textContent="Adding… 0 / "+YA.length;
   try{
    const base=Date.now();
    for(let i=0;i<YA.length;i+=400){
     const b=fs.batch();
     YA.slice(i,i+400).forEach((r,j)=>{b.set(fs.collection("stock").doc(r[0]),{brand:"Yamaha",cod:r[3],cur:"RON",disc:0,disc2:0,fam:r[1]?"Premium":"Comercial Audio",nume:r[2],ord:base+i+j,pb:"Yamaha",plist:r[5],pret:r[5],qty:0,sec:"Other",spec:r[4]})});
     await b.commit();sp.textContent="Adding… "+Math.min(i+400,YA.length)+" / "+YA.length;
    }
    const pf=fs.collection("cfg").doc("prodfam"),cur=await pf.get(),L=((cur.exists&&cur.data().list)||[]).slice();
    ["Comercial Audio","Premium"].forEach(n=>{if(!L.some(x=>x&&x.n===n&&x.pb==="Yamaha"))L.push({n,pb:"Yamaha"})});
    await pf.set({list:L},{merge:true});
    await ref.set({done:true,at:Date.now()});
    sp.textContent="Done: "+YA.length+" products added ✓";setTimeout(()=>bar.remove(),3500);
   }catch(e){console.error(e);sp.textContent="Failed: "+((e&&e.message)||e);bar.querySelectorAll("button").forEach(b=>b.disabled=false)}
  };
 }catch(e){console.error(e)}
}
</script>
""".replace("__YA__",SEED)
import time
UPD='''<script>window.__BUILD="@@B@@";(function(){const chk=()=>{fetch(location.pathname+"?_="+Date.now(),{cache:"no-store"}).then(r=>r.text()).then(t=>{const m=t.match(/__BUILD="(\\d+)"/);if(m&&m[1]!==window.__BUILD&&!document.getElementById("updbar")){const d=document.createElement("div");d.id="updbar";d.style.cssText="position:fixed;left:12px;right:12px;bottom:14px;z-index:9999;background:#3b82f6;color:#fff;padding:12px 16px;border-radius:12px;font:600 15px system-ui;text-align:center;cursor:pointer;box-shadow:0 6px 24px rgba(0,0,0,.4)";d.textContent="New version available \u2014 tap to update";d.onclick=()=>{location.replace(location.pathname+"?v="+m[1])};document.body.appendChild(d)}}).catch(()=>{})};addEventListener("load",()=>setTimeout(chk,2500));document.addEventListener("visibilitychange",()=>{if(!document.hidden)chk()})})();</script>'''.replace("@@B@@",str(int(time.time())))
rep('</head>',BOOT+SEEDJS+UPD+'</head>')
# 2 init
rep('try{db=await claude.use("db")}catch(e){}','try{db=await fbStart()}catch(e){}')
rep('},e=>console.error(e))}','},e=>fbErr(e,k))}')
# 3 downloads
n=src.count('claude.use("downloads")')
src=src.replace('claude.use("downloads")','fbDl()')
# 4 sign out button
rep('<!--AXOUT-->','<div class="axx"><button type="button" id="fbout">Sign out</button></div>')
rep('<main id="main">','<script>document.addEventListener("click",e=>{const t=e.target;if(t&&t.closest&&t.closest("#fbout")){firebase.auth().signOut().then(()=>location.reload())}});</script>\n<main id="main">')
open(os.path.join(HERE,'index.html'),'w',encoding='utf8').write(src)
print("ok",n)
