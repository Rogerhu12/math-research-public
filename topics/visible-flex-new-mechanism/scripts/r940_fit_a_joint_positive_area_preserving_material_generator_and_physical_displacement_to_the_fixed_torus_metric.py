"""Move the true returned 180-coordinate torus and register it against one fixed material tensor."""
import json
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
from endpoint_conformal_proof import points as endpoint_points
import joint_symplectic_world_on_the_180_coordinate_torus as sw

gen=sw.gen;prior=sw.prior;fit=sw.fit;mix=sw.mix;saved=sw.saved;cone=prior.cone
# These physical coordinates include both axes of the material torus and all world axes.
modes=np.flatnonzero(np.sum(prior.WAVES**2,axis=1)<=2)
indices=np.r_[modes,modes+len(prior.WAVES)]
physical=[(int(i),j) for i in indices for j in range(3)]
nw=len(physical);ng=2*len(sw.MODES);dim=nw+ng


def field(q):
    B=prior.basis(q)[:,:,indices]
    return prior.components(B)


def coefficients(ticks):
    C=np.zeros((2*len(prior.WAVES),3),np.int64)
    for v,(i,j) in zip(ticks[:nw],physical):C[i,j]=v
    return C


def chart_nodes(ep,g):
    grid=np.asarray(endpoint_points((25,29)))
    pts=[np.asarray(g['locks'].q)]
    for item in ep['signed']:
        z=np.asarray(item.get('labels',[]))
        if z.size:
            pts.append(grid[z.astype(int)] if z.ndim==1 else z.reshape(-1,2))
    marks=np.unique(np.vstack(pts)%1,axis=0)
    x=np.unique(np.r_[0.,grid[:,0],marks[:,0]]);y=np.unique(np.r_[0.,grid[:,1],marks[:,1]])
    ij=[(int(np.searchsorted(x,u)),int(np.searchsorted(y,v))) for u,v in marks]
    return x,y,ij,marks


def optimize(T,E,F,W,Th,H,Wtarget,r,fun,shape,budget):
    rows=[];rhs=[]
    def append(z,v,k):
        row=np.zeros(2*dim+2);row[:dim]=z
        if k is not None:row[2*dim+k]=-1
        rows.append(row);rhs.append(-float(v))
    for z,v,k in cone.spectral_cuts(T,E,np.zeros(dim)):append(z,v,k)
    for z,v,k in cone.geometric_cuts(F,W,np.zeros(nw),r,fun):append(np.r_[z,np.zeros(ng)],v,k)
    # An isotopic material chart preserves the genuine period matrix exactly.
    # Its finite Poisson approximation is evaluated on the original parameter grid.
    for z,v,k in cone.MarkedEnergyBound(Th,H,shape,Wtarget).rows(np.zeros(nw)):
        append(np.r_[z,np.zeros(ng)],v,k)
    for j in range(dim):
        for sign in (-1,1):
            row=np.zeros(2*dim+2);row[j]=sign;row[dim+j]=-1;rows.append(row);rhs.append(0.)
    if budget is not None:
        row=np.zeros(2*dim+2)
        for j,(mode,axis) in enumerate(physical):
            k=prior.WAVES[mode%len(prior.WAVES)]
            row[dim+j]=1/(4*np.pi**2*(k@k))
        rows.append(row);rhs.append(budget)
    widths=np.r_[np.full(nw,.065),np.full(ng,.030)]
    cost=np.r_[np.zeros(dim),np.full(dim,1.e-4),1.,.15]
    sol=linprog(cost,A_ub=rows,b_ub=rhs,bounds=[(-w,w) for w in widths]+[(0,w) for w in widths]+[(0.,3.),(0.,3.)],method='highs')
    return np.rint(sw.CD*sol.x[:dim]).astype(np.int64) if sol.success else np.zeros(dim,np.int64)


def main():
    ctx.prec=176;out=Path('world');out.mkdir(exist_ok=True)
    W=sw.World(sw.read());K,ts,g,layers,ref,ep,qheld,held,gt,spots=W.raw
    x,y,ij,marks=chart_nodes(ep,g);D=sw.nodal_dictionary(x,y,ij)
    gh=(25,29);qh=fit.points(gh);targetH=sw.energy_reference(ref,qh,gh)
    q0=fit.unique_rows(np.vstack((fit.points((23,27),.31),qheld[::16],spots[::3,1:3])))
    peek=np.asarray(W.rec['peaks'])[W.rec['selected']]
    scan_times=np.unique(np.r_[ts[::4],ts[-1],peek[:,0],np.linspace(0,1,43)])
    L0=np.linalg.inv(np.linalg.cholesky(ref.at(q0)))
    scan=[]
    for t in scan_times:
        val,ids=saved.spectral(W.jets(t,q0),L0);scan.append([float(t),float(max(val)),*q0[ids[int(np.argmax(val))]]])
    s=np.array(scan)
    # Choose a true worst station in each time slab, including both free endpoints.
    cuts=np.unique(np.r_[np.linspace(0,1,15),ts[::33],0,1]);centers=[0.,1.]
    for a,b in zip(cuts,cuts[1:]):
        ii=np.flatnonzero((s[:,0]>=a)&(s[:,0]<=b))
        if len(ii):centers.append(s[ii[np.argmax(s[ii,1])],0])
    clock=np.unique(np.r_[centers,peek[:,0],float(ts[315]),float(ts[164])])
    q=fit.unique_rows(np.vstack((q0,peek[:,1:3],s[:,2:4],qheld[::9])))
    qg=fit.unique_rows(np.vstack((fit.points((29,33),.47),g['BG'].x[::3],spots[::3,1:3])))
    L=np.linalg.inv(np.linalg.cholesky(ref.at(q)))
    FG=field(qg);FH=field(qh)[:,:,1:3];FQ=field(q)[:,:,1:3];chart=sw.chart_fields(q,D,x,y)
    safe0=W.rec['strong_end_bounds'][W.rec['selected']];d=sw.mix.diam_lower(ep)
    room=.18*min(float(arb(safe0['image']).lower()),float((min(map(arb,safe0['signed']))-arb(3)/10)*d))
    r0=float((arb(ep['initial_physical_diameter'])/10).upper())
    bank=np.zeros((len(clock),dim),np.int64)
    S=dict(finished=False,selected=-1,source=sw.ID,static_tensor=ref.sha,working=[],scan=scan,
           grid=[len(q),len(qg),len(clock)],modes=indices.tolist(),generator_modes=sw.MODES)
    gains=[0.,1.,.5,.25]
    def save():
        fit.report(out,sw.OUT,S)
        np.savez_compressed(out/sw.PAR,time=clock,controls=bank,
            material_modes=sw.MODES,physical_mode_indices=indices,
            denominator=sw.CD,nodal_denominator=sw.MD,nodal_dictionary=D,anchors=np.array(ij),x=x,y=y,
            selected=S['selected'],gains=gains,source=sw.ID,static_tensor=ref.sha)
    @lru_cache(maxsize=100)
    def floor(tup):
        U=sw.combine(np.array(tup,np.int64),D)
        return gen.jacobian_lower(U,sw.MD*sw.CD,x,y,ij)[0]
    def apply(t,q,coeff):
        delta=np.zeros((2*len(prior.WAVES),3))
        for v,(i,j) in zip(coeff[:nw],physical):delta[i,j]=v/sw.CD
        if np.any(coeff[nw:]):
            U=np.tensordot(coeff[nw:]/sw.CD,D/sw.MD,axes=1)
            zz,J=gen.Generator(U,x,y).chart(q)
            return J@W.jets(t,zz,1,delta)
        return W.jets(t,q,1,delta)
    # Check the nonlinear map's pullback derivative on the actual retained world.
    b=next((i for i in range(ng) if np.linalg.norm(chart[i][0])>1.e-6),0)
    probe=q[:13];step=2**-15
    v=np.zeros(dim);v[nw+b]=sw.CD*step
    fd=(apply(.51,probe,v)-apply(.51,probe,-v))/(2*step)
    exact=sw.chart_jet_response(W.jets(.51,probe,2),sw.chart_fields(probe,D[b:b+1],x,y))[0]
    S['chart_fd_relative']=float(np.max(abs(fd-exact))/(1+np.max(abs(exact))))
    if S['chart_fd_relative']>2.e-4:raise ArithmeticError('incorrect material chain rule on retained world')
    save()
    for j,t in enumerate(clock):
        F=W.jets(t,q,2);G=W.jets(t,qg,2);H=W.jets(t,qh,1)
        E=L@np.concatenate((FQ,sw.chart_jet_response(F,chart)))
        z=optimize(L@F[:,1:3],E,G,FG,H,FH,targetH,r0,g['fun'],gh,room if t in (0.,1.) else None)
        base=saved.spectral(F[:,1:3],L)[0];oldh=float(fit.distances(saved.Periods(H.reshape(*gh,2,3)).H[None],targetH)[0])
        best=float(max(base))+.15*oldh
        hist=[]
        for a in (1.,.5,.25,.125):
            ticks=np.rint(a*z).astype(np.int64);fl=floor(tuple(ticks[nw:]))
            if fl<=0:continue
            c=coefficients(ticks)
            tan=apply(t,q,ticks);spec=float(max(saved.spectral(tan,L)[0]))
            e=np.array([ticks[k]/sw.CD for k in range(nw)])
            hs=float(fit.distances(saved.Periods(cone.trial(H,FH,e).reshape(*gh,2,3)).H[None],targetH)[0])
            rr=r0+(2*float(sw.amplitude(c))/10 if t==0 else 0.)
            checks=saved.shape_rows(cone.trial(G,FG,e),np.nextafter(rr,np.inf),g['fun'])
            score=spec+.15*hs;hist.append([a,spec,hs,float(fl),checks.tolist()])
            if max(checks)<1 and score<best-1.e-10:
                best=score;bank[j]=ticks
        S['working'].append([float(t),base.tolist(),oldh,hist]);save()
    # Dyadic gains are exactly represented. The convex smoothstep interpolation
    # between two neighboring positive nodal arrays is positive over the whole slice.
    S['clock_positive_floor']=[str(min(floor(tuple(v[nw:])) for v in bank))]
    # Price the actual dyadic endpoint gain with a matching exact denominator.
    def endpoints(a):
        c0,c1=coefficients(bank[0]),coefficients(bank[-1])
        loss0=sw.amplitude(c0)*(arb(int(4*a))/4);loss1=sw.amplitude(c1)*(arb(int(4*a))/4)
        D0=arb(ep['initial_physical_diameter']);m=list(map(arb,safe0['signed']))
        outmarks=[((v*d-loss0-loss1)/(d+2*loss0)).lower() for v in m]
        img=(arb(safe0['image'])-loss0-loss1).lower()
        return dict(signed=list(map(str,outmarks)),image=str(img),diameter_upper=str((D0+2*loss0).upper()),valid=bool(min(outmarks)>arb(3)/10 and img>0))
    eproof=[endpoints(a) for a in gains];th=np.unique(np.r_[clock,ts[::9]])
    tg=np.unique(np.r_[clock,gt[::3],(clock[:-1]+clock[1:])/2])
    dates=np.unique(np.r_[scan_times,th,tg,held[::4],(np.arange(47)+.273)/47])
    fine=fit.unique_rows(np.vstack((q,qheld[::3],fit.points((37,43),.248))))
    geo=fit.unique_rows(np.vstack((qg,g['BG'].x,fit.points((41,47),.847))))
    LF=np.linalg.inv(np.linalg.cholesky(ref.at(fine)))
    FT=field(geo);ghf=(33,37);qq=fit.points(ghf);HP=field(qq)[:,:,1:3]
    h0=sw.energy_reference(ref,qq,ghf);SC=np.zeros((len(gains),6))
    mah=[set(tg),set(th)]
    for j,t in enumerate(dates):
        z=mix.interpolate(clock,bank,t)
        if t in mah[0]:U=W.jets(t,geo,2)
        if t in mah[1]:H=W.jets(t,qq,1)
        for k,a in enumerate(gains):
            arow=a*z
            spec=saved.spectral(apply(t,fine,arow),LF)[0];SC[k,:2]=np.maximum(SC[k,:2],spec)
            e=arow[:nw]/sw.CD
            if t in mah[0]:
                r=np.nextafter(float((arb(eproof[k]['diameter_upper'])/10).upper()),np.inf)
                sb=saved.shape_rows(cone.trial(U,FT,e),r,g['fun']);SC[k,2:5]=np.maximum(SC[k,2:5],sb)
            if t in mah[1]:
                hs=float(fit.distances(saved.Periods(cone.trial(H,HP,e).reshape(*ghf,2,3)).H[None],h0)[0]);SC[k,5]=max(SC[k,5],hs)
        if (j+1)%30==0:S.update(priced=j+1,metrics=SC.tolist(),endpoints=eproof);save()
    ok=[k for k in range(1,len(gains)) if max(SC[k,:2])<max(SC[0,:2])-1.e-9 and SC[k,2:5].max()<1 and eproof[k]['valid']]
    joint=[k for k in ok if SC[k,5]<SC[0,5]-1.e-9]
    valid=joint or ok
    S.update(finished=True,metrics=SC.tolist(),endpoints=eproof,selected=int(min(valid,key=lambda k:max(SC[k,:2])) if valid else -1),
             joint=joint,accepted=ok,pricing=[len(dates),len(fine),len(tg),len(geo),len(th)])
    save();print('actual positive generating chart and joint world field', {k:S[k] for k in ('pricing','metrics','endpoints','clock_positive_floor','chart_fd_relative','selected')},flush=True)


if __name__=='__main__':main()
