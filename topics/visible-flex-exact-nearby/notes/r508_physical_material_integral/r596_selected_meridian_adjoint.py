"""Signed low-test adjoints of the eight physical high meridian waves."""
import hashlib, json, sys, runpy
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from material_terminal_directed_rayleigh import wave
from material_terminal_moments import Bank, Border
from r508_material_scalar import Ball

def gauss10():
    c=[-63,0,3465,0,-30030,0,90090,0,-109395,0,46189]
    def p(x):
        s=Q(0)
        for v in reversed(c): s=s*x+v
        return s
    xs=[];ws=[]
    for seed in (.14887433898163122,.4333953941292472,.6794095682990244,.8650633666889845,.9739065285171717):
        a=b=seed
        for _ in range(4): a=np.nextafter(a,-np.inf);b=np.nextafter(b,np.inf)
        assert p(Q(float(a)))*p(Q(float(b)))<0
        x=Ball.endpoints(a,b);der=Ball(0.)
        for k in range(10,0,-1): der=der*x+k*c[k]
        w=Ball(2)/((1-x*x)*(der/256)*(der/256))
        xs.extend((-x,x));ws.extend((w,w))
    def array(z): return Ball(np.array([t.c for t in z]).reshape(-1,1,1),np.array([t.r for t in z]).reshape(-1,1,1))
    return array(xs),array(ws)

def dot(m,v):
    a,b=m.c,v.c
    c=a@b
    rad=(np.abs(a)@v.r+m.r@(np.abs(b)+v.r)+2e-12*(np.abs(a)@np.abs(b)))*(1+3e-12)+1e-200
    return Ball(c,rad)

def digest(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()

def run(root):
    tr=next(root.rglob('nodes.npy'));vl=tr.with_name('values.npy')
    assert digest(tr)=='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'
    assert digest(vl)=='7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad'
    nodes=np.load(tr);values=np.load(vl,mmap_mode='r')
    B=Bank(list((root/"bank").rglob("rows.bin")),next(root.rglob("ritz-clock.json")),next(root.rglob("directional-head.json")))
    j=np.arange(47,355);i=np.arange(47);ij=j[None,:]+i[:,None];ji=j[None,:]-i[:,None]
    energies=np.zeros((3,8));err=np.zeros(3)
    norms=Ball(np.zeros(8))
    bands=[(0,25),(25,40),(40,47)]
    src=Path(__file__).resolve().parents[1]/"2026-12-08-e68bc6c3-R596-signed-band-traces.py"
    spec=list(runpy.run_path(str(src))["trials"](root));grid=spec[0][1]
    assert np.array_equal(grid,spec[1][1])
    H=np.stack([t[2][:,:,0] for t in spec],axis=-1)
    P=np.stack([t[3][:,:,:,0] for t in spec],axis=-1)
    A=np.stack([t[4][:,:,:,0] for t in spec],axis=-1)
    def herm(k):
        h=Ball(grid[k+1])-grid[k]
        c0=Ball(H[k]);c1=h*P[k,0];c2=h*h*A[k,0]/2
        du=Ball(H[k+1])-c0-c1-c2
        dp=h*P[k,1]-c1-2*c2
        da=h*h*A[k,1]-2*c2
        return [c0,c1,c2,10*du-4*dp+da/2,-15*du+7*dp-da,6*du-3*dp+da/2],h
    pair=Ball(np.zeros((2,8)));gridcell=0;hc,dh=herm(0)
    def split_border(group,lo,hi):
        paths=[]
        for p in (root/group).rglob("*.bin"):
            if "spline-border-0-47935367082" in str(p):continue
            with p.open("rb") as f: magic=f.read(8)
            if magic==(b"KWB00001" if lo==0 else b"KWB09701"):paths.append(p)
        assert len(paths)==24
        return Border(paths,lo,hi)
    borders=[split_border("kw-low",0,97),split_border("kw-high",97,355)]
    ks=[0,0];kw=Ball(np.zeros(8));bkerr=np.zeros(2)
    q,w=gauss10()
    scalar=np.zeros((3,8));scalarError=np.zeros(3)
    parts=sorted((json.loads(p.read_text())['first'],p.parent) for p in root.rglob('summary.json') if p.with_name('interiors.npy').exists())
    end=0;cell=0;cidx=0;eta=Ball(np.zeros(8))
    for start,d in parts:
        src=d/'interiors.npy';s=json.loads((d/'summary.json').read_text())
        assert start==end and digest(src)==s['interiorSha256']
        end=s['end'];inner=np.load(src,mmap_mode='r')
        for k in range(start,end):
            cf=np.concatenate((values[k:k+2,47:],inner[k-start,:,47:]),axis=0)
            l,r=nodes[k:k+2]
            for ix,bor in enumerate(borders):
                left=l
                while left<r:
                    a,b,eps,*_=bor.rows[ks[ix]];right=min(r,b);assert a<=left<right
                    seg=Ball(right)-left
                    def local(a,b): return ((Ball(left)-a)+(Ball(right)-b)+seg*q)/(Ball(b)-a)
                    slab=cf[:,:50] if ix==0 else cf[:,50:]
                    v0=wave(Ball(slab),Ball(slab),local(l,r),Ball(r)-l)[0]
                    cc=bor.data(ks[ix]);u=local(a,b);u=Ball(u.c[:,:,0],u.r[:,:,0])
                    offs=47 if ix==0 else 0
                    h=Ball(cc[3,offs:])
                    for power in (2,1,0): h=h*u+cc[power,offs:]
                    term=dot(Ball(h.c[:,None,:],h.r[:,None,:]),v0)
                    kw=kw+(term*w).sum(axis=0).at(0)*seg/2
                    bkerr[ix]+=(right-left)*eps**2/(1+9*max(47,bor.first)**2)*(1+2e-12)
                    left=right
                    if right==b:ks[ix]+=1
            left=l
            while left<r:
                row=B.rows[cell][0];a,b=row[:2];ccrow=B.clock[cidx];right=min(b,r,grid[gridcell+1],ccrow[1]);assert a<=left<right
                s2=Ball(right)-left
                def t(a,b): return ((Ball(left)-a)+(Ball(right)-b)+s2*q)/(Ball(b)-a)
                v,dt,th=wave(Ball(cf),-Ball(cf)*j[:,None]*3,t(l,r),Ball(r)-l)
                sqnorm=v*v+dt*dt+th*th
                sc=sqnorm.sum(axis=1)
                norms=norms+(sc*Ball(w.c[:,:,0],w.r[:,:,0])).sum(axis=0)*s2/4
                raw=B.data(cell);tc=t(a,b)
                u=Ball(tc.c[:,:,0],tc.r[:,:,0]);AB=[]
                for z in range(4):
                    h=Ball(raw[3,z])
                    for power in (2,1,0): h=h*u+raw[power,z]
                    x=Ball(h.c[:,ij],h.r[:,ij]);y=Ball(h.c[:,ji],h.r[:,ji])
                    AB.append(((x+y)*.5,(x-y)*.5))
                comb=[]
                for z in range(4,7):
                    h=Ball(raw[3,z,j])
                    for power in (2,1,0): h=h*u+raw[power,z,j]
                    mat=Ball(h.c[:,None,:],h.r[:,None,:])
                    cc=dot(mat,dt if z==4 else v)
                    comb.append(cc)
                    scalar[z-4]+=((cc*cc*w).sum(axis=0)*s2/2).mag().reshape(8)*(1+2e-12)+1e-210
                    scalarError[z-4]=max(scalarError[z-4],row[2+z])
                u=t(ccrow[0],ccrow[1])
                c=Ball(ccrow[3],ccrow[6])+(Ball(ccrow[4])+u*ccrow[5])*u
                g=Ball(ccrow[7],ccrow[10])+(Ball(ccrow[8])+u*ccrow[9])*u
                eta=eta+((c*(comb[0]+comb[2])+g*comb[1])*w).sum(axis=0).at(0)*s2/32
                fr=dot(AB[0][0],dt)+dot(AB[1][0],th)
                fv=dot(AB[3][0],v)-(dot(AB[1][1],dt)-dot(AB[2][1],th))*(3*i[:,None])
                xx=(t(grid[gridcell],grid[gridcell+1])+1)/2
                z=hc[5];p=hc[5]*5
                for ix in (4,3,2,1): z=z*xx+hc[ix];p=p*xx+ix*hc[ix]
                z=z*xx+hc[0];p=p/dh
                def transpose(a):
                    return Ball(a.c.transpose(0,2,1),a.r.transpose(0,2,1))
                term=dot(transpose(p),fr)+dot(transpose(z),fv)
                pair=pair-(term*w).sum(axis=0)*s2/2
                en=(fr*fr+(fv*fv)/(1+9*i[:,None]**2))*np.where(i[:,None]==0,1,2)
                for z,(lo,hi) in enumerate(bands):
                    u=Ball(en.c[:,lo:hi,:],en.r[:,lo:hi,:])
                    energies[z]+=((Ball(u.c.sum(axis=1,keepdims=True), (u.r+2e-14*np.abs(u.c)).sum(axis=1,keepdims=True)*(1+2e-14)+1e-220)*w).sum(axis=0)*s2/2).mag().reshape(8)*(1+2e-12)+1e-210
                    e0,e1,e2,e3=row[2:6]
                    err[z]=max(err[z],np.hypot(e0+e1,e1+e2+e3/np.hypot(1,3*lo))*(1+3e-12))
                left=right
                if right==b:cell+=1
                if right==ccrow[1]:cidx+=1
                if right==grid[gridcell+1]:
                    gridcell+=1
                    if gridcell<len(grid)-1:hc,dh=herm(gridcell)
        print('R596_SELECTED_ADJOINT_PROGRESS',end,flush=True)
    assert end==4119 and cell==len(B.rows) and gridcell==len(grid)-1
    assert cidx==len(B.clock) and all(k==len(b.rows) for k,b in zip(ks,borders))
    hi=np.sqrt(norms.mag())*(1+2e-12)+1e-155
    lo=np.sqrt(np.maximum(norms.c-norms.r,0))*(1-2e-12)
    print("R596_SELECTED_ADJOINT",json.dumps({"normHigh":hi.tolist(),"normLow":lo.tolist(),"cubicRemainder":err.tolist(),"kwCenter":kw.c.tolist(),"kwError":(kw.r+np.sqrt(bkerr.sum())*(1+1e-9)*hi+1e-180).tolist(),"etaCenter":eta.c.tolist(),"etaRadii":eta.r.tolist(),"trialCenters":pair.c.tolist(),"trialRadii":pair.r.tolist(),"scalarL2":(np.sqrt(scalar)*(1+3e-10)+1e-155).tolist(),"scalarError":scalarError.tolist(),"upper":((np.sqrt(energies)+hi*err[:,None])*(1+3e-10)+1e-155).tolist()}),flush=True)
if __name__=='__main__':
    run(Path(sys.argv[1]))
