"""Evaluate a continuously defined position update between the 17 genuine nonruled gripper states."""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy import sparse

HERE=Path(__file__).resolve().parent
def mod(name):
    sp=importlib.util.spec_from_file_location(name,HERE/(name+'.py'))
    out=importlib.util.module_from_spec(sp);sp.loader.exec_module(out);return out

N=mod('3f95_short_nonruled_height_curvature')
C=mod('3f95_short_continuous_phase_position_step')
D,H=N.D,N.H
CHILD=["0a2fbe480735e50bea651a1225deed38bffec9953a84b28982a3a38b7861d840","468a240b8ef3aebf6c88f5608420b8cf21ded636c9bcb4d3750d0e9114cbb8e4","380d23d80b5125b40dbe66b50ff118218ec3ca5ba09a77c1ff0aaae7e713ea4e","c5547b872c6c43fbca62a6eb8eb3633691499b99b38bee4582b346fada63a75a","b6b4921ec2a7c46ec0aa99e6388d85c0993230abd862df1e13fab26d2f6088a2","cc8f5389d8d84a841738f99b06cacea830249d9a50380b5d048c38ffded4e775","4e4f9caa39044da37b954d16532a907fadef4941e1bb185e024fc8f5c82b77f4","fb11215b0c1a0499f39edc8d9304d079fb0c31f5eac9660c5003742163ee6b01","4b2a3a1f73cf8ecaab41e0dbeb72307c6e6341402b437bbda67983bb4fdf439b","8f99a36cf35b9b987aaeca66302f1c0e800dd314e7f2044e3d147d7f04d2daea","1ff985beb2949326db4184c609200350e5dad1abcc3878e38666780ecd1398f7","1477c2b2fc3f76478f2c8db281f791ac9628767ed312dce21cafdb135cf84783","5ecc57f021cd8da37225daacc7fdb2174001e6f413e2d67b88a992129a8bee82","f56b2f573d5316524b3a4e5f55b704dede07a1ef9fe34fe02d7a4a7180bd72c6","5c2b6cd7f951aec7dc414832f756f1bf79c4690b1fa57402929b3019d755ee44","73339d57c94217aba02360612fb5ee6951a897a9a870ae5913e7c0ecb0005118","4f4b272dd90e43446df2a5df1982a1f33029ee948dad972bc1ca91ef83cf1d13"]


def previous17(path,first,n):
    rows={}
    for l in path.read_text().splitlines():
        if '"stage": "genuine_shifted_height_position"' not in l:continue
        v=json.loads(l[l.index('{'):])
        if v['sha'] not in CHILD:continue
        k=CHILD.index(v['sha']);c=np.array(v['controls'],dtype='<f8')
        t=np.linspace(0,np.pi,17)[k]
        if v['t']!=t or c.shape!=(n,3) or N.sha(c)!=CHILD[k]:raise ArithmeticError('17 actual charts')
        rows[k]=c-N.between(first,t)
    if set(rows)!=set(range(17)):raise ArithmeticError('missing physical phase')
    return [rows[k] for k in range(17)]


def raw_height(a,j,c,P,damp):
    p=a.position(j,c);g=a.g;v,u=p[1],p[2]
    e,f,gg=D.dot(v,v)-g.e,D.dot(v,u)-g.f,D.dot(u,u)-g.g
    k=g.f/g.e;d=g.g-k*g.f
    weak=[e/g.e,(f-k*e)/np.sqrt(g.e*d),(gg-2*k*f+k*k*e)/d]
    peak=(abs(weak[0]+weak[2])+np.hypot(weak[0]-weak[2],2*weak[1]))*.5
    w=.14+(peak/max(peak.max(),1e-13))**3
    vx,uy=v[:,2],u[:,2];mx,my=a.m[1:3]
    de=mx.multiply((2*vx)[:,None]);df=mx.multiply(uy[:,None])+my.multiply(vx[:,None]);dg=my.multiply((2*uy)[:,None])
    cols=[de.multiply((w/g.e)[:,None]),(df-de.multiply(k[:,None])).multiply((w*np.sqrt(2/(g.e*d)))[:,None]),
          (dg-2*df.multiply(k[:,None])+de.multiply((k*k)[:,None])).multiply((w/d)[:,None])]
    mat=sparse.vstack(cols+[damp*m for m in a.m[3:]],format='csr')
    rhs=np.r_[-w*weak[0],-np.sqrt(2)*w*weak[1],-w*weak[2],np.zeros(3*len(e))]
    v=c.copy();v[:,2]+=D.scaled_solve(mat,rhs,ridge=1e-8)
    v[:,:2]+=H.plane(P,a,j,v)
    return v


def direction(a,j,c,P,label):
    if label=='plane':
        v=c.copy();v[:,:2]+=H.plane(P,a,j,c);return v
    if label=='height':
        return raw_height(a,j,c,P,7e-5)
    A,r,ma,mr,sh,dc,W=H.candidates(a,j,c,P,True)
    A[:-1,:-1]+=(2e-5)**2*ma+(3e-5)**2*sh;r[:-1]-=(2e-5)**2*mr
    d=H.normstep(A,r);v=c.copy();v[:,2]+=d[:-1]
    v[:,:2]+=H.plane(P,a,j,v)-dc+d[-1]*dc
    return v


def main(args):
    seed=D.SEED.build();space=N.Fixed(7);grids=[D.Grid(seed,space,k) for k in range(3)];a,b,h=grids;P=H.Project(a.m)
    first=N.original_chain(args.five,a.n);extra=previous17(args.seventeen,first,a.n)
    registry=[];poses={};times=np.linspace(0,np.pi,args.intervals+1)
    if args.intervals%16:raise ValueError('include all 17 exact controls')
    print(json.dumps(dict(stage='curvature_and_conic_fixture',**C.fixture())),flush=True)
    for k,t in enumerate(times):
        c=N.between(first,t)+N.between(extra,t);origin=c.copy()
        knot=k%(args.intervals//16)==0
        gain=0. if knot else float(np.sin(16*t)**2)
        js,pose=N.read_fields(t,[h] if knot else grids);audit=js[-1]
        if k in (0,len(times)-1):poses[k]=pose
        before=h.view(audit,c);history=[]
        if not knot:
            j,jb,_=js
            for method in ('plane','full','height','plane'):
                v=direction(a,j,c,P,method);d=gain*(v-c)
                lines=[C.PhysicalLine(g.position(q,c),g.position(q,c+d),g.g) for q,g in zip(js,(a,b))]
                s,report=C.minimize(lines)
                if s:
                    # Re-evaluate the true finite field, including both denominator signs.
                    v=c+s*d
                    check=[g.view(q,v) for q,g in zip(js,(a,b))]
                    if any(row['gram']>p+2e-12 or row['K']>9.033+1e-9 for row,p in zip(check,report['original'])):
                        raise ArithmeticError(('physical safeguard',method,check,report))
                    c=v
                history.append([method,s,report['curvature_endpoint'],report['relative_upper']])
        after=h.view(audit,c);registry.append([before['gram'],after['gram'],after['K']])
        print(json.dumps(dict(stage='evaluated_continuous_phase',t=t,original=N.sha(origin),actual=N.sha(c),
                              seven_or_seventeen_knot=knot,gain=gain,steps=history,third_parent=before,third_child=after)),flush=True)
    ends=[poses[0],poses[len(times)-1]];ai,af=[np.arctan2(r['basis'][1][2],r['basis'][1][1]) for r in ends];ang=ai-af
    z=ends[0]['center'];zz=ends[1]['center']
    held=(.70960-z[1])*np.sin(ang)-2*.228056473465*np.sin(ang/2)**2+z[2]*np.cos(ang)-zz[2]
    print(json.dumps(dict(stage='complete_phase_operator_observation',sites=len(times),maxima=np.max(registry,axis=0).tolist(),held=held,
                           reference='R407, original 48 native phases',earlier_five_controls=N.PREVIOUS,earlier_seventeen_controls=CHILD)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--five',type=Path,required=True);p.add_argument('--seventeen',type=Path,required=True)
    p.add_argument('--intervals',type=int,default=64);main(p.parse_args())
