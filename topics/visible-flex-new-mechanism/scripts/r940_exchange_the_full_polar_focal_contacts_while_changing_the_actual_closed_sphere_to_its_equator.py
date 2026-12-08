"""Exchange the actual full-cap focal points against complete pole-to-equator measurements."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.linalg import solve
import clarabel

from complete_equator_response import whole_response,whole_view,metrics
from whole_ray_connector import Ring,trace
from geodesic_step import sphere_controls
from green_mixed_parent import add,setgrid,adjust_jets,raddesign,price
from axial_lengths import extra
from joined_material import member


def bank(W,data,nfull,diagonal=None):
    ts=data['radial_nodes'] if nfull==4096 else np.unique(np.r_[np.linspace(.0001,1,93),1-np.geomspace(.00001,.12,21)])
    C=data['parent_fourier'];co=data['added_bspline'];css=data['scale'];m=int(data['mmax']);parts=int(data['parts'])
    ori=float(data['orientation']);L=W.shape[3]
    b,K,rho,f,_=raddesign(ts,W.shape,W.h)
    weights=np.gradient(ts)*f*np.exp(b);weights/=weights.sum()*nfull
    stat=None;loss=0;contacts={};supmin=(float('inf'),0.,0.);diag=np.array([.06731396848262847,.1756892071383089,2.756996824379063]) if diagonal is None else np.asarray(diagonal);u=2*np.pi*np.arange(nfull)/nfull
    # All old material indices and all new physical coefficients participate.
    for k in range(0,len(ts),8):
        a=slice(k,k+8);B,F,_,_=setgrid(C,W.shape,ts[a],4096,nfull,m,parts,css)
        F+=add(B,co,nfull)+extra(rho[a],ts[a],W.shape,nfull,data['axis_control_coefficients'])
        for j,(r,t) in enumerate(zip(rho[a],ts[a])):
            # The old target-orthonormal q-Hessian differs from the plane Hessian
            # by a tangent-valued connection term whose trace vanishes.
            q=W.displacement_jets(r,u);lam=L*f[k+j]/r
            fp=1-2*W.shape[0]*t*t+W.shape[0]*t**4
            X,dr,du,drr,dru,duu=q
            F[j,0]+=X;F[j,1]+=du/lam;F[j,2]+=dr/lam
            F[j,3]+=(duu+(fp-1)*dr/r)/lam**2
            F[j,4]+=(dru+(1-fp)*du/r)/lam**2
            F[j,5]+=(drr+(1-fp)*dr/r)/lam**2
        F=adjust_jets(F,b[a])
        E,V=F[:,1],F[:,2]
        NN=ori*np.cross(E,V);area=np.linalg.norm(NN,axis=-1);NN/=area[...,None]
        ss=np.sum(NN*diag*(F[:,0]-.955*NN),axis=-1);i,j=np.unravel_index(np.argmin(ss),ss.shape)
        if ss[i,j]<supmin[0]:supmin=(float(ss[i,j]),float(rho[k+i]),float(u[j]))
        v0=(E*E).sum(-1);v1=(E*V).sum(-1);v2=(V*V).sum(-1)
        q0=(F[:,3]*NN).sum(-1);q1=(F[:,4]*NN).sum(-1);q2=(F[:,5]*NN).sum(-1)
        kg=(q0*q2-q1*q1)/(area*area);tr=(v0*q2+v2*q0-2*v1*q1)/(area*area)
        kap=(abs(tr)+np.sqrt(np.maximum(tr**2-4*kg,0)))/2
        for ir in range(len(kap)):
            for sector,y in enumerate(np.array_split(kap[ir],32)):
                j=sector*(nfull//32)+int(y.argmax());rc=float(rho[k+ir])
                key=min(39,int(40*rc)),sector
                rec=(float(kap[ir,j]),rc,float(u[j]))
                if rec[0]>.94 and (key not in contacts or rec[0]>contacts[key][0]):contacts[key]=rec
        J,_,z=price(F,K[a],ori,weights[a,None],.955,(.12,.18,3.),False,True)
        loss+=J
        stat=z if stat is None else [min(x,y) if j in (1,3,9) else max(x,y) for j,(x,y) in enumerate(zip(stat,z))]
    return list(contacts.values()),dict(support=supmin,log=stat[0],gram=stat[1:3],area_min=stat[3],twice_radius=stat[6],curvature=stat[8],min_K=stat[9],poisson=stat[4],det=stat[5],energy=loss)



def focal_rows(W,contacts):
    out=[];val=[];groups={}
    for old,r,u in contacts:groups.setdefault(r,[]).append(u)
    for r,angles in groups.items():
        u=np.array(angles);R,H,RR,RH,HH=W.jets(r,u);P=np.stack([R,H],axis=-1)
        N=np.cross(R,H);N/=np.linalg.norm(N,axis=1)[:,None]
        G=P.swapaxes(-1,-2)@P;ev,vec=np.linalg.eigh(G)
        Inv=(vec*ev[:,None,:]**-.5)@vec.swapaxes(-1,-2)
        II=np.stack([(N*x).sum(1) for x in (RR,RH,RH,HH)],axis=1).reshape(-1,2,2)
        kv,kw=np.linalg.eigh(Inv@II@Inv)
        idx=np.argmax(abs(kv),axis=1);vs=(Inv@kw)[np.arange(len(idx)),:,idx];ks=kv[np.arange(len(idx)),idx]
        B=W.design(r,u)
        for j,(v,k) in enumerate(zip(vs,ks)):
            T=P[j]@v;D=v[0]**2*RR[j]+2*v[0]*v[1]*RH[j]+v[1]**2*HH[j]
            C=np.linalg.solve(G[j],P[j].T@D)
            dotNterm=C[0]*B[1][j]+C[1]*B[2][j]
            dd=v[0]**2*B[3][j]+2*v[0]*v[1]*B[4][j]+v[1]**2*B[5][j]-dotNterm
            dc=dd[:,None]*N[j]-2*k*(v[0]*B[1][j]+v[1]*B[2][j])[:,None]*T
            out.append(np.sign(k)*.955*dc.ravel());val.append(.955*abs(k)-1)
    return np.array(out),np.array(val)


def direction(M,v,A,e,sc,w):
    nv=len(sc);mt=M.T@M
    h=sparse.block_diag((sparse.csc_matrix(mt+2.e-7*np.eye(nv)),sparse.csc_matrix([[w]])),format='csc')
    c=np.r_[M.T@v,0.]
    C=sparse.csc_matrix(np.block([[A*sc,-np.ones((len(A),1))],[np.zeros((1,nv)),-np.ones((1,1))]]))
    rhs=np.r_[-e,0.]
    opts=clarabel.DefaultSettings();opts.verbose=False;opts.max_iter=120
    opts.tol_feas=opts.tol_gap_abs=opts.tol_gap_rel=2.e-8
    ans=clarabel.DefaultSolver(sparse.triu(h).tocsc(),c,C,rhs,[clarabel.NonnegativeConeT(len(rhs))],opts).solve()
    if ans.x is None:return None
    xx=np.asarray(ans.x);worst=float(np.max(C@xx-rhs))
    if worst>2.e-6:return None
    return (sc*xx[:-1]).reshape(-1,3),dict(status=str(ans.status),epigraph=float(xx[-1]),constraint_error=worst)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    def read(name):
        with np.load(member(root/str(cfg['parent_archive']),name)) as f:return {k:f[k] for k in f}
    data=read(cfg['parent_member']);cap=read('new-physical-disk-complete-geodesic-jacobi-fields.npz')
    ann=read('complete-polar-to-equatorial-rays-in-the-actual-annulus-192.npz')
    R=Ring(data,root,4096);R.initialize_chart(root);W=R.W
    levels=W.target_length*np.r_[np.linspace(.055,.85,14),.895,.925,.95];later=np.linspace(5.75,6.87,14)
    wt=dict(cap=.50,external=.75,equator=1.,beta=1.7,oblique=2.,length=3.)
    def score(z):return float(sum(wt[k]**2*np.mean(z[k]**2) for k in wt)**.5)
    def compute(n,capsteps,ringsteps):
        cr,cc=W.trace(n,capsteps)
        if cr['complete']!=n:return None
        wr,aa=trace(R,cc,ringsteps,1)
        return whole_view(R,cc,aa,levels,later),cc,aa,cr,wr
    contacts,geo=bank(W,data,4096);history=[];trials=[]
    print('TRUE_FIRST_FULL_CONTACT_BANK',json.dumps(dict(geometry=geo,rows=len(contacts),worst=sorted(contacts,reverse=True)[:12])),flush=True)
    for it in range(cfg['iterations']):
        z0=W.delta.copy()
        base,J=whole_response(R,cap,ann,levels,later);f0=score(base);epeak=metrics(base)['equator'][1]
        A,e=focal_rows(W,contacts);old,v,sc=sphere_controls(W,data)
        ms=[];vs=[]
        for k,w in wt.items():
            D=J[k].reshape(-1,len(sc));vv=base[k].ravel()
            if len(vv)>1200:
                take=np.unique(np.r_[np.arange(0,len(vv),3),np.argsort(abs(vv))[-300:]])
                D=D[take];vv=vv[take]
            ms.append(w/np.sqrt(len(vv))*D*sc);vs.extend(w/np.sqrt(len(vv))*vv)
        ms.append(.16/np.sqrt(len(v['g']))*old['g']*sc);vs.extend(.16/np.sqrt(len(v['g']))*v['g'])
        M=np.vstack(ms);qs=[];seen=[]
        for w in (1.2,6.,22.):
            dr=direction(M,np.array(vs),A,e,sc,w)
            if dr is None:continue
            dz,info=dr
            for factor in (.65,.325,.1625,.08125):
                W.delta=z0+factor*dz
                c,g=bank(W,data,256)
                if g['twice_radius']>=9.60 or g['area_min']<.35 or g['support'][0]<=.015 or g['curvature']>=geo['curvature']+.025:continue
                try:res=compute(96,384,96)
                except (ValueError,ArithmeticError):continue
                if res is None:continue
                vals,_,_,_,wr=res;f=score(vals);peak=wr['equatorial_radial_log_peak']
                row=dict(iteration=it+1,weight=w,factor=factor,objective=f,peak=peak,curvature=g['curvature'],cone=info)
                seen.append(row)
                if peak<epeak and f<f0:
                    normalized=f/f0+.55*max(.0,.955*g['curvature']-1)/max(.025,.955*geo['curvature']-1)
                    qs.append((normalized,W.delta.copy(),row))
        trials.extend(seen);print('EXCHANGED_PHYSICAL_FOCAL_AND_EQUATORIAL_TRIALS',it+1,json.dumps(seen),flush=True)
        accepted=False
        for _,dz,row in sorted(qs,key=lambda q:q[0])[:6]:
            W.delta=dz
            newcontacts,gg=bank(W,data,4096)
            if gg['curvature']>=geo['curvature']-1e-5 or gg['support'][0]<=.015 or gg['twice_radius']>=9.60:continue
            try:res=compute(192,768,256)
            except (ValueError,ArithmeticError):continue
            if res is None:continue
            z,cc,aa,cr,wr=res;f=score(z)
            if f>=f0 or wr['equatorial_radial_log_peak']>=epeak:continue
            curve=dict(iteration=it+1,objective=f,previous=f0,world=gg,measures=metrics(z),equator=wr,cap=cr,
                       selected=row,full_focal_contacts=len(newcontacts),worst=sorted(newcontacts,reverse=True)[:5])
            print('CHANGED_COMPLETE_SPHERE_AND_BOTH_SEAMS',json.dumps(curve),flush=True)
            history.append(curve);cap=cc;ann=aa;contacts,geo=newcontacts,gg
            data['new_ray_world_coefficients']=W.delta.copy()
            np.savez_compressed(out/cfg['parent_member'],**data)
            np.savez_compressed(out/'new-physical-disk-complete-geodesic-jacobi-fields.npz',**cap)
            np.savez_compressed(out/'complete-polar-to-equatorial-rays-in-the-actual-annulus-192.npz',**ann)
            accepted=True;break
        if not accepted:
            W.delta=z0;print('NO_ADMISSIBLE_NEW_STEP_IN_THIS_FINITE_PHYSICAL_SPACE',it+1,flush=True);break
    if history:
        held=compute(320,1152,384)
        if held is not None:
            z,cc,aa,cr,wr=held
            print('INDEPENDENT_320_DIRECTIONS_AND_REFINED_MERIDIONAL_STEPS',json.dumps(dict(measures=metrics(z),objective=score(z),cap=cr,equator=wr)),flush=True)
    (out/'whole-sphere-focal-exchange-and-geodesic-history.json').write_text(json.dumps(dict(accepted=history,trials=trials)))


if __name__=='__main__':main()
