"""Continuous degree-certified material residuals of a recorded dyadic wave trial."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, Scalar, ballstack, dot_matrix, root_table
from r508_material_taylor import Taylor, poly
from r508_material_field import centered, radial_fields, scalar_fields
from r518_continuous_body_defect import acceleration

def basis(degree,N,cs,count):
    co,si=cs; k=np.arange(degree+1)[:,None]
    ix=k*np.arange(N)[None,:]%N
    a=Ball(.43);J=3*((1+a*a)+2*a*co)/(1-a*a)
    Jy=-6*a*si/(1-a*a);Jyy=-6*a*co/(1-a*a)
    C=Ball(co.c[ix],co.r[ix]);S=Ball(si.c[ix],si.r[ix])
    D1=-S*k;D2=-C*(k*k);D3=S*(k**3)
    out=[C,D1*J,D2*(J*J)+D1*(Jy*J)]
    if count==4:out.append(D3*(J*J*J)+D2*(3*J*J*Jy)+D1*(J*(Jy*Jy+J*Jyy)))
    return out

class ScalarAngular:
    def __init__(self,Z,N,cs):
        co=cs[0];a=Ball(.43)
        self.weight=(1-a*a)/(1+a*a+2*a*co);self.N=N
        self.Z=Z;self.b=basis(Z.jets.shape[1]-1,N,cs,4);self.last=None
        self.bubbles=self.project(ballstack([Z.ca,Z.cb]))
    def project(self,a):return tuple(dot_matrix(a,b) for b in self.b)
    def base(self,i):
        if self.last!=i:
            v,p,_,cf=self.Z.data(i)
            self.model=self.project(ballstack([v,p]+cf));self.last=i
        return self.model

class WaveAngular:
    def __init__(self,path,m,N,cs):
        raw=np.memmap(path,dtype='<f8',mode='r')
        self.rows=raw.reshape((-1,1+4*(m+1)))
        if self.rows[0,0]>self.rows[-1,0]:self.rows=self.rows[::-1]
        self.time=self.rows[:,0]
        if not np.all(np.diff(self.time)>0):raise ValueError('wave clock is repeated or reversed')
        self.m=m;self.b=basis(m,N,cs,3);self.last=None
    def base(self,i):
        if self.last==i:return self.model
        a=Ball(self.rows[i,1:].reshape((4,-1)));b=Ball(self.rows[i+1,1:].reshape((4,-1)))
        d=Ball(self.time[i+1])-Ball(self.time[i]);out=[]
        for z in [0,1]:
            y=a.at(z);dy=b.at(z)-y;s0=a.at(z+2)*d;s1=b.at(z+2)*d
            cf=ballstack([y,s0,3*dy-2*s0-s1,s0+s1-2*dy])
            out.append([dot_matrix(cf,M) for M in self.b[:3-z]])
        self.model=out;self.last=i
        return out
    def at(self,i,l,r):
        vals=[];d=Ball(self.time[i+1])-Ball(self.time[i])
        x=centered(l,r,Ball(self.time[i]))/d
        for field in self.base(i):
            v=[];q=[]
            for a in field:
                x0=[a.at(k) for k in range(4)]
                v.append(poly(x0,x));q.append(poly([x0[k]*k/d for k in range(1,4)],x))
            vals.append((v,q))
        return vals

def price_cell(AF,trial,i,j,row,l,r,regime,metric_values=None):
    u,k,_,w=radial_fields(row,l,r) if metric_values is None else metric_values
    J=w*w
    (v,a,aa,aaa),(p,pa,paa,_)=scalar_fields(AF,i,l,r,regime)
    v=v+Ball(0.,8.96e-11)
    q=acceleration(AF,i,l,r,regime)
    hdata,pdata=trial.at(j,l,r)
    (h,hx,hxx),(ht,htx,_)=hdata
    (P,Px),(Pt,_)=pdata
    C=aa+u*p-J;M=pa-u*a;B=q-u*p-J
    Cx=aaa+u*pa;Mx=paa-u*aa
    T=2*J*v-p*p-a*a;Tx=2*J*a-2*p*pa-2*a*aa
    Tt=2*J*(p+2*u*v)-2*p*q-2*a*pa
    f=B*C-M*M-k*T
    G=-k*T*hx-M*P;Gx=-k*(Tx*hx+T*hxx)-Mx*P-M*Px
    E1=C*ht-M*hx+P;E1x=Cx*ht+C*htx-Mx*hx-M*hxx+Px
    E3=C*E1x-Cx*E1
    E2=C*C*(2*T*(Pt+u*P)-3*Tt*P)+2*C*T*Gx-2*T*Cx*G-3*C*Tx*G+2*J*C*C*(3*f+2*k*T)*h
    # The trapezoidal mean of every squared numerator is exact on the
    # uniform Mobius grid. Price all times of the current closed interval.
    W=T/J
    cbox=(-C).rng(); tbox=T.rng();wbox=W.rng();jbox=J.rng()
    if np.any(cbox.c<=cbox.r):raise ValueError('unresolved negative angular Hessian')
    wr=wbox.sqrt();invC=cbox.recip();invC2=invC*invC;invC5=invC2*invC2*invC
    weights=[AF.weight*.65*invC2,
             AF.weight*invC5/(4*tbox*tbox*jbox*wbox*wr),
             AF.weight*invC5/wr]
    # Re W>.568 and -Re B22>.243 on |Im y|<=.045. Each rational
    # integration weight is holomorphic there with modulus <10000.
    # At true fixed time E is finite, so coefficient alias is controlled
    # relative to its own flat squared norm, not via the analytic size of E.
    upper=Ball(0.)
    for e,weight,degree in zip((E1,E2,E3),weights,[trial.m+98,trial.m+488,trial.m+197]):
        # e^(-.04499 L) <= (1+.04499 L/2048)^(-2048). Use
        # binary64 elementary positive arithmetic with generous outward slack.
        x=.04499*(AF.N-2*degree)
        base=1+x/2048
        rem=2.00001*(4*degree+1)*10000*base**(-2048)*(1+1e-10)+1e-280
        z=Ball(e.rng().mag());eu=z*z
        upper=upper+(eu*(weight+rem)).sum()/AF.N
    return float(np.nextafter(upper.sqrt().mag(),np.inf))

def price(inp,wave,m,N,probes,out):
    if N<=2*(m+488):raise ValueError('inadequate exact angular quadrature')
    Z=Scalar(inp/'meta.json',inp/'jets.bin');cs=root_table(N);AF=ScalarAngular(Z,N,cs)
    T=WaveAngular(wave,m,N,cs)
    rows=[json.loads(s) for s in (inp/'metric.ndjson').read_text().splitlines()]
    rl=np.array([a['l'] for a in rows]);rr=np.array([a['r'] for a in rows])
    if not np.all(rl[1:]==rr[:-1]):raise ValueError('uncovered metric model')
    records=[]
    for target in probes:
        j=int(np.searchsorted(T.time,target,'right')-1)
        if j<0 or j+1>=len(T.time):raise ValueError('outside trial')
        a,b=T.time[j:j+2]
        if a<rl[0] or b>rr[-1]:raise ValueError('endpoint extrapolation requires separate root model')
        p=sorted(set([float(a),float(b)]+[x for x in [5.05,6.] if a<x<b]+
          list(Z.times[(Z.times>a)&(Z.times<b)])+list(rl[(rl>a)&(rl<b)])))
        peak=0.;count=0
        for lo,hi in zip(p,p[1:]):
            i=int(np.searchsorted(Z.times,lo,'right')-1)
            ri=int(np.searchsorted(rl,lo,'right')-1)
            if not (lo>=rl[ri] and hi<=rr[ri]):raise ValueError('bad metric subclock')
            reg='before' if hi<=5.05 else 'after' if lo>=6 else 'inside'
            v=price_cell(AF,T,i,j,rows[ri],lo,hi,reg)
            peak=max(peak,v);count+=1
        records.append(dict(target=target,interval=[a,b],fullAngularNodes=N,subcells=count,upper=peak))
    output=dict(wave=wave.name,sha256=hashlib.sha256(wave.read_bytes()).hexdigest(),
                materialMetricHash=hashlib.sha256((inp/'metric.ndjson').read_bytes()).hexdigest(),
                state='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
                realC=8.96e-11,scope='complete time and angular bounds on exactly the listed material panels',rows=records)
    out.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output),flush=True)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('input',type=Path);a.add_argument('wave',type=Path)
    a.add_argument('output',type=Path);a.add_argument('--cut',type=int,required=True)
    a.add_argument('--nodes',type=int,default=2048);a.add_argument('--times',type=float,nargs='+',required=True)
    d=a.parse_args();price(d.input,d.wave,d.cut,d.nodes,d.times,d.output)
