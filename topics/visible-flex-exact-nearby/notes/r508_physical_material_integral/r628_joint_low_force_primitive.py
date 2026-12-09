"""Directed common-primitive projection on the two main physical force cells."""
import json
from pathlib import Path
import sys

import numpy as np

from material_terminal_eight_response_complements import projected_flux
from r508_material_scalar import Ball, ballstack
from r596_full_physical_trial_load import design, rhs_inputs
from r596_full_wave_low_adjoints import legendre_transform
from r596_joined_physical_load import SPAN, poly
from r596_p6_low_adjoint_primitives import connection, flat, response
from r596_selected_meridian_adjoint import dot, gauss10
from r628_correlated_meridian_model_errors import combine, open_model, unique, weighted_controls
from r628_darboux_null_test_pairings import NODE_SHA, digest


UP=1.00000004
ORD=np.arange(25)
MASS=np.where(ORD,.5,1.)
CELLS=(3176,3177)


def low_force(root):
    parents=sorted(root.rglob('packed-*.json'))
    if len(parents)!=16:raise ValueError('missing one of sixteen native packed force partitions')
    pieces=[]
    for path in parents:
        spans=json.loads(path.read_text())
        values=np.memmap(path.with_suffix('.bin'),'<f8','r',shape=(len(spans),25,10))
        if path.with_suffix('.bin').stat().st_size!=len(spans)*25*10*8:
            raise ValueError('force stream byte count')
        pieces.extend((s[0],s[1],c) for s,c in zip(spans,values))
    pieces.sort(key=lambda p:p[0])
    if len(pieces)!=40633 or any(a[1]!=b[0] for a,b in zip(pieces,pieces[1:])):
        raise ValueError('different complete signed physical mesh')
    return pieces,np.array([a[0] for a in pieces])


def stacked(values):
    return Ball(np.stack([a.c for a in values],axis=-1),
                np.stack([np.broadcast_to(a.r,a.c.shape) for a in values],axis=-1))


def linear_combination(values,c):
    return sum((values.at((Ellipsis,k))*a for k,a in enumerate(c)),Ball(0.))


def added_field(B,ib,v,dt,local):
    inp=np.arange(47)
    a,b=B.rows[ib][0][:2]
    zz=local(a,b).at((slice(None),0,0)).at((slice(None),None))
    add=ORD[:,None]+inp;sub=abs(ORD[:,None]-inp);sg=np.sign(inp-ORD[:,None])
    even=[];odd=[]
    for c in range(4):
        s=poly(B.data(ib)[:,c,:72],zz)
        p=s.at((slice(None),add));m=s.at((slice(None),sub))
        if c==1:m=m*sg
        even.append((p+m)/2);odd.append((p-m)/2)
    theta=-v*(3*inp[:,None])
    return -(dot(even[0],dt)+dot(even[1],theta)), -dot(even[3],v)+(dot(odd[1],dt)-dot(odd[2],theta))*(3*ORD[:,None])


def scores(mats, h, R):
    # Directly integrate the residual about one dyadic parent fit.
    mm=Ball(np.zeros((6,25,R)))
    for ds,tr,F in mats:
        z=flat(F.at(slice(0,6))/(2*np.arange(6)[:,None,None]+1),(6,25*R))
        mm=mm+flat(dot(Ball(tr.c.T,tr.r.T),z),(6,25,R))*(ds/h)
    target=flat(Ball(mm.c*(2*np.arange(6)[:,None,None]+1)),(6,25*R))
    sq=np.zeros((25,R))
    for ds,tr,F in mats:
        fit=flat(dot(tr,target),(6,25,R))
        rem=np.concatenate(((F.at(slice(0,6))-fit).mag(),F.at(slice(6,None)).mag()))
        sq+=ds.mag()*np.sum(rem**2/(2*np.arange(11)[:,None,None]+1),axis=0)/MASS[:,None]*UP
    return sq*UP


def run(root,out):
    path=unique(root/'short','short-collars.json')
    sm=json.loads(path.read_text())
    vals=unique(root/'trace','values.npy')
    if digest(vals)!=sm['referenceTrace']:raise ValueError('different three unshifted fields')
    npath=unique(root/'trace','nodes.npy')
    if digest(npath)!=NODE_SHA:raise ValueError('different meridian nodes')
    nodes=np.load(npath);values=np.load(vals,mmap_mode='r')
    ip=unique(root/'interior','interiors.npy')
    head=json.loads(ip.with_name('summary.json').read_text());start=head['first']
    if digest(ip)!=head['interiorSha256'] or not start<=min(CELLS)<=max(CELLS)<head['end']:
        raise ValueError('different actual field interiors')
    interior=np.load(ip,mmap_mode='r')
    param_path=unique(root/'trace','parameters.npy')
    trace_head=json.loads(param_path.with_name('summary.json').read_text())
    sp_original=np.load(param_path)
    if (digest(param_path)!=trace_head['files']['parameters.npy'] or sp_original.shape!=(2,3)
            or not np.array_equal(sp_original,np.array(trace_head['scaledParameters']))):
        raise ValueError('different positive unshifted parameter trial')
    B,borders=open_model(root/'model')
    grid=np.array(B.head['grid'])
    yy,dp,dq,bp=design(root/'five',grid,B.head['anchor'])
    controls=weighted_controls();r=Ball(1.699864e-7,1.e-22)/Ball(SPAN)
    a=(1-r)/2;b=(1+r)/2
    blossom=[[(1-u)*(1-v),u*(1-v)+(1-u)*v,u*v] for u,v in ((a,a),(a,b),(b,b))]
    tparam=stacked([stacked([combine(Ball(bp[:,k]),c) for k in range(2)]) for c in controls])
    psource,starts=low_force(root/'force')
    breaks=np.unique(np.r_[nodes,grid,B.starts,B.clock[:,0],borders[0].starts,borders[1].starts,starts])
    x,w=gauss10();rule=legendre_transform(x,w)
    def trans(v,R):
        return flat(dot(rule,flat(v,(10,25*R))),(10,25,R))
    pilot=[];new=[];rad=[];checks=[]
    for i in CELLS:
        l,h=nodes[i],nodes[i+1]
        width=Ball(h)-l
        close=breaks[np.searchsorted(breaks,l):np.searchsorted(breaks,h)+1]
        if not len(close)>1 or close[0]!=l or close[-1]!=h:raise ValueError('missing intersection')
        z=np.concatenate([values[i:i+2],interior[i-start]],axis=0)
        R=13
        parts=[];prefix=Ball(np.zeros((25,R)));radius=np.zeros(25)
        j=np.arange(355);add=ORD[:,None]+j;sub=abs(j-ORD[:,None]);sign=np.sign(j-ORD[:,None])
        for left,right in zip(close[:-1],close[1:]):
            ds=Ball(right)-left
            def loc(a,b):return ((Ball(left)-a)+(Ball(right)-b)+ds*x)/(Ball(b)-a)
            def loc2(a,b):return loc(a,b).at((slice(None),0,0)).at((slice(None),None))
            k=np.searchsorted(grid,left,'right')-1;ib=np.searchsorted(B.starts,left,'right')-1
            ic=np.searchsorted(B.clock[:,0],left,'right')-1;fc=np.searchsorted(starts,left,'right')-1
            fs,fe,cf=psource[fc]; bs,be=B.rows[ib][0][:2];cl=B.clock[ic]
            if right>min(fe,be,cl[1],grid[k+1]):raise ValueError('clock grid mismatch')
            f=poly(cf[:,:9].T,loc2(fs,fe));radius+=ds.mag()*cf[:,9]**2*UP
            v,dt=rhs_inputs(yy,dp,dq,Ball(grid[k+1])-grid[k],k,(loc(grid[k],grid[k+1])+1)/2)
            pt,qt=added_field(B,ib,v,dt,loc)
            ps,qs=response(B,ib,z,loc,x,j,ORD,add,sub,sign,l,h)
            cp=B.data(ib);yb=loc2(bs,be);yc=loc2(cl[0],cl[1])
            gp=poly(cl[3:6],yc);gg=poly(cl[7:10],yc)
            pp=gp*poly(cp[:,4,:25],yb)/16
            vv=(gg*poly(cp[:,5,:25],yb)+gp*poly(cp[:,6,:25],yb))/16
            bd=borders[0];ii=np.searchsorted(bd.starts,left,'right')-1
            bl,br=bd.rows[ii][:2]
            if right>br:raise ValueError('frozen border grid mismatch')
            kk=poly(bd.data(ii)[:,:25],loc2(bl,br))
            pv=[Ball(np.zeros((10,25)))];qv=[f]
            for col,c in enumerate(controls):
                P=combine(pt,c);Q=combine(qt,c)
                pr=pp*tparam.at((0,col));vr=vv*tparam.at((0,col))+kk*tparam.at((1,col))
                sp=linear_combination(ps,blossom[col]);sv=linear_combination(qs,blossom[col])
                se,sk=[linear_combination(Ball(row),blossom[col]) for row in sp_original]
                sp=sp+pp*se;sv=sv+vv*se+kk*sk
                pv.extend((P,sp,P+pr,P+pr-sp));qv.extend((Q,sv,f+Q+vr,f+Q+vr-sv))
            F,prefix=projected_flux(trans(stacked(pv),R),trans(stacked(qv),R),ds,prefix)
            parts.append((ds,connection(rule,loc(l,h)),F))
        ss=scores(parts,width,R)
        model=np.sqrt(radius/MASS)*width.mag()/11*UP
        joint=np.sqrt(np.sum((np.sqrt(ss)+model[:,None])**2,axis=0)*UP)*UP
        pilot.append(ss);new.append(joint);rad.append(model)
        checks.append(dict(cell=i,start=float(l),end=float(h),partitions=len(close)-1,
            nominal=np.sqrt(ss.sum(axis=0)*UP).tolist(),sourceWithRadius=joint.tolist(),
            forceModel=float(np.linalg.norm(model)*UP)))
    if not np.all(np.isfinite(new)) or not max(np.diff(nodes))<.0797:raise ValueError('unverified width')
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'signed-two-cell-primitive.npz',cells=np.array(CELLS),nodes=nodes,
        nominalSquared=np.array(pilot),forceModel=np.array(rad),withForceModel=np.array(new))
    rep=dict(fields=['force']+['%s-%s'%(col,k) for col in range(3)
                    for k in ('fieldT','fieldSWithParams','forcePlusTParams','forcePlusTParamsMinusSFieldAndParams')],
             range=1.699864e-7,cells=checks,maximumWidth=float(max(np.diff(nodes))),
             scope='nominal reference force, field and parameter forms plus force radius')
    (out/'signed-two-cell-primitive.json').write_text(json.dumps(rep)+'\n')
    print('SIGNED_TWO_CELL_PRIMITIVE',json.dumps(rep),flush=True)


if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
