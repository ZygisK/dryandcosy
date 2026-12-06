"""Autopilot queue helper.  Usage: python3 ops/dayqueue.py [N=8] > /tmp/q.js
Slots: 09:00, 12:30, 16:00, 19:45 Dublin, starting with the next free slot.
Takes the next N approved pins, marks them posted in pins.yaml, prints ONE JS snippet
to run in an open ie.pinterest.com tab. The page posts them hours apart (tab must stay
open) and skips any title already on the account."""
import json, sys, yaml, subprocess
N=int(sys.argv[1]) if len(sys.argv)>1 else 4
pins=yaml.safe_load(open("pins.yaml"))
todo=[p for p in pins if p.get("status")=="approved" and p.get("url")][:N]
import datetime as dt
from zoneinfo import ZoneInfo
tz=ZoneInfo("Europe/Dublin"); now=dt.datetime.now(tz)
SL=[(9,0),(12,30),(16,0),(19,45)]
slots=[]; d=now.date()
while len(slots)<N:
    for h,m in SL:
        t=dt.datetime(d.year,d.month,d.day,h,m,tzinfo=tz)
        if t>now+dt.timedelta(minutes=1) and len(slots)<N: slots.append(t)
    d+=dt.timedelta(days=1)
OFFS=[max(1,int((t-now).total_seconds()//60)) for t in slots]
Q=[]
for p,off in zip(todo,OFFS):
    o=subprocess.run([sys.executable,"ops/pinjs.py",p["slug"]],capture_output=True,text=True,check=True).stdout.strip()
    Q.append({"slug":p["slug"],"at":off,"options":json.loads(o[len("const options="):-1])})
    subprocess.run([sys.executable,"ops/markposted.py",p["slug"]],check=True,capture_output=True)
left=sum(1 for p in pins if p.get("status")=="approved" and p.get("url"))-len(Q)
sys.stderr.write(f"queued {len(Q)}: {[q['slug'] for q in Q]} | pool left: {left}\n")
print("""const Q=%s;
const csrf=document.cookie.match(/csrftoken=([^;]+)/)[1];
const H={'X-CSRFToken':csrf,'X-Requested-With':'XMLHttpRequest','Content-Type':'application/x-www-form-urlencoded'};
const log=m=>{try{const l=JSON.parse(localStorage.dc_log||'[]');l.push(new Date().toISOString()+' '+m);localStorage.dc_log=JSON.stringify(l.slice(-80));}catch(e){}};
async function titles(){let all=[],bm=null;for(let k=0;k<20;k++){const o={username:'dryandcosyhome',page_size:50,field_set_key:'grid_item'};if(bm)o.bookmarks=[bm];
 const r=await fetch('/resource/UserActivityPinsResource/get/?data='+encodeURIComponent(JSON.stringify({options:o,context:{}})),{headers:{...H,'X-Pinterest-PWS-Handler':'www/[username]/_created.js'}}).then(r=>r.json());
 all.push(...(r.resource_response.data||[]).map(p=>p.title||''));bm=r.resource_response.bookmark;if(!bm||bm==='-end-')break;}return all;}
for(const q of Q){setTimeout(async()=>{try{
 if((await titles()).includes(q.options.title)){log('skip '+q.slug);return;}
 const body=new URLSearchParams({source_url:'/pin-creation-tool/',data:JSON.stringify({options:q.options,context:{}})});
 const c=await fetch('/resource/PinResource/create/',{method:'POST',headers:{...H,'X-Pinterest-PWS-Handler':'www/pin-creation-tool.js'},body}).then(r=>r.json());
 log(q.slug+' '+(c.resource_response.data?.id||JSON.stringify(c.resource_response.error)));
}catch(e){log(q.slug+' ERR '+e)}},q.at*60000);}
document.title='DC autopilot: '+Q.length+' queued';
'queued '+Q.map(q=>q.slug+' @+'+q.at+'m').join(', ')+' | last log: '+(localStorage.dc_log||'[]').slice(-400)""" % json.dumps(Q))
