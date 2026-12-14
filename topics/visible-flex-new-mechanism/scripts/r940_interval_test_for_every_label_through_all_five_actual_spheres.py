"""Exact-ball proof for the complete affine intervals. Run from the directory
with the pinned files static_gram.py, static_tube.py and binary velocity.npy.
All correction coefficients denote exact binary64 entries, not estimates of a root.
"""
import static_gram as g
import static_tube as tube
from static_gram import (A,Matrix,Poly,pi,one,zero,unit,ctx,exact,bycontrol,
    angles,bernstein,full_panel,operators,basis3,local_coefficients,reflected,
    native_data,uniform,make_field,dots,zipsub,zipadd,comb,log)
from collections import Counter
from pathlib import Path
import sys,os,hashlib,json,time,subprocess,ctypes
import numpy as np
import multiprocessing as mp
ctx.prec=184
pin='43e70a86ca40c33b76615c3705e9d20a7c5e659152b88ee006ed6c63f747c718'
def velocities(cfg,scale):
    points=sorted(set(cfg['fine'][::3])|set(cfg['knots'])|set(cfg['corrections'][0]['add'])|{cfg['fine'][-1]})
    assert len(points)==142
    path=Path('velocity.npy')
    assert hashlib.sha256(path.read_bytes()).hexdigest()==pin
    V=np.load(path,allow_pickle=False)
    m=56
    mats=operators(points,m,False)
    assert V.shape==(3,mats[0].shape[1]) and cfg['resolution']%m==0
    def weights(points):
        x=[A(str(v)) for v in points]
        t=[-v for v in x[3:0:-1]]+x+[2-v for v in x[-2:-5:-1]]
        grid=cfg['mesh']
        U=[A(2*i+1)/12 for i in range(6)]
        L=Matrix([[comb(5,j)*v**j*(1-v)**(5-j) for j in range(6)] for v in U]).inv()
        out=[]
        for i in range(len(grid)-1):
            z=cfg['fine'][i]
            k=points.index(z) if z in points else max(c for c,e in enumerate(points) if e<z)
            assert points[k]<=z and points[k+1]>=cfg['fine'][i+1]
            S=[]
            for v in U:
                w=basis3(grid[i]+(grid[i+1]-grid[i])*v,t,k)
                S.append([w.get(j,zero) for j in range(len(t)-4)])
            out.extend((L*Matrix(S)).tolist())
        return Matrix(out)

    R=weights(points)
    panels=[]
    for v in V:
        coords=[]
        for B in mats:
            assert np.max(np.diff(B.indptr))<=1 and np.all(abs(B.data)==1.)
            M=(B@v).reshape(len(points)+2,m+3)
            coords.append((R*Matrix([[exact(z)/scale for z in row] for row in M])).tolist())
        flat=[coords[a][i*6+r] for i in range(len(cfg['mesh'])-1) for a in range(3) for r in range(6)]
        panels.append([Matrix([row[q:q+4] for row in flat]) for q in range(m)])
    return panels

def direction(p,j,left):
    nt=cfg['quadrant']
    v=Poly([A(2*j+1)/(2*nt),one/(2*nt)])
    m=56
    q=left*m//cfg['resolution']
    t=[A(k)/m for k in range(-3,m+4)]
    W=basis3(v,t,q)
    H=Matrix([[W[q+r][k] for k in range(4)] for r in range(4)])
    return (motion[p][q]*H).tolist()

# Same interval comparisons, now one central reference and 18 controls.
csrc=g.csrc.replace('[5]','[19]').replace('i<5;i++','i<19;i++')
csrc=csrc.replace('*.2;','/19.;').replace('165','627').replace('n<38','n<72')
assert csrc.count('i<19;i++')==4 and '[5]' not in csrc
def gram_kernel():
    Path("metric.cpp").write_text(csrc)
    subprocess.run(["g++","-O3","-std=c++17","-shared","-fPIC","-fno-fast-math","-ffp-contract=off","metric.cpp","-o","metric.so"],check=True)
    f=ctypes.CDLL("./metric.so").enclose
    ptr=ctypes.c_void_p
    f.argtypes=[ptr,ptr,ctypes.c_int,ptr]
    f.restype=ctypes.c_int
    return f


def cross_gram(F,E):
    x,y=F[3:6],F[6:9]
    u,v=E[3:6],E[6:9]
    return [[z*2 for z in dots(x,u)],zipadd(dots(x,v),dots(u,y)),[z*2 for z in dots(y,v)]]

def pack(W,Z,k):
    last=(k+2==len(cfg['mesh']))
    X,G=make_field(W,k,cfg,last)
    V,H=make_field(Z,k,cfg,last)
    return X,V,G,cross_gram(X,V),H

def controls(objects,power):
    ref=objects[2][2]
    out=[uniform(v) for v in ref]
    h=one/(2**power)
    for X,V,G,L,H in objects:
        poly=[zipsub(u,v) for u,v in zip(G,ref)]
        for t,b in [(1,1),(-1,1),(0,-1)]:
            for a,u,w in zip(poly,L,H):
                out.append(uniform([x+y*(h*t)+z*(h*h*b) for x,y,z in zip(a,u,w,strict=True)]))
    flat=[p for row in out for p in row]
    assert len(flat)==627
    return flat

def metric_test(data,left,right,stats,power):
    flat=controls(data,power)
    def solve(l,r,lev):
        iv=l.union(r)
        raw=native_data(p(iv) for p in flat)
        ct=np.zeros(2,dtype=np.int64)
        if not check_metric(raw.ctypes.data,eps.ctypes.data,min(15,6+lev),ct.ctypes.data):
            stats['metric_ok']+=int(ct[0])
            stats['radial_g']=max(stats['radial_g'],int(ct[1]))
            stats['angle_g']=max(stats['angle_g'],lev)
            return True
        if lev>=9:return False
        t=(l+r)/2
        return solve(l,t,lev+1) and solve(t,r,lev+1)
    return solve(left,right,0)

def tube_test(obj,k,left,right,stats,power):
    a=1-cfg['mesh'][k];b=1-cfg['mesh'][k+1]
    assert a>b
    last=(k+2==len(cfg['mesh']))
    X,V,G,L,H=obj
    h=unit/(2**power)
    # Make every radial Bernstein coefficient cover the full time range.
    # The time-radius is introduced only after polar division.
    rows=[[x+v*h for x,v in zip(s,z,strict=True)] for s,z in zip(X,V,strict=True)]
    rows+=[[Poly([zero])]]*(22-len(rows))
    rows+=[[x+y*h+z*(h*h) for x,y,z in zip(s,t,w,strict=True)] for s,t,w in zip(G,L,H)]
    rows.append([Poly([zero])])
    sizes=np.asarray([len(v) for v in rows],dtype=np.int32)
    assert len(sizes)==26 and min(sizes)>0 and max(sizes)<=11
    # Diameter belongs to the unmodified center of the first segment,
    # already certified. Its bound need not hold on the entire segment.
    aux=native_data([a,b,one,cfg["R1"]])
    flat=[v for t in rows for v in t]
    def solve(l,r,lev):
        iv=l.union(r)
        data=native_data(q(iv) for q in flat)
        ct=np.zeros(2,dtype=np.int64)
        why=check_tube(sizes.ctypes.data,int(last),data.ctypes.data,aux.ctypes.data,min(16,6+lev),ct.ctypes.data)
        if not why:
            stats['tube_ok']+=int(ct[0])
            stats['radial_t']=max(stats['radial_t'],int(ct[1]))
            stats['angle_t']=max(stats['angle_t'],lev)
            return True
        if lev>=8:
            stats['flag'+str(why)]+=1
            return False
        t=(l+r)/2
        return solve(l,t,lev+1) and solve(t,r,lev+1)
    return solve(left,right,0)

def scan(worker):
    N=cfg['resolution'];nt=cfg['quadrant']
    stats=Counter();failed=[]
    modules=[nt,56]+[m for m,_ in layers]
    assert not nt%2 and all(N%m==0 for m in modules)
    cuts=sorted(set(i*N//m for m in modules for i in range(m+1) if i*2<=m))
    start=(len(cuts)-1)*part//3
    stop=(len(cuts)-1)*(part+1)//3
    log("COVER",worker=worker,lo=start,hi=stop,total=len(cuts)-1,first=cuts[start],last=cuts[stop])
    for l in range(start+worker,stop,4):
        a,b=cuts[l:l+2];j=a*nt//N
        assert all((a*m//N)==((b-1)*m//N) for m in modules)
        t0=2*A(a)*nt/N-(2*j+1)
        t1=2*A(b)*nt/N-(2*j+1)
        left=[(full_panel(i,j,a),direction(i,j,a)) for i in range(3)]
        right=[(reflected(full_panel(i,nt-1-j,N-b)),reflected(direction(i,nt-1-j,N-b))) for i in range(3)]
        panels=left+right
        for k in range(len(cfg['mesh'])-1):
            data=[pack(X,Y,k) for X,Y in panels]
            for p in range(1,6):
                if metric_test(data,t0,t1,stats,p):break
            else:
                failed.append([a,b,k,'metric'])
            stats['g_pow'+str(p)]+=1
            for i,obj in enumerate(data):
                for p in range(1,6):
                    if tube_test(obj,k,t0,t1,stats,p):break
                else:failed.append([a,b,k,'tube',i])
                stats['t_pow'+str(p)]+=1
            stats['panels']+=1
        stats['cells']+=1
        if (l-start)%32==worker:
            log("TRACE",worker=worker,cell=l,stats=stats,unresolved=len(failed),seconds=time.monotonic()-begin)
        if len(failed)>5:break
    jobs_out.put((worker,dict(stats),failed,len(cuts)-1))

def watched(worker):
    try:scan(worker)
    except BaseException:
        import traceback
        traceback.print_exc()
        jobs_out.put((worker,None,[],0))
        raise

def run(parameters):
    global jobs_out,check_metric,check_tube,eps,cfg,begin,layers,motion,part
    part=int(os.environ['SLICE'])
    assert 0<=part<3
    assert ctx.prec==184
    targets={}
    cfg=parameters
    assert A(str(cfg["R"]))>A(29865399)/100000000
    p=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    raw=np.load(p,allow_pickle=False)
    V,waist_k,K,n=bycontrol(cfg,raw)
    g.waist_k=waist_k
    L=cfg["L"]=A(str(cfg["length"]));C=cfg["C"]=A(str(cfg["perimeter_scale"]))
    cfg["fine"]=sorted(set(cfg["knots"]+sum([s["add"] for s in cfg["corrections"]],[])))
    cfg["mesh"]=[A(str(z)) for z in cfg["fine"]]
    cfg["k0"]=one
    scale=exact(raw["x"][0]).exp()
    cfg["R1"]=A(str(cfg["R"]))/scale
    cfg["eps"]=A(str(cfg["limit"]))
    cfg["radius"]=A(str(cfg["outer"]))/scale
    cfg["top"]=max(2*cfg["modes"]+1,4*cfg["seam_order"],2*n)
    assert cfg["R1"]*5>cfg["radius"] and cfg["odd_terms"]==0
    assert all(row[n]>cfg["R1"] for row in V)
    begin=time.monotonic()
    coeff=[bernstein(cfg,v[n:],K) for v in V]
    nt=cfg["quadrant"];D=cfg["order"]
    cfg["h"]=pi/(4*nt)
    models=[angles(zero,v[:n],cfg["top"],2*nt,D,C) for v in V]
    dx=models[0][0][0]
    dy=angles(pi/2,V[0][:n],cfg["top"],2*nt,D,C)[0][1]
    allfields=local_coefficients(cfg,scale,targets)
    g.cfg=cfg
    g.coeff=coeff
    g.models=models
    g.layers=layers=allfields
    motion=velocities(cfg,scale)
    eps=native_data([one/1000000])
    check_metric=gram_kernel()
    check_tube=tube.kernel()
    zs=[]
    for i in range(3):
        def mark(s):
            m=56;q=s*(m-1)
            weights=basis3(A(s),[A(k)/m for k in range(-3,m+4)],q)
            return scale*sum(weights[q+k]*motion[i][q][6*s,k] for k in range(4))
        delta=mark(0)-mark(1)
        assert delta>0
        zs.append(str(delta))
    log("INPUT",Nr=len(cfg["mesh"])-1,delta=zs,R=str(cfg['R1']*scale),seconds=time.monotonic()-begin)
    jobs_out=mp.get_context("fork").Queue()
    children=[]
    for k in range(4):
        z=mp.get_context("fork").Process(target=watched,args=(k,))
        z.start();children.append(z)
    stats=Counter();missing=[];seen=set()
    for _ in children:
        worker,c,d,num=jobs_out.get(timeout=18600)
        if c is None:
            for h in children:h.terminate()
            raise ValueError("subdomain")
        assert worker not in seen
        seen.add(worker)
        for key in ["radial_t","angle_t","radial_g","angle_g"]:stats[key]=max(stats[key],c.pop(key,0))
        stats.update(c);missing.extend(d)
    for h in children:
        h.join();assert h.exitcode==0
    assert len(seen)==4
    data=dict(slice=part,sha=pin,stats=dict(stats),delta=zs,missing=sorted(missing))
    path=Path('certificate.json')
    path.write_text(json.dumps(data,sort_keys=True))
    log("REPORT",cells=num,stats=stats,miss=len(missing),examples=sorted(missing)[:8],
        sha=hashlib.sha256(path.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
    assert not missing
    assert stats['cells']==(num*(part+1))//3-(num*part)//3
    assert stats['panels']==stats['cells']*(len(cfg['mesh'])-1)
if __name__=="__main__":
    run(json.loads(Path(sys.argv[1]).read_text()))
