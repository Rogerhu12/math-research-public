"""Measure canonical flat-area affinity and change the physical 180-coordinate torus on its actual time intervals."""
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
import joint_symplectic_world_on_the_180_coordinate_torus as sw
import unmarked_flat_area_affinity as affinity

prior=sw.prior;fit=sw.fit;mix=sw.mix;cone=prior.cone
OUT='unmarked_flat_area_affinity_and_adjoint_world_displacements_of_the_actual_second_torus.json'
PAR='true_dyadic_cartesian_displacements_priced_against_the_single_unmarked_affinity.npz'
DEN=sw.CD
DIMS=6*len(prior.WAVES)


def fake(ref,q,shape):
    T=np.zeros((len(q),2,3));T[:,:,:2]=np.linalg.cholesky(ref.at(q))
    return T.reshape(*shape,2,3)


def main():
    ctx.prec=170;W=sw.World(sw.read());K,ts,g,layers,ref,ep,qheld,held,geo,spots=W.raw
    out=Path('world');out.mkdir(exist_ok=True)
    import json
    pp=Path("previous");reg=json.loads((pp/sw.OUT).read_text())
    with np.load(pp/sw.PAR) as z:
        if not reg["finished"] or reg["selected"]!=-1 or int(z["selected"])!=-1 or int(z["source"])!=sw.ID:
            raise ArithmeticError("unexpected accepted symplectic successor")
        nz=np.count_nonzero(z["controls"],axis=1).tolist()
    print("actual returned positive chart control counts and local nonlinear trials",nz,[(v[0],len(v[-1])) for v in reg["working"]],flush=True)
    shape=(29,33);q=fit.points(shape);refT=fake(ref,q,shape);target=affinity.values(refT)[0]
    hb=sw.saved.Periods(refT).H;Bstar=target[0]['affinity']
    dates=np.unique(np.r_[ts[::9],ts[[0,1,2,3,4,164,315,327,332]],np.linspace(0,1,18)])
    vals=[];scan=[]
    for t in dates:
        T=W.jets(t,q,1).reshape(*shape,2,3)
        v,_=affinity.values(T);bs=[r['affinity'] for r in v];vals.append(bs[0]);scan.append([float(t),bs])
    vals=np.array(vals);key=np.unique(np.r_[0,len(dates)-1,vals.argmin(),vals.argmax(),np.argsort(abs(vals-Bstar))[-3:]])
    dense=[]
    for shape2 in ((43,47),(61,67),(83,89)):
        q2=fit.points(shape2);vt=affinity.values(fake(ref,q2,shape2))[0]
        for i in key:
            t=dates[i];v,_=affinity.values(W.jets(t,q2).reshape(*shape2,2,3))
            dense.append([list(shape2),float(t),[r['affinity'] for r in v],[r['affinity'] for r in vt]])
    qt=fit.unique_rows(np.vstack((qheld[::8],fit.points((29,33),.247),spots[:,1:3])))
    qg=fit.unique_rows(np.vstack((g['BG'].x[::3],fit.points((31,35),.61),spots[:,1:3])))
    L=np.linalg.inv(np.linalg.cholesky(ref.at(qt)))
    E=prior.components(prior.basis(q)[:,1:3]).reshape(DIMS,*shape,2,3)
    ET=prior.components(L@prior.basis(qt)[:,1:3]);EG=prior.components(prior.basis(qg))
    ctime=[0.,1.,*dates[key],*ts[[1,4,164,315,327]]]
    # Each true interval gets one candidate time, chosen from the actual invariant span.
    for a,b in zip(np.linspace(0,1,9)[:-1],np.linspace(0,1,9)[1:]):
        v=np.flatnonzero((dates>=a)&(dates<=b))
        if len(v):ctime.append(dates[v[np.argmax(abs(vals[v]-Bstar))]])
    clock=np.unique(ctime);bank=np.zeros((2,len(clock),2*len(prior.WAVES),3),np.int64)
    r0=float(arb(ep['initial_physical_diameter']).upper())/10
    wm=W.rec['strong_end_bounds'][W.rec['selected']];Dl=mix.diam_lower(ep)
    cap=.18*min(float(arb(wm['image']).lower()),float((min(map(arb,wm['signed']))-arb(3)/10)*Dl))
    costw=np.repeat(1/(4*np.pi**2*np.tile((prior.WAVES**2).sum(1),2)),3)
    S=dict(finished=False,selected=-1,source=sw.ID,held=ref.sha,rough=[list(shape),scan],dense=dense,
        target_affinities=[v['affinity'] for v in target],millionth_transfer=affinity.error_limit(1.e-6),physical_responses=[])
    gains=[0.,1.,.5,.25,.125]
    def write():
        fit.report(out,OUT,S)
        np.savez_compressed(out/PAR,fields=bank,denominator=DEN,knots=clock,gains=gains,selected=S['selected'],source=sw.ID)
    write()
    for it,t in enumerate(clock):
        T=W.jets(t,q).reshape(*shape,2,3);p=sw.saved.Periods(T);value,grad=affinity.differential(T,E,p)
        z=value[0]['affinity']-Bstar;G=W.jets(t,qg,2);U=L@W.jets(t,qt)
        test=np.cos(np.arange(DIMS)*.71)/(DIMS**.5);h=2**-15
        delta=np.einsum('d,dmnij->mnij',test,E)
        fd=(affinity.values(T+h*delta,classes=((1,0),))[0][0]['affinity']-
            affinity.values(T-h*delta,classes=((1,0),))[0][0]['affinity'])/(2*h)
        err=float(abs(fd-grad@test))
        if err>4.e-6*(1+abs(fd)):raise ArithmeticError(('flat-area world adjoint',t,fd,grad@test,err))
        A=[];b=[]
        def add(x,val,j=None):
            line=np.zeros(2*DIMS+3);line[:DIMS]=x
            if j is not None:line[2*DIMS+j]=-1.
            A.append(line);b.append(float(-val))
        for x,v,k in cone.spectral_cuts(U,ET,np.zeros(DIMS)):add(x,v,0)
        for x,v,k in cone.geometric_cuts(G,EG,np.zeros(DIMS),r0,g['fun']):add(x,v)
        rows=cone.MarkedEnergyBound(T.reshape(-1,2,3),E.reshape(DIMS,-1,2,3),shape,hb).rows(np.zeros(DIMS))
        for x,v,k in rows:add(x,v,k)
        for sg in (-1,1):add(sg*grad,sg*z,2)
        for i in range(DIMS):
            for sg in (-1,1):
                row=np.zeros(2*DIMS+3);row[i]=sg;row[DIMS+i]=-1;A.append(row);b.append(0.)
        if t==0 or t==1:
            row=np.zeros(2*DIMS+3);row[DIMS:2*DIMS]=costw;A.append(row);b.append(cap)
        actual0=max(sw.saved.spectral(U,np.eye(2))[0]);hd0=float(fit.distances(p.H[None],hb)[0])
        saved=[]
        for case,wgt in enumerate((.6,3.)):
            obj=np.r_[np.zeros(DIMS),np.full(DIMS,5.e-5),1.,.14,wgt]
            sol=linprog(obj,A_ub=A,b_ub=b,bounds=[(-.075,.075)]*DIMS+[(0.,.075)]*DIMS+[(0.,3.)]*3,method='highs')
            if not sol.success:continue
            best=actual0+.14*hd0+wgt*abs(z)
            for gain in (1.,.5,.25,.125):
                ticks=np.rint(gain*DEN*sol.x[:DIMS]).astype(np.int64);d=ticks/DEN
                tn=cone.trial(T,E,d);pp=sw.saved.Periods(tn)
                bv=affinity.values(tn,pp,classes=((1,0),))[0][0]['affinity'];hh=float(fit.distances(pp.H[None],hb)[0])
                ee=max(sw.saved.spectral(cone.trial(U,ET,d),np.eye(2))[0])
                rr=r0+(2*float(sw.amplitude(ticks.reshape(-1,3)))/10 if t==0 else 0)
                gg=sw.saved.shape_rows(cone.trial(G,EG,d),rr,g['fun'])
                score=ee+.14*hh+wgt*abs(bv-Bstar)
                if score<best-1.e-9 and max(gg)<1:
                    bank[case,it]=ticks.reshape(-1,3);best=score;saved.append([case,gain,ee,hh,bv,gg.tolist()])
        S['physical_responses'].append([float(t),value[0]['affinity'],float(np.linalg.norm(grad)),err,saved]);write()
    choices=[(0,0.)]+[(i,v) for i in (0,1) for v in gains[1:]]
    def end(k,a):
        ratio=arb(int(8*a))/8;da=sw.amplitude(bank[k,0])*ratio;db=sw.amplitude(bank[k,-1])*ratio
        mm=[((v*Dl-da-db)/(Dl+2*da)).lower() for v in map(arb,wm['signed'])]
        dist=(arb(wm['image'])-da-db).lower()
        return dict(signed=list(map(str,mm)),image=str(dist),D=str((arb(ep['initial_physical_diameter'])+2*da).upper()),valid=bool(min(mm)>arb(3)/10 and dist>0))
    ends=[end(*a) for a in choices]
    qf=fit.unique_rows(np.vstack((qt,qheld[::3],fit.points((39,45),.873))))
    qs=fit.unique_rows(np.vstack((qg,g['BG'].x,fit.points((41,45),.393))))
    LS=np.linalg.inv(np.linalg.cholesky(ref.at(qf)));hf=(39,43);qq=fit.points(hf);fr=fake(ref,qq,hf)
    fp=sw.saved.Periods(fr);hh=fp.H;bb=affinity.values(fr,fp,classes=((1,0),))[0][0]['affinity']
    E0=prior.basis(qf)[:,1:3];EG0=prior.basis(qs);EH0=prior.basis(qq)[:,1:3]
    tg=np.unique(np.r_[clock,geo[::3],(clock[:-1]+clock[1:])/2])
    th=np.unique(np.r_[clock,ts[::7],dates]);df=np.unique(np.r_[dates,tg,th,held[::4]])
    scores=np.zeros((len(choices),7));br=np.zeros((len(choices),2));br[:,0]=1.
    gs=set(tg);hs=set(th)
    for j,t in enumerate(df):
        U=W.jets(t,qf);V=[mix.interpolate(clock,b,t)/DEN for b in bank]
        if t in gs:G=W.jets(t,qs,2)
        if t in hs:H=W.jets(t,qq)
        for k,(m,a) in enumerate(choices):
            c=a*V[m];iv=sw.saved.spectral(U+E0@c,LS)[0];scores[k,:2]=np.maximum(scores[k,:2],iv)
            if t in gs:
                rg=np.nextafter(float((arb(ends[k]['D'])/10).upper()),np.inf)
                scores[k,2:5]=np.maximum(scores[k,2:5],sw.saved.shape_rows(G+EG0@c,rg,g['fun']))
            if t in hs:
                tv=(H+EH0@c).reshape(*hf,2,3);pv=sw.saved.Periods(tv);bv=affinity.values(tv,pv,classes=((1,0),))[0][0]['affinity']
                scores[k,5]=max(scores[k,5],float(fit.distances(pv.H[None],hh)[0]))
                scores[k,6]=max(scores[k,6],abs(bv-bb));br[k]=[min(br[k,0],bv),max(br[k,1],bv)]
        if (j+1)%30==0:S.update(priced=j+1,scores=scores.tolist(),B_ranges=br.tolist());write()
    eligible=[k for k in range(1,len(choices)) if max(scores[k,:2])<max(scores[0,:2])-1.e-8 and max(scores[k,2:5])<1 and ends[k]['valid']]
    dual=[k for k in eligible if scores[k,6]<scores[0,6]-1.e-8 and scores[k,5]<scores[0,5]-1.e-8]
    order=dual or eligible
    S.update(finished=True,scores=scores.tolist(),B_ranges=br.tolist(),B_target=bb,choices=choices,eligible=eligible,joint=dual,
             selected=int(min(order,key=lambda k:max(scores[k,:2])) if order else -1),ends=ends,grids=[len(df),len(qf),len(tg),len(qs),len(th)])
    write();print('unmarked true affinity and physical corrections', {k:S[k] for k in ('grids','B_target','B_ranges','scores','selected')},flush=True)

if __name__=='__main__':main()
