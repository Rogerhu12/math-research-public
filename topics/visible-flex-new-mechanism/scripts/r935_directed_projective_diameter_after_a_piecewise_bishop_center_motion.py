"""Directed enclosures for the genuine piecewise Bishop center and both reoriented projective meridian legs."""
from fractions import Fraction as Q
from r935_ambient_projective_polar_jets_and_whole_endpoint_supports import Body,F,prange,I,box
from r935_projective_elliptical_latitudes_on_a_piecewise_bishop_center import pieces,AXES


class FoldedEndpoint(Body):
    def __init__(self,world,power,pose):
        super().__init__(world.model,world.axis,world.modes,world.fields,power)
        qs=[[F(float(a)) for a in v] for v in pose]
        self.bands=pieces(self.ax[2],qs)
        self.ds=2*self.ax[2]/len(self.bands)

    def radial(self,l,r):
        result=super().radial(l,r)
        def height(z):return self.ax[2]*(z-self.alpha)/(1-self.alpha*z)
        def fromheight(s):return (s+self.alpha*self.ax[2])/(self.ax[2]+self.alpha*s)
        L,R=height(l),height(r)
        envelope={}
        def include(key,p):
            if key in envelope:
                a,b=envelope[key];envelope[key]=min(a,p.a),max(b,p.b)
            else:envelope[key]=p.a,p.b
        for j,(pre,center,u,i0,i1,K,KK) in enumerate(self.bands):
            s0=self.ds*j-self.ax[2];s1=s0+self.ds
            a=max(s0,L);b=min(s1,R)
            if a>b:continue
            low=(a-s0)/self.ds;high=(b-s0)/self.ds
            raw=prange(u,low,high);uu=raw.sq()
            den=1+uu;inv=I(1/den.b,1/den.a)
            sine=2*raw*inv;cosine_loss=2*uu*inv
            z=I(fromheight(a),fromheight(b));zq=z.sq()
            k=1-self.alpha*z;ki=I(1/k.b,1/k.a)
            radius=self.c*ki*(1-zq).sqrt()*(self.b+(1-self.b)*zq).sqrt()
            xyr=(self.ax[0]*radius,self.ax[1]*radius)
            primitive0=prange(i0,low,high);primitive1=prange(i1,low,high)
            for d in range(3):
                cc=I(center[d])+pre[d,2]*primitive0+sum(pre[d,k]*K[k,2] for k in range(3))*primitive1
                if d==2:cc-=I(a,b)
                include((d,0,0),cc)
                for k in range(2):
                    value=I(pre[d,k]-int(d==k))
                    value+=sum(pre[d,m]*K[m,k] for m in range(3))*sine
                    value+=sum(pre[d,m]*KK[m,k] for m in range(3))*cosine_loss
                    include((d,1,k),value*xyr[k])
        if len(envelope)!=9:raise ValueError('invalid complete latitude interval')
        return result+[(d,k,t,box(a,b)) for (d,k,t),(a,b) in envelope.items()]
