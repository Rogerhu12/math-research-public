"""Multiple shooting with two Gauss stages on the complete reflected meridian.

Physical values at the outer end are boundary rows. Intermediate coordinates are
eliminated per element, so growing homogeneous polar columns are never marched
across the entire active hemisphere in order to cancel them at the rim.
"""
import json
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from hermite_mirror_cubic_jets import (Background,initial,J,NQ,m,ij,world,fft,dot,q)

OUT=Path("mirror_multiple_native")
OUT.mkdir(exist_ok=True)
A=np.array([[.25,.25-np.sqrt(3.)/6],[.25+np.sqrt(3.)/6,.25]])
EYE=np.eye(2)
nodes=A.sum(axis=1)


class Assembly:
    def __init__(self,bg,sub,cylinder):
        self.bg=bg
        endpoints=[]
        for l,r,g in bg.parts[:-1]+[(0.,cylinder*bg.rw,bg.cylinder)]:
            parts=np.linspace(l,r,sub+1)
            for a,b in zip(parts[:-1],parts[1:]):
                endpoints.append([np.array(g(a+(b-a)*c)) for c in nodes])
                for z in endpoints[-1]:z[-1]*=b-a
        self.geom=np.array(endpoints)
        self.e=len(endpoints)
        self.transfer={}
        self.polar=[]
        for j in m:
            h=np.zeros_like(m,dtype=complex);h[j]=1./bg.r0**j if j else 1.
            if j:h[j]/=2
            polar=initial(bg,[h])[0][0,:,j]
            self.polar.append(polar)
            self.make(j)
    def make(self,j):
        g=self.geom;r,p,c,km,ds=g.transpose(2,0,1)
        M=np.zeros((self.e,2,2,2))
        if j==0:
            M[:,:,0,0]=p/r
        else:
            M[:,:,0,0]=(1-j*j)*p/r
            M[:,:,0,1]=-j*j*c/r
            M[:,:,1,:]=-(p/c)[:,:,None]*M[:,:,0,:]
        M*=ds[:,:,None,None]
        a=A[None,:,None,:,None]*M[:,None,:,:,:].transpose(0,1,3,2,4)
        W=np.linalg.inv(np.eye(4)-(a.reshape(self.e,4,4)))
        L=W@np.tile(EYE,(2,1))
        P=EYE+.5*np.einsum('eabc,eacj->ebj',M,L.reshape(self.e,2,2,2))
        self.transfer[j]=(M,W,L,P)
    def factor(self,j,homogeneous):
        M,W,L,P=self.transfer[j]
        nr=2*(self.e+1)
        rr=[];cc=[];vv=[]
        def push(i,k,x):
            rr.append(i);cc.append(k);vv.append(x)
        for e in range(self.e):
            for i in range(2):
                g=2*e+i
                push(g,2*(e+1)+i,1.)
                for k in range(2):push(g,2*e+k,-P[e,i,k])
        if homogeneous:
            push(nr-2,0,1);push(nr-1,1,1.)
        else:
            v=self.polar[j];norm=np.linalg.norm(v)
            push(nr-2,0,-v[1]/norm);push(nr-2,1,v[0]/norm)
            push(nr-1,nr-1,1.)
        H=coo_matrix((vv,(rr,cc)),shape=(nr,nr)).tocsc().astype(complex)
        return splu(H)
    def solve(self,j,src,initial_value,fixed,fac):
        M,W,L,P=self.transfer[j];nr=2*(self.e+1)
        weighted=src*self.geom[:,:,4,None]
        load=np.einsum('ab,ebi->eai',A,weighted)
        eta=np.einsum('eij,ej->ei',W,load.reshape(self.e,4))
        total=.5*np.sum(weighted+np.einsum('eaij,eaj->eai',M,eta.reshape(self.e,2,2)),axis=1)
        rhs=np.empty(nr,complex);rhs[:-2]=total.ravel()
        v=self.polar[j]
        if fixed:rhs[-2:]=initial_value
        else:rhs[-2:]=[(-v[1]*initial_value[0]+v[0]*initial_value[1])/np.linalg.norm(v),0.]
        y=fac.solve(rhs).reshape(self.e+1,2)
        stage=(np.einsum('eij,ej->ei',L,y[:-1])+eta).reshape(self.e,2,2)
        dy=np.einsum('eaij,eaj->eai',M,stage)/self.geom[:,:,4,None]+src
        h=np.vdot(v,y[0]-initial_value)/np.vdot(v,v)
        return stage,dy,y,h


def fftv(v):return np.fft.rfft(v,axis=-1)[...,:J+1]/NQ
def inv(v):return np.fft.irfft(v,n=NQ,axis=-1)*NQ
def prod(a,b):return np.sum(a*b,axis=-2)


def series(bg,asm,weights,factors):
    h1=np.zeros(J+1,complex);h1[2]=.5*weights[0]*bg.famp[0]
    h1[5]=-.5j*weights[1]*bg.famp[1]
    harms=[];ss=[];qs=[];sqs=[];spans=[]
    r,p,c,km,_=[a[:,:,None] for a in asm.geom.transpose(2,0,1)]
    records=[];norms=[]
    for k in range(3):
        H=h1.copy() if k==0 else np.zeros_like(h1)
        raw=initial(bg,harms+[H])[0][-1]
        span=set(np.nonzero(H)[0]);span|={-j for j in span}
        for i in range(k):span|={a+b for a in spans[i] for b in spans[k-1-i]}
        spans.append(span)
        shape=(asm.e,2,J+1)
        if k:
            aa=-.5*sum(prod(ss[i],ss[k-1-i]) for i in range(k))
            bb=-sum(prod(ss[i],qs[k-1-i]) for i in range(k))
            cc=-.5*sum(prod(qs[i],qs[k-1-i]) for i in range(k))/r
            cs=(-sum(prod(sqs[i],qs[k-1-i]) for i in range(k))-p*cc)/r
            aa,bb,cc,cs=[fftv(v) for v in (aa,bb,cc,cs)]
        else:aa,bb,cc,cs=[np.zeros(shape,complex) for _ in range(4)]
        for j in m:
            if j not in span:
                for v in (aa,bb,cc,cs):v[:,:,j]=0.
        dU=-ij*bb/r
        dW=aa/c-(p/c)*dU-km*cc/c**2
        dU[:,:,0]=bb[:,:,0]/r[:,:,0]
        dW[:,:,0]=aa[:,:,0]/c[:,:,0]-km[:,:,0]*cc[:,:,0]/c[:,:,0]**2
        U,W,US,WS=[np.zeros(shape,complex) for _ in range(4)]
        endpoints=np.zeros((J+1,2),complex)
        for j in sorted(span):
            if j<0:continue
            fixed=k==0 or (k==2 and j in (2,5))
            src=np.stack([dU[:,:,j],dW[:,:,j]],axis=-1)
            if (j,fixed) not in factors:factors[j,fixed]=asm.factor(j,fixed)
            v,vs,ys,h=asm.solve(j,src,raw[:,j],fixed,factors[j,fixed])
            U[:,:,j],W[:,:,j]=v[:,:,0],v[:,:,1]
            US[:,:,j],WS[:,:,j]=vs[:,:,0],vs[:,:,1]
            endpoints[j]=ys[-1]
            if not fixed:H[j]=h/(2*bg.r0**j) if j else h
        a=U+cc;a[:,:,0]=cc[:,:,0]
        b=np.empty_like(a);b[:,:,0]=U[:,:,0];b[:,:,1:]=-U[:,:,1:]/ij[1:]
        f=W-p*cc/c
        da=US+cs;da[:,:,0]=cs[:,:,0]
        db=np.empty_like(b);db[:,:,0]=US[:,:,0];db[:,:,1:]=-US[:,:,1:]/ij[1:]
        df=WS+km*cc/c**2-p*cs/c
        ss.append(inv(np.stack([da,db,df],axis=-2)))
        qs.append(inv(np.stack([ij*a-b,ij*b+a,ij*f],axis=-2)))
        sqs.append(inv(np.stack([ij*da-db,ij*db+da,ij*df],axis=-2)))
        norms.append(float(np.max(abs(inv(np.stack([a,b,f],axis=-2))))))
        records.append(endpoints)
        harms.append(H)
    return np.array(records),norms


def main():
    original=json.loads(Path('mirror_parent/records.json').read_text())
    records=[]
    for row in original:
        if row['width'] not in (.65,1.25) or row['ease']!=.06:continue
        bg=Background(row,row['source'])
        for cylinder in (.12,.60):
            for sub in (24,48):
                asm=Assembly(bg,sub,cylinder);fac={}
                ans=[]
                for w in [(1,0),(0,1),(1,1)]:
                    ep,norm=series(bg,asm,w,fac)
                    ans.append(dict(weights=w,linear=list(2*np.abs(ep[0,[2,5],1])),
                           quadraticResidual=float(np.max(np.abs(ep[1,:,1]))),
                           twoCubic=[float(2*ep[2,2,1].real),float(-2*ep[2,5,1].imag)],
                           nonresCubic=float(np.max(abs(np.delete(ep[2,:,1],[2,5])))),
                           maxXYZComponent=norm))
                a,b,ab=[np.array(k['twoCubic']) for k in ans]
                mat=np.array([[a[0],ab[0]-a[0]],[ab[1]-b[1],b[1]]])
                rec=dict(height=row['height'],width=bg.width,cylinder=cylinder,sub=sub,
                         results=ans,matrix=mat.tolist(),det=float(np.linalg.det(mat)))
                records.append(rec)
                (OUT/'multiple.json').write_text(json.dumps(records,allow_nan=False))
                print('MULTIPLE_JET '+json.dumps(dict(height=row['height'],width=bg.width,
                      cylinder=cylinder,sub=sub,matrix=mat.tolist(),first=ans[-1]['linear'],
                      second=ans[-1]['quadraticResidual'],thirdOther=ans[-1]['nonresCubic'],
                      size=ans[-1]['maxXYZComponent']),allow_nan=False),flush=True)
    print('ALL_MULTIPLE_JET '+str(len(records)),flush=True)


if __name__=='__main__':main()
