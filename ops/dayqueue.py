"""Daily autopilot helper.
Usage: python3 ops/dayqueue.py <created_titles.json> [N=4]
1) marks as posted every approved pin whose title is already on the Pinterest Created list
2) prints ONE JS snippet that queues the next N approved, unposted pins in the open
   ie.pinterest.com tab, posting them hours apart (tab must stay open).
"""
import json, sys, yaml, subprocess
titles=set(json.load(open(sys.argv[1])))
N=int(sys.argv[2]) if len(sys.argv)>2 else 4
pins=yaml.safe_load(open("pins.yaml"))
done=[p["slug"] for p in pins if p.get("status")=="approved" and p["title"][:100] in titles]
for s in done:
    subprocess.run([sys.executable,"ops/markposted.py",s],check=True,capture_output=True)
pins=yaml.safe_load(open("pins.yaml"))
todo=[p for p in pins if p.get("status")=="approved" and p.get("url") and p["title"][:100] not in titles][:N]
OFFS=[2,180,420,660,840][:N]  # minutes after queueing
Q=[]
for p,off in zip(todo,OFFS):
    o=subprocess.run([sys.executable,"ops/pinjs.py",p["slug"]],capture_output=True,text=True,check=True).stdout.strip()
    Q.append({"slug":p["slug"],"at":off,"options":json.loads(o[len("const options="):-1])})
left=sum(1 for p in pins if p.get("status")=="approved" and p.get("url") and p["title"][:100] not in titles)-len(Q)
sys.stderr.write(f"reconciled {len(done)} posted: {done}\nqueued {len(Q)}: {[q['slug'] for q in Q]}\npool left after today: {left}\n")
print("""const Q=%s;
const csrf=document.cookie.match(/csrftoken=([^;]+)/)[1];
const H={'X-CSRFToken':csrf,'X-Requested-With':'XMLHttpRequest','Content-Type':'application/x-www-form-urlencoded'};
const log=m=>{try{const l=JSON.parse(localStorage.dc_log||'[]');l.push(new Date().toISOString()+' '+m);localStorage.dc_log=JSON.stringify(l.slice(-60));}catch(e){}};
for(const q of Q){setTimeout(async()=>{try{
 const lq=encodeURIComponent(JSON.stringify({options:{username:'dryandcosyhome',page_size:10,field_set_key:'grid_item'},context:{}}));
 const lr=await fetch('/resource/UserActivityPinsResource/get/?data='+lq,{headers:{...H,'X-Pinterest-PWS-Handler':'www/[username]/_created.js'}}).then(r=>r.json());
 if((lr.resource_response.data||[]).some(p=>(p.title||'')===q.options.title)){log('skip '+q.slug);return;}
 const body=new URLSearchParams({source_url:'/pin-creation-tool/',data:JSON.stringify({options:q.options,context:{}})});
 const c=await fetch('/resource/PinResource/create/',{method:'POST',headers:{...H,'X-Pinterest-PWS-Handler':'www/pin-creation-tool.js'},body}).then(r=>r.json());
 log(q.slug+' '+(c.resource_response.data?.id||JSON.stringify(c.resource_response.error)));
}catch(e){log(q.slug+' ERR '+e)}},q.at*60000);}
document.title='DC autopilot: '+Q.length+' queued';
'queued '+Q.map(q=>q.slug+'@+'+q.at+'m').join(', ')""" % json.dumps(Q))
