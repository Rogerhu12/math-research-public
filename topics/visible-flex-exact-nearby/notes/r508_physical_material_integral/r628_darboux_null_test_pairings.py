"""Cell Hessians, signed radial jumps, and the null-Lagrangian Gauss pairing."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

from r628_full_cauchy_response import load_input
from r628_joint_gauss_taylor import ENERGY, ETA, XI, LAMBDA
from r628_two_complete_taylor_actions import POLAR, SCALE, TRACE, SLOPE, ANGULAR


UP=1.0000005
N=3*np.arange(355)
NODE_SHA='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'
VALUE_SHA='7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad'


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def single(root,name):
    matches=list(root.rglob(name))
    if len(matches)!=1:raise ValueError(('ambiguous member',name,len(matches)))
    return matches[0]


def tests(root,nodes):
    nd=single(root,'nodes.npy');v=single(root,'values.npy')
    if digest(nd)!=NODE_SHA or digest(v)!=VALUE_SHA or not np.array_equal(np.load(nd),nodes):
        raise ValueError('different frozen physical tests')
    values=np.load(v,mmap_mode='r')
    summaries=[p for p in root.rglob('summary.json') if p.with_name('interiors.npy').is_file()]
    parts=sorted((json.loads(p.read_text())['first'],p) for p in summaries)
    if len(parts)!=8:raise ValueError('missing original trial interiors')
    out=np.zeros((4119,6,2));edge=np.zeros((4120,2));cap=np.zeros((2,3,2))
    prev=pr=None;last=0;hashes=[]
    for start,path in parts:
        head=json.loads(path.read_text());end=head['end'];f=path.with_name('interiors.npy')
        hh=digest(f);hashes.append(hh)
        if start!=last or hh!=head['interiorSha256']:raise ValueError('wrong physical segment')
        z=np.load(f,mmap_mode='r')
        for i in range(start,end):
            length=nodes[i+1]-nodes[i]
            c=np.concatenate((values[i:i+2],z[i-start]),axis=0)[:,:,[1,3]]
            cen=.5*(c[0]+c[1]);dif=c[1]-c[0];m0=np.abs(c[0])+np.abs(c[1])
            # Convert exactly defined P6 shapes to Legendre coefficients.
            lc=np.zeros_like(c);lc[0]=cen;lc[1]=.5*dif
            for k in range(2,7):
                lc[k]+=c[k]/(2*k-1);lc[k-2]-=c[k]/(2*k-1)
            scale=m0+2*np.sum(np.abs(c[2:]),axis=0)
            vabs=np.sum(np.abs(lc),axis=0)+2e-13*scale+1e-195
            tabs=(np.abs(dif)+2*np.sum(np.abs(c[2:]),axis=0)+2e-13*scale)/length
            t2=2*sum(k*(k-1)*np.abs(c[k]) for k in range(2,7))/length**2
            a=N[:,None]
            out[i]=np.stack([np.sum(e,axis=0) for e in
                       (vabs,tabs,a*vabs,t2,a*tabs,a*a*vabs)])*UP+1e-195
            left=(dif+2*sum((-1)**(k-1)*c[k] for k in range(2,7)))/length
            right=(dif+2*np.sum(c[2:],axis=0))/length
            err=2e-13*scale/length+1e-195
            if prev is not None:edge[i]=np.sum(np.abs(left-prev)+err+pr,axis=0)*UP
            if i in (0,4118):
                e=0 if i==0 else 1
                value=np.abs(c[e]);slope=left if e==0 else right
                cap[e]=np.stack([np.sum(x,axis=0) for x in (value,np.abs(slope)+err,a*value)])*UP
            prev,pr=right,err
        last=end
    if last!=4119:raise ValueError('incomplete physical wave domain')
    return out,edge,cap,hashes


def weights(row,h):
    g,b=row['G'],row['B']
    z,p,a,ss,st,aa=h[:6]*UP
    drift=(ETA*g['g']+XI*LAMBDA**2*g['shell'])*UP
    gp=(24.2*ETA*g['active']+XI*LAMBDA*g['shell'])*UP
    E=np.exp(2*drift)*UP;w=np.exp(drift)*g['w']*UP;iw=np.exp(drift)*g['iw']*UP
    du=g['u']+gp;w2=w*w
    physg=np.exp(drift)*np.hypot(1.54+p,.72+a)*UP
    hgrad=np.exp(drift)*np.hypot(p,a)*UP
    dW=2*z+np.expm1(2*drift)*(1.54**2+.72**2)+E*((3.08+p)*p+(1.44+a)*a)
    W=(g['W']-dW)/UP
    if W<=0:raise ValueError('material scalar denominator')
    X=E*(b['X']+.010301+1+ss+gp*g['iw']*(1.54+p))-1
    C=E*(b['C']+.00001001+1+aa+gp*g['iw']*(1.54+p))-1
    M=E*(b['M']+.00001801+st+gp*g['iw']*(.72+a))
    B=max(X,C)+M
    K=E*(g['K']+2502*ETA*g['active']+XI*g['iw']**2*g['shell'])
    kd=2*drift*K+E*(2502*ETA*g['active']+XI*g['iw']**2*g['shell'])
    dx=2*drift*(X+1)+gp*iw*physg; dc=2*drift*(C+1)+gp*iw*physg
    dm=2*drift*M+gp*iw*physg; dw=2*drift*physg**2
    v=2.23+z;fdelta=dx*C+X*dc+2*dm*M+2*kd*v+K*dw
    # A tighter full path F bound follows the original once-differentiated determinant.
    F=row['F'][1]+UP*(fdelta+E*((ss+gp*g['iw']*p)*C+(aa+gp*g['iw']*p)*X+
                            2*(st+gp*g['iw']*a)*M)+K*(2*z+2*physg*hgrad))
    J=W**-1.5;S=W**-2.5;D=W**-3.5
    dj=1.5*S*dw
    pm=J*(max(dx,dc)+dm)+dj*B
    vm=w2*(2*drift*(2*K*J+3*F*S)+2*kd*J+3*K*S*dw+3*fdelta*S+7.5*F*D*dw)
    purep=.5*gp*J*dw
    pp=w*physg;factor=2*(X+C)+4*K*v+F*(1+6*v/W)
    purev=(gp*pp*(dj*(C+M)+J*(dc+dm))+
           drift*w2*((2*drift*J+dj)*factor+J*(2*(dx+dc)+4*kd*v+
             fdelta*(1+6*v/W)+6*F*v*dw/W**2)))
    return dict(w=w,iw=iw,u=du,B=B,K=K,F=F,J=J,S=S,D=D,G=physg,
                pm=pm*UP,vm=vm*UP,mp=purep*UP,mv=purev*UP,
                Hh=E*(max(ss,aa)+st+2*gp*g['iw']*np.hypot(p,a))*UP)


def cell(data,q):
    w,iw,u,B,K,F,J,S,D,G=[data[k] for k in ('w','iw','u','B','K','F','J','S','D','G')]
    v,t,a,tt,ta,aa=q
    grad=iw*np.hypot(t,a)
    hss=iw**2*(tt+u*t);hst=iw**2*(ta+u*a);haa=iw**2*(aa+u*t)
    C=12*K*S+15*F*D
    common=6*S*B*G*grad+3*S*B*v
    mixed=w*(6*S*B*grad+(15*D*B**2*G+3*S*K*G+C*G)*v)
    diag=np.stack((w*w*C*v,J*haa+common,J*hss+common))
    mat=np.zeros((3,3,2))
    for i in range(3):mat[i,i]=diag[i]
    mat[0,1]=mat[1,0]=mixed*.5
    mat[0,2]=mat[2,0]=mixed*.5
    mat[1,2]=mat[2,1]=J*hst
    return mat*UP,grad


def allocate(f,cap,E=ENERGY):
    # f is a nonnegative squared-norm multiplier; cap is a local energy bound.
    # Return the integrated price, already quadratic in the physical response.
    f=f*UP;cap=cap*UP
    order=np.argsort(-f);xs=f[order];cs=cap[order]
    reach=np.flatnonzero(np.cumsum(cs)>=E*E)
    threshold=0. if not len(reach) else xs[reach[0]]
    return (threshold*E*E+np.maximum(f-threshold,0)@cs)*UP


def main(field,geometry,root,out):
    nodes,physical,rows=load_input(field,geometry);length=(np.diff(nodes)+2e-13)*UP
    q,jump,cut,hashes=tests(root,nodes)
    pars=[weights(row,h) for row,h in zip(rows,physical)]
    mats=np.stack([cell(p,v)[0] for p,v in zip(pars,q)])
    w=np.array([r['G']['w'] for r in rows]);qs=q[:,0]
    # Physical coordinate gradients of the held scalar included in the jets.
    hc=physical[:,0]*UP
    pt=np.minimum(w*physical[:,1],w*w*physical[:,6])*UP
    at=np.minimum.reduce((w*physical[:,2],w*w*physical[:,7],np.full(4119,615*ENERGY)))*UP
    heightcap=min(3.02e-7, np.sqrt(709*1.1)*ENERGY*UP)
    hc=np.minimum(hc,heightcap)*UP
    bounds=np.stack((hc,pt,at),axis=1)
    energycap=length*(bounds*bounds).sum(axis=1)*UP
    J=np.array([p['J'] for p in pars]);iw=np.array([p['iw'] for p in pars])
    node=np.zeros((4120,2));node[1:-1]=np.minimum((J*iw**2)[:-1],(J*iw**2)[1:])[:,None]*jump[1:-1]
    pttrace=np.zeros(4120);pttrace[1:-1]=np.minimum(at[:-1],at[1:])
    results=[]
    for k in range(2):
        mc=mats[:,:,:,k]
        f=np.max(mc.sum(axis=2),axis=1)
        direct=length@np.einsum('ij,ijk,ik->i',bounds,mc,bounds)
        density=min(direct,allocate(f,energycap))*UP
        # Zero modes carry no angular trace. Each adjacent endpoint bound
        # uses n^2 coth(sqrt(1+n^2)h)/sqrt(1+n^2) <= 1063+1/h.
        wt=.5*(node[:-1,k]+node[1:,k])*(1063+1/(np.diff(nodes)*(1-2e-14)))*UP
        edges=min((pttrace**2)@node[:,k],allocate(wt,energycap))*UP
        mixedcoeff=np.array([p['pm']*np.hypot(x[1,k],x[2,k]) for p,x in zip(pars,q)])
        mixedheight=np.array([p['vm']*x[0,k] for p,x in zip(pars,q)])
        mixed=min(ENERGY*np.sqrt(length@(mixedcoeff**2+mixedheight**2)),
                  length@(mixedcoeff*np.hypot(pt,at)+mixedheight*hc))*UP
        puremetric=.5*length@np.array([p['mp']*x[1,k]+p['mv']*x[0,k] for p,x in zip(pars,q)])*UP
        free=0.;extra=0.
        for e,i in enumerate((0,4118)):
            p=pars[i];v,t,a=cut[e,:,k]
            hval=(2.12**2*np.array([1.027694e-13,5.640791e-13])+SCALE*np.array([2.234805e-9,1.320773e-8]))[e]*UP
            ht,ha=SCALE[e]*SLOPE[e],SCALE[e]*ANGULAR[e]
            hu=np.hypot(ht,ha)
            tv=hval+p['G']*p['iw']*hu
            free+=(.5*(p['J']*p['Hh']+3*p['S']*tv*p['B'])+p['pm'])*hu*v
            extra+=.5*(p['J']*p['iw']**2*ha*(ha*t+ht*a)+3*p['S']*hval*v*p['B']*hu)
        polar=POLAR@TRACE[:,k]*UP
        total=(.5*(density+edges)+mixed+puremetric+free+extra+polar)*UP
        results.append(dict(test=[1,3][k],volume=.5*density,interiorJumps=.5*edges,
               scalarMetric=mixed,metricSelf=puremetric,free=free,outerNew=extra,
               polar=polar,complete=total,unit=total/[8.03818554,7.82275949][k]*UP))
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/'two-wave-hessians-and-radial-jumps.npz',nodes=nodes,
                        derivatives=q,jumps=jump,outer=cut)
    result=dict(results=results,traceSha256=VALUE_SHA,sevenShapeInteriors=hashes)
    (out/'null-lagrangian-pairings.json').write_text(json.dumps(result,indent=2)+'\n')
    print('R628_DARBOUX_SECOND_VARIATIONS',json.dumps(result),flush=True)


if __name__=='__main__':
    main(*(Path(p) for p in sys.argv[1:]))
