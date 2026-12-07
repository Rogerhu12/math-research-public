"""Assemble the fixed-point physical load and price a signed 25-mode Newton response."""
import hashlib
import json
import shutil
import sys
from pathlib import Path

import numpy as np

notes = Path(__file__).resolve().parent
area = Path(sys.argv[1]).resolve()
stage = sys.argv[2]
prefix = "2026-12-07-e68bc6c3-R570-"
# R570 full-polar checker, Q128 endpoints rounded out to multiples of 10^-24.
polar = [[[-25515142,-24758422],[-215927,149535],[-180939,180905],[-179131,179130],[-177360,177354],[-175604,175598],[-173865,173859],[-172143,172138],[-170438,170435],[-168750,168749],[-167079,167077],[-165424,165424],[-163786,163786],[-162166,162163],[-160557,160561],[-158971,158968],[-157395,157396],[-155837,155837],[-154294,154294],[-152767,152766],[-151253,151255],[-149757,149755],[-148273,148274],[-146806,146805],[-145351,145353]],[[-62759,4890],[2410,18476],[-7951,7954],[-7873,7873],[-7795,7795],[-7718,7718],[-7642,7642],[-7566,7566],[-7491,7491],[-7417,7417],[-7344,7344],[-7271,7271],[-7199,7199],[-7128,7128],[-7057,7057],[-6987,6987],[-6918,6918],[-6850,6850],[-6782,6782],[-6715,6715],[-6648,6648],[-6582,6582],[-6517,6517],[-6453,6453],[-6389,6389]]]

def replace(s, a, b):
    if s.count(a) != 1:
        raise ValueError("unexpected specialization: " + a)
    return s.replace(a, b)

def join():
    old = json.loads((area / "specific-load-head.json").read_text())
    rows = []
    with (area / "packed-joined.bin").open("wb") as out:
        for shard in range(4):
            stem = "packed-%d" % shard
            sub = json.loads((area / (stem + ".json")).read_text())
            data = area / (stem + ".bin")
            if data.stat().st_size != len(sub)*25*10*8:
                raise ValueError("partial signed load")
            rows.extend(sub)
            with data.open("rb") as stream:
                shutil.copyfileobj(stream, out)
    a=np.array(sorted(old,key=lambda t:t[0]));b=np.array(sorted(rows,key=lambda t:t[0]))
    if len(a)!=11906 or b[0,0]!=a[0,0] or b[-1,1]!=a[-1,1] or np.any(b[1:,0]!=b[:-1,1]) or np.any(b[:,1]<=b[:,0]) or not set(a[:,0]).issubset(set(b[:,0])):
        raise ValueError("incomplete refined physical forcing partition")
    (area / "packed-joined.bin").replace(area / "specific-load.bin")
    for r in rows:
        k=int(np.searchsorted(a[:,0],r[0],side="right")-1)
        if not (a[k,0]<=r[0]<r[1]<=a[k,1] and r[2]>0 and r[3]>=0): raise ValueError("unpaired metric envelope")
        r[2:4]=[max(j,l) for j,l in zip(r[2:4],a[k,2:4])]
    (area / "specific-load-head.json").write_text(json.dumps(rows,separators=(",",":")))
    print("ORIGINAL_CLOCK_MATCHES_PACKED_FORCE",len(rows),flush=True)

def select():
    path=notes / (prefix+"selected-three-responses.py")
    s=path.read_text()
    for a,b in [("len(lo),25,8","len(lo),25,10"),("leggauss(4)","leggauss(5)"),
                ("force[child,:,6]","force[child,:,8]"),("range(5,-1,-1)","range(7,-1,-1)")]:
        s=replace(s,a,b)
    i=s.index("    for side,(key,rows) in enumerate(")
    j=s.index("    X=solve_banded",i)
    s=s[:i]+"""    for side,rs in enumerate(polar):
        load[-1 if side else 0]+=np.array([lo+hi for lo,hi in rs])*5e-25
    rhs=np.zeros((n,3),order='F')
    rhs[:,0]=-load.ravel()
    rhs[:,1:]=columns.reshape(n,2)/np.array([16,1])
"""+s[j:]
    i=s.index("    small=ga@X")
    j=s.index("if stage=='ports'",i)
    s=s[:i]+"""    small=ga@X
    target=-np.array([[float(150339791332564632726461)/2**128],
                      [float(29756493648893159442542)/2**128]])
    params=np.linalg.solve(small[:,1:],small[:,:1]-target)
    result=np.vstack((X[:,:1]-X[:,1:]@params,params)).astype('<f8')
    result.tofile(directory/'negative-newton-nodes.bin')
    print('RECENTERED_NEGATIVE_TRIAL',hashlib.sha256(result.tobytes()).hexdigest(),flush=True)

"""+s[j:]
    sys.argv=[str(path),str(area),"select"]
    exec(compile(s,str(path),"exec"),{"__file__":str(path),"__name__":"__main__","polar":polar})

def price():
    path=notes / (prefix+"selected-split-residual.py")
    s=path.read_text().replace("3.326e-15","3e-30")
    s=replace(s,"self.count.max()>512","self.count.max()>4096")
    gaugestart="    return install_split(s)"
    s=replace(s,gaugestart,'''    s=change(s,"[grid,clock[:,0],clock[:,1]]","[grid,clock[:,0],clock[:,1],fmeta[:,0],fmeta[:,1]]")
    s=change(s,"    bs0=np.array","    orderF=np.argsort(fmeta[:,0]); sortF=fmeta[orderF,0]; fid=orderF[np.searchsorted(sortF,L,side='right')-1]\\n    if np.any(L<fmeta[fid,0]) or np.any(R>fmeta[fid,1]):raise ValueError('source grid crosses a cell')\\n    bs0=np.array")
    old="if np.any(fmeta[inside,0]!=cl[:,0]) or np.any(fmeta[inside,1]!=cl[:,1]):raise ValueError('changed source clock')"
    s=change(s,old,"fi=fid[ix]; tf=b.coordinates(L[ix],R[ix],fmeta[fi,0],fmeta[fi,1],False)")
    s=change(s,"F=force[inside,:e,:]","F=force[fi,:e,:]")
    s=change(s,"b.extend(tm),F[:,:,9,None]","b.extend(tf),F[:,:,9,None]")
    s=change(s,"wi=fmeta[inside,2];u=fmeta[inside,3]","wi=fmeta[fi,2];u=fmeta[fi,3]")
    s=change(s,"abs(y[0,0,0]-y[-1,0,0])+4.419e-16",
        "abs((y[0,0,0]-y[-1,0,0])-150339791332564632726461/2**128)+2e-14*(abs(y[0,0,0])+abs(y[-1,0,0]))+1e-30")
    s=change(s,"abs(ga@y[anchor,:,0])+8.747e-17",
        "abs(ga@y[anchor,:,0]-29756493648893159442542/2**128)+2e-13*(abs(ga)@abs(y[anchor,:,0]))+2.24e-20")
    s=change(s,"    aN=.143429934*(3*j*weights)*y[-1,:,0]-bn0[:,0]", "    aN=.143429934*(3*j*weights)*y[-1,:,0]-bn0[:,0]\\n    aS[0]-=.000035918233789*y[0,0,0]; aN[0]-=.000004099098897*y[-1,0,0]")
    s=change(s,"extra+=1.000008*delta*norms(y[side,:,0]*sd)","extra+=1.000008*(delta*norms(y[side,1:,0]*sd[1:])+(8.147e-8 if side==0 else 1.235e-9)*abs(y[side,0,0]))")
    s=change(s,"[(0,.000948545),(-1,.000083153)]", "[(0,.000088312),(-1,.000016163)]")
    s=change(s,"    extra+=.000011165", "    print('ACTUAL_CAP_TRACE_NORMS',*[norms(y[i,:,0]*sd) for i in (0,-1)],eta,flush=True)\\n    extra+=.000011165")
    return install_split(s)''')
    insertion="""    original=change(original,"    data=np.fromfile(area/'negative-newton-nodes.bin',dtype='<f8')", """ + repr("""    for side,(key,rows) in enumerate((('south',srows),('north',cap['rows']))):
        for rr,(lo,hi) in zip(rows,polar[side]):
            rr[key]={'loQ128':str((lo*(1<<128))//10**24),'hiQ128':str(-((-hi*(1<<128))//10**24))}
    data=np.fromfile(area/'negative-newton-nodes.bin',dtype='<f8')""") + """)
    original=change(original,"scope['splitMeans']=True","scope['splitMeans']=False")
    start=original.index("    scope['splitMeans']=False",original.index("    result=fn("))
    end=original.index("else:raise ValueError(stage)",start)
    original=original[:start]+""" + repr("""    m0=min(result['liftEstimate'],28062.982*result['fullWeakResidualUpper'])
    norm=result['trialProductIntegrated']
    gap=(m0+28062.982*1.60315e-7*norm)/(1-28062.982*1.60315e-7)
    result.update(typeFixedError=m0*(1+1e-10),rawError=gap*(1+1e-10),rawResponse=(gap+norm)*(1+1e-10))
    print('SIGNED_PHYSICAL_25_RESPONSE',json.dumps(result,separators=(',',':')),flush=True)
""") + """+original[end:]
    original=original.replace('3.326e-15','3e-30')
"""
    key="    exec(compile(original,str(notes/base),'exec'),"
    s=replace(s,key,insertion+key)
    s=replace(s,"'SplitResidual':SplitResidual}","'SplitResidual':SplitResidual,'polar':polar}")
    sys.argv=[str(path),str(area),"validate"]
    exec(compile(s,str(path),"exec"),{"__file__":str(path),"__name__":"__main__","polar":polar})

if stage=="join": join()
elif stage=="select": select()
elif stage=="price": price()
else: raise ValueError(stage)
