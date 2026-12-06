"""Repair simultaneous signed focal peaks on the physical spindle after its actual area and material changes."""
import json,sys,time
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r939_repair_separated_signed_curvature_peaks_of_the_two_physical_middle_spindles_using_all_six_retained_material_and_area_layouts as parent
area=parent.area
old=parent.old
pack=parent.pack
physical=parent.physical


def combine(fs):
    out=[]
    for k in (0,1):
        merged=fs[k]
        for f in fs[k+2::2]:merged=old.merge(merged,f)
        out.append(merged)
    return out


def contacts(fs,H,r):
    return np.array([[max(pair[0]) for pair in old.pairs(f,H,r,1)[2]] for f in fs+combine(fs)])


def cluster(fs,rr,H,op,radius):
    cap,cover=old.field.lower_cap_clearance(H,1.49,.723,192,29);tree=cKDTree(cap)
    data=[]
    for k,(f,R) in enumerate(zip(fs,rr)):
        i,j=np.where(abs(f['K'])>min(op['threshold'],max(abs(f['K']).ravel())-.13))
        data.extend((float(abs(f['K'][p,q])),k,int(p),int(q)) for p,q in zip(i,j))
    used=[]
    for _,k,i,j in sorted(data,reverse=True):
        f=fs[k];C=f['X'][i];rad=min(radius,.80*(C[2]-.05),tree.query(C)[0]-cover-.033)
        if rad<.009 or any(np.linalg.norm(C-start)<=.62*min(r0,rad) for start,r0,_,_ in used):continue
        e=f['N'][i];v=rr[k][i,:,j]@f['T'][i];v/=np.linalg.norm(v)
        used.append((C,rad,e,v))
        if len(used)>=op['regions']:break
    return used


class Quadratic:
    """One scalar spatial displacement, independent of material coordinates."""
    def __init__(self,mode,C,e,v,r):
        self.mode,self.C,self.e,self.v,self.r=mode,np.asarray(C),np.asarray(e),np.asarray(v),float(r)

    def read(self,X,order=2):
        t=(X-self.C)/self.r;w=np.maximum(0,1-np.einsum('nd,nd->n',t,t))
        u=t@self.v;g0=np.zeros_like(t);M=np.zeros((3,3))
        if self.mode==0:q=np.ones(len(X))
        elif self.mode==1:
            q=u;g0[:]=self.v
        elif self.mode==2:
            q=.5*u*u;g0=u[:,None]*self.v;M=np.outer(self.v,self.v)
        else:raise ValueError('Unexpected physical potential degree')
        f=self.r**2*w**5*q
        if order==0:return (f,)
        g=self.r*((w**5)[:,None]*g0-(10*w**4*q)[:,None]*t)
        if order==1:return f,g
        cross=t[:,:,None]*g0[:,None,:]+g0[:,:,None]*t[:,None,:]+q[:,None,None]*np.eye(3)
        h=(w**5)[:,None,None]*M-(10*w**4)[:,None,None]*cross+(80*w**3*q)[:,None,None]*(t[:,:,None]*t[:,None,:])
        return f,g,h


def group_fields(groups):
    fields=[];owners=[]
    for j,(C,r,e,v) in enumerate(groups):
        w=np.cross(e,v);w/=np.linalg.norm(w);diag=(v+w)/np.sqrt(2)
        for mode,d in ((0,v),(1,v),(1,w),(2,v),(2,w),(2,diag)):
            fields.append(Quadratic(mode,C,e,d,r));owners.append(j)
    return fields,np.array(owners)


def active(f,X):
    return np.flatnonzero(np.sum((X-f.C)**2,axis=1)<f.r*f.r)


def upward_root(x,bits=72):
    if x<0:raise ArithmeticError('Negative squared norm')
    if not x:return Q(0)
    # Return an exact rational upper bound, including the square case.
    den=1<<bits;v=isqrt((x.numerator*den**2)//x.denominator)
    if Q(v*v,den**2)<x:v+=1
    return Q(v,den)


def cert(groups,fields,owners,c):
    # Norm the actual sum of scalar potentials per support before combining the
    # supports. All coefficients and coordinates below are exact dyadic inputs.
    assert Q(1,11)*Q(10,11)**10<Q(3,16)**2
    assert 16*Q(3,11)**3*Q(8,11)**8<Q(3,16)**2 and 36*Q(1,2)**11<Q(3,16)**2
    assert 2*Q(8,11)**4<1 and Q(10,3)*Q(8,9)**4<Q(21,10)
    weights=[]
    for j,(_,radius,axis,_) in enumerate(groups):
        const=Q(0);linear=[Q(0)]*3;quad=[[Q(0)]*3 for _ in range(3)]
        for i in np.flatnonzero(owners==j):
            f=fields[i];z=Q(float(c[i]));v=list(map(lambda t:Q(float(t)),f.v))
            if f.mode==0:const+=z
            elif f.mode==1:linear=[a+z*b for a,b in zip(linear,v)]
            elif f.mode==2:
                for k in range(3):
                    for l in range(3):quad[k][l]+=z*v[k]*v[l]
            else:raise ValueError('Invalid compact polynomial')
        ln=upward_root(sum(x*x for x in linear));qn=upward_root(sum(x*x for row in quad for x in row))
        en=upward_root(sum(Q(float(x))**2 for x in axis));weights.append(Q(float(radius))*en*(Q(21,10)*abs(const)+ln+Q(3,16)*qn))
    centers=[[Q(float(x)) for x in center] for center,_,_,_ in groups];r=[Q(float(rad)) for _,rad,_,_ in groups]
    adj={i:{j for j,b in enumerate(centers) if j!=i and sum((x-y)**2 for x,y in zip(a,b))<=(r[i]+r[j])**2} for i,a in enumerate(centers)}
    def clique(nodes,current,best):
        # Every simultaneous nonzero set of fields occurs in a clique of this graph.
        left=sum(weights[i] for i in nodes)
        for k,i in enumerate(nodes):
            if current+left<=best:break
            best=max(best,current+weights[i]);tail=[j for j in nodes[k+1:] if j in adj[i]]
            if tail:best=clique(tail,current+weights[i],best)
            left-=weights[i]
        return best
    order=sorted((i for i,w in enumerate(weights) if w),key=lambda i:weights[i],reverse=True)
    return Q(1)-clique(order,Q(0),Q(0))


def apply(W,N,fields,owners,c):
    X=W[0];Y=W.copy()
    J=np.broadcast_to(np.eye(3),(len(X),3,3)).copy();used=np.zeros(len(X),bool)
    for j in np.unique(owners):
        slots=np.flatnonzero(owners==j);F=fields[slots[0]];ids=active(F,X)
        if not len(ids):continue
        q=np.zeros(len(ids));g=np.zeros((len(ids),3));h=np.zeros((len(ids),3,3))
        for i in slots:
            if c[i]:
                a,b,d=fields[i].read(X[ids]);q+=c[i]*a;g+=c[i]*b;h+=c[i]*d
        e=F.e;used[ids]=True;J[ids]+=e[None,:,None]*g[:,None,:]
        dq=np.einsum('nid,nd->ni',W[1:3,ids].transpose(1,0,2),g)
        Y[0,ids]+=q[:,None]*e;Y[1,ids]+=dq[:,0,None]*e;Y[2,ids]+=dq[:,1,None]*e
        for v,i,k in ((3,1,1),(4,1,2),(5,2,2)):
            dd=np.sum(W[v,ids]*g,axis=1)+np.einsum('ni,nij,nj->n',W[i,ids],h,W[k,ids])
            Y[v,ids]+=dd[:,None]*e
    nnew=N.copy()
    if used.any():
        m=np.linalg.solve(J[used].transpose(0,2,1),N[used,:,None])[:,:,0]
        nnew[used]=m/np.linalg.norm(m,axis=1)[:,None]
    return Y,nnew


def check_intersecting_jets():
    """Check a two-axis active intersection through position, tangent, Hessian, and normal."""
    X=np.array([.16,-.11,.19])
    P=np.array([1.,.1,.2]);U=np.array([-.2,.9,.14]);N=np.cross(P,U);N/=np.linalg.norm(N)
    A=np.array([.29,-.07,.18]);B=np.array([.15,-.11,.3]);D=np.array([-.36,.13,.09])
    W=np.stack((X,P,U,A,B,D))[:,None,:]
    groups=[(np.array([.02,-.07,.02]),.57,np.array([1.,.2,-.1]),np.array([.3,-.7,.1])),
            (np.array([.01,-.19,.21]),.49,np.array([-.2,.3,1.]),np.array([.5,.15,.9]))]
    fields,owners=group_fields(groups)
    c=np.array([.003,-.004,.001,.13,-.11,.04,-.002,.004,.005,-.18,.07,.11])
    if not 0<cert(groups,fields,owners,c)<1:raise ArithmeticError('Invalid overlapping signed-speed fixture')
    Y,normal=apply(W,N[None,:],fields,owners,c)
    def point(s,t):
        x=X+s*P+t*U+.5*s*s*A+s*t*B+.5*t*t*D
        return x+sum((ci*f.read(x[None,:],0)[0][0]*f.e for ci,f in zip(c,fields)),np.zeros(3))
    h=2.**-13;origin=point(0,0)
    fd=np.stack((origin,(point(h,0)-point(-h,0))/(2*h),(point(0,h)-point(0,-h))/(2*h),
        (point(h,0)+point(-h,0)-2*origin)/h**2,
        (point(h,h)-point(h,-h)-point(-h,h)+point(-h,-h))/(4*h*h),
        (point(0,h)+point(0,-h)-2*origin)/h**2))
    err=np.max(abs(fd-Y[:,0]),axis=1)
    expected=np.cross(Y[1,0],Y[2,0]);expected/=np.linalg.norm(expected)
    if err.max()>2e-6 or abs(normal[0]-expected).max()>2e-12:raise ArithmeticError(('Invalid full overlapping jet',err.tolist()))
    return err.tolist()


def mesh_step(M,fields,owners,co):
    x=M['X'];n=M['N'];sg=np.where(x[:,2]<0,-1.,1.);mirror=np.stack([np.ones_like(sg),np.ones_like(sg),sg],axis=1)
    # The body is the mirror double of its registered upper half, so use the reflected upper-half ambient field at negative heights.
    xx=x*mirror;nn=n*mirror;W=np.zeros((6,len(x),3));W[0]=xx
    Y,N=apply(W,nn,fields,owners,co);return Y[0]*mirror,N*mirror,M['F']


gradients=parent.gradients
measured=parent.measured


def model(D,Ms,frames,fields,op,grp,j,it,out):
    F,R,U,gm,ds=zip(*frames);n=len(fields);A=[];b=[];all_da=[]
    B=max(abs(f['K']).max() for f in F)
    def add(a,v,t=0):
        a=np.atleast_2d(a);A.append(np.column_stack((a,np.full(len(a),t))));b.extend(np.broadcast_to(v,len(a)))
    for d,M,f,r,v,mu,am in zip(D,Ms,F,R,U,gm,ds):
        kg,gr,da,sp=gradients(d,M,f,r,v,mu,am,fields);all_da.append(da);k=f['K']
        ids,jj=np.where(abs(k)>B-.15);add(np.sign(k[ids,jj,None])*kg[ids,jj],B-abs(k[ids,jj]),1)
        old=abs(k).max()
        ids,jj=np.where(abs(k)>old-.12);add(np.sign(k[ids,jj,None])*kg[ids,jj],max(old,1/op['r'])+.0008-abs(k[ids,jj]))
        a,g=np.where(abs(mu)>abs(mu).max()-.095)
        add(np.sign(mu[a,g,None])*gr[a,g],abs(mu).max()+.00035-abs(mu[a,g]))
        ar=measured(d,M,am);cap=abs(ar)+.000015
        add(da,cap-ar);add(-da,cap+ar);add(sp,M['ratios'].max()+.00009-M['ratios'])
    # Keep the primary two fine registered area errors in their present common direction.
    for idx in (1,5,7):
        ar=measured(D[idx],Ms[idx],ds[idx]);f=F[idx]
        da=all_da[idx]
        if abs(ar[1])>5e-5:add(np.sign(ar[1])*da[1],0.)
    A=np.vstack(A);b=np.array(b);res=linprog(np.r_[np.zeros(n),-1.],A_ub=A,b_ub=b,
        bounds=[(-op['bound'],op['bound'])]*n+[(0,.28)],method='highs-ds')
    np.savez_compressed(out/f'focal-peak-model-{j}-{it}-{grp}.npz',A=A,b=b,coeff=res.x if res.success else [],status=res.message)
    if not res.success or res.x[-1]<1e-6:return None
    target=.88*res.x[-1]
    small=np.column_stack((A[:,:-1],np.zeros(len(A))))
    coupling=np.vstack((np.eye(n),-np.eye(n)))
    rows=np.vstack((small,np.column_stack((coupling,-np.ones(2*n)))))
    rhs=np.r_[b-A[:,-1]*target,np.zeros(2*n)]
    short=linprog(np.r_[np.zeros(n),1.],A_ub=rows,b_ub=rhs,
        bounds=[(-op['bound'],op['bound'])]*n+[(0,op['bound'])],method='highs-ds')
    proposal=short.x[:n] if short.success else res.x[:n]
    np.savez_compressed(out/f'focal-peak-short-direction-{j}-{it}-{grp}.npz',coeff=proposal,target=target,success=short.success)
    return proposal


def main(cfg,src,out):
    op=cfg['focal_area'];beg=time.perf_counter();history=[]
    def emit(tag,**kw):
        d=dict(tag=tag,seconds=time.perf_counter()-beg,**kw);history.append(d)
        (out/'summary.json').write_text(json.dumps(history,allow_nan=False))
        print('REGISTERED_OVERLAPPING_FOCAL',tag,json.dumps(d,allow_nan=False),flush=True)
    emit('overlap_jet_audit',six_trace_difference=check_intersecting_jets())
    for j in op['times']:
        hard=area.read(src,f'closed-shape-hard-{j}.npz');H=(hard['X'],hard['N'])
        if H[0][:192*29,2].max()>=.049:raise ValueError('The shape support could enter the lower donor')
        D=[];Ms=[];frames=[];fixed=[]
        for k in range(8):
            ref=area.read(src,f'facewise-new-reference-closed-0-{k%2}.npz')
            fixed.append(dict(lower=ref['CR'],upper=ref['P1']))
            if str(j) in op['parents'] and k<6:
                parent_stage=op['parents'][str(j)]
                d=area.read(src,f'physical-focal-world-{j}-{parent_stage}-{k}.npz')
                M=area.read(src,f'physical-focal-mesh-{j}-{parent_stage}-{k}.npz')
            elif k<4:
                d=area.read(src,f'whole-area-physical-world-{j}-{k}.npz')
                M=area.read(src,f'whole-area-physical-mesh-{j}-{k}.npz')
            else:
                d=area.read(src,(f'fourth-{j}-{k%2}.npz' if k>=6 else f'actual-material-pullback-{j}-0-{k%2}.npz'))
                if not all(np.array_equal(d[key],D[k%2][key]) for key in ('x','u')) or np.max(abs(d['reference_G']-D[k%2]['reference_G']))>1e-12:
                    raise ValueError('Source samples differ in their material parameters or initial metric')
            d['pl_reference']=area.pl(ref['X'],ref['F'])
            P=physical(d['W'],d['N'],d['reference_G'])
            if np.max(abs(P[0]['G']-d['G']))>2e-8 or np.max(abs(P[0]['II']-d['II']))>2e-8:
                raise ValueError('Saved complete six-jet and signed forms disagree')
            if k>=6 or (k>=4 and str(j) not in op['parents']):
                orient=old.orientation(frames[k%2][0])*old.orientation(P[0])
                if orient<0:P=physical(d['W'],-d['N'],d['reference_G'])
                if k>=6:
                    for name in op['carry_fields'].get(str(j),[]):
                        K=area.read(src,name)
                        ff=[old.field.Field(int(m),C,e,v,float(r),(0,1)) for m,C,e,v,r in zip(K['mode'],K['center'],K['direction'],K['tangent'],K['radius'])]
                        WW,NN=apply(d['W'],P[0]['N'],ff,K['owner'],K['coeff']);d['W']=WW;P=physical(WW,NN,d['reference_G'])
                d.update({s:P[0][s] for s in ('G','II','K','N')})
                waist=int(np.sum(abs(Ms[k%2]['X'][:,2])<1e-13))
                if not waist or 192%waist:raise ArithmeticError('Missing closed waist resolution')
                X,N,F,meta=old.middle.spectra.surface.build(d,hard,192,29,192//waist)
                M=old.middle.shape_mesh(X,N,F,fixed[k],op['load_count'])
            D.append(d);Ms.append(M);frames.append(P)
        for it in range(op['steps']):
            FF=[f[0] for f in frames];rays=[f[1] for f in frames]
            B=np.array([abs(f['K']).max() for f in FF]);G=np.array([abs(f[3]).max() for f in frames])
            A=np.array([measured(d,m,p[4]) for d,m,p in zip(D,Ms,frames)])
            S=np.array([m['ratios'].max() for m in Ms]);ball0=contacts(FF,H,op['r']);accepted=False
            emit('baseline',index=j,iteration=it,peak=B.tolist(),area=A.tolist(),gram=G.tolist(),signed_ball=ball0.tolist(),spectrum=S.tolist(),extrema=old.extrema(FF,D))
            for grp,radius in enumerate(op['radii']):
                groups=cluster(FF,rays,H,op,radius)
                if not groups:continue
                fields,owners=group_fields(groups)
                c=model(D,Ms,frames,fields,op,grp,j,it,out)
                if c is None:
                    emit('empty_direction',index=j,iteration=it,radius=radius);continue
                for alpha in (1.,.65,.36,.16,.07,.025):
                    co=alpha*c;speed=cert(groups,fields,owners,co)
                    if speed<=0:continue
                    wns=[apply(d['W'],f['N'],fields,owners,co) for d,f in zip(D,FF)]
                    trial=[physical(w,n,d['reference_G']) for (w,n),d in zip(wns,D)]
                    pp=np.array([abs(f[0]['K']).max() for f in trial]);gg=np.array([abs(f[3]).max() for f in trial])
                    pts=[mesh_step(m,fields,owners,co) for m in Ms]
                    ar=np.array([measured(d,dict(X=p[0],F=p[2]),f[4]) for d,p,f in zip(D,pts,trial)])
                    ok=(pp.max()<B.max()-.0001 and np.all(pp<=np.maximum(B,1/op['r'])+.0015) and np.all(gg<=G+.0007)
                          and np.all(abs(ar)<=abs(A)+.000035) and abs(ar[[1,5,7],1]).mean()<=abs(A[[1,5,7],1]).mean()+.000015)
                    bb=None;ss=None
                    if ok:
                        bb=contacts([f[0] for f in trial],H,op['r']);ok=np.all(bb<=np.maximum(0,ball0+1.5e-7))
                    if ok:
                        new_m=old.middle.systems(pts,fixed,op['load_count']);ss=np.array([m['ratios'].max() for m in new_m])
                        ok=np.all(ss<=S+.0002) and ss.max()<=S.max()+.0001
                    emit('trial',index=j,iteration=it,radius=radius,alpha=alpha,peak=pp.tolist(),gram=gg.tolist(),area=ar.tolist(),
                            lower_speed=float(speed),ball=None if bb is None else bb.tolist(),spectrum=None if ss is None else ss.tolist(),accepted=bool(ok))
                    if not ok:continue
                    np.savez_compressed(out/f'accepted-physical-focal-{j}-{it}.npz',center=np.stack([v.C for v in fields]),
                        radius=[v.r for v in fields],direction=np.stack([v.e for v in fields]),tangent=np.stack([v.v for v in fields]),mode=[v.mode for v in fields],
                        owner=owners,coeff=co,lower_speed=str(speed),index=j,time=cfg['shared_read']['times'][j])
                    for k,(d,p,(w,n),m) in enumerate(zip(D,trial,wns,new_m)):
                        d.update(W=w,**{s:p[0][s] for s in ('N','II','G','K')})
                        np.savez_compressed(out/f'physical-focal-world-{j}-{it}-{k}.npz',**{key:v for key,v in d.items() if key!='pl_reference'})
                        np.savez_compressed(out/f'physical-focal-mesh-{j}-{it}-{k}.npz',**m)
                    frames=trial;Ms=new_m;accepted=True
                    break
                if accepted:break
            if not accepted:break
    emit('complete',accepted=[v.name for v in sorted(out.glob('accepted-physical-*.npz'))])

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
