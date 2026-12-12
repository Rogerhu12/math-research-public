"""Repair active fixed-product-metric directions by smooth, compact Cartesian jet fields on the genuine quintic movie."""
from fractions import Fraction
from pathlib import Path
import json
import os
import time
import numpy as np
from scipy.optimize import linprog
from flint import ctx
import physical_product_coframe_update as law
from actual_product_metric_receipt import RUN,HASH

OUT='physical_cartesian_peak_jet_repairs_of_the_quintic_torus_against_its_frozen_product_reference.json'
PAR='retained_compact_physical_jet_fields_on_the_full_product_reference_movie.npz'
def field_clock(ts,c,span):
    return np.maximum(0.,1-((np.asarray(ts)-c)/span)**2)**3

def main():
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    raw=json.loads((p/law.parent.OUT).read_text());d=json.loads((p/law.OUT).read_text())
    if not(raw['finished'] and raw['entire_tube'] and d['finished']) or d['selected'] is not None or d['parent_sha256']!=law.HASH:raise ValueError('different product/coframe parent')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:
        K=z['controls'].copy();clock=z['clock'].copy()
        if int(z['spatial_denominator'])!=law.DEN or int(z['clock_denominator'])!=law.parent.TD:raise ValueError('wrong physical lattice')
    w=d['weight_eighths']/8;c=d['scalar_numerator']/d['scalar_denominator'];cap=Fraction(*raw['endpoint']['D_rational']);r=float(cap)/10
    ts=clock/law.parent.TD;nx,ny=law.SH;Basis=law.Basis;den=law.DEN
    G=lambda u:u@u.swapaxes(-1,-2)
    def white(B):
        g,_=law.metric(B.jets(K[0]/den),B.jets(K[-1]/den),w)
        return np.linalg.inv(np.linalg.cholesky(c*g))
    fine=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    m=d['independent_parent'];hot=fine[[int(a[2]) for a in m['arg']]]
    centers=[];scores=[];q=np.vstack([law.grid((51,53),.311),law.grid((41,43),.73),hot]);B=Basis(q,nx,ny,2);W=white(B)
    pick=np.unique(np.r_[np.arange(0,len(ts),12),len(ts)-1,*[min(len(ts)-1,int(a[0])+j) for a in m['arg'] for j in (0,1)]])
    for i in pick:
        A=B.jets(K[i]/den);T=A[:,1:3];Z=W@T;lam,Q=np.linalg.eigh(G(Z))
        for k,sg in ((0,-1.),(1,1.)):
            rank=np.argsort(-sg*(lam[:,k]-1))
            for j in rank[:16]:
                v=Q[j,:,k]@W[j];v/=np.linalg.norm(v@T[j])
                Bworld=T[j];g=Bworld@Bworld.T;dual=g@v;direction=v@Bworld
                # A unit coefficient supplies a finite correction to the offending tangent line.
                correction=-sg*.075*np.outer(dual,direction)
                scores.append((float(sg*(lam[j,k]-1)),float(ts[i]),q[j].copy(),correction,sg))
    for score,t,pt,jet,sg in sorted(scores,key=lambda z:-z[0]):
        if any(abs(t-z[0])<.11 and np.linalg.norm((pt-z[1]+.5)%1-.5)<.046 and sg==z[3] for z in centers):continue
        centers.append((t,pt,jet,sg,score))
        if len(centers)==32:break
    if not centers:raise ArithmeticError('no actual upper/lower peak jets')
    mesh=law.grid((nx,ny),0.);bank=[];cent=[];span=[]
    for t,pt,jet,sg,score in centers:
        # The physical controls directly sample a compactly supported affine displacement.
        # Cardinal evaluation below computes its true material derivatives, including every transition.
        for rad,dt in ((.071,.18),(.125,.29)):
            u=(mesh-pt+.5)%1-.5;chi=np.maximum(0.,1-np.sum(u*u,axis=1)/rad**2)**4
            arr=np.rint(den*chi[:,None]*(u@jet)).reshape(nx,ny,3).astype(np.int32)
            bank.append(arr);cent.append(t);span.append(dt)
    bank=np.array(bank);cent=np.array(cent);span=np.array(span);n=len(bank)
    ring=np.stack([np.cos(np.arange(16)*2*np.pi/16),np.sin(np.arange(16)*2*np.pi/16)],axis=1)
    q=np.unique(np.vstack([q,*[(z[1]+.073*f*ring)%1 for z in centers for f in (.25,.69,1.1)]]),axis=0)
    B=Basis(q,nx,ny,2);W=white(B);C=np.ascontiguousarray([B.jets(v/den) for v in bank],dtype=np.float32)
    rows=[];bias=[];georows=[];geocost=[];states=[]
    for i in pick:
        A=B.jets(K[i]/den);T=A[:,1:3];sec=A[:,3:];Z=W@T;ev,Q=np.linalg.eigh(G(Z));a=field_clock(ts[i],cent,span)
        normal=np.cross(T[:,0],T[:,1]);normal/=np.linalg.norm(normal,axis=1)[:,None]
        H=G(T);hw=np.linalg.inv(np.linalg.cholesky(H));II=(sec@normal[:,:,None])[...,0]
        el,V=np.linalg.eigh(hw@II[:,[0,1,1,2]].reshape(-1,2,2)@hw.swapaxes(1,2))
        for k,sg in ((0,-1.),(1,1.)):
            co=sg*(ev[:,k]-1);ids=np.argsort(-co)[:110];v=np.einsum('qi,qij->qj',Q[ids,:,k],W[ids]);vx=np.einsum('qi,qia->qa',v,T[ids])
            u=np.einsum('qi,lqia,qa->ql',v,C[:,ids,1:3],vx,optimize=True)
            rows.extend(2*sg*a*u);bias.extend(co[ids])
            co=r*sg*el[:,k];ids=np.argsort(-co)[:100];v=np.einsum('qi,qij->qj',V[ids,:,k],hw[ids]);vv=np.column_stack([v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2])
            acc=np.einsum('qi,qia->qa',vv,sec[ids]);gamma=np.linalg.solve(H[ids],(T[ids]@acc[:,:,None]))[:,:,0]
            dv=np.einsum('qi,lqia->lqa',v,C[:,ids,1:3],optimize=True)
            vx=np.einsum('qi,qia->qa',v,T[ids]);dg=2*np.einsum('lqa,qa->ql',dv,vx)
            da=np.einsum('qi,lqia->lqa',vv,C[:,ids,3:],optimize=True)-np.einsum('qi,lqia->lqa',gamma,C[:,ids,1:3],optimize=True)
            db=np.einsum('lqa,qa->ql',da,normal[ids]);georows.extend(r*sg*a*(db-el[ids,k,None]*dg));geocost.extend(co[ids])
        states.append([float(ts[i]),float(ev[:,0].min()),float(ev[:,1].max()),float(np.max(r*abs(el)))])
    Bmat=np.asarray(rows);bias=np.asarray(bias);Amat=np.asarray(georows);gc=np.asarray(geocost)
    plans=[];training=[]
    for trust,guard in ((.2,.9925),(.6,.9935),(1.,.995)):
        A1=np.c_[Bmat,-Bmat,-np.ones(len(Bmat))]
        A2=np.c_[Amat,-Amat,np.zeros(len(Amat))]
        bounds=[(0.,trust)]*(2*n)+[(0.,2.)];rhs=np.r_[-bias,np.maximum(guard,gc+1.e-6)-gc,3.5]
        opt=linprog(np.r_[np.full(2*n,1.e-6),1.],A_ub=np.vstack([A1,A2,np.r_[np.ones(2*n),0.]]),b_ub=rhs,bounds=bounds,method='highs')
        if opt.success:
            v=opt.x[:n]-opt.x[n:2*n];plans.append(v);training.append([trust,guard,float(opt.x[-1])])
    def move(v,amp):
        Y=K.copy()
        for i,t in enumerate(ts):
            coeff=amp*field_clock(t,cent,span)*v;ids=np.flatnonzero(abs(coeff)>1.e-12)
            if len(ids):
                add=np.rint(np.tensordot(coeff[ids],bank[ids],axes=1)).astype(np.int64);tmp=K[i].astype(np.int64)+add
                if np.max(abs(tmp))>=2**31:raise ArithmeticError('new physical control overflow')
                Y[i]=tmp.astype(np.int32)
        return Y
    D=dict(finished=False,source=RUN,zip=HASH,target=[d['weight_eighths'],d['scalar_numerator'],d['scalar_denominator']],parent=d['independent_parent'],
           chosen=None,training=training,basis_dimension=n,states=states,proposals=[])
    def save():(o/OUT).write_text(json.dumps(D))
    save();np.savez_compressed(o/'compact_peak_cartesian_world_candidates_before_geometry.npz',bank=bank,cent=cent,span=span,plans=np.asarray(plans),source=RUN,denominator=den)
    bc=Basis(q,nx,ny,1);wc=white(bc);sub=np.unique(np.r_[pick,np.arange(0,len(ts),9)]);parentcoarse=law.prices(K[sub],bc,wc,False)
    print('compact true peak world before geometry',n,len(pick),parentcoarse['peak'],training,flush=True)
    short=[]
    for i,v in enumerate(plans):
        for h in (1.,.5,.25,.125,.0625):
            Y=move(v,h);price=law.prices(Y[sub],bc,wc,False);z=len(D['proposals'])
            D['proposals'].append(dict(plan=i,gain=h,coarse=price));save()
            if price['peak']<parentcoarse['peak']-1.e-8:short.append((price['peak'],z))
    bf=Basis(fine,nx,ny,1);wf=white(bf);cert=law.parent.certified;cert.DEN=den;cert.prepare()
    qg=law.grid((71,73),.433);bg=Basis(qg,nx,ny,2);old=law.parent.old;pool=[]
    for _,z in sorted(short)[:7]:
        rec=D['proposals'][z];Y=move(plans[rec['plan']],rec['gain'])
        pri=law.prices(Y,bf,wf);rec['independent']=pri;save()
        if pri['peak']>=m['peak']-1.e-8:continue
        cap1=cap if np.array_equal(Y[0],K[0]) else cert.diameter(Y[0]);ep=law.endpoints(Y,raw,cap1);rec['endpoint']=ep;save()
        if not ep['valid']:continue
        radius=float(cap1)/10;geo=np.zeros(4);bad=False
        for j in pick:
            A=bg.jets(Y[j]/den);foc=old.focus(A,radius)[0].max();g=old.src.pair.geometry(*old.src.pair.surface(A),radius)
            geo=np.maximum(geo,[foc,*g])
            if geo.max()>1.000001:bad=True;break
        rec['geometry_screen']=geo.tolist();save()
        if not bad:pool.append((pri['peak'],z))
    cover=law.parent.cover;cover.OUT=o;cover.DEN=den;stop=int(os.environ['BOUR_SCIENCE_START'])+305*60
    for _,z in sorted(pool):
        if time.time()>stop-12*60:break
        rec=D['proposals'][z];Y=move(plans[rec['plan']],rec['gain']);geom={}
        def update():rec['tube']=geom;save()
        from independent_complete_contact_ledger import full_cover
        ordered=[min(len(Y)-2,int(a[0])) for a in rec['independent']['arg']]
        if not full_cover(cover,Y,rec['endpoint'],ordered,stop,geom,update,'compact-physical-proposal-'+str(z)):continue
        np.savez_compressed(o/PAR,controls=Y,clock=clock,denominator=den,original_reference=K[[0,-1]],weight_eighths=d['weight_eighths'],
                      scalar_numerator=d['scalar_numerator'],scalar_denominator=d['scalar_denominator'],proposal=z,parent=RUN)
        D['chosen']=z;print('accepted full-tube compact physical peak correction',m['peak'],rec['independent'],rec['endpoint'],flush=True);break
    D['finished']=True;save()
    print('attained product-metric focal-aware physical proposals',D['chosen'],[(i,z['coarse']['peak'],z.get('independent',{}).get('peak'),z.get('geometry_screen')) for i,z in enumerate(D['proposals'])],flush=True)


if __name__=='__main__':main()
