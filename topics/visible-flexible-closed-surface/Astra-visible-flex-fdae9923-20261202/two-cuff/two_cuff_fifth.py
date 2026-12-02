"""Fifth-order cylindrical Cauchy lift; compare the actual full metric near the seams."""
import argparse
import runpy
import sys
import numpy as np
from numpy.polynomial import Polynomial
from two_arc_outer_cuff import cuff
from two_cuff_physical import Shell, BI, meridian, inner, trace, rot
from two_cuff_forms import terms

class FifthShell(Shell):
    def __init__(self,jmax,mmax,y,u,length=2.2,width=.08,b=.02):
        super().__init__(jmax,mmax,y,u,length,width,b)
        R=meridian(np.array([1.]),length,width)[0][0]
        source=(inner(u),cuff(R,b,u,order=96,mirror=True)[:3])
        k2=np.pi*(-1 if width else 3)
        yi=Polynomial([0,1]);yo=Polynomial([1,-1])
        def add(g,data):
            a,au,auu=data;aw=au+rot(a);aww=auu+2*rot(au)+rot(rot(a))
            h,h1,h2=[g.deriv(k)(y)[:,None,None] for k in range(3)]
            for z,q,f in zip(self.base,(h,h1,h,h2,h1,h),(a,a,aw,a,aw,aww)):z+=q*f
        for side in (0,1):
            a=trace(u,bool(side),b if side else BI)
            # Shape S=1-|nu/theta'|^2 and its first two ordinary angular jets.
            axis=2 if a[0].ndim==3 else 1
            q0=1-(a[0]*a[0]).sum(axis)
            q1=-2*(a[0]*a[1]).sum(axis)
            q2=-2*((a[1]*a[1]).sum(axis)+(a[0]*a[2]).sum(axis))
            sign=1 if not side else -1
            lam3=sign*length*k2/3
            lam4=-sign*length*np.pi/2
            d4=[];d5=[]
            for l,q in enumerate((q0,q1,q2)):
                unit=np.zeros_like(a[l])
                if l==0:unit[:,0]=1
                v=a[l]-unit
                diff=source[side][l]-source[1-side][l]
                cubic=lam3*v+10*diff
                fourth=lam4*v-15*diff+8*cubic
                fifth=6*diff-28*cubic+8*fourth
                fifth[:,2]+=length*k2*k2*q/10
                d4.append(fourth);d5.append(fifth)
            t,other=(yi,yo) if not side else (yo,yi)
            add(t**4*other**8,d4);add(t**5*other**8,d5)
        p=y*(1-y);pd=1-2*y
        g=(16*p*p)[:,None,None,None]
        gd=(32*p*pd)[:,None,None,None]
        gdd=(32*(pd*pd-2*p))[:,None,None,None]
        jx,jy,ju,jyy,jyu,juu=self.J
        self.J=[g*jx,g*jy+gd*jx,g*ju,g*jyy+2*gd*jy+gdd*jx,g*jyu+gd*ju,g*juu]

def check():
    u=(np.arange(241)+.13)*np.pi/241
    for t in (.02,.01,.005,.0025):
        ans=[]
        for cls in (Shell,FifthShell):
            mod=cls(2,1,np.array([t,1-t]),u)
            ans.append(terms(mod,np.zeros(len(mod.keys)))[1][0])
        print('distance, cubic and fifth Gram', t,*ans)

if __name__=='__main__':
    if sys.argv[1:2]==['solve']:
        # The standard fit CLI, changing only the explicitly selected physical
        # map. Local process state is isolated from cubic solves.
        sys.argv=sys.argv[:1]+sys.argv[2:]
        import two_cuff_physical
        two_cuff_physical.Shell=FifthShell
        runpy.run_module('two_cuff_solve',run_name='__main__')
    else:check()
