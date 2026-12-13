"""Usage: python3 ops/postnow.py 3 > now.js ; run now.js in an ie.pinterest.com tab.
It skips titles already on the account, posts the rest 12s apart, returns 'slug=pinid' lines.
Then: python3 ops/markposted.py <slug> for each slug that got an id or 'skip'."""
import json,sys,yaml,subprocess
N=int(sys.argv[1]) if len(sys.argv)>1 else 3
todo=[p for p in yaml.safe_load(open("pins.yaml")) if p.get("status")=="approved" and p.get("url")][:N]
L=[]
for p in todo:
    o=subprocess.run([sys.executable,"ops/pinjs.py",p["slug"]],capture_output=True,text=True,check=True).stdout.strip()
    L.append({"slug":p["slug"],"o":json.loads(o[len("const options="):-1])})
print("""const L=%s;
const csrf=document.cookie.match(/csrftoken=([^;]+)/)[1];
const H={'X-CSRFToken':csrf,'X-Requested-With':'XMLHttpRequest','Content-Type':'application/x-www-form-urlencoded'};
const q=encodeURIComponent(JSON.stringify({options:{username:'dryandcosyhome',page_size:50,field_set_key:'grid_item'},context:{}}));
const have=(await fetch('/resource/UserActivityPinsResource/get/?data='+q,{headers:{...H,'X-Pinterest-PWS-Handler':'www/[username]/_created.js'}}).then(r=>r.json())).resource_response.data.map(p=>p.title||'');
const out=[];
for(const x of L){ if(have.includes(x.o.title)){out.push(x.slug+'=skip');continue;}
 const body=new URLSearchParams({source_url:'/pin-creation-tool/',data:JSON.stringify({options:x.o,context:{}})});
 const c=await fetch('/resource/PinResource/create/',{method:'POST',headers:{...H,'X-Pinterest-PWS-Handler':'www/pin-creation-tool.js'},body}).then(r=>r.json());
 out.push(x.slug+'='+(c.resource_response.data?.id||'ERR '+JSON.stringify(c.resource_response.error).slice(0,120)));
 await new Promise(s=>setTimeout(s,12000));}
out.join('\\n')""" % json.dumps(L))
sys.stderr.write("posting: %s\n" % [x["slug"] for x in L])
