"""Price the literal piecewise C2 position, including the restored circular arc and both physical collars."""
import numpy as np,sys,hashlib,json
from pathlib import Path
from scipy.interpolate import BPoly
from scipy.special import betainc,betaln
import r940_continue_both_true_bands_with_the_inner_ball_debit_of_the_two_horizontal_moments as up
import r940_release_the_signed_radial_density_of_the_full_disk_using_the_018_true_rim_and_all_preserved_layers as core
from r940_release_the_signed_radial_density_of_the_full_disk_using_the_018_true_rim_and_all_preserved_layers import length,dot,mul,pairs
pi=np.pi

def values(z):
    return (float(z.max()),float(z.min()))

def inspect(jets,y,a,L,J,cfg):
    X,S,T,P,Q,Z=jets.reshape(6,-1,3)
    J=J.repeat(len(a))
    U=S/L;V=T/J[:,None];A=P/L**2;B=Q/(L*J[:,None]);C=Z/J[:,None]**2
    cross=np.cross(U,V);area=length(cross)
    N=cross/area[:,None]
    E=dot(U,U);F=dot(U,V);G=dot(V,V);D=area**2
    b0=-dot(N,A);b1=-dot(N,B);b2=-dot(N,C)
    mu=(G*b0-2*F*b1+E*b2)/(2*D)
    dev=np.sqrt(np.maximum(0.,mu**2-(b0*b2-b1*b1)/D))
    err=.5*(abs(E+G-2)+np.hypot(E-G,2*F))
    R=cfg['R']
    def peak(v):
        i,j=np.unravel_index(v.argmax(),(len(y),len(a)))
        return [float(v.max()),float(y[i]),float(a[j])]
    return dict(spec=peak(err),focal=peak(R*(abs(mu)+dev)),area=float(area.min()),
           radius=peak(length(X)),flow=float(dot(N*np.array(cfg['axis']),X-R*N).min()),n=len(E))

def merge(v):
    return {k: (sum if k=='n' else min if k in ['area','flow'] else max)(r[k] for r in v) for k in v[0]}

class Belt:
    def __init__(self,z,cfg):
        self.cfg=cfg;self.C=float(z['C']);self.e=float(z['cell'])
        self.delta=z["waist_delta"];self.waist=up.front.Waist(cfg)
        self.k=(1-self.waist.full@self.delta/(pi/2))*float(z['mu'])
        self.S=2*self.e
        self.end=self.S+float(z['s'])
        cut=dict(J=z['leading_J'][-1],Jp=z['leading_j'][-1],
                 field=z['lead'][-1,:,:2],spatial=z['lead'][-1,:,2:])
        self.J0=cut['J'];self.q0=cut['Jp']
        self.n=len(z['initial'])
        tail=up.Rolling(dict(cfg,dd=self.k),cut,self.n)
        self.coef=tail.M@z['control'][1:]+self.k*np.array([1,-7,21,-35,35,-21,7,-1])
        self.nodes=np.r_[0.,self.e*z['lead_times'],self.S+z['s']*tail.ts]
        self.nodes[-1]=self.end
        a=np.vstack([z['initial'][None],z['lead'],z['values']])
        J,dd=self.profile(self.nodes)
        assert np.max(abs(J[1:1+len(z['lead'])]-z["leading_J"]))<2e-13
        assert abs(J[-1]-float(z['J']))<2e-13
        K=a[:,:,0]/J[:,None];m=a[:,:,1]/J[:,None]**2
        X,T,V,N=np.split(a[:,:,2:],4,axis=2)
        A=(m*m-(dd/J)[:,None])/K
        A[-1]=m[-1]**2/K[-1];A[0]=0.
        # The same projected end data as core.entry, with +V rather than -V in the physical coordinate s.
        jets=np.stack([X,V,A[:,:,None]*N],axis=1)
        c=np.fft.rfft(jets,axis=2)/self.n
        c[:,:,::2,:2]=0;c[:,:,1::2,2]=0
        c[:,:,:,0]=c[:,:,:,0].real;c[:,:,:,1]=1j*c[:,:,:,1].imag;c[:,:,:,2]=c[:,:,:,2].real
        c[:,:,1:-1]*=2
        self.c=c
        self.L0=self.e*.66
        self.b=BPoly.from_derivatives(self.nodes,c)
    def profile(self,s):
        e=self.e;k=self.k
        p=np.maximum(0.,1-s/e)
        J=self.C+k*(s*s/2-e*s/4+e*e*(1-p**5)/20)
        dd=k*(1-p**3)
        a=s>self.S
        z=s[a]-self.S;t=z/(self.end-self.S);u=np.arange(8)
        J[a]=self.J0+z*self.q0+z*z*np.polynomial.polynomial.polyval(t,self.coef/((1+u)*(2+u)))
        dd[a]=np.polynomial.polynomial.polyval(t,self.coef)
        return J,dd

    def grid(self,n):
        assert n>=self.n and n%4==0
        self.nt=n;self.a=2*pi*np.arange(n//4+1)/n
        self.f=np.arange(self.n//2+1)
        arc=up.front.Arc(self.waist,self.a)
        _,_,Y,_,_=arc.curve(np.r_[self.delta,self.C])
        exact=np.pad(Y,((0,0),(0,0),(0,1)));exact[0,:,2]=self.cfg['halfdepth']
        self.fix=np.stack([exact[j]-self.sample(self.c[:1,0],j)[0] for j in range(3)])
    def sample(self,c,j):
        sc=c*((1j*self.f)**j)[None,:,None]
        sc[:,1:]*=.5
        if self.nt==self.n:sc[:,-1]*=2.
        return np.fft.irfft(sc*self.nt,n=self.nt,axis=1)[:,:len(self.a)]
    def jets(self,s):
        c=[self.b(s,nu=i) for i in range(3)]
        u=np.minimum(1.,s/self.L0)
        h=np.array([1-u**3*(10-15*u+6*u*u),-30*u*u*(1-u)**2/self.L0,
                    -60*u*(1-u)*(1-2*u)/self.L0**2])
        return np.stack([(-1)**i*(self.sample(c[i],j)+h[i,:,None,None]*self.fix[j]) for i,j in pairs])

def disk(z,cfg):
    j=float(z["J"])
    X,E,V,N=np.split(z['spatial'],4,axis=1)
    k,m=z['field'].T
    c,_,_=core.entry(np.column_stack([k/j,m/j**2,X,E,V,-N]))
    w=z["weights"];d=np.arange(len(w));i=1+d;v=len(w)+1-d
    avg=np.exp(betaln(i+.5,v)-betaln(i,v))
    p=z['level0'];H,cx,cy,L=p[:4]
    b=core.SavedLayer((z['radial0'],z['angular0']),*cfg['new_grid'])
    b.coef=p[len(w)+1:]
    assert len(b.coef)==sum(b.sizes)
    def evaluate(y,a):
        M=y[:,None]*betainc(i,v,y[:,None]**2)-avg*betainc(i+.5,v,y[:,None]**2)
        W=L*(y-M@w)
        jets=core.lift(c,y,a)@np.r_[1,L,L*L,H,cx,cy]+b.jets(b.ops(y,a))
        return jets.reshape(6,len(y),len(a),3),W
    return b,L,evaluate

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    assert hashlib.sha256(Path(cfg['input']).read_bytes()).hexdigest()==cfg['sha']
    z=np.load(cfg['input'],allow_pickle=False)
    belt=Belt(z,cfg)
    b,L,eval_disk=disk(z,cfg)
    records=[]
    for n,m,h in cfg['checks']:
        belt.grid(n)
        nodes=np.unique(np.r_[belt.nodes,belt.L0,belt.e])
        yt=np.unique(np.r_[nodes,core.samples(nodes,np.arange(.5,m)/m,False)])
        reports=[]
        for y in np.array_split(yt,1+len(yt)//8):
            B=belt.jets(y);J=belt.profile(y)[0]
            reports.append(inspect(B,y,belt.a,1.,J,cfg))
        t=merge(reports)
        y=np.array([belt.end])
        raw=belt.jets(y)
        end,W=eval_disk(np.ones(1),belt.a)
        for q,(i,j) in enumerate(pairs):end[q]/=L**i
        seam=np.max(abs(end-raw),axis=(1,2,3))
        report=dict(angles=n,meridional=m,collar=t,correction=np.max(abs(belt.fix),axis=(1,2)).tolist(),
          seam=seam.tolist(),metric_seam=float(W[0]-z['J']),e=belt.e,C=belt.C,
          width=belt.end,check='six literal derivatives')
        print('LITERAL_JETS',json.dumps(report),flush=True)
        off=(np.arange(h)+.46)/h
        yp=np.unique(np.r_[b.r[1:],core.samples(b.r,off,False),.00001,.999999,.99995])
        a=np.unique(np.r_[b.a,core.samples(b.a,off,False),pi/2])
        reports=[]
        for y in np.array_split(yp,1+len(yp)//20):
            jets,J=eval_disk(y,a)
            reports.append(inspect(jets,y,a,L,J,cfg))
        cap=merge(reports)
        report.update(cap=cap,union=merge([cap,t]),polar_focal=float(cfg['R']*max(abs(z['level0'][1:3]))/L**2))
        records.append(report)
        print('LITERAL_WHOLE',json.dumps(report),flush=True)
        (dest/'actual-polynomial-skin.json').write_text(json.dumps(records,indent=2))
if __name__=='__main__':main()
