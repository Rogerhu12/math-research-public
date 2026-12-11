"""Complete material and world rim jets for a moving nonround disk."""
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
from r940_build_an_asymmetric_flat_u_disk_with_a_true_open_center_and_two_signed_mark_certificates import Source as Rolled,Directed,ar,step,primitive

from r940_check_all_directrix_pairs_and_the_common_moving_planar_sector_of_the_short_disk import planar

class Boundary:
    """v has period one; phase is in radians, from 0 to p, with no normalization."""
    def __init__(self,waist,polygon):
        self.waist=dict(waist,k=list(waist['k']),r=polygon['r'])
        for i,x in polygon['zero_based_curvature_changes'].items():self.waist['k'][int(i)]=x
        self.waist.update({key:polygon[key] for key in ('phase','negative','positive') if key in polygon})
        self.curve=Rolled(self.waist)
        self.P=np.asarray(polygon['material_vertices_ccw'],float);self.delta=polygon['half_corner_width']
        D=np.roll(self.P,-1,axis=0)-self.P
        self.length=np.linalg.norm(D,axis=1);self.E=D/self.length[:,None]
        self.nodes=np.r_[0,np.cumsum(self.length)];self.period=self.nodes[-1]
        self.phase=self.waist['phase'];self.side=int(polygon['straight_side_index'])
    def material(self,v):
        s=np.remainder(v,1.)*self.period
        j=np.minimum(np.searchsorted(self.nodes,s,side='right')-1,len(self.P)-1)
        h=s-self.nodes[j];e=self.E[j];pos=self.P[j]+h[...,None]*e
        j0=np.where(h>self.length[j]-self.delta,(j+1)%len(self.P),j)
        d=np.where(h>self.length[j]-self.delta,h-self.length[j],h)
        a=self.E[j0-1];b=self.E[j0];z=(d+self.delta)/(2*self.delta)
        inside=abs(d)<self.delta
        pc=self.P[j0]+d[...,None]*a+2*self.delta*primitive(z)[...,None]*(b-a)
        vel=np.where(inside[...,None],a+step(z)[...,None]*(b-a),e)
        w=np.clip(z,0,1);acc=(b-a)*(30*w*w*(1-w)**2/(2*self.delta))[...,None]
        return np.where(inside[...,None],pc,pos),vel*self.period,acc*self.period**2
    def at(self,v,phase):
        v,phase=np.broadcast_arrays(np.asarray(v,float),np.asarray(phase,float))
        pq,pp,p2=self.material(v);ct=np.cos(phase);st=np.sin(phase)
        def rotate(a):
            return a[...,0]*ct-a[...,1]*st,a[...,0]*st+a[...,1]*ct
        x,y=rotate(pq);xd,yd=rotate(pp);xdd,ydd=rotate(p2);c=self.curve
        j=np.clip(np.searchsorted(c.knots,x,side='right')-1,0,len(c.knots)-1)
        g=c.prefix[j]-c.prefix[0]+c._integrate(c.knots[j],x)
        co0=np.cos(c.offset);si0=np.sin(c.offset)
        theta=c._original(x);co=np.cos(theta);si=np.sin(theta);zeros=np.zeros_like(x)
        K=c.k[0]+step((x[...,None]-c.br+c.e)/(2*c.e))@c.dk
        vec=lambda *args:np.stack(args,axis=-1)
        N=vec(si,zeros,-co);X=vec(co0*g[...,0]-si0*g[...,1],y,si0*g[...,0]+co0*g[...,1])
        def push(a,b):
            return vec(co*a,b,si*a)
        C=np.hypot(xd,yd);u=xd/C;v1=yd/C;T=push(u,v1);V=push(v1,-u)
        kg=(xd*ydd-yd*xdd)/C**3
        k=K*u*u;m=K*u*v1;n=K*v1*v1
        Fu=push(xd,yd);Fuu=push(xdd,ydd)-(K*xd**2)[...,None]*N
        return dict(X=X,T=T,V=V,N=N,C=C,q=kg*C,kg=kg,k=k,m=m,n=n,
                    Fs=V,Fu=Fu,Fss=-n[...,None]*N,Fsu=kg[...,None]*Fu-(C*m)[...,None]*N,Fuu=Fuu,
                    Fphase=push(-y,x),Fphasephase=push(-x,-y)-(K*y**2)[...,None]*N,
                    Fuphase=push(-yd,xd)+(K*x*y)[...,None]*N,material=pq)
    jets=at

class BourStrip:
    """eta is arclength along a material straight side, zero at the subarc midpoint."""
    def __init__(self,boundary,pg,mixed=False):
        self.b=boundary;self.i=pg['bour_side_index'];self.L=pg['bour_lambda'];self.H=pg['bour_depth'];self.mixed=mixed
        if mixed:self.L=pg.get('mixed_lambda',.004)
        mid=pg.get('mixed_midpoint',.712)
        a,c=(([mid-.004,mid+.004] if 'mixed_midpoint' in pg else [.708,.716]) if mixed else pg['bour_side_fraction']);self.half=(c-a)*boundary.length[self.i]/2
        self.v0=(boundary.nodes[self.i]+(a+c)*boundary.length[self.i]/2)/boundary.period
        u,w=np.polynomial.legendre.leggauss(16);self.nodes=(u+1)/2;self.weights=w/2
    def at(self,eta,sigma,phase):
        eta,sigma,phase=np.broadcast_arrays(np.asarray(eta,float),np.asarray(sigma,float),np.asarray(phase,float))
        base=self.b.at(np.full_like(phase,self.v0),phase);N=base['N'];ex=np.stack((-N[...,2],np.zeros_like(eta),N[...,0]),axis=-1)
        ay=base['T'][...,1];ax=np.sum(base['T']*ex,axis=-1);kap=.9995;om=kap*ax
        def rates(s,b,w):
            J=1+self.L*s**3;Jp=3*self.L*s*s;Jpp=6*self.L*s
            if self.mixed:
                h=.8/self.H
                J=1-self.L*s**3*(1-h*s);Jp=-self.L*s*s*(3-4*h*s);Jpp=-self.L*s*(6-12*h*s)
            rho=np.sqrt(J*J-b*b)/abs(w);dr=J*Jp/(w*w*rho);ddr=((Jp**2+J*Jpp)/(w*w)-dr**2)/rho
            dz=-w*rho/J*np.sqrt(1-dr**2);ddz=dz*(dr/rho-Jp/J-dr*ddr/(1-dr**2))
            db=-b*dz/(w*rho**2);ddb=-b*(ddz-2*dz*dr/rho)/(w*rho**2)
            return J,rho,dr,ddr,dz,ddz,db,ddb
        J,rho,dr,ddr,dz,ddz,db,ddb=rates(sigma,ay,om)
        tabs=rates(sigma[...,None]*self.nodes,ay[...,None],om[...,None]);z=sigma*(tabs[4]@self.weights)
        ang=om*eta+sigma*(tabs[6]@self.weights);co=np.cos(ang)[...,None];si=np.sin(ang)[...,None]
        E=co*N+si*ex;D=-si*N+co*ex
        mul=lambda a,b:a[...,None]*b
        ey=np.zeros_like(N);ey[...,1]=1
        F=base['X']-N/kap+mul(rho,E)+mul(ay*eta+z,ey)
        Fh=mul(rho*om,D)+mul(ay,ey);Fs=mul(dr,E)+mul(rho*db,D)+mul(dz,ey)
        Fhh=-mul(rho*om*om,E);Fhs=mul(dr*om,D)-mul(rho*om*db,E)
        Fss=mul(ddr-rho*db**2,E)+mul(2*dr*db+rho*ddb,D)+mul(ddz,ey)
        normal=np.cross(Fh,Fs)/J[...,None]
        return dict(X=F,Fe=Fh,Fs=Fs,Fee=Fhh,Fes=Fhs,Fss=Fss,N=normal,J=J)
    def rim(self,v,phase):
        v,phase=np.broadcast_arrays(np.asarray(v,float),np.asarray(phase,float))
        z=self.b.at(v,phase)
        out={k:np.array(z[k],copy=True) for k in ('X','T','V','N','C','q','kg','k','m','n','Fs','Fu','Fss','Fsu','Fuu')}
        eta=(v-self.v0)*self.b.period;ix=abs(eta)<self.half
        if not np.any(ix):return out
        x=eta[ix]/self.half;s=self.H*(1-x*x)**4
        ds=-8*self.H*x*(1-x*x)**3/self.half;dds=-8*self.H*(1-x*x)**2*(1-7*x*x)/self.half**2
        b=self.at(eta[ix],s,phase[ix]);J=b['J'];N=b['N'];mul=lambda a,z:a[...,None]*z
        h=np.hypot(J,ds);C=h*self.b.period;T=(b['Fe']+mul(ds,b['Fs']))/h[...,None]
        V=(mul(J,b['Fs'])-mul(ds/J,b['Fe']))/h[...,None]
        Fuu=(b['Fee']+mul(2*ds,b['Fes'])+mul(ds**2,b['Fss'])+mul(dds,b['Fs']))*self.b.period**2
        dot=lambda a,b:np.sum(a*b,axis=-1)
        K=-dot(b['Fee'],N)/J**2;M=-dot(b['Fes'],N)/J;A=-dot(b['Fss'],N)
        k=(J**2*K+2*J*ds*M+ds**2*A)/h**2
        m=(-J*ds*K+(J**2-ds**2)*M+J*ds*A)/h**2
        n=(ds**2*K-2*J*ds*M+J**2*A)/h**2;kg=-dot(Fuu,V)/C**2
        fields=dict(X=b['X'],T=T,V=V,N=N,C=C,q=C*kg,kg=kg,k=k,m=m,n=n,Fs=V,Fu=mul(C,T),Fss=-mul(n,N),
                    Fsu=mul(C*kg,T)-mul(C*m,N),Fuu=Fuu)
        for key,val in fields.items():out[key][ix]=val
        return out

def bour_bounds(d,pg,P):
    i=pg['bour_side_index'];A=P[i];B=P[(i+1)%len(P)]
    e0=[y-x for x,y in zip(A,B)];L=sum(v*v for v in e0).sqrt();ex,ey=[x/L for x in e0]
    kk=ar('.9995');a=ar(pg['bour_side_fraction'][0]);b=ar(pg['bour_side_fraction'][1])
    xlo=-d.l+7*d.w+ar('0.00001');xhi=-d.l+16*d.w-ar('0.00001')
    for q in (a,b):
        X=A[0]+q*e0[0];Y=A[1]+q*e0[1]
        for j in range(128):
            ph=d.ph*(arb(2*j+1)/256+arb(0,ar(1)/256))
            x=X*ph.cos()-Y*ph.sin()
            assert x>xlo and x<xhi
    r=d.r;coupling=ar(pg['bour_lambda']);H=ar(pg['bour_depth'])
    md=ar(1)
    for j in range(128):
        ph=d.ph*(arb(2*j+1)/256+arb(0,ar(1)/256))
        a0=ex*ph.cos()-ey*ph.sin();b0=ex*ph.sin()+ey*ph.cos();om=kk*a0
        assert abs(a0)>ar('.90')
        for i in range(24):
            s=H*(arb(2*i+1)/48+arb(0,ar(1)/48))
            J=1+coupling*s**3;Jp=3*coupling*s*s;K=-6*coupling*s/J
            kk1=(om**2*(1-b0**2/J**2)-Jp**2).sqrt()/J;m=om*b0/J**2
            aa=(K+m*m)/kk1
            for sign in (-1,1):
                det=1+sign*r*(kk1+aa)+r*r*K
                assert 1+sign*r*kk1>0 and det>ar('.015')
                md=min(md,det.lower())
    u=d.ph/2
    diff=kk*((ex*u.cos()-ey*u.sin())**2-ex**2)
    assert diff>ar('.10')
    return dict(gram='dsigma^2+(1+lambda*sigma^3)^2*deta^2',focal_determinant_lower=str(md),
                failure_of_rigid_transport=str(diff.lower()),terminal_K=str(-6*coupling*H/(1+coupling*H**3)))

def prove(waist,pg):
    ctx.prec=144;w=dict(waist,k=list(waist['k']),r=pg['r']);
    for i,x in pg['zero_based_curvature_changes'].items():w['k'][int(i)]=x
    w.update({key:pg[key] for key in ('phase','negative','positive') if key in pg})
    if 'rolling_dent' in pg:w['rolling_dent']=pg['rolling_dent']
    if 'right_extension' in pg:w['right_extension']=pg['right_extension']
    w.update({key:pg[key] for key in ('left_prism_extension','kernel_left_extension','min_core_cross') if key in pg})
    d=Directed(w);O=list(map(ar,pg['core_ball_center_left_frame']));R=ar(pg['core_ball_radius'])
    extra_margin=ar('.0001') if 'left_prism_extension' in pg else ar(0)
    P=[list(map(ar,p)) for p in pg['material_vertices_ccw']];n=len(P)
    # The rolling-center graph is one-Lipschitz in Cartesian material coordinates.
    leaves=0;maxdep=0;small=arb(99)
    radius=lambda v:sum(a*a for a in v).sqrt()
    for i,A in enumerate(P):
        B=P[(i+1)%n];h=[b-a for a,b in zip(A,B)];L=radius(h);H=max(radius(A),radius(B))
        assert L>2*ar(pg['half_corner_width'])
        for j,Q in enumerate(P):
            if j not in (i,(i+1)%n):assert h[0]*(Q[1]-A[1])-h[1]*(Q[0]-A[0])>0
        for ra,mu,_ in w['negative']+w['positive']:
            x=ar(ra)*d.l*ar(mu).cos();y=ar(ra)*d.l*ar(mu).sin()
            small=min(small,((h[0]*(y-A[1])-h[1]*(x-A[0]))/L).lower())
        stack=[(0,0,0,0)]
        while stack:
            m,j,k,z=stack.pop();maxdep=max(maxdep,m,k)
            a=arb(2*j+1)/(2**(m+1));tau=d.ph*(2*z+1)/(2**(k+1))
            p=[v+a*t for v,t in zip(A,h)];co=tau.cos();si=tau.sin()
            x=co*p[0]-si*p[1];y=si*p[0]+co*p[1]
            G,t=d.at(x);t+=arb(0,2*ar(w['half_smoothing']))
            v=[G[0]-d.r*t.sin()-O[0],y-O[1],G[1]+d.r*t.cos()-O[2]]
            ex=L/(2**(m+1));et=H*d.ph/(2**(k+1))
            if radius(v)+ex+et<R-ar('.0003') and x-ex-et>-d.l-ar('.805') and x+ex+et<d.l+ar('.014'):
                leaves+=1;continue
            if maxdep>24:raise ArithmeticError((i,m,j,k,z))
            if ex>et:stack.extend([(m+1,2*j,k,z),(m+1,2*j+1,k,z)])
            else:stack.extend([(m,j,k+1,2*z),(m,j,k+1,2*z+1)])
    assert small>2*ar(pg['half_corner_width'])
    # The retained bump is entirely inside the revised material polygon.
    dent=pg.get('rolling_dent',{});rad=ar(dent.get('center_radius','4.13'));width=ar(dent.get('width','.34'))
    ang=arb.pi()-d.ph/2+ar('.01');cxy=[rad*ang.cos(),rad*ang.sin()]
    for i,A in enumerate(P):
        B=P[(i+1)%n];dx=B[0]-A[0];dy=B[1]-A[1]
        assert (dx*(cxy[1]-A[1])-dy*(cxy[0]-A[0]))/radius([dx,dy])>width+2*ar(pg['half_corner_width'])
    # The entire designated straight segment, endpoints included, sweeps inside the same affine patch.
    side=pg['straight_side_index'];flat_end=-d.l+8*d.l/len(d.k)-ar(w['half_smoothing'])
    side_lo,side_hi=pg.get('straight_side_fraction',[0,1]);start=P[side];end=P[(side+1)%n]
    for frac in [side_lo,side_hi]:
        A=[a+ar(frac)*(b-a) for a,b in zip(start,end)]
        for j in range(256):
            t=d.ph*(arb(2*j+1)/512+arb(0,ar(1)/512))
            x=t.cos()*A[0]-t.sin()*A[1]
            assert x>-d.l-ar('.803') and x<flat_end-ar('.001')
    ew=[]
    for idx,lo,hi in pg.get('extra_ports',[]):
        A=P[idx];B=P[(idx+1)%n];e=[b-a for a,b in zip(A,B)];L=radius(e);lo=ar(lo);hi=ar(hi)
        depth=ar(pg['extra_port_depth'])
        for ii in range(8):
            a=lo+(hi-lo)*(2*ii+1)/16;p=[x+a*dx for x,dx in zip(A,e)]
            for jj in range(32):
                ph=d.ph*(2*jj+1)/64;x=ph.cos()*p[0]-ph.sin()*p[1];y=ph.sin()*p[0]+ph.cos()*p[1]
                G,t=d.at(x);t+=arb(0,2*ar(w['half_smoothing']))
                V=[G[0]-d.r*t.sin()-O[0],y-O[1],G[1]+d.r*t.cos()-O[2]]
                rad=depth+L*(hi-lo)/16+d.ph*(radius(p)+L*(hi-lo)/16)/64
                assert radius(V)+rad<R-extra_margin and x-rad>-d.l-ar('.805') and x+rad<d.l+ar('.014')
        ew.append([idx,str(lo),str(hi),str(depth)])
    base=planar(w,list(pg['core_ball_center_left_frame'])+[pg['core_ball_radius']])
    c=Boundary(waist,pg);s=c.side;v=[(c.nodes[s]+side_lo*c.length[s]+c.delta)/c.period,(c.nodes[s]+side_hi*c.length[s]-c.delta)/c.period]
    return dict(four_collar_depths=ew,bour_open_finger=bour_bounds(d,pg,P) if 'bour_side_index' in pg else None,whole_closed=base,leaves=leaves,depth=maxdep,mark_edge_distance=str(small),D_upper=str(2*(R+d.r)),r=str(d.r),
                common_straight_v=v,perimeter_before_corner_rounding=c.period)

def main():
    wa=json.loads(Path(sys.argv[1]).read_text())['waists'];pg=json.loads(Path(sys.argv[2]).read_text())
    out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    for name,one in pg['polygons'].items():
        w=wa[one['waist']];c=Boundary(w,one);report=prove(w,one)
        for j,t in enumerate([0,c.phase/2,c.phase]):
            a=c.at(np.arange(8192)/8192,t)
            np.savez_compressed(out/('%s-real-rounded-rim-phase-%d.npz'%(name,j)),**a)
            if 'bour_side_index' in one:
                b=BourStrip(c,one).rim(np.arange(8192)/8192,t)
                np.savez_compressed(out/('%s-extended-finger-rim-phase-%d.npz'%(name,j)),**b)
                if 'mixed_lambda' in one:
                    m=BourStrip(c,one,mixed=True).rim(np.arange(8192)/8192,t)
                    np.savez_compressed(out/('%s-mixed-finger-rim-phase-%d.npz'%(name,j)),**m)
        (out/(name+'-bounds.json')).write_text(json.dumps(report));print(name,json.dumps(report),flush=True)
if __name__=='__main__':main()
