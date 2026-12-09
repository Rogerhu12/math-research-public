"""Price the actual combined R607 quintic/parameter coefficient errors in both common forms."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

from material_terminal_moments import Bank, Border
from r508_material_scalar import Ball
from r596_full_physical_trial_load import design, rhs_inputs
from r596_joined_physical_load import COEFF, SPAN, choose, high, poly
from r596_selected_meridian_adjoint import gauss10
from r628_darboux_null_test_pairings import NODE_SHA, digest


UP=1+3.e-9
RESERVES=np.array((4.79154174e-10,2.43e-10))
ORDERS=np.arange(355)
MASS=np.where(ORDERS,.5,1.)


def unique(root,name):
    (result,)=list(root.rglob(name))
    return result


def open_model(root):
    b=Bank(list(root.rglob('rows.bin')),unique(root,'ritz-clock.json'),
           unique(root,'directional-head.json'))
    # The original preparation retains the old high-border zero file alongside
    # its measured replacement. Identify by the real old path, not sorted order.
    files=list(root.rglob('border.bin'))
    sets=[[],[]]
    for path in files:
        with path.open('rb') as stream:
            magic=stream.read(8)
        if magic==b'KWB00001':sets[0].append(path)
        elif magic==b'KWB09701' and 'spline-border-0-47935367082' not in path.parts:
            sets[1].append(path)
    if len(b.maps)!=24 or list(map(len,sets))!=[24,24]:
        raise ValueError(('original signed banks',len(b.maps),list(map(len,sets))))
    return b,[Border(sets[0],0,97),Border(sets[1],97,355)]


def weighted_controls():
    # The exact affine endpoints are +/- 1.699864e-7 in the original span.
    # Use Ball division and a decimal-enclosing numerator.
    r=Ball(1.699864e-7,1.e-22)/Ball(SPAN)
    a=(1-r)/2;b=(1+r)/2
    bloom=[[(1-u)*(1-v),u*(1-v)+(1-u)*v,u*v] for u,v in ((a,a),(a,b),(b,b))]
    out=[]
    for column in bloom:
        out.append(sum((Ball(COEFF[:,i])*x for i,x in enumerate(column)),Ball(np.zeros(5))))
    return out


def combine(v,control):
    return sum((v.at((Ellipsis,k))*control.at(k) for k in range(5)),Ball(0.))


def bounds(root,part,out):
    weight_path=unique(root/'weights','installed-weights.npz'); data=np.load(weight_path)
    nodes,principal=data['nodes'],data['principal']
    if principal.shape!=(4119,3) or len(nodes)!=4120:raise ValueError('original material weights')
    mem=__import__('io').BytesIO();np.save(mem,nodes)
    if hashlib.sha256(mem.getvalue()).hexdigest()!=NODE_SHA:raise ValueError('different material knots')
    if min(np.diff(nodes))<=0 or max(np.diff(nodes))>=.0797:raise ValueError('low derivative dual width')
    B,borders=open_model(root/'model')
    head=B.head;grid=np.array(head['grid'])
    yy,dp,dq,bp=design(root/'five',grid,head['anchor'])
    controls=weighted_controls()
    params=np.stack([[combine(Ball(bp[:,k]),c).mag() for k in range(2)] for c in controls])*UP
    points=np.unique(np.r_[nodes,B.starts, B.clock[:,0], grid, borders[0].starts,borders[1].starts])
    x,w=gauss10()
    weights=choose(w,(slice(None),0,0)).mag()*UP
    g=choose(x,(slice(None),slice(None),0))
    lo,hi=4119*part//8,4119*(part+1)//8
    # For each cell, reserve, control, and the fields, parameter and joined
    # models. Each quantity accumulates squared dual norm, not a signed load.
    result=np.zeros((hi-lo,2,3,3))
    ordinary=np.zeros((hi-lo,3,3))
    for elt in range(lo,hi):
        l,r=nodes[elt:elt+2]
        intervals=points[np.searchsorted(points,l):np.searchsorted(points,r)+1]
        common=(principal[elt][None,:]/34.+RESERVES[:,None])*(1-3e-12)
        allw=np.vstack((common,np.ones((1,3))))
        store=np.zeros((3,3,3))
        for u,v in zip(intervals[:-1],intervals[1:]):
            ds=Ball(v)-u; du=ds.mag()*UP
            def loc(a,b,t):
                return ((Ball(u)-a)+(Ball(v)-b)+ds*t)/(Ball(b)-a)
            k=np.searchsorted(grid,u,'right')-1;iz=np.searchsorted(B.starts,u,'right')-1
            ic=np.searchsorted(B.clock[:,0],u,'right')-1
            bl,br,ed,es,ea,ev,e4,e5,e6,_=B.rows[iz][0]
            cl=B.clock[ic];t=loc(cl[0],cl[1],g)
            if v>min(br,cl[1],grid[k+1]):raise ValueError('unresolved coefficient breakpoint')
            f,ft=rhs_inputs(yy,dp,dq,Ball(grid[k+1])-grid[k],k,(loc(grid[k],grid[k+1],x)+1)/2)
            z=loc(bl,br,g);raw=B.data(iz)
            ch=[poly(raw[:,j,:355],z).mag()*UP for j in (4,5,6)]
            gp=poly(cl[3:6],t).mag()[:,0]*UP; gg=poly(cl[7:10],t).mag()[:,0]*UP
            kw=[]
            for bd in borders:
                ii=np.searchsorted(bd.starts,u,'right')-1
                ll,rr,ee,*_=bd.rows[ii]
                if not ll<=u<v<=rr:raise ValueError('unresolved frozen border')
                kw.append(ee)
            def rms(a):return np.sqrt(np.maximum(0.,weights@(a*a)/2))*UP
            def angular(a,w):
                return np.sqrt(np.sum(a*a*w,axis=1))*UP
            for col,c in enumerate(controls):
                F=combine(f,c).mag()*UP; T=combine(ft,c).mag()*UP
                v0=rms(angular(F,MASS[:47]))
                vt=rms(angular(T,MASS[:47]))
                va=rms(angular(F,MASS[:47]*(3*ORDERS[:47])**2))
                field=np.array((ed*vt+es*va,es*vt+ea*va,ev*v0))
                ep=params[col,0]*(rms(gp)*e4+cl[6]*(rms(angular(ch[0],1/MASS))+e4))/16
                for j,(wt,wa,wv) in enumerate(allw):
                    wk=wv+wa*(3*ORDERS)**2
                    # The seven-channel bank bounds e5,e6 in the ordinary
                    # all-angle norm; min(wv,wa) also covers an H^-1 value norm.
                    fac=np.sqrt(min(wv,wa))
                    evp=(rms(gg)*e5/fac+rms(gp)*e6/fac+cl[10]*(
                        rms(angular(ch[1],1/(MASS*wk)))+e5/fac)+cl[6]*(
                        rms(angular(ch[2],1/(MASS*wk)))+e6/fac))*params[col,0]/16
                    evk=params[col,1]*np.hypot(kw[0]/np.sqrt(wv),kw[1]/np.sqrt(wv+wa*291**2))
                    A=field/np.sqrt((wt,wa,wv))
                    P=np.array((ep/np.sqrt(wt),0.,evp+evk))
                    store[j,col]+=du*np.array((A@A,P@P,(A+P)@(A+P)))*UP
        result[elt-lo]=store[:2]*UP;ordinary[elt-lo]=store[2]*UP
    if not np.isfinite(result).all():raise ValueError('nonfinite model budget')
    out.mkdir(parents=True,exist_ok=True)
    path=out/f'physical-model-{part}.npz'
    np.savez_compressed(path,first=lo,end=hi,nodes=nodes[lo:hi+1],reserve=RESERVES,
                        model2=result,ordinary2=ordinary,absParams=params)
    print('COMBINED_MERIDIAN_MODEL',json.dumps(dict(first=lo,end=hi,sha=digest(path),
          common=np.sqrt(result.sum(axis=0)*UP).tolist(),
          ordinary=np.sqrt(ordinary.sum(axis=0)*UP).tolist(),
          maximumCell=float(np.max(np.diff(nodes))))),flush=True)


def join(root,out):
    parts=sorted(root.rglob('physical-model-*.npz'))
    if len(parts)!=8:raise ValueError('missing physical model pieces')
    sq=[];old=[];meta=[]
    for i,path in enumerate(parts):
        d=np.load(path)
        if (int(d['first']),int(d['end']))!=(4119*i//8,4119*(i+1)//8):
            raise ValueError('incorrect ranges')
        sq.append(d['model2']);old.append(d['ordinary2']);meta.append(digest(path))
    a=np.vstack(sq);b=np.vstack(old)
    price=np.sqrt(a.sum(axis=0)*UP)*UP
    order=np.sqrt(b.sum(axis=0)*UP)*UP
    # Common less ordinary is never inferred. Both include independent source
    # changes; choose either proven price at the final assembly.
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'all-physical-model-errors.npz',model2=a,ordinary2=b,reserve=RESERVES)
    report=dict(common=price.tolist(),ordinary=order.tolist(),pieceSHA=meta)
    (out/'combined-model-errors.json').write_text(json.dumps(report)+'\n')
    print('ALL_COMBINED_MERIDIAN_MODEL',json.dumps(report),flush=True)


if __name__=='__main__':
    if sys.argv[1]=='join':join(Path(sys.argv[2]),Path(sys.argv[3]))
    else:bounds(Path(sys.argv[2]),int(sys.argv[3]),Path(sys.argv[4]))
