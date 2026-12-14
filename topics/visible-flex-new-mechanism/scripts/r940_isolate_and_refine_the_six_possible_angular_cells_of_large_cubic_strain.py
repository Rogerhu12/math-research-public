"""Recover the thresholds of every exceptional cubic cell of the
pinned 56-link proof. Its original run 49158582678 recorded zero
cells above 87 ppm outside the indicated angular groups. The two
three-angle groups span worker 3 from j=7 to j=15 and worker 0
from j=52 to j=60. Each index includes the mirrored angular panel.
"""
import json,sys,time,hashlib,importlib.util
from collections import Counter
from pathlib import Path
spec=importlib.util.spec_from_file_location('cubic_source',sys.argv[1])
c=importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
log=c.log
A,full_panel,reflected=c.A,c.full_panel,c.reflected
panels,jets,metric=c.panels,c.jets,c.metric
combine,controls,bridgegram=c.combine,c.controls,c.bridgegram
check=c.check

def process(section,angles_left,angles_right):
    cfg,ports,shorts,jobs_out,begin=c.cfg,c.ports,c.shorts,c.jobs_out,c.begin
    stats=Counter();fails=[];result=[]
    d=cfg["mesh"]
    ids=cfg["ids"][1:]+[18]
    active=list(range(cfg["first"],cfg["last"]))
    needed=set([18]+sum([cfg['pairs'][i] for i in active],[]))
    def panel(j,rev):
        transform=reflected if rev else (lambda a:a)
        poses={i:transform(full_panel(p,j)) for p,i in enumerate(ids) if i in needed}
        extra=[]
        for key in range(len(active)):
            extra.append([transform(M) for M in panels(j,key,ports,2)+panels(j,key,shorts,11)])
        return poses,extra
    for j in [7,11,15,52,56,60][section::4]:
        start= time.monotonic()
        sets=[panel(j,False),panel(cfg['quadrant']-j-1,True)]
        for k in range(len(d)-1):
            W=jets(sets[0][0][18],k,True)[1]
            rows=W[:]
            for pose,extra in sets:
                posed={i:jets(M,k,True) for i,M in pose.items()}
                for key,p in enumerate(active):
                    i,r=cfg["pairs"][p]
                    U,V,*aux=[jets(M,k)[0] for M in extra[key]]
                    X,g=posed[i];Y,h=posed[r]
                    first,mat=X,g
                    for w in range(4):
                        if w==3:last,tensor=Y,h
                        else:
                            last=combine(X,Y,U,V,aux[w],A(w+1)/4)
                            tensor=metric(last)
                        F=controls(first,last,aux[3+2*w],aux[4+2*w])
                        rows+=bridgegram(F,W,mat,tensor)
                        first,mat=last,tensor
            ok,idx=check(rows,k,j,stats,fails)
            stats["worst"+str(idx)]+=1
            result.append((j,k,cfg["ppm"][idx] if ok else 0))
            if not ok:
                stats["missing"]+=1
                if len(fails)<5:log("MISS",example=fails[-1])
            stats["cells"]+=1
        stats["angles"]+=1
        del sets
        if j%12==section:log("HARD",j=j,stats=dict(stats),panel=time.monotonic()-start,elapsed=time.monotonic()-begin)
        if len(fails)>cfg["stop_after"]:break
    Path('checked-%d.json'%section).write_text(json.dumps(result))
    jobs_out.put((section,stats,fails))

def main():
 cfg=json.loads(Path(sys.argv[2]).read_text())
 assert cfg['quadrant']==240 and cfg['first']==1 and cfg['last']==8
 cfg.update(ppm=[87,89,90,91,92,93,94,95],refine=5,depth_max=10,stop_after=800)
 Path('cubic-request.json').write_text(json.dumps(cfg))
 c.process=process
 sys.argv=[sys.argv[1],'cubic-request.json','result']
 c.main()
 data=sorted(x for i in range(4) for x in json.loads(Path('checked-%d.json'%i).read_text()))
 assert [(j,k) for j,k,cost in data]==[(j,k) for j in (7,11,15,52,56,60) for k in range(70)]
 raw=json.dumps(data,separators=(',',':')).encode()
 Path('cubic-ceilings.json').write_bytes(raw)
 log('CUBIC',counts=Counter(v for j,k,v in data),sha256=hashlib.sha256(raw).hexdigest())
 for j,k,v in data:
  if v>87 or not v:log('HIGH',j=j,k=k,level=v)
if __name__=='__main__':main()
