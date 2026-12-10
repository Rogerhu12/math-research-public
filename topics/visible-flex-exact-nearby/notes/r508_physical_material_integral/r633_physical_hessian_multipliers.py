"""Pointwise action of a frozen radial multiplier on two physical Hessian rows."""
from fractions import Fraction
from functools import lru_cache
import numpy as np
from scipy.linalg import solve
from r633_full_critical_source import lebesgue
from r607_south_physical_dtn import CollarBank
from material_terminal_complete_angular_sweep import fourier_grid

n=355
m=np.arange(n)
s=np.sqrt(np.where(m==0,1.,2.))
L=8192
roots=fourier_grid()[2][1]
ix=(np.arange(L//2+1)[:,None]*m[None,:])%L
even=roots[ix]*s
odd=roots[(ix-L//4)%L]*s
odd[:,0]=0
R0=np.sqrt(2*n-1)
up=1.000005
def matrix(c,odd_input):
 i=m[:,None];j=m[None,:];q=np.abs(i-j)
 t=.5*(c[i+j]+(np.sign(j-i) if odd_input else 1)*c[q])*s[:,None]*s
 if odd_input:t[:,0]=0
 return t

def angular_price(T,ib,z1,z2):
 a=even@T
 bnorm=np.sum(ib*ib,axis=1)
 proj=np.sum(a*ib,axis=1)/np.maximum(1e-120,bnorm)
 rem=a-proj[:,None]*ib
 rad=np.sqrt(np.sum(rem*rem,axis=1))
 factor=z1/max(z2,1e-150)
 cutoff=np.maximum(0.,np.abs(proj)-factor*rad/np.sqrt(np.maximum(1e-100,bnorm*(bnorm-factor*factor))))
 beta=np.where(bnorm>factor*factor,np.copysign(cutoff,proj),0.)
 err=a-beta[:,None]*ib
 gram=np.sqrt(np.sum(err*err,axis=1))*up+1e-120
 # Frozen root grid entries have absolute error below 3.1e-11.
 # The BLAS row is formed from 355 entries; bound evaluation,
 # normalization, the selected center subtraction and norm conversion.
 tnorm=min(np.linalg.norm(T,'fro')*up,np.sqrt(np.linalg.norm(T,1)*np.linalg.norm(T,np.inf))*up)
 gram+=1e-9*R0*(tnorm+abs(beta))+2e-11*(np.max(np.sum(abs(T),axis=1))+1)*R0
 return up*(abs(beta)*z1+gram*z2),tnorm

def norms(t):
    return min(float(np.linalg.norm(t,'fro')),float(np.sqrt(np.linalg.norm(t,1)*np.linalg.norm(t,np.inf))))*up+1e-99


def physical_interval(header,ends):
    a,b=map(lambda z:Fraction(float(z)),header[:2])
    left,right=map(lambda z:Fraction(float(z)),ends)
    lo=(2*max(a,left)-a-b)/(b-a)
    hi=(2*min(b,right)-a-b)/(b-a)
    if not -1<=lo<hi<=1:raise ValueError('bad physical overlap')
    mid=(lo+hi)/2
    for l,r in ((lo,mid),(mid,hi)):
        center=float((l+r)/2)
        half=float(max(abs(l-Fraction(center)),abs(r-Fraction(center))))*up+1e-18
        yield center,half,float(max(abs(l),abs(r)))*up+1e-18


def price(bank,ends,g,amin,branches):
    if not amin>0 or not len(branches)==2:raise ValueError('invalid radial reserve or source')
    maxima=np.zeros(2)
    projection=up*float(lebesgue())
    bern=up/(1-.5*(3.14159265359*(n-1)/L)**2)
    for k,(header,*_) in enumerate(bank.rows):
        coeff=bank.coeff(k)[:3,:,:709]
        if not (np.isfinite(coeff).all() and np.min(header[2:5])>=0):
            raise ValueError('invalid physical cubic')
        for center,half,max_time in physical_interval(header,ends):
            c=coeff[:,0]+center*coeff[:,1]+center**2*coeff[:,2]+center**3*coeff[:,3]
            radial=matrix(c[0],False)
            channel=[matrix(c[1],True),matrix(c[2],False),np.eye(n)]
            speed=abs(coeff[:,1])+2*max_time*abs(coeff[:,2])+3*max_time**2*abs(coeff[:,3])
            error=up*(np.array([g['dA'],g['dE'],g['dD']])+11*np.array(header[2:5])+
                      half*2*np.sum(speed,axis=1)+2e-12*np.sum(abs(coeff),axis=(1,2))+1e-99)
            # The matrix from any stable solve is a witness; its actual residual is charged below.
            solves=np.split(solve(radial,np.column_stack(channel),assume_a='sym',check_finite=True),3,axis=1)
            sampled=np.zeros((2,len(even)))
            for kind,(op,raw,inbasis,e) in enumerate(zip(solves,channel,(odd,even,even),(error[1],error[2],0.))):
                nrm=norms(op)
                residual=np.linalg.norm(radial@op-raw,'fro')*up
                residual+=2e-12*(np.linalg.norm(radial,'fro')*np.linalg.norm(op,'fro')+np.linalg.norm(raw,'fro'))+1e-90
                uncertainty=up*R0*(residual+e+error[0]*nrm)/amin
                for r,(s1,s2,t1,t2,f,other) in enumerate(branches):
                    z,zz=((s1,s2),(t1,t2),(projection*f,f))[kind]
                    if zz==0:continue
                    estimate,_=angular_price(op,inbasis,z,zz)
                    sampled[r]+=(2 if kind==0 else 1)*(estimate+uncertainty*zz)
            maxima=np.maximum(maxima,bern*np.max(sampled,axis=1))
    costs=up*(maxima+np.array([b[5] for b in branches]))+1e-99
    if np.any(costs<=0) or not np.all(np.isfinite(costs)):raise ValueError('invalid complete radial price')
    return costs
