"""Remove the full known scalar differential from the positive R607 value source."""
import argparse
import json
from pathlib import Path
import numpy as np

from material_terminal_positive_green_pressure import (
    N,UP,SQ,LAMBDA,PAY,inputs,local_rows,pressure,first)


def remaining(root):
    def install(values,nodes):
        files=list((root/'green').rglob('positive-pressure.npz'))
        if len(files)!=16:raise ValueError('incomplete original positive calculation')
        seen=set()
        for f in files:
            with np.load(f,allow_pickle=False) as data:
                ix=data['indices'];v=data['physical']
                if not np.array_equal(data['nodes'],nodes) or np.any(v>values[ix]*PAY):raise ValueError('different original prices')
                if any(i in seen for i in ix):raise ValueError('overlap')
                seen.update(ix.tolist());values[ix]=np.minimum(values[ix],v)
        if len(seen)!=403:raise ValueError('unexpected first positive layer')
    return install


def tails(root):
    cap=json.loads(first(root,'extended-cuts.json').read_text())
    if cap['weight']!=1.04 or cap['width']!=2**-16:raise ValueError('different polar completion')
    return [np.array(i['strip']) for i in cap['fields']]


def shifted(nodes,rows,loc,cap):
    new={};extra=np.full((4120,3),np.inf);known={}
    for i,v in loc.items():
        t=rows[i];g=t['G'];B=t['B'];w=g['w'];u=g['u'];sc=1+g['ds']
        z,p,a,ss,st,tt=t['jets']
        p0=w*p*PAY;a0=w*a*PAY
        p1=(w*w*st+u*a0)*PAY;a1=(w*w*tt+u*p0)*PAY
        # The true collar metric is a constant scaling on either outer region.
        # These coordinates dominate the original and current physical frames.
        p0*=sc;a0*=sc;p1*=sc*sc;a1*=sc*sc
        ss=t['split'][0];st*=sc;tt*=sc
        dx=g['ds']*(B['X']+1);dc=g['ds']*(B['C']+1);dm=g['ds']*B['M']
        dw=g['ds']*(1.54**2+.72**2);dk=g['ds']*B['K']
        f0=(1.885e-9+dx*(B['C']+dc)+B['X']*dc+(2*B['M']+dm)*dm+
            dk*4.46+g['K']*dw)*PAY
        grad=sc*(p*p+a*a)
        dwq=2*z+2*sc*(1.54*p+.72*a)
        # F_A - F'_A q = F(base,g_A)-det Hess(q)-K |grad(q)|^2.
        # The final term differentiates W^(-3/2) at the same physical base.
        fback=(f0+ss*tt+st*st+g['K']*grad+1.5*v['pk']*dwq/g['W'])*PAY
        opacity=(w*w*v['ja']*(fback+v['eta']*v['pk'])+v['pure']+v['frozen'])*PAY
        H=np.array([z,a0,a1]);Rh=np.array([p0,p1])
        high=np.zeros(5);point=np.r_[p0,p1]
        if v['cap']:
            b=cap[v['side']]
            tr=np.array([b[0],w*b[1],w*b[2],w*w*b[4]+u*w*b[2],w*w*b[5]+u*w*b[1]])*sc**2*PAY
            high=np.sqrt(2)*np.exp(-.015*355)*tr*PAY
            abs_tail=2*np.exp(-.015*355)/np.sqrt(-np.expm1(-.03))*tr*PAY
            point=np.minimum(LAMBDA*point,point+abs_tail[[1,3]])*PAY
        # x=h-Pq; add B_A(1-P)q to the new weak source. The true field
        # has no high angular tail other than the cap lift at the two cuts.
        fP=g['Amax']*high[1]+g['E']*high[2]
        fA=g['E']*high[1]+g['D0']*high[2]
        V=v['V'];nr=dict(v)
        for k in range(3):nr['H'+str(k)]=(v['H'+str(k)]+H[k])*PAY
        rt=np.sqrt(nodes[i+1]-nodes[i])*PAY
        nr['E0']=(v['E0']+rt*Rh[0])*PAY;nr['E1']=(v['E1']+rt*Rh[1])*PAY
        nr.update(F=(opacity+V*(nr['H0']+high[0]))*PAY,q=0.,q1=0.,extraP=fP*PAY,extraA=fA*PAY)
        nr['R']=nr['F']
        known[i]=dict(trace=H,r=Rh,point=point,tail=high,source=opacity)
        new[i]=nr
        for j in (i,i+1):extra[j]=np.minimum(extra[j],H)
    return new,known,extra


def calculate(root,out,part,parts):
    nodes,rows,ids,old,E,prev,mean,edges,sup,hull,npack,lower=inputs(root,remaining(root))
    ix=np.array_split(ids,parts)[part];loc=local_rows(nodes,rows,ix,E,mean,hull,lower)
    new,q,extra=shifted(nodes,rows,loc,tails(root))
    physical=[];diag=[]
    for i in ix:
        cur=old[i].copy();best=np.full(2,np.inf);win=np.full(2,-1)
        for width in (4,8,12,20,32,48,64):
            l=max(0,i-width);r=min(4119,i+width+1)
            if any(j not in loc for j in range(l,r)):continue
            raw=pressure(nodes,new,i,l,r,edges,prev,additional=extra)
            win=np.where(raw<best,width,win);best=np.minimum(best,raw)
        if not np.isfinite(best).all():
            physical.append(cur);diag.append([*win,0,0,0,0]);continue
        t=rows[i];g=t['G'];v=loc[i];x=new[i];z=q[i];w=g['w'];iw=g['iw'];u=g['u']
        u0=min(prev[i,0],cur[1]*w)+z['r'][0]
        u1=min(prev[i,1],cur[4]*w*w+u*mean[i,0,1])+z['r'][1]
        a=v['a']
        h0=(best[0]+SQ*(x['extraP']+v['e']*x['H1']+v['da']*u0))/a+z['point'][0]
        h1=(best[1]+SQ*(N*x['extraP']+v['e']*x['H2']+v['ep']*x['H1']+v['da']*u1+v['ap']*u0))/a+z['point'][1]
        h0=min(cur[1]*w,h0*PAY);h1=min(cur[4]*w*w+u*sup[i,0,1],h1*PAY)
        cur[1]=min(cur[1],iw*h0*PAY);cur[6]=min(cur[6],iw**2*h0*PAY)
        cur[4]=min(cur[4],iw**2*(h1+u*sup[i,0,1])*PAY)
        cur[5]=min(cur[5],iw**2*(sup[i,0,2]+u*h0)*PAY)
        eff=a-v['supA']-1e-12
        if eff>0:
            ratio=v['d']/a
            err=v['supD']+ratio*v['supA']
            drift=v['ja']*(2*g['K']+3*v['pk']/g['W'])*(1.54*iw*h0+.72*iw*sup[i,0,1]+sup[i,0,0])
            direct=v['ja']*(v['rem']+v['eta']*v['pk'])+(v['pure']+v['frozen'])*iw**2
            rem=err*cur[5]+2*v['supE']*cur[4]+LAMBDA*(drift+direct)+SQ*v['rawA']*v['tail']
            cur[3]=min(cur[3],(v['st']+ratio*cur[5]+rem/eff)*PAY)
        physical.append(cur);diag.append([*win,*best,z['source'],x['extraP']])
    out.mkdir(exist_ok=True,parents=True)
    v=np.asarray(physical).reshape(-1,8);d=np.asarray(diag).reshape(-1,6)
    if not np.isfinite(v).all() or np.any(v<0):raise ArithmeticError('unpriced cell')
    np.savez_compressed(out/'shifted-pressure.npz',nodes=nodes,indices=ix,physical=v,diagnostics=d)
    print('SHIFTED_POSITIVE_MERIDIANS',json.dumps(dict(part=part,indices=ix.tolist(),passed=ix[v.max(axis=1)<.001].tolist(),
        max=v.max(axis=0).tolist() if len(ix) else [],points={str(j):c.tolist() for j,c in zip(ix,v) if j in (0,11,4116,4118)})),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--part',type=int,required=True);p.add_argument('--parts',type=int,required=True)
    a=p.parse_args();calculate(a.root,a.out,a.part,a.parts)
