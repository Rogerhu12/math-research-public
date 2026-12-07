"""Design the material terminal matrix from a signed reference coefficient stream."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.linalg import solve, svd, svdvals


class Stream:
    def __init__(self, area):
        self.clock = np.asarray(json.loads((area / 'ritz-clock.json').read_text()))
        self.head = json.loads((area / 'directional-head.json').read_text())
        if self.head['state'] != '27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203':
            raise ValueError('unexpected physical field')
        count = (area / 'ritz-coefficients.bin').stat().st_size // (8*len(self.clock)*8*4)
        self.coeff = np.memmap(area / 'ritz-coefficients.bin', '<f8', mode='r', shape=(len(self.clock),8,count,4))
        if (self.clock[:-1,1] != self.clock[1:,0]).any():
            raise ValueError('incomplete coefficient clock')
        if max(self.clock[:,2]) != len(self.clock)-1:
            raise ValueError('invalid row mapping')

    def value(self, time):
        i = min(len(self.clock)-1,np.searchsorted(self.clock[:,0],time,side='right')-1)
        c = self.clock[i]
        if not c[0] <= time <= c[1]:
            raise ValueError('time outside interval')
        t = 2*(time-c[0])/(c[1]-c[0])-1
        p = np.array([1,t,t*t])
        return self.coeff[int(c[2]),:,:,:3] @ p, c[3:6]@p,c[7:10]@p


class Meridian:
    def __init__(self, modes):
        self.m=modes
        j=np.arange(modes+1)
        self.i=j[:,None]
        self.j=j[None,:]
        self.add=self.i+self.j
        self.diff=np.abs(self.i-self.j)
        self.sign=np.sign(self.j-self.i)
        self.weight=np.where(j,0.5,1.)
        self.sqrtT=np.sqrt(34*self.weight*np.sqrt(144+9*j*j))

    def forms(self, stream, time):
        symbols,c,g=stream.value(time)
        tail=max(0,2*self.m+1-symbols.shape[1])
        if tail:
            symbols=np.pad(symbols,((0,0),(0,tail)))
        D,S,X,V=symbols[:4]
        d=.5*(D[self.diff]+D[self.add])
        s=-1.5*self.j*(S[self.add]+self.sign*S[self.diff])
        h=4.5*self.i*self.j*(X[self.diff]-X[self.add])+.5*(V[self.diff]+V[self.add])
        sym=symbols[4:,:self.m+1]
        flux=np.column_stack((c*sym[0]/16,np.zeros(self.m+1)))
        value=np.column_stack(((g*sym[1]+c*sym[2])/16,sym[3]))
        return d,s,h,flux,value

    def element(self, stream,l,r):
        h=r-l
        ll=rr=lr=fl=fr=0
        for t in (0.5-0.5/np.sqrt(3),0.5+0.5/np.sqrt(3)):
            d,s,q,p,v=self.forms(stream,l+h*t)
            st=s+s.T
            d=d/h
            # Raw variational form is minus the gradient/value rows in the stream.
            ll=ll+.5*(-d+(1-t)*st-h*(1-t)**2*q)
            rr=rr+.5*(-d-t*st-h*t*t*q)
            lr=lr+.5*(d+t*s-(1-t)*s.T-h*t*(1-t)*q)
            fl=fl+.5*(-p+h*(1-t)*v)
            fr=fr+.5*(p+h*t*v)
        return ll,lr,rr,fl,fr

    def quadratic_element(self,stream,l,r):
        h=r-l
        q=np.sqrt(3/5)
        z=[[0 for _ in range(3)] for _ in range(3)]
        rhs=[0,0,0]
        for t,w in ((.5-.5*q,5/18),(.5,4/9),(.5+.5*q,5/18)):
            d,s,v,fp,fv=self.forms(stream,l+h*t)
            b=(1-t,t,4*t*(1-t))
            a=(-1,1,4*(1-2*t))
            for i in range(3):
                rhs[i]=rhs[i]+w*(a[i]*fp+h*b[i]*fv)
                for j in range(i,3):
                    z[i][j]=z[i][j]-w*((a[i]*a[j]/h)*d+a[i]*b[j]*s+b[i]*a[j]*s.T+(h*b[i]*b[j])*v)
        c=solve(z[2][2],np.column_stack((z[0][2].T,z[1][2].T,rhs[2])),assume_a='sym',check_finite=False)
        n=self.m+1
        c0,c1,cp=c[:,:n],c[:,n:2*n],c[:,2*n:]
        return z[0][0]-z[0][2]@c0,z[0][1]-z[0][2]@c1,z[1][1]-z[1][2]@c1,rhs[0]-z[0][2]@cp,rhs[1]-z[1][2]@cp

    def half(self,stream,points,backwards):
        n=self.m+1
        lap=np.diag((.143429934 if backwards else .225620999)*3*np.arange(n)*self.weight)
        col=np.zeros((n,2))
        trace=np.zeros((1,n))
        trace[0,0]=1
        offset=np.zeros((1,2))
        for i,(a,b) in enumerate(zip(points,points[1:])):
            ll,lr,rr,fl,fr=self.element(stream,min(a,b),max(a,b))
            if backwards:
                ll,lr,rr,fl,fr=rr,lr.T,ll,fr,fl
            q=lap+ll
            y=solve(q,np.column_stack((lr,col+fl)),assume_a='sym',check_finite=False)
            jump=y[:,:n]
            forcing=y[:,n:]
            lap=rr-lr.T@jump
            lap=(lap+lap.T)*.5
            col=fr-lr.T@forcing
            offset=offset-trace@forcing
            trace=-trace@jump
        return lap,col,trace,offset

    def close(self,left,right):
        n=self.m+1
        eye=np.eye(n,dtype=complex)
        def coords(half,orientation):
            mat,col,row,offset=half
            s=1/self.sqrtT
            k=mat*s[:,None]*s[None,:]
            b=col*s[:,None]
            # u scaled by sqrt(T), and y = p_left/sqrt(T) + i sqrt(T) u.
            w=solve(orientation*k+1j*eye,eye,assume_a='sym',check_finite=False)
            z=-orientation*(w@b)
            rr=row*s
            return w,z,rr@w,offset+rr@z
        uL,bL,gL,cL=coords(left,1)
        uR,bR,gR,cR=coords(right,-1)
        modes=np.arange(n)
        anchor=(1-.43**2)*modes*.43**np.maximum(0,modes-1)/self.sqrtT
        field=-2j*(uL-uR)
        t=np.block([[field,-2j*(bL-bR)],[gL-gR,cL-cR],[(anchor@uL)[None,:],(anchor@bL)[None,:]]])
        self.terminal=t
        l,sv,r=svd(t,full_matrices=False,check_finite=False)
        def peaks(z):
            return [[int(j),float(abs(z[j])**2)] for j in np.argsort(-abs(z)**2)[:8]]
        active=[dict(value=float(sv[i]),incoming=peaks(r[i]),test=peaks(l[:,i])) for i in (-1,-2,-3)]
        a=eye-2j*uL
        b=eye-2j*uR
        return dict(active=active,minimum=float(sv[-1]),lastFive=sv[-5:].tolist(),fieldMinimum=float(svdvals(field)[-1]),
                    unitaryDefect=max(np.linalg.norm(a.conj().T@a-eye,np.inf),np.linalg.norm(b.conj().T@b-eye,np.inf)))

def grid(stream,spacing,outer):
    source=np.array(stream.head['grid'])
    anchor=source[stream.head['anchor']]
    points=np.asarray([source[0],4.670,anchor,6.233,source[-1]])
    if not np.all(np.diff(points)>0):
        raise ValueError('anchor outside physical core')
    grids=[np.linspace(l,r,int(np.ceil((r-l)/(spacing if k in (1,2) else outer)))+1)
           for k,(l,r) in enumerate(zip(points,points[1:]))]
    left=np.concatenate((grids[0][:-1],grids[1]))
    right=np.concatenate((grids[2][:-1],grids[3]))[::-1]
    return left,right


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('area',type=Path)
    p.add_argument('--m',type=int,required=True)
    p.add_argument('--spacing',type=float,required=True)
    p.add_argument('--outer',type=float,required=True)
    p.add_argument('--order',type=int,choices=(1,2),default=2)
    args=p.parse_args()
    obj=Stream(args.area)
    m=Meridian(args.m)
    if args.order==2:
        m.element=m.quadratic_element
    l,r=grid(obj,args.spacing,args.outer)
    result=m.close(m.half(obj,l,False),m.half(obj,r,True))
    print(json.dumps(dict(m=args.m,order=args.order,left=len(l)-1,right=len(r)-1,storedFourierOrder=obj.coeff.shape[2]-1,**result)))
