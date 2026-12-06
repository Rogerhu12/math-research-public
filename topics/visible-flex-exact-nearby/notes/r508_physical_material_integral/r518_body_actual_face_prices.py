"""Physical endpoint mismatch of the verified comparison, on whole angular cells."""
import argparse,json
from ast import literal_eval
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,root_table,ballstack,dot_matrix
from root_density_derivatives import diff,polynomial
from r518_pointwise_root_body import root_only,trace_coefficients,projected,angular_matrix,eval_jets
from r508_material_inner import J
from r508_material_field import radial_fields

def mag(b):return float(np.nextafter(np.max(b.mag()),np.inf))

def scalar_at(Z,t):
    i=np.searchsorted(Z.times,t.c)-1
    v,p,h,c=Z.data(i);d=t-Z.times[i];x=d/h
    V=v+d*p+d*d*polynomial([a/((j+1)*(j+2)) for j,a in enumerate(c)],x)
    P=p+d*polynomial([a/(j+1) for j,a in enumerate(c)],x)
    width=Ball(6.)-Ball(5.05);r=(t-5.05)/width
    if not (r.c-r.r>0 and r.c+r.r<1):raise ArithmeticError("different center")
    for c,b in ((Z.ca,[0,0,0,1,-3,3,-1]),(Z.cb,[0,0,0,-1,5,-9,7,-2])):
        fi=width*polynomial([Ball(0.)]+[Ball(a)/(n+1) for n,a in enumerate(b)],r)
        fs=width*width*polynomial([Ball(0.),Ball(0.)]+[Ball(a)/((n+1)*(n+2)) for n,a in enumerate(b)],r)
        V=V+c*fs;P=P+c*fi
    return V,diff(V,False),diff(diff(V,False),True),P

def projection(c,odd,grid,N,cs,r):
    n=np.arange(len(c.c));ix=(n[:,None]*grid)%N
    tt=cs[odd]
    return dot_matrix(c,Ball(tt.c[ix],tt.r[ix]+n[:,None]*r*(1+1e-13)+1e-295))

def trial_face(inp,side,roots,mid,where):
    ep=1-2*side; f=np.load(inp/('body-trial-'+str(side)+'.npz'));ys=f['y']
    ref=float(np.mean(roots[side]['root']));t=Ball.endpoints(*roots[side]['root'])
    tn=ref+ep*ys*ys;tn[0]=ref+ep*(.00002-8e-15);tn[-1]=mid.c+ep*(mid.r+8e-15)
    if where=='initial':i=0;tt=t+ep*.00002
    else:i=len(tn)-2;tt=mid
    ta,tb=tn[i:i+2]
    ya=((Ball(ta)-ref)*ep).sqrt();yb=((Ball(tb)-ref)*ep).sqrt();h=yb-ya
    # At the right face use the symmetric backwards Hermite formula.
    def compute(ix,jx,ta,ya,h):
        z=(tt-ta)*ep/((((tt-ref)*ep).sqrt()+ya)*h)
        def row(part):
            B=Ball(part(f['b'][ix]));C=Ball(part(f['b'][jx]));p=Ball(part(f['by'][ix]));q=Ball(part(f['by'][jx]))
            d=C-B
            return B+z*(h*p+z*(3*d-h*(2*p+q)+z*(-2*d+h*(p+q))))
        return row(np.real),row(np.imag)
    if where=='initial':return compute(i,i+1,ta,ya,h)
    return compute(i+1,i,tb,yb,-h)

def main(inp,N):
    Z=Scalar(inp/'meta.json',inp/'jets.bin');rr=json.loads((inp/'roots.json').read_text())
    roots=[Ball.endpoints(*a['root']) for a in rr];mid=(roots[0]+roots[1])*.5
    raw=next(json.loads(t) for t in (inp/'metric.ndjson').read_text().splitlines()
             if json.loads(t)['l']<=mid.c<=json.loads(t)['r'])
    l=np.nextafter(mid.c-mid.r,-np.inf); r=np.nextafter(mid.c+mid.r,np.inf)
    if l<raw['l'] or r>raw['r']:raise ArithmeticError("split the true middle circle")
    u,k,kp,w=radial_fields(raw,l,r);w=w.rng();u=u.rng()
    modal=scalar_at(Z,mid)
    anchor=Path(__file__).parents[1]/'2026-12-07-e68bc6c3-amplitude-locked-midpoint-phase.py'
    lines=anchor.read_text().splitlines()
    exact=lambda tag: Ball(np.array(literal_eval(next(z[len(tag)+1:] for z in lines if z.startswith(tag+'=')))))/1e9
    re,im=exact('RE'),exact('IM')
    lip=2*sum((j*(re.at(j).mag()+im.at(j).mag()) for j in range(1,len(re.c))))
    cs=root_table(N);arc=3.141593/N;aa=Ball(.43)
    traces=[trace_coefficients(Z,a) for a in roots]
    fields=[[trial_face(inp,k,rr,mid,q) for q in ('initial','final')] for k in range(2)]
    bounds=dict(initial=[0.,0.],reference=0.,qmid=0.)
    for first in range(0,N,256):
        grid=np.arange(first,min(first+256,N))
        vv,va,vaa,p=[projection(a,k%2 if k<3 else 0,grid,N,cs,arc) for k,a in enumerate(modal)]
        W=2*(vv+Ball(0.,8.96e-11))-(p*p+va*va)/(w*w);C=(vaa+u*p)/(w*w)-1
        Q=(-C)*w/W.sqrt();bounds['qmid']=max(bounds['qmid'],mag(Q))
        c=cs[0].at(grid);s=cs[1].at(grid);den=1+aa*aa+2*aa*c
        xc=(2*aa+(1+aa*aa)*c)/den;xs=(1-aa*aa)*s/den
        co=Ball(1.);si=Ball(0.);ar=re.at(0)
        for n in range(1,len(re.c)):
            co,si=co*xc-si*xs,si*xc+co*xs
            ar=ar+2*(re.at(n)*co-im.at(n)*si)
        ar=ar+Ball(0.,float(lip)*2.51*arc*(1+1e-13))
        B=Ball(0.)
        for side in (0,1):
            eps=1-2*side;row=root_only(rr[side],side)
            root=roots[side];i,cf=traces[side]
            mat=[angular_matrix(col,n,grid,cs,N,arc) for n,col in enumerate(cf)]
            data=eval_jets(i,Z,mat,J(0.,1.),root,eps,side)
            V,P,A=data[0][0].a[0],data[0][1].a[0],data[0][2].a[0]
            a,pa,aaa=data[1][0].a[0],data[1][1].a[0],data[2][0].a[0]
            wr=Ball.endpoints(*row['w'][0]);ur=Ball.endpoints(*row['u'][0]);ww=wr*wr
            kap,kpt=(Ball.endpoints(*v) for v in row['kap'][:2])
            W0=2*(V+Ball(0.,8.96e-11))-(P*P+a*a)/ww
            S=(A-ur*P)/ww-1;C0=(aaa+ur*P)/ww-1;M=(pa-ur*a)/ww
            U=P*(S*C0-M*M)/(C0*W0);mu=eps*(ur*S/C0+U)
            a0=kap.sqrt().recip()/32;f0=-2*a0/3
            d1=a0*(4*eps*(2*U-ur)+1.5*kpt/kap);f1=2*(mu*f0-d1)
            G0=projected(row,traces[side],Z,side,grid,N,cs,arc,(0.,0.))[0]
            vals=[]
            for real,imag in fields[side]:
                mult=np.where(np.arange(len(real.c))==0,1.,2.)
                vals.append(projection(real*mult,0,grid,N,cs,arc)-projection(imag*mult,1,grid,N,cs,arc))
            err=vals[0]-Ball(.00002).sqrt()*G0
            bounds['initial'][side]=max(bounds['initial'][side],mag(err))
            ym=((mid-root)*eps).sqrt();B=B+vals[1]+f0/(ym*ym*ym)+f1/ym
        bounds['reference']=max(bounds['reference'],mag(Q*B-ar))
    return bounds
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('--nodes',type=int,default=32768)
    a=p.parse_args();print(json.dumps(main(a.input,a.nodes),indent=2))
