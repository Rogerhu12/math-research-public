"""Check the far opposite centers and the two-point edge gate on the full disk.

All integer comparisons include cover and conversion error.  The smaller cut
inherits the opposite-center inequalities on this disk without new integration.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
import cap
from flint import arb

rat=cap.rat
zero,one=arb(0),arb(1)
pi=arb.pi()
B=rat('2.415662')
ordinary=rat('.3995')
r=rat('.399')
unit=1000000
nphi=512
skip=12
ex=rat('.021')
ep=rat('.037')
erim=rat('.025')
hx=rat('.25')

def freeze(a):
    result=int(round(float(a.mid())*unit))
    if not abs(a-result/arb(unit))<rat('.000002'):
        raise ArithmeticError(('narrow integer point',a))
    return result

def world(co,si,v):
    return [co*v[0]-si*v[1],si*v[0]+co*v[1],v[2]]

def run_frame(out):
    send,scale,H,a=map(rat,cap.cases[1])
    if not ordinary>r or not B*ordinary<1 or not 4*arb(2).sqrt()*ordinary/3>rat('.750'):
        raise ArithmeticError('first contact chord')
    if not all(r*rat(v[1])>rat('1.001') for v in cap.cases):
        raise ArithmeticError('physical radius for both cuts')
    domain=cap.grid(send)
    maxV=max(j[-1][-1].upper() for j in domain)
    du=pi/nphi
    if not maxV<rat('1.001'):raise ValueError('meridian speed')
    net=[];mask=[];near={}
    cover=[0.,0.,0.]
    for k in range(nphi//4+1):
        u=2*pi*k/nphi
        si,co=(2*u).sin(),(2*u).cos()
        eu,et=u.cos(),u.sin()
        q=(zero,zero,zero,one)
        X=[zero]*3;rot=zero;err=zero
        for j,(left,right,ds) in enumerate(domain):
            dp=right-left;A,J,K,V=ds
            am,jm,km,vm=[v.mid() for v in ds]
            gx=am*si;gy=km*co-jm
            ed=abs(A-am)+abs(J-jm)+abs(K-km);omega=cap.norm(gx,gy)
            T,N=cap.frame(q)
            lastedge=j==len(domain)-1
            if j%skip==0 or lastedge:
                stop=domain[min(j+skip-1,len(domain)-1)][1]
                path=maxV*(stop-left)+stop*du
                xe=err+path
                oe=xe+r*(rot+B*path)
                # Each coordinate rounds within 2 micro-units; Euclidean cost below 4.
                if not (xe+rat('.000004')<ex and oe+rat('.000004')<ep):
                    raise ArithmeticError(('volume cover',k,j,xe,oe))
                if lastedge and not oe+rat('.000004')<erim:
                    raise ArithmeticError(('rim center cover',k,j,oe))
                cover[0]=max(cover[0],math.nextafter(float(xe.upper()),math.inf))
                cover[1]=max(cover[1],math.nextafter(float(oe.upper()),math.inf))
                if lastedge:
                    cover[2]=max(cover[2],math.nextafter(float(oe.upper()),math.inf))
                    P=cap.hull(left,right);w=1/(1-cap.d*P**2).sqrt()
                    c=A/V
                    d0=1-r*cap.C*w
                    a0=cap.C*w+c/w
                    den=d0**2-(r*c/w)**2
                    if not d0>0 or not den>0:raise ArithmeticError('edge tangent cone')
                    beta=(r*c/den.sqrt()).atan()
                    omega_angle=cap.norm(1/V,P*a0)
                    theta=2*beta+hx*omega_angle
                    if not theta<pi/2:raise ArithmeticError(('ordered edge kernel',theta))
                    near=dict(beta=math.nextafter(float(beta.upper()),math.inf),
                              edge_speed=math.nextafter(float(omega_angle.upper()),math.inf),
                              cone=math.nextafter(float(theta.upper()),math.inf))
                W=world(eu,et,X);NN=world(eu,et,N)
                row=np.array([[freeze(a) for a in W],
                              [freeze(a+r*b) for a,b in zip(W,NN)],
                              [freeze(a-r*b) for a,b in zip(W,NN)]],dtype=np.int64)
                net.append(row)
                # Use actual radial/material index, not rounded XYZ, to label the edge.
                mask.append([k,j,int(lastedge)])
            z1=dp*gx/4;z2=dp*gy/4;rr=z1**2+z2**2
            step=(2*z1/(1+rr),2*z2/(1+rr),zero,(1-rr)/(1+rr))
            err+=dp*(abs(V-vm)+V.upper()*(rot+dp*(omega+ed))).upper()
            rot+=(dp*ed+(dp*omega)**3/48).upper()
            X=[x+dp*vm*y for x,y in zip(X,T)]
            q=cap.qmul(q,step)
    net=np.stack(net);mask=np.array(mask,dtype=np.int64)
    np.savez_compressed(out/'opposite-center-quarter-net.npz',scale=unit,rounded=net,indices=mask)
    print('DIRECTED_CENTER_NET',net.shape,cover,near,flush=True)
    return net,mask,cover,near

def both_center_comparisons(net,mask,cover,near):
    # Reflections of both positive and negative signed centers are true because the
    # coordinate reflection in the domain cancels the orientation reversal in space.
    blocks=[];labels=[]
    for sx,sy in [(1,1),(-1,1),(-1,-1),(1,-1)]:
        k=mask[:,0];j=mask[:,1]
        angle=k if sx==sy==1 else nphi//2-k if sx==-1 and sy==1 else nphi//2+k if sx==sy==-1 else nphi-k
        blocks.append(net*np.array([sx,sy,1],dtype=np.int64))
        labels.append(np.stack([angle%nphi,j,mask[:,2]],axis=1))
    fields=np.concatenate(blocks);labels=np.concatenate(labels)
    _,take=np.unique(labels[:,:2],axis=0,return_index=True)
    fields=fields[take];labels=labels[take]
    if np.max(np.abs(fields))>10000000:raise ValueError('signed 64-bit square range')
    den=np.sum(fields**2,axis=2)
    def least(source,targets,include,slot,dst):
        ds=(source[:,slot]**2).sum(axis=1)[:,None]+den[targets,dst]-2*(source[:,slot]@fields[targets,dst].T)
        ma=np.where(include,ds,2**60)
        ij=np.unravel_index(ma.argmin(),ma.shape)
        return int(ma[ij]),int(ij[0]),int(targets[ij[1]])
    result={}
    for task in ['volume','edge']:
        sources=np.arange(len(net)) if task=='volume' else np.flatnonzero(mask[:,2])
        targets=np.arange(len(fields)) if task=='volume' else np.flatnonzero(labels[:,2])
        limit=872000 if task=='volume' else 848000
        # 2r=.798, add 2*.037 (volume) or 2*.025 (edge).
        best=2**60;count=0;who=None;block=12 if task=='volume' else 64
        for i in range(0,len(sources),block):
            idx=sources[i:i+block];ss=net[idx]
            if task=='volume':
                dx=(ss[:,0]**2).sum(axis=1)[:,None]+den[targets,0]-2*(ss[:,0]@fields[targets,0].T)
                include=dx>=708000**2   # true chord >=.750, center costs <=.042
            else:
                delta=np.abs(mask[idx,0][:,None]-labels[targets,0])
                di=np.minimum(delta,nphi-delta)
                # True angle separation >=.25; each angular center costs pi/nphi.
                # Including all index separations >=18 is conservative: (17+1)*2pi/512 < .25.
                if not 18*2*pi/nphi<hx:raise ArithmeticError('edge angle threshold')
                include=di>=18
            count+=2*int(include.sum())
            for src,dst in [(1,2),(2,1)]:
                val,ii,jj=least(ss,targets,include,src,dst)
                if val<best:best=val;who=(int(idx[ii]),jj,src,dst)
        lower=math.nextafter(float((arb(best).sqrt()/unit-2*(ep if task=='volume' else erim)).lower()),-math.inf)
        result[task]=dict(retained=count,integer_best=best,witness=who,lower=lower,
                          passed=best>limit**2)
        print('OPPOSITE_CENTER_CHECK',task,result[task],flush=True)
    return result

def main(out):
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    args=run_frame(out)
    result=both_center_comparisons(*args)
    (out/'opposite-center-results.json').write_text(json.dumps(dict(cover=args[2],near=args[3],results=result),indent=2))
    if not all(x['passed'] for x in result.values()):raise ArithmeticError('unclosed opposite-center comparison')
if __name__=='__main__':main(sys.argv[1])
