"""Join three signed physical shooting loads on the 4119-cell P6 mesh."""
from pathlib import Path
import argparse
import ast
import hashlib
import json
import numpy as np
from material_terminal_moments import Bank, Border
from r508_material_scalar import Ball
from r596_full_physical_trial_load import stack
from r596_selected_meridian_adjoint import gauss10

SPAN=2.171e-7
COEFF=np.array([[1,1,1],[-SPAN,0.,SPAN],[1.,-.5,0.],[0.,2.,0.],[0.,-.5,1.]])
PART_SHA="67d57ab791be234902717aafe47de340bbb5d05e429c81e91e257259b7556bca dd8609d132e82e1c71073efec512ef6b927c751c88e86490fd80db5125204690 46bb0440ed80bcbb76ff94f31cbb29fcfac292db41104982a876ba7ce9f5e08a 8e681d54265cc766dc7abd0d2fac2fed5c794ff35d9163241cb4b81e4e104496 4475dc5b0af7288652094d72bad81305494605b98a84dc7164ebe10a31adbb1b 9bd0296084ae4d3f69f37aef53e309cdf942715a5d8c92b0206dc5a2d2a7193a ebbcb1c42ee3c8c27f77db27dcec15e517028f89f565fc16694f45d471388044 277b3710b933fdf551cd8ff110945745f2ffaf6668bf3cca2202dc8de9d58ec4".split()
BODY_SHA="43ea3d17e48d3889f087131459bc7b76bbf0d0de6d6963b0217bf7910f6ba09a 7303daad35e1c51d20ec7a5b174f82034f8cb5c43938936b17aca201c9a0eeb9 27af9a34c596052ca0e76d604b28c367f8c0c03444c7a47aabac447d218eb45a".split()
SIDES=(.225620999,.143429934)
CUT_MEAN=(-.000035918233789,-.000004099098897)
MAT='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'

def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def high(x):return x.mag()*(1+2e-12)+1e-150

def poly(coeff,t):
    v=Ball(coeff[-1])
    for z in reversed(coeff[:-1]):v=v*t+z
    return v

def choose(v,axis):return Ball(v.c[axis],np.broadcast_to(v.r,v.c.shape)[axis])

def test_basis(x,h):
    leg=[Ball(np.ones_like(x.c)),x]
    for k in range(2,7):leg.append(((2*k-1)*x*leg[-1]-(k-1)*leg[-2])/k)
    return ([(1-x)/2,(1+x)/2]+[(leg[k]-leg[k-2])/(2*k-1) for k in range(2,7)],
            [-Ball(np.ones_like(x.c))/h,Ball(np.ones_like(x.c))/h]+[2*b/h for b in leg[1:6]])

def arcs(root):
    banks=[]
    for sub,first,last in [('lo',0,97),('hi',97,355)]:
        files=[]
        for f in (root/sub).rglob('*'):
            if not f.is_file():continue
            with f.open('rb') as q:magic=q.read(8)
            if magic==(b'KWB00001' if first==0 else b'KWB09701'):
                if first!=0 and 'spline-border-0-47935367082' in f.parts:continue
                files.append(f)
        banks.append(Border(files,first,last))
    return banks

def params(nodes,B,bd,j0,j1):
    x,w=gauss10();x=choose(x,(slice(None),slice(None),0));w=choose(w,(slice(None),slice(None),0))
    nu=np.where(np.arange(355),.5,1.)
    omega=1+9*np.arange(355)**2
    model=np.zeros(2);errors=np.zeros(2);complement=np.zeros(2)
    records=[]
    ix=range(j0,j1)
    time=np.unique(np.r_[nodes[j0:j1+1],B.starts,B.clock[:,0],bd[0].starts,bd[1].starts])
    for elt in ix:
        L,R=nodes[elt:elt+2];h=Ball(R)-L
        slices=time[np.searchsorted(time,L):np.searchsorted(time,R)+1]
        moment=Ball(np.zeros((7,355,2)));square=np.zeros(2)
        for u,v in zip(slices[:-1],slices[1:]):
            seg=Ball(v)-u
            def co(a,b):return ((Ball(u)-a)+(Ball(v)-b)+seg*x)/(Ball(b)-a)
            iz=np.searchsorted(B.starts,u,'right')-1
            meta=B.rows[iz][0];a,b,e0,e1,e2,e3,e4,e5,e6,e7=meta
            k=np.searchsorted(B.clock[:,0],u,'right')-1;clock=B.clock[k]
            assert v<=min(clock[1],b)
            shape,der=test_basis(co(L,R),h)
            z=co(a,b);t=co(clock[0],clock[1])
            g1=poly(clock[3:6],t);g0=poly(clock[7:10],t)
            b0=B.data(iz)
            ch=[poly(b0[:,i,:355],z) for i in (4,5,6)]
            P=g1*ch[0]/16;Q=(g0*ch[1]+g1*ch[2])/16
            kw=[];ke=[]
            for bb in bd:
                k=np.searchsorted(bb.starts,u,'right')-1
                a,b,e,_,_=bb.rows[k];assert v<=b
                kw.append(poly(bb.data(k),co(a,b)));ke.append(e/np.sqrt(1+9*bb.first**2))
            K=Ball(np.concatenate([z.c for z in kw],axis=1),np.concatenate([np.broadcast_to(z.r,z.c.shape) for z in kw],axis=1))
            # Retained signed weak forcing at both clock endpoints and all bubbles.
            moment=moment+stack([stack([((P*d+Q*s)*w).sum(axis=0)*seg/2,
                                         (K*s*w).sum(axis=0)*seg/2],axis=-1) for s,d in zip(shape,der)])
            def rms(z,weight):
                return np.sqrt(high((z*z*w/weight).sum()/2))*(1+1e-13)
            a1=high((g1*g1*w).sum()/2)**.5;a0=high((g0*g0*w).sum()/2)**.5
            # Radius for the two original quadratic time profiles and for the
            # physical angular data, with their high component already in L2.
            eP=(a1*e4+clock[6]*(rms(ch[0],nu)+e4))/16
            eQ=(a0*e5+a1*e6+clock[10]*(rms(ch[1],nu*omega)+e5)+clock[6]*(rms(ch[2],nu*omega)+e6))/16
            model+=high(seg)*np.array([eP*eP+eQ*eQ,np.sum(np.square(ke))])*(1+3e-12)
            # Continuous complement, independent of a terminal solve. Retain
            # the stronger all-test omega weight wherever it wins.
            wq=np.maximum(omega,(11/high(h))**2)
            square+=high(seg)*np.array([2*(rms(P,nu)**2+rms(Q,nu*wq)**2),rms(K,nu*wq)**2])*(1+3e-12)
        weight=np.stack([nu*omega*high(h)/56]*2+[4*nu/(high(h)*(2*k-1)) for k in range(2,7)])
        errors+=np.sum(moment.r**2/weight[:,:,None],axis=(0,1))*(1+2e-11)
        complement+=square
        records.append(moment.c)
    return np.array(records),[np.sqrt(q)*(1+1e-10)+1e-135 for q in (errors,model,complement)]

def capdata(root):
    notes=Path(__file__).resolve().parents[1]
    base=(notes/'2026-12-07-e68bc6c3-R570-packed-material-response.py').read_text()
    old=ast.literal_eval(base.split('polar = ',1)[1].split('\n',1)[0])
    new=json.loads(next(root.rglob('material47-signed-caps.json')).read_text())
    assert new['state']==MAT
    center=np.zeros((2,355));radius=np.zeros((2,47))
    for e,rec in enumerate(new['rows']):
        b=[(a*1e-24,z*1e-24) for a,z in old[e]]
        b.extend((int(a)/2**128,int(z)/2**128) for a,z in rec['intervals'][1:])
        assert len(b)==47
        for j,(u,v) in enumerate(b):
            center[e,j]=(u+v)/2
            radius[e,j]=(v-u)/2+(abs(u)+abs(v))*3e-15+rec['primitiveRemainder']+1e-39
    return center,radius

def combo(a):
    return np.einsum('...i,ik->...k',a,COEFF,optimize=False)

def joint(root,part):
    paths=[next(root.rglob('field355-prices-'+str(i)+'.npz')) for i in range(8)]
    meta=[dict(np.load(p)) for p in paths]
    nodes=np.r_[np.concatenate([m['nodes'][:-1] for m in meta]),meta[-1]['nodes'][-1]]
    assert len(nodes)==4120 and all(meta[i]['nodes'][-1]==meta[i+1]['nodes'][0] for i in range(7))
    s,e=(4119*part//8,4119*(part+1)//8)
    assert np.array_equal(nodes[s:e+1],meta[part]['nodes'])
    m=meta[part];field=np.load(next(root.rglob('field355-'+str(part)+'.npy')),mmap_mode='r')
    assert hashlib.sha256(np.ascontiguousarray(field).tobytes()).hexdigest()==PART_SHA[part]
    bor=m['borders'].T@COEFF
    cut=combo(m['cut']);ac=combo(m['anchor'])
    caps,ru=capdata(root);edge=np.repeat(caps[:,:,None],3,axis=2)
    j=np.arange(47);nu=np.where(j,.5,1.)
    for side in range(2):
        edge[side,:47]+=SIDES[side]*(3*j*nu)[:,None]*cut[side]
        edge[side,0]+=CUT_MEAN[side]*cut[side,0]
    edge[1,0]+=-1.1896288443220617*.00000904277924989749*bor[0]/16
    gauge=np.stack([cut[0,0]-cut[1,0]+150339791332564632726461/2**128,
                   ((1-.43**2)*j*.43**np.maximum(0,j-1))@ac+29756493648893159442542/2**128])
    ref=[];names=['low','middle','high']
    for k,(minj,maxj) in enumerate([(0,24),(25,46),(47,354)]):
        f=next(p for p in root.rglob('body.bin') if 'material-source-band-'+names[k] in str(p))
        assert sha(f)==BODY_SHA[k]
        with f.open('rb') as q:assert q.read(8)==b'HBOD0355'
        ref.append(np.memmap(f,'<f8','r',8,(4119,7,maxj-minj+1))[s:e])
    # The physical shooting equations use +w^2 F J. HBOD0355 stores -w^2 F J.
    ref=np.concatenate(ref,axis=2)
    B=Bank(list(root.rglob('rows.bin')),next(root.rglob('ritz-clock.json')),next(root.rglob('directional-head.json')))
    assert B.head['state']==MAT
    par,fees=params(nodes,B,arcs(root),s,e)
    d=json.loads(next(root.rglob('full-d1-physical.json')).read_text())
    d1=np.load(next(root.rglob('full-d1-physical.npy')))
    assert d1.shape==(17,7,355) and np.array_equal(nodes[d['first']:d['end']+1],d['nodes'])
    arr=combo(field)-ref[:,:,:,None]+np.einsum('ijkp,pa->ijka',par,bor,optimize=False)
    size=np.einsum('ijkp,pa->ijka',abs(field),abs(COEFF),optimize=False)+abs(ref)[:,:,:,None]+np.einsum('ijkp,pa->ijka',abs(par),abs(bor),optimize=False)
    left=max(s,d['first']);right=min(e,d['end'])
    if left<right:
        term=d1[left-d['first']:right-d['first'],:,:,None]*COEFF[1]
        arr[left-s:right-s]+=term;size[left-s:right-s]+=abs(term)
    h=np.diff(nodes[s:e+1])[:,None];j=np.arange(355);modes=np.where(j,.5,1.)
    wt=np.stack([modes*h*(1+9*j*j)/56]*2+[4*modes/(h*(2*k-1)) for k in range(2,7)],axis=1)
    error=np.sqrt(np.sum(((size*3e-13+1e-140)**2)/wt[:,:,:,None],axis=(0,1,2)))*(1+2e-10)+1e-130
    out=root/('joint355-'+str(part)+'.npy');np.save(out,arr)
    low=np.sqrt(nu*np.sqrt(1+9*j[:47]**2))
    capFee=np.zeros(3)
    for side,(op,m0,refHigh) in enumerate([(.000088312,8.147e-8,2.590e-17),(.000016163,1.235e-9,1.002e-19)]):
        hfee=op*np.linalg.norm(low[1:,None]*cut[side,1:],axis=0)+m0*abs(cut[side,0])
        capFee+=1.000008*(hfee+np.linalg.norm(ru[side]/low)+refHigh/(1+9*47**2)**.25)
    capFee+=1.000008*1.71713e-8*abs(bor[0]/16)+1e-25
    receipt=dict(start=s,end=e,capFee=(capFee*(1+1e-10)).tolist(),fieldPart=PART_SHA[part],joint=sha(out),parameter=bor.tolist(),gauges=gauge.tolist(),
          capInput=cut.tolist(),referenceCapRadius=ru.tolist(),parameterFees=[p.tolist() for p in fees],
          assemblyError=error.tolist(),xi=COEFF[1].tolist())
    np.save(root/('joint-ends-'+str(part)+'.npy'),edge)
    (root/('joint355-'+str(part)+'.json')).write_text(json.dumps(receipt,separators=(',',':')))
    print('JOINT_PHYSICAL_LOAD',json.dumps({k:v for k,v in receipt.items() if k not in ('capInput','referenceCapRadius')}),flush=True)

def aggregate(root):
    from scipy.linalg import solveh_banded
    pieces=[json.loads(next(root.rglob('joint355-'+str(k)+'.json')).read_text()) for k in range(8)]
    ends=np.load(next(root.rglob('joint-ends-0.npy')))
    for k in range(1,8):
        assert np.array_equal(np.load(next(root.rglob('joint-ends-'+str(k)+'.npy'))),ends)
        assert pieces[k]['parameter']==pieces[0]['parameter'] and pieces[k-1]['end']==pieces[k]['start']
    out=np.lib.format.open_memmap(root/'joined-physical-body.npy',mode='w+',dtype='<f8',shape=(4119,7,355,3))
    for k,r in enumerate(pieces):
        x=next(root.rglob('joint355-'+str(k)+'.npy'))
        assert sha(x)==r['joint']
        out[r['start']:r['end']]=np.load(x,mmap_mode='r')
    out.flush()
    nodes=np.load(next(root.rglob('nodes.npy')))
    assert sha(next(root.rglob('nodes.npy')))=='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'
    h=np.diff(nodes);rhs=np.zeros((4120,47,3))
    rhs[:-1]+=out[:,0,:47];rhs[1:]+=out[:,1,:47];rhs[[0,-1]]+=ends[:,:47]
    diagnostics=np.zeros(3)
    for j in range(47):
        mass=1. if j==0 else .5;om=1+9*j*j
        d=mass*(1/h+om*h/3);off=mass*(-1/h+om*h/6)
        band=np.zeros((2,4120));band[0,:-1]+=d;band[0,1:]+=d;band[1,:-1]=off
        acts=rhs[:,j];trial=solveh_banded(band,acts,lower=True,check_finite=True)
        diagnostics+=np.sum(acts*trial,axis=0)
    if np.any(diagnostics<0):raise ArithmeticError('nonpositive diagnostic')
    diag=np.sqrt(diagnostics)
    xx=np.asarray(pieces[0]['parameter'])
    fees=np.sqrt(np.sum(np.asarray([r['parameterFees'] for r in pieces])**2,axis=0))*(1+1e-10)+1e-130
    ar=np.sqrt(np.sum(np.asarray([r['assemblyError'] for r in pieces])**2,axis=0))*(1+1e-10)+1e-130
    np.save(root/'joined-physical-cuts.npy',ends)
    report=dict(shape=list(out.shape),span=SPAN,body=sha(root/'joined-physical-body.npy'),
        cut=sha(root/'joined-physical-cuts.npy'),gauges=pieces[0]['gauges'],parameter=xx.tolist(),
        capFee=pieces[0]['capFee'],parameterFees=fees.tolist(),assembly=ar.tolist(),
        measuredLowNodalDual=diag.tolist(),retainedPhysicalParameterFees=(fees@abs(xx)*(1+1e-10)+1e-130).tolist(),
        normalization='positive shooting body; scaled eta and frozen kappa included; cut and gauge loads separate',
        weights=COEFF.tolist(),radialMesh='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff')
    (root/'joined-physical-load.json').write_text(json.dumps(report,separators=(',',':')))
    print('JOINED_PHYSICAL_LOAD',json.dumps(report),flush=True)
    if np.max(diag)>1e-14:raise ArithmeticError('signed physical low-load cancellation failed')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('part',type=int)
    args=p.parse_args()
    if args.part==-1:aggregate(args.root)
    else:joint(args.root,args.part)
