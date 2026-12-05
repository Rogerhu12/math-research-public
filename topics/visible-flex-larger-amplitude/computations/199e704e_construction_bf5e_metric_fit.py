"""Fit the three measured radial controls and the 134 measured physical and polar columns."""
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import clarabel

import sys
R=Path(sys.argv[1]).resolve()
read=lambda p:json.loads(Path(p).read_bytes())
pack=[read(R/f"cap-columns/column-{i}.json") for i in range(134)]
old=read(R/"spatial/response.json")
assert old['field_sha256']=='e3b2951e48005dd22f682248101c15c9fa22447ff720a7af0c16b9dc8a083c8f'
assert all(q['i']==i and q['relative']<1e-6 and q['raw']=='6749ecb8fdc11d6ca96612ab825f48f7d6cb53218ae0f4f1e653a00589d9def4' for i,q in enumerate(pack))
names=[x['col'][0]+str(x['col'][1]) for x in pack[6:]]
units=np.array([x['unit'] for x in pack]);pu=np.array([2e-5,5e-5,5e-5,5e-5,5e-5,1e-8])
n=134
pad=lambda a:np.pad(a,[(0,0)]*(a.ndim-1)+[(6,0)])
seq=[old['endpoint']['columns'].index(x) for x in names]
U=units[6:];oldn=old['endpoint']
orig={'hard':np.array(oldn['base'])[48:],'G':np.array([oldn['gap']])}
dorig={'hard':pad(np.array(oldn['J'])[48:,seq]*U),'G':pad(np.array(oldn['gapJac'])[seq][None,:]*U)}
for k,b in pack[0]['baseline'].items():
    orig[k]=np.array(b);dorig[k]=np.array([q['D'][k] for q in pack]).T
cart=np.load(R/'spatial/cartesian-response.npz')
for j in range(6):
    key='shoulder'+str(j);orig[key]=cart['base'][j,::4,:].ravel()
    dorig[key]=pad((cart['jacobian'][j,::4,:][...,seq]*(U/np.asarray(old['units'])[seq])).reshape(-1,128))
def observed(key):
    controls=R/'prev'/'repair-plan'/key;path=R/'returned'/key
    guard=read(controls/'selected/nonlinear-cone.json')
    cap=read(path/'cap/cartesian.json');cd=read(path/'cap/edge.json')
    f=read(path/'shoulder/field.json');body=read(path/'shoulder/direct-jets.json')
    assert guard['raw']==cap['identity']['canonical']==f['binding']['raw']==body['curve']
    assert f['binding']['radial_rule']==f['field']['radial_rule']=='lobatto6'
    assert len(f['field']['dense'])+1==len(f['field']['grid'])==298
    q=f['field']['final'];v={'G':np.array([q['gap']]),'hard':np.r_[q['right'],q['mean']]}
    e=(np.array(body['final'])-np.array(body['target']))[::4];e[:,0,2]-=body['dz']
    for j in range(6):v['shoulder'+str(j)]=e[:,j].ravel()
    for side in ('inner','outer'):
        v[side+'dn']=np.array(cd[side+'_slope_difference'])
        x=np.array(cap['sides'][side]['baseline'])[::8]
        for j in range(6):v[side+str(j)]=x[:,j].ravel()
    x=np.array(read(controls/'model.json')['candidates'][0]['coordinates'])*float((controls/'selected/fraction').read_text())
    x[:6]*=pu/units[:6]
    return guard['raw'],v,x

_,bv,bx=observed('balanced');curve,gv,gx=observed('gain')
Y=np.column_stack((bx,gx));L=np.linalg.pinv(Y,rcond=1e-11)
J={}
for k,m in dorig.items():
    known=np.column_stack((bv[k]-orig[k],gv[k]-orig[k]))
    J[k]=m+(known-m@Y)@L
    assert np.abs(J[k]@Y-known).max()<5e-10
# Full cap and all its data stay fixed under a compact change of the shoulder metric.
rd=R/'radial';source=read(rd/'zero.json')
assert source['canonical']==curve and source['K']==18
runit=np.array([.012,.004,.002]);rindex=[0,1,6]
def radial_obs(w,k):
    if k=='G':return np.array([w['G']])
    if k=='hard':
        s=np.array(w['endpoint']);return np.r_[s[:18],np.zeros(30),s[-1]]
    if k.startswith('shoulder'):
        return np.array(w['cartesian'])[:,int(k[-1]),:].ravel()
    return np.zeros_like(gv[k])
for k in J:
    cols=[]
    for i,u in zip(rindex,runit):
        p=read(rd/('p'+str(i)+'.json'));m=read(rd/('m'+str(i)+'.json'))
        cols.append((radial_obs(p,k)-radial_obs(m,k))*u/.0003)
    J[k]=np.column_stack((J[k],*cols))
n=137
g=J['G'][0]
cn=read(R/'cone-8725.json');assert cn['raw']==curve and cn['mode_order']==names and cn['n']==2048
cp=np.pad(pad(np.array(cn['cols'])[:,::2].transpose(1,2,0).reshape(-1,128)),((0,0),(0,3)))
# Each measured jet is a three-vector. Include all vector RMS rows and additionally
# protect the signed magnitude at every near-maximal ray of each significant jet.
w=[];v=[];guard=[];capb=[]
for k,b in gv.items():
    if k=='G':continue
    m=J[k]
    if k=='hard':scale=max(abs(b))*.18
    elif k.endswith('dn'):scale=max(np.linalg.norm(b)/np.sqrt(len(b)),2e-5)
    else:
        j=int(k[-1]);vec=b.reshape(-1,3);jac=m.reshape(-1,3,n)
        rr=np.linalg.norm(vec,axis=1);peak=np.max(rr)
        floor=[6e-6,1.5e-4,1e-5,4e-4,2e-4,5e-5][j]
        scale=max(np.linalg.norm(vec)/np.sqrt(len(vec)),floor)
        if not (k.startswith('inner') and j in (0,2,5)):
            for i in np.where(rr>.85*peak)[0][::4]:
                guard.append((vec[i]@jac[i])/(max(rr[i],1e-35)*max(peak,floor)))
                capb.append(1.01-rr[i]/max(peak,floor))
    w.append(m/(scale*np.sqrt(len(b))));v.append(b/(scale*np.sqrt(len(b))))
hh=np.vstack((J['hard'],J['outerdn'][:7]));rhs=np.r_[gv['hard'],gv['outerdn'][:7]]
wins=np.r_[np.full(49,max(abs(gv['hard']))),np.maximum(abs(gv['outerdn'][:7]),.0001)]
hn=hh/wins[:,None];vn=rhs/wins
reg=np.r_[np.full(6,.30),[.22+.12*(int(x[1:])/12)**1.2 for x in names],np.full(3,.24)]
A=np.vstack(w+[np.diag(reg)]);b=np.r_[np.concatenate(v),np.zeros(n)]
P=A.T@A;q=A.T@b;scale=max(abs(P).max(),abs(q).max());P=P/scale+1e-10*np.eye(n);q=q/scale
T=np.vstack((np.eye(n),-np.eye(n),cp,-cp,hn,-hn,np.array(guard)))
d=np.r_[np.full(2*n,1),np.full(len(cp)*2,.24),1-vn,1+vn,capb]
tv=np.r_[np.zeros(2*n+2*len(cp)),np.ones(2*len(hn)),np.zeros(len(guard))]
l=linprog(np.r_[np.zeros(n),-1],A_eq=np.c_[g[None,:],np.zeros(1)],b_eq=[0],A_ub=np.c_[T,tv],b_ub=d,
          bounds=[(None,None)]*n+[(0,1)],method='highs')
if not l.success:raise ValueError(l.message)
for tag,coef,frac in [('gain',.35,.45)]:
    alpha=coef*l.x[-1];rr=d-alpha*tv
    u=linprog(-g,A_ub=T,b_ub=rr,bounds=[(None,None)]*n,method='highs');assert u.success
    target=float(frac*g@u.x);gh=g/np.linalg.norm(g)
    M=sparse.csc_matrix(np.vstack((gh,T)));rhs=np.r_[target/np.linalg.norm(g),rr]
    cfg=clarabel.DefaultSettings();cfg.verbose=False;cfg.max_iter=280
    S=clarabel.DefaultSolver(sparse.triu(sparse.csc_matrix(P)).tocsc(),q,M,rhs,
       [clarabel.ZeroConeT(1),clarabel.NonnegativeConeT(len(T))],cfg);sol=S.solve();x=np.array(sol.x)
    assert np.max(T@x-rr)<2e-6 and abs(g@x-target)<1e-8
    p=R/'fit'/tag;p.mkdir(parents=True,exist_ok=True)
    (p/'model.json').write_text(json.dumps(dict(raw=curve,mode_order=names,units=U.tolist(),candidates=[dict(coordinates=np.r_[x[:6]*units[:6]/pu,x[6:134]].tolist())]),indent=2)+'\n')
    proposed=x[134:]*runit
    frozen=np.array([float.fromhex(t) for t in ('-0x1.1a0f14ab28754p-7','0x1.56d6ab89f7daep-10','0x1.c8bd263dc0728p-11')])
    report=dict(proposed_metric_controls=proposed.tolist(),frozen_metric_controls=frozen.tolist(),max_abs_difference=float(np.max(abs(proposed-frozen))),metric_index=rindex,raw=curve,target=tag,current_G=float(gv['G'][0]),dG=target,maxG=float(g@u.x),common=float(l.x[-1]),goal=float(alpha),jet_guards=len(guard),relative_guard=float(np.max(abs(cp@x))),energy_before=float(np.linalg.norm(b)),energy_after=float(np.linalg.norm(A@x+b)),subspace_singular=np.linalg.svd(Y,compute_uv=False).tolist(),state='secant forecast; nonlinear return required')
    (p/'receipt.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
