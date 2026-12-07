"""Full-angle Cauchy propagation from the literal wide strong waist using the radial GC system.

R is the inverse of positive hoop curvature and V=R m for the waist-to-pole
meridional orientation. Cartesian axes are initialized once at the actual waist.
The spectral filter removes the top third only for nonlinear evolution. All
reported world diagnostics use the literal Fourier interpolation of the positions.
"""
import argparse,json
import numpy as np
R0=.8590125446526646
W=1.3859281964837653
L=.02
CUT=L+W*(4/9)
PC=.8010943018221144
BETA=np.array([-4.783275276183692,-2.343454979354222,6.021432729541594,-.24828328884301643,-.2699991271766052])
from scipy.integrate import quad,solve_ivp

class WideReference:
    """The analytic P(t) radial driver; t=(s-L)/W and r_s=-P."""
    def __init__(self):
        self.ri=R0+.2*(1-np.cos(3.6*L))/3.6
        self.a=-.2*np.sin(3.6*L)-PC
        self.b=2*self.a-W*.2*3.6*np.cos(3.6*L)
        self.v=0.
        rr=self.ri-W*quad(lambda u:self.p(u)[0],0.,1.,epsabs=2e-14)[0]
        self.v=W*(1-PC*PC)/rr
        self.r=solve_ivp(lambda t,y:[-W*self.p(t)[0]],(0.,1.),[self.ri],method="DOP853",rtol=1e-13,atol=2e-15,max_step=.015,dense_output=True).sol
    def p(self,t):
        w=np.pi*np.arange(5)
        b=BETA@np.cos(w*t);bp=-(BETA*w)@np.sin(w*t)
        f=self.a+self.b*t+t*t*b
        fp=self.b+2*t*b+t*t*bp
        P=PC+(1-t)**2*f+self.v*t*t*(1-t)*(1.5-2.5*t)
        Pt=(1-t)**2*fp-2*(1-t)*f+self.v*(3*t-12*t*t+10*t**3)
        return P,Pt
    def jets(self,s):
        if s<=L:
            return R0+.2*(1-np.cos(3.6*s))/3.6,.2*np.sin(3.6*s),.72*np.cos(3.6*s)
        t=(s-L)/W;p,pp=self.p(t)
        return float(self.r(t)[0]),-p,-pp/W

class Hyperbolic:
    def __init__(self,n,params,rise=None,rimK=.05,lead=L,tail=None):
        self.n=n;self.q=q=2*np.pi*np.arange(n)/n;self.k=np.fft.fftfreq(n,1/n)
        self.mask=np.abs(self.k)<=n//3
        self.old=WideReference();self.ctrl=params;self.rise=rise;self.lead=lead;self.rimK=rimK;self.tail=tail
        if rise is not None:
            rr,rs,_=self.old.jets(lead)
            self.sol=solve_ivp(lambda s,y:[y[1],-self.designK(s)*y[0]],(lead,lead+rise),[rr,rs],method="DOP853",rtol=3e-13,atol=2e-15,max_step=rise/40,dense_output=True).sol
        def weight(q):
            if q<=.72:return np.cos(q)**6
            if q>=1.02:return 0.
            u=(q-.72)/.30
            return np.cos(q)**6/(1+np.exp(np.clip(1/(1-u)-1/u,-680,680)))
        a=.8*np.pi/2/quad(weight,0,1.02,points=[.72],epsabs=2e-14)[0]
        folded=np.arccos(abs(np.cos(q)));speed=np.array([.2+a*weight(v) for v in folded])
        phi=q+self.d((speed-speed.mean())[:,None],-1)[:,0]
        eq=np.c_[-np.sin(phi),np.cos(phi),np.zeros(n)];es=np.tile([0,0,1.],(n,1))
        F=R0*self.d(eq,-1);self.ini=np.column_stack([R0/speed,np.zeros(n),F,es,eq,np.cross(es,eq)])
    def d(self,v,o):
        f=np.fft.fft(v,axis=0)
        if o==-1:
            k=self.k.copy();k[0]=1;f[0]=0
        else:k=self.k
        return np.fft.ifft(f*((1j*k)**o)[:,None],axis=0).real
    def designK(self,s):
        r,_,rss=self.old.jets(s);width=self.rise if self.tail is None else min(self.rise,self.tail)
        t=np.clip((s-(self.lead+self.rise-width))/width,0,1);a=t**3*(10+t*(-15+6*t))
        return -(1-a)*rss/r+a*self.rimK
    def jets(self,s):
        if self.rise is not None and s>self.lead:
            r,rs=self.sol(s);return r,-rs,self.designK(s)
        r,rs,rss=self.old.jets(s)
        if len(self.ctrl) and L<s<CUT:
            t=(s-L)/(CUT-L);z=t*(1-t);b=np.exp(4-1/z);a=(1-2*t)/z**2;ap=-2/z**2-2*(1-2*t)**2/z**3
            f=np.arange(len(self.ctrl))*np.pi;w=np.asarray(self.ctrl)/(1+(np.arange(len(f))/2)**2)
            cc=np.cos(f*t);sn=np.sin(f*t)
            r+=b*(cc@w);rs+=b*((a*cc-f*sn)@w)/(CUT-L)
            rss+=b*((((a*a+ap)-f*f)*cc-2*a*f*sn)@w)/(CUT-L)**2
        return r,-rs,-rss/r
    def field(self,s,z):
        r,p,K=self.jets(s);R=z[:,0];V=z[:,1];F,es,eq,N=z[:,2:].reshape(-1,4,3).transpose(1,0,2)
        qr,qv=self.d(z[:,:2],1).T
        fr=(V*qr-R*qv-p*R*(1-V*V-K*R*R))/r
        fv=(K*R*qr+V*qv+p*V*(1+V*V+K*R*R))/r
        mat=np.fft.fft(np.c_[fr,fv],axis=0);mat[~self.mask]=0
        m=V/R;l=K*R+V*m
        return np.column_stack([np.fft.ifft(mat,axis=0).real,es,l[:,None]*N,m[:,None]*N,-l[:,None]*es-m[:,None]*eq])
    def audit(self,s,z):
        r,p,K=self.jets(s);R=z[:,0];V=z[:,1];n=1/R;m=V/R;l=K*R+V*m
        k=np.abs((n+l)/2)+np.hypot((n-l)/2,m)
        F,es,eq,N=z[:,2:].reshape(-1,4,3).transpose(1,0,2);h=self.d(F,1)/r
        aa=(es*es).sum(1);ab=(es*h).sum(1);bb=(h*h).sum(1)
        err=np.max(np.abs((aa+bb-2)/2)+np.hypot((aa-bb)/2,ab))
        normal=np.cross(es,h);normal/=np.linalg.norm(normal,axis=1)[:,None]
        b11=l*(N*normal).sum(1)
        b12=(self.d(es,1)*normal).sum(1)/r
        b22=(self.d(F,2)*normal).sum(1)/r**2
        area=aa*bb-ab*ab
        trace=(bb*b11-2*ab*b12+aa*b22)/area
        det=(b11*b22-b12*b12)/area
        actualC=float(np.max(abs(trace)/2+np.sqrt(np.maximum(0,trace**2/4-det))))
        return dict(actualC=actualC,formC=float(k.max()),minAreaSquared=float(area.min()),s=s,r=float(r),pout=float(p),K=K,minR=float(R.min()),maxV=float(np.abs(V).max()),C=float(k.max()),gram=float(err),frame=float(np.linalg.norm(h-eq,axis=1).max()),materialC=float(r*n.mean()))
    def run(self,end,ds,out):
        z=self.ini.copy();s=0.;last=0.;nstep=0
        keep=[z.copy()];station=[s];history=[self.audit(s,z)]
        while s<end-1e-14:
            r,p,K=self.jets(s);R=z[:,0];V=z[:,1]
            speed=max(np.abs(V)+np.sqrt(abs(K))*abs(R))/r
            st=min(ds,.6*2*np.pi/(self.n*(.1+speed)),end-s)
            a=self.field(s,z);b=self.field(s+st/2,z+st*a/2);c=self.field(s+st/2,z+st*b/2);d=self.field(s+st,z+st*c)
            zz=z+st*(a+2*b+2*c+d)/6
            if min(zz[:,0])<.025 or np.any(~np.isfinite(zz)) or np.max(np.abs(zz[:,:2]))>50:
                break
            z=zz;s+=st;nstep+=1
            if s-last>=.01 or end-s<1e-14:
                keep.append(z.copy());station.append(s);history.append(self.audit(s,z));last=s
        rec=dict(end=s,nstep=nstep,full=s>=end-1e-12,initial=history[0],terminal=self.audit(s,z),
                 maxC=max(v['C'] for v in history),maxFormC=max(v['formC'] for v in history),
                 maxActualC=max(v['actualC'] for v in history),maxGram=max(v['gram'] for v in history))
        self.last=z;self.history=history
        if out:np.savez(out,xyz=np.array(keep),s=np.array(station),q=self.q,history=json.dumps(history),rim=z[:,2:].reshape(-1,4,3),n=1/z[:,0],mout=-z[:,1]/z[:,0],ell=self.jets(s)[2]*z[:,0]+z[:,1]**2/z[:,0],r=self.jets(s)[0],pout=self.jets(s)[1],K=self.jets(s)[2])
        return rec
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--q',type=int,default=512);a.add_argument('--step',type=float,default=.0006)
    a.add_argument('--end',type=float,default=CUT);a.add_argument('--ctrl',default='[]');a.add_argument('--out')
    a.add_argument('--tail',type=float);a.add_argument('--rise',type=float);a.add_argument('--rimK',type=float,default=.05);a.add_argument('--lead',type=float,default=L);c=a.parse_args()
    end=c.end if c.rise is None else c.lead+c.rise
    print(json.dumps(Hyperbolic(c.q,json.loads(c.ctrl),c.rise,c.rimK,c.lead,c.tail).run(end,c.step,c.out)),flush=True)
