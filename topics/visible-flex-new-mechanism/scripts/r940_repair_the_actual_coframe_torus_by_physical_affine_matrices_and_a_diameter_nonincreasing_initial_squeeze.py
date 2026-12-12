"""Change the actual third torus by independent physical affine tensors, including a diameter-nonincreasing initial tensor."""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import actual_periodic_coframe_world as base
from bound_fourth_coframe_field_and_its_directed_initial_area import RUN,HASH,DIAMETER

UNIT=1<<25
OUT='physical_spatial_affine_repairs_of_the_full_registered_tangent_field_on_the_third_torus.json'
PAR='attained_positive_spatial_controls_for_the_third_torus_with_a_contracted_initial_world.npz'
I=np.eye(3)
def vec(V):
    x,y,z=V.T
    return np.stack((x*x,y*y,z*z,2*x*y,2*x*z,2*y*z),axis=-1)


def mat(x):
    a,b,c,d,e,f=x
    return np.array([[a,d,e],[d,b,f],[e,f,c]])


def values(P):return np.array([P[0,0],P[1,1],P[2,2],P[0,1],P[0,2],P[1,2]])


def positive(M):
    a,b,c=[int(M[i,i]) for i in range(3)];d,e,f=int(M[0,1]),int(M[0,2]),int(M[1,2])
    return min(a,b,c,a*b-d*d,a*c-e*e,b*c-f*f,a*b*c+2*d*e*f-a*f*f-b*e*e-c*d*d)>=0


def physical(P,first,last):
    if last:
        v=int(np.rint(UNIT*np.sqrt(np.trace(P)/3)));A=np.eye(3,dtype=np.int64)*v
    else:
        if first:
            P=P-max(0.,np.linalg.eigvalsh(P)[-1]-1+2e-7)*I
        A=np.rint(UNIT*np.linalg.cholesky(P)).astype(np.int64)
    if min(np.diag(A))<=0:raise ValueError('singular actual world map')
    Q=A.astype(object)@A.astype(object).T;unit=UNIT**2
    if first and not positive(unit*I.astype(int)-Q):raise ValueError('initial diameter could expand')
    return A


def coframes(six,r):
    _,normal,_,_,_=base.data(six);T=six[:,1:3]
    W=base.whiten(T@T.swapaxes(1,2));Z=W@T
    a=np.einsum('nj,nkj->nk',normal,six[:,3:6]);B=np.zeros((len(T),2,2))
    B[:,0,0]=a[:,0];B[:,0,1]=B[:,1,0]=a[:,1];B[:,1,1]=a[:,2]
    B=(r*W@B)@W.swapaxes(1,2)
    ev,U=np.linalg.eigh(B);geo=[];rhs=[]
    angles=np.pi*np.arange(12)/12
    directions=[U[:,:,j] for j in range(2)]+[np.tile([np.cos(t),np.sin(t)],(len(T),1)) for t in angles]
    for v in directions:
        tang=np.einsum('ni,nij->nj',v,Z);lv=np.abs(np.einsum('ni,nij,nj->n',v,B,v))
        ids=np.argpartition(lv,-min(22,len(lv)))[-min(22,len(lv)):]
        geo.extend(vec(tang[ids])-lv[ids,None]*vec(normal[ids])/2);rhs.extend(lv[ids]/2)
    X=six[:,0];tree=cKDTree(X)
    for sign in (-1,1):
        _,ix=tree.query(X+sign*r*normal,k=min(12,len(X)))
        D=X[ix]-X[:,None];sq=np.sum(D*D,axis=2);ratio=2*r*np.abs(np.sum(D*normal[:,None],axis=2))/np.maximum(sq,1e-28)
        ratio[sq<1e-22]=0;ii,jj=np.unravel_index(np.argsort(ratio.ravel())[-40:],ratio.shape)
        ratio=ratio[ii,jj];v=D[ii,jj]/np.sqrt(np.maximum(sq[ii,jj],1e-24))[:,None]
        geo.extend(vec(v)-ratio[:,None]*vec(normal[ii])/2);rhs.extend(ratio/2)
    return np.array(geo),np.array(rhs)


def metric_rows(T,targets):
    rows=[];rhs=[]
    for H in targets:
        W=base.whiten(H);z=W@T;ev,V=np.linalg.eigh(z@z.swapaxes(1,2))
        for side in (0,1):
            sg=side*2-1;val=sg*(ev[:,side]-1);ids=np.argpartition(val,-12)[-12:]
            real=np.einsum('ni,nij->nj',V[ids,:,side],z[ids]);rows.extend(sg*vec(real));rhs.extend(np.repeat(sg,len(ids)))
    return np.array(rows),np.array(rhs)


def proposal(geo,rhs,T,targets,trust,first=False,last=False):
    spec,srhs=metric_rows(T,targets);eye=values(I);extra=[];br=[]
    bounds=[(1-trust,1+trust)]*3+[(-trust,trust)]*3+[(0.,3.),(0.,.02)]
    eq=None;beq=None
    if last:
        eq=np.zeros((5,8));eq[0,:3]=[1,-1,0];eq[1,:3]=[1,0,-1];eq[2:,3:6]=I;beq=np.zeros(5)
    x=np.r_[eye,2.,.001]
    # The scalar margin is shared by all focal and chord rows. An infeasible geometry cannot win over a repaired trial.
    for it in range(11):
        if first:
            ev,V=np.linalg.eigh(mat(x[:6]))
            extra.append(np.r_[vec(V[:,2][None])[0],0.,0.]);br.append(1.)
            extra.append(np.r_[-vec(V[:,0][None])[0],0.,0.]);br.append(-(1-trust))
        geom=np.c_[-geo,np.zeros(len(geo)),-np.ones(len(geo))]
        metr=np.c_[spec,-np.ones(len(spec)),np.zeros(len(spec))]
        A=np.vstack([geom,metr]+([np.array(extra)] if extra else []));b=np.r_[-rhs-1.0e-4,srhs,br]
        obj=np.r_[np.zeros(6),.001 if first else 1.,5e4]
        result=linprog(obj,A_ub=A,b_ub=b,A_eq=eq,b_eq=beq,bounds=bounds,method='highs')
        if not result.success:raise ArithmeticError(result.message)
        if np.max(abs(result.x-x))<1e-9:break
        x=result.x
        # Expose the true active material direction of the proposed world, even when it was not one of the original two.
        L=np.linalg.cholesky(mat(x[:6]));newrows=[];newrhs=[]
        for H in targets:
            z=base.whiten(H)@T;A1=z@L;ev,V=np.linalg.eigh(A1@A1.swapaxes(1,2))
            for side,sg in ((0,-1),(1,1)):
                val=sg*(ev[:,side]-1);ids=np.argpartition(val,-6)[-6:]
                t=np.einsum('ni,nij->nj',V[ids,:,side],z[ids]);newrows.extend(sg*vec(t));newrhs.extend([sg]*len(ids))
        spec=np.vstack([spec,newrows]);srhs=np.r_[srhs,newrhs]
    return physical(mat(result.x[:6]),first,last),[float(result.x[6]),float(result.x[7])]


def endpoint(ep,A0,A1):
    # At the material initial/terminal times this is an ordinary contraction and a positive scalar.
    Q=A0.astype(object)@A0.astype(object).T;eye=np.eye(3,dtype=int).astype(object)
    if not positive(UNIT**2*eye-Q):raise ValueError('initial contraction lost')
    # Remove the initial rigid component by polar decomposition. Both signed macro witnesses permit that same proper rotation.
    lo,hi=0,UNIT
    while hi-lo>1:
        mid=(lo+hi)//2
        if positive(Q-mid*mid*eye):lo=mid
        else:hi=mid
    b=Fraction(UNIT-lo,UNIT);s=Fraction(int(A1[0,0]),UNIT);D=Fraction(float(ep['D_upper']))
    # Jung's radius bound in R^3 applies to the whole initial image, hence to every weighted label set as well.
    rad=Fraction(612373,10**6)
    if 8*rad**2<3:raise ArithmeticError('invalid rational enclosing radius')
    delta=rad*max(abs(s-Fraction(lo,UNIT)),abs(s-1))
    dlow=Fraction(float(np.nextafter(ep['D_lower'],-np.inf)))*lo/UNIT
    signed=[[sig,float(np.nextafter(float(s*Fraction(float(np.nextafter(value,-np.inf)))-delta),-np.inf))] for sig,value in ep['signed']]
    image=float(np.nextafter(float(s*Fraction(float(np.nextafter(ep['image'],-np.inf)))-D*delta),-np.inf))
    return dict(valid=bool(image>0 and min(v for _,v in signed)>.3),D_upper=ep['D_upper'],D_lower=float(np.nextafter(float(dlow),-np.inf)),old_D_lower=ep['D_lower'],
                signed=signed,image=image,initial_distortion_upper=[b.numerator,b.denominator],terminal_scale=[s.numerator,s.denominator])


def load(p):
    full=base.restore(p);bank=json.loads((p/base.OUT).read_text());check=json.loads((p/DIAMETER).read_text())
    if not bank['finished'] or not check['finished'] or check['input']!=RUN or check['zip']!=HASH or check['D_upper']!=check['old_D_upper']:
        raise ValueError('wrong physical coframe field or directed initial radius')
    with np.load(p/base.PAR,allow_pickle=False) as z:
        if int(z['source'])!=base.ID or int(z['denominator'])!=base.DEN or z['keys'][28].tolist()!=[3,64]:
            raise ValueError('wrong fourth periodic field')
        C=np.rint(z['control'][3]/64).astype(np.int64);kn=z['nodes'].copy();labels=z['anchors'].copy();sh=tuple(z['shape'])
    if np.any(C[0]) or bank['endpoint'][28]['D_upper']!=check['D_upper']:raise ValueError('different initial image')
    return full,bank['endpoint'][28],kn,C,labels,sh


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    full,ep,oldnodes,C,labels,sh=load(p);T0,Cat,controls,fam,*_=full[0][0][0][0]
    nodes=np.unique(np.r_[oldnodes,(oldnodes[1:]+oldnodes[:-1])/2]);shape=(39,43)
    q=base.grid(43,49,.341).reshape(-1,2);g=base.grid(*shape,.637).reshape(-1,2)
    sites=lambda Q:base.field.Basis(Q,sh,labels)
    bm,bg=sites(q),sites(g);radius=np.nextafter(ep['D_upper']/10.,np.inf);ref=None
    assert nodes[0]==0 and nodes[-1]==1
    training=[len(nodes),len(q),len(g)];trusts=(.002,.005,.013,.027);law=[[] for _ in trusts];info=[[] for _ in trusts]
    def evaluate(s,b,q,g,bm,bg,shape):
        nonlocal ref
        body=base.Body(s,b,full,ref,shape)
        if ref is None:ref=body.ref
        v=base.parent.mix(s.t,oldnodes,C)/base.DEN
        tensor=body.physical(q)[:,1:3]+np.stack([bm.at(s.t)[i]@v for i in (1,2)],axis=1)
        whole=base.field.registered_six(body,g)[0]+base.field.evalsix(bg.at(s.t),v)
        return tensor,whole
    for i,(st,b) in enumerate(base.parent.old.frames(fam,controls,T0,Cat,nodes,shape)):
        tensors,six=evaluate(st,b,q,g,bm,bg,shape);geo,rhs=coframes(six,radius)
        if i==0:initial=tensors.copy();fixed=ref(q)
        for j,tr in enumerate(trusts):
            lo=initial@(law[j][0]/UNIT) if i else initial
            form,target=proposal(geo,rhs,tensors,[fixed,lo@lo.swapaxes(1,2)],min(tr,.012) if i==0 else tr,first=i==0,last=i==len(nodes)-1)
            law[j].append(form);info[j].append(target)
        if (i+1)%30==0:print('third coframe all physical contact and tensor changes',i+1,flush=True)
    basecase=np.repeat((UNIT*I).astype(np.int64)[None],len(nodes),axis=0);A=np.stack([basecase,*law])
    P=(A/UNIT)@(A/UNIT).swapaxes(2,3);ends=[endpoint(ep,a[0],a[-1]) for a in A]
    np.savez_compressed(o/PAR,source=RUN,base_choice=28,nodes=nodes,triangular=A,denominator=UNIT)
    q=base.grid(71,79,.419).reshape(-1,2);g=base.grid(59,67,.271).reshape(-1,2)
    q=np.vstack([q,base.grid(31,37,.779).reshape(-1,2),labels]);bm,bg=sites(q),sites(g);shape=(53,59)
    times=np.unique(np.r_[nodes,(nodes[1:]+nodes[:-1])/2,(np.arange(157)+.625)/157,(np.arange(137)+.317)/137])
    extent=np.zeros((len(A),2,2));geo=np.zeros((len(A),3));ids=np.zeros((len(A),3))
    D=dict(source=RUN,source_sha=HASH,base_choice=28,finished=False,directed_initial_diameter=ep['D_upper'],
           end=ends,objective=info,training_grid=training,independent_grid=[len(times),len(q),len(g)])
    def save():(o/OUT).write_text(json.dumps(D))
    for z,(st,b) in enumerate(base.parent.old.frames(fam,controls,T0,Cat,times,shape)):
        tensor,six=evaluate(st,b,q,g,bm,bg,shape)
        if not z:
            original=ref(q);initial=tensor
            Ws=[]
            for a in A:
                v=initial@(a[0]/UNIT);Ws.append([base.whiten(original),base.whiten(v@v.swapaxes(1,2))])
        k=max(0,min(np.searchsorted(nodes,st.t,side='right')-1,len(nodes)-2));w=(st.t-nodes[k])/(nodes[k+1]-nodes[k])
        for j in range(len(A)):
            L=np.linalg.cholesky((1-w)*P[j,k]+w*P[j,k+1]);raw=base.geom(six@L,radius)
            for ku in range(2):extent[j,ku]=np.maximum(extent[j,ku],base.price(tensor@L,Ws[j][ku]))
            ids[j]=np.where(raw>geo[j],st.t,ids[j]);geo[j]=np.maximum(geo[j],raw)
        if (z+1)%100==0:D['priced']=z+1;D['geometry']=geo.tolist();D['spectra']=extent.tolist();save()
    ok=[i for i in range(1,len(A)) if max(geo[i])<1 and ends[i]['valid']]
    selected=[min((i for i in ok if max(extent[i,k])<max(extent[0,k])-1e-8),key=lambda i:max(extent[i,k]),default=None) for k in (0,1)]
    D.update(finished=True,geometry=geo.tolist(),spectra=extent.tolist(),worst_times=ids.tolist(),selected=selected);save()
    print('coframe true physical affine repair',D['independent_grid'],selected,[(i,extent[i].tolist(),geo[i].tolist(),ends[i]) for i in range(len(A))],flush=True)


if __name__=='__main__':main()
