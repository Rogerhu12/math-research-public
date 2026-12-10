"""Line-search the original saved physical changes and retain independently admissible common initial fields."""
from pathlib import Path
import json
import sys
import numpy as np
from r940_release_one_actual_initial_metric_on_the_repaired_whole_forward_cap_movie_with_integral_rolling_chord_guards import (
    Movie,Work,process,score,diameter,rot,spatial,price,report)
from r940_compose_the_two_attained_physical_time_segments_and_the_positive_material_disks_and_track_their_true_full_cap_extrema import unique

def field_at(M,hist,t,y,u):
    site=M.S.patch(y,u);phi=spatial(site.sites,M.S,5)[0][:,:,:hist[0][1].shape[0]]
    c=sum((a@rot(t,M.end,k).T for k,a in hist))
    return M.evaluate(t,y,u)+phi@c
def explore(M,hist,r,seed):
    val,t,y,u=seed
    for k in range(6):
        v=.52**k
        ys=np.unique(np.clip(np.r_[y+v*.011*np.arange(-1,2),np.floor(512*y)/512,np.ceil(512*y)/512],0,1-4e-7))
        us=(u+v*.064*np.arange(-1,2))%(2*np.pi)
        a,b=np.meshgrid(ys,us,indexing='ij');a=a.ravel();b=b.ravel();left=field_at(M,hist,0.,a,b)
        for tt in np.unique(np.clip(t+v*.0008*np.arange(-1,2),0,M.end)):
            X=field_at(M,hist,float(tt),a,b);_,_,f=price(np.stack((left,X)),r)
            it,ix=np.unravel_index(np.argmax(f),f.shape)
            if f[it,ix]>val:val,t,y,u=float(f[it,ix]),float(tt) if it else 0.,float(a[ix]),float(b[ix])
    return [val,t,y,u]
def components(B,hist):
    X,p,c,Ct,_,_,_=process(B,hist,False)
    return X-B.base,p-B.pole,c,Ct
def evaluate(B,d,alpha,balls):
    X,ep,c,Ct=d;Y=B.base+alpha*X;P=B.pole+alpha*ep
    rows,E,F=B.rates_with_response(Y,P,alpha*c,alpha*Ct,balls)
    peaks=[]
    for i in range(len(rows)):
        j,k=np.unravel_index(np.argmax(F[i]),F[i].shape)
        peaks.append([float(F[i,j,k]),float(B.ts[i]) if j else 0.,float(B.y[k]),float(B.u[k])])
    return rows,peaks
def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Movie(root,aux);ret=report(aux,'stable-closed-cap-common-initial-world-response.json')
    if len(ret['work'])!=16 or abs(ret['end']-M.end)>1e-14:raise ArithmeticError('wrong temporal parent')
    old=report(aux,'directed-initial-diameter-and-two-measured-focal-thresholds.json')
    D=float(np.nextafter(float(old['physical_initial_upper']),np.inf))
    arr=np.load(unique(aux,'common-world-step-16.npz'));hist=list(zip(map(int,arr['kinds']),arr['fields']))
    W=Work(M,49,71,25);W.oldD=D
    initial,_,_=W.rates_with_response(W.base,W.pole,W.zero(),np.zeros((len(W.ts),W.n,3)),True)
    orig=score(initial);scans=[];rank=[]
    for j in (4,10,16):
        dd=components(W,hist[:j])
        for a in (1/16,1/8,.25,.4,.55,.7,.85):
            rr,hot=evaluate(W,dd,a,False);g=max(v['peak'] for v in rr);fo=max(v[0] for v in hot)
            scans.append((j,a,g,fo))
            if fo>=1 or g>=orig[1]-5e-8:continue
            rr,hot=evaluate(W,dd,a,True);v,g,tip,geom=score(rr)
            if v==0:rank.append((g,j,a,hot))
    rank.sort(key=lambda q:q[0]);print('SHARP COMMON RAY SCANS',orig,scans,[(a,b,c) for a,b,c,_ in rank],flush=True)
    F=Work(M,61,83,33);F.oldD=D;basis={};meta=[];selected=None
    oldrows,_,_=F.rates_with_response(F.base,F.pole,F.zero(),np.zeros((len(F.ts),F.n,3)),True)
    finebase=score(oldrows)
    for _,j,a,workhot in rank:
        if j not in basis:basis[j]=components(F,hist[:j])
        dd=basis[j];vals,hot=evaluate(F,dd,a,True);v,g,tip,geom=score(vals)
        upper=diameter(D,a*dd[2],True);r=upper/10
        candidate=[(k,a*c) for k,c in hist[:j]]
        seeds=sorted(workhot+hot,reverse=True);distinct=[]
        for z in seeds:
            if all(abs(z[1]-s[1])>.0004 or abs(z[2]-s[2])>.012 or abs(np.angle(np.exp(1j*(z[3]-s[3]))))>.12 for s in distinct):distinct.append(z)
            if len(distinct)==5:break
        exact=[explore(M,candidate,r,x) for x in distinct];f=max([geom[0]]+[x[0] for x in exact])
        meta.append(dict(j=j,alpha=a,D=upper,peak=g,tip=tip,geometry=geom,extrema=exact))
        print('SHARP HELD SINGLE NEW INITIAL WORLD',j,a,g,geom,f,upper,flush=True)
        if v==0 and f<1 and g<finebase[1]-5e-8 and (selected is None or g<selected[0]):
            selected=(g,j,a,upper)
            np.savez_compressed(out/'selected-sharp-diameter-one-initial-and-whole-movie.npz',
                kinds=[k for k,c in candidate],fields=[c for k,c in candidate],D0_upper=upper,end=M.end)
        if selected and len(meta)>=5:break
    data=dict(end=M.end,D0_parent_upper=D,work_base=orig,held_base=finebase,scans=scans,inspected=meta,selected=selected)
    (out/'sharp-initial-diameter-shared-cap-physical-ray-results.json').write_text(json.dumps(data))
    print('INDEPENDENTLY RETAINED SHARP COMMON FIELD',selected,flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
