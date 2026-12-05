"""Choose a physical height and two positive section weights from the true rim slopes.

For fixed k the scalar comparison equation is h_ZZ=k**2 h. The acceleration cost
is maximized analytically along each whole height interval at each tested angle.
"""
import numpy as np

def mode(length,k,h0,h1):
    if k<1e-9:
        p=(h1-h0)/length
        return p,p,np.zeros_like(p)
    A=k*length;sh=np.sinh(A);ch=np.cosh(A)
    p0=k*(h1-ch*h0)/sh;p1=k*(ch*h1-h0)/sh
    energy=p0**2-(k*h0)**2
    point=np.sqrt(np.maximum(0.,.5*(1+3*energy)))
    values=[]
    for slope in (p0,p1,0*p0,point,-point):
        v=np.clip(slope,p0,p1)
        values.append(k*np.sqrt(np.maximum(0.,v*v-energy))/(1+v*v)**1.5)
    return p0,p1,np.max(values,axis=0)

def fixed(p,options):
    h0,h1=p['left'][0],p['right'][0];true0,true1=p['left'][1],p['right'][1];limit=1/(2*p['r'])
    rows=[]
    for L in options['lengths']:
        for k in options['rates']:
            p0,p1,q=mode(L,k,h0,h1)
            left=(true0-p0);right=(p1-true1)
            e=[float(left.min()),float(right.min()),float((limit-q).min())]
            ids=[int(left.argmin()),int(right.argmin()),int(q.argmax())]
            rows.append(dict(L=L,k=k,clearance=e,angles=p['phi'][ids].tolist(),score=min(e[0],e[1],.35*e[2])))
    return sorted(rows,key=lambda x:-x['score'])

def measure(z,u,zl,zr,k,lower,upper):
    a=lower.section(np.full_like(u,zl),u);b=upper.section(np.full_like(u,zr),u)
    L=zr-zl
    if k>1e-9:
        denom=np.sinh(k*L)
        U=np.sinh(k*(zr-z))/denom;V=np.sinh(k*(z-zl))/denom
        Uz=-k*np.cosh(k*(zr-z))/denom;Vz=k*np.cosh(k*(z-zl))/denom
    else:
        U=(zr-z)/L;V=1-U;Uz=np.full_like(z,-1/L);Vz=-Uz
    h=U*a[0]+V*b[0]
    return np.stack((h,Uz*a[0]+Vz*b[0],k*k*h,U*a[3]+V*b[3],Uz*a[3]+Vz*b[3],U*a[5]+V*b[5]))

def budget(row):
    k,L=row['k'],row['L']
    return dict(endpoint_slopes=row['clearance'][:2],entire_height_q_limit=row['clearance'][2],
                positive_weights=True,dimensionless_rate=k*L)

class SmoothBridge:
    """Convolve only across the two actual seams, with positive height weights and literal hard openings."""
    def __init__(self,body,wide,r,lo,upper,k,width):
        self.body=body;self.r=r;self.zl=lo;self.zr=upper;self.left=wide;self.k=k;self.width=width
        self.nodes,self.weights=np.polynomial.legendre.leggauss(12)
        self.norm=1/np.polynomial.polynomial.polyint(np.polynomial.polynomial.polypow([1.,0.,-1.],4))[1::2].sum()/2
    def raw(self,z,u):
        y=np.empty((6,len(z)));low=z<self.zl;high=z>self.zr;middle=~(low|high)
        if low.any():y[:,low]=self.left.section(z[low],u[low])
        if high.any():y[:,high]=self.right.section(z[high],u[high])
        if middle.any():y[:,middle]=measure(z[middle],u[middle],self.zl,self.zr,self.k,self.left,self.right)
        return y
    def smooth(self,z,u,seam):
        # Integrate the piecewise second derivative and include the exact negative slope atom.
        w=self.width;cut=np.clip((z-seam)/w,-1.,1.)
        full=np.zeros((6,len(z)));total=np.zeros(len(z))
        for a,b in ((-np.ones_like(z),cut),(cut,np.ones_like(z))):
            for n,wt in zip(self.nodes,self.weights):
                s=.5*((1-n)*a+(1+n)*b);d=.5*(b-a)*wt*self.norm*(1-s*s)**4
                full+=d*self.raw(z-w*s,u);total+=d
        if np.max(abs(total-1))>1e-11:raise ArithmeticError('Compact convolution weight lost its positive unit mass')
        pp=measure(np.full_like(z,seam),u,self.zl,self.zr,self.k,self.left,self.right)[1]
        slope=(pp-self.left.section(np.full_like(z,seam),u)[1] if seam==self.zl else
               self.right.section(np.full_like(z,seam),u)[1]-pp)
        full[2]+=slope*(self.norm/w)*np.maximum(0.,1-((z-seam)/w)**2)**4
        return full
    def center(self,z,u):
        z,u=np.broadcast_arrays(z,u);z=z.ravel();u=u.ravel()
        V=self.raw(z,u);w=self.width
        for seam in (self.zl,self.zr):
            use=abs(z-seam)<3*w
            if not use.any():continue
            zz,pp=z[use],u[use];A=V[:,use];F=self.smooth(zz,pp,seam);d=zz-seam
            t=np.clip(3-abs(d)/w,0.,1.);s=t**3*(10-15*t+6*t*t)
            sp=-np.sign(d)*30*t*t*(1-t)**2/w;spp=60*t*(1-t)*(1-2*t)/w**2
            result=A+s[None,:]*(F-A)
            result[1]+=sp*(F[0]-A[0]);result[2]+=2*sp*(F[1]-A[1])+spp*(F[0]-A[0])
            result[4]+=sp*(F[3]-A[3]);V[:,use]=result
        return V
