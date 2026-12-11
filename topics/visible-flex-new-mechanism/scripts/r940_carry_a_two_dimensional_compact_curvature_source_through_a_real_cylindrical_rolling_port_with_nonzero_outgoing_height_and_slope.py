"""A two-dimensional material curvature load, its open rolling exits, and the complete local Gram bound."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.special import beta as euler_beta,betainc
from flint import arb,ctx
from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import ar,Directed,Boundary,load_single,norm
from r940_evaluate_the_explicit_convex_parallel_body_behind_two_separately_moving_planar_rim_arcs import ClosedCarrier
from r940_move_the_entire_free_material_sphere_by_a_positive_flow_and_carry_the_physical_offsets import coordinate,rotating

def moments(u,v,p):
    a=np.maximum(1-u*u,0);z=np.sqrt(a);y=np.clip(.5+.5*v/np.maximum(z,1e-20),0,1)
    A=euler_beta(.5,p+1)*a**(p+.5)*betainc(p+1,p+1,y)
    M=-np.maximum(a-v*v,0)**(p+1)/(2*p+2)
    return A,v*A-M

def main():
    ctx.prec=192;cfg=json.loads(Path(sys.argv[1]).read_text())
    ws=json.loads(Path(sys.argv[2]).read_text())['waists'];pg=load_single(sys.argv[3])
    w=ws[pg['waist']];boundary=Boundary(w,pg);d=Directed(boundary.waist)
    center=list(map(ar,cfg['center']));cx,cy=center;hw=ar(cfg['source_radius'])
    xlo,xhi,ylo,yhi=map(ar,cfg['rectangle']);r0=ar('.16');K=ar('.9995');scale=ar(cfg['amplitude'])
    assert max(norm([x-cx,y-cy]) for x in [xlo,xhi] for y in [ylo,yhi])<r0
    ix=pg['bour_side_index'];P=[[ar(x) for x in z] for z in pg['material_vertices_ccw']]
    A,B=P[ix],P[(ix+1)%len(P)];e=[B[i]-A[i] for i in range(2)];L=norm(e);nn=[e[1]/L,-e[0]/L]
    def sd(x,y):return nn[0]*(x-A[0])+nn[1]*(y-A[1])
    for rad,th,shadow in [(ar('3.57'),arb.pi()-d.ph/2+ar('.01'),ar('.18')),(ar('3.68'),ar('-.43'),ar('.38'))]:
        assert sd(rad*th.cos(),rad*th.sin())+shadow < sd(cx,cy)-hw
    assert sd(cx,cy)>hw and max(sd(x,ylo) for x in [xlo,xhi])<0
    for aa,bb in zip(P,P[1:]+P[:1]):
        v=[bb[j]-aa[j] for j in range(2)]
        assert all(v[0]*(ylo-aa[1])-v[1]*(x-aa[0])>0 for x in (xlo,xhi))
    lo=arb(100);hi=arb(-100);sphere=arb(0);gate=arb(20);anchor=[cx,ylo]
    O=list(map(ar,pg['core_ball_center_left_frame']));rad=ar('.90')
    for i in range(512):
        z=(arb(i)+arb(1)/2)*d.ph/512;dt=(r0+norm(center))*d.ph/1024
        for x in (xlo,xhi):
            for y in (ylo,yhi):
                s=x*z.cos()-y*z.sin();lo=min(lo,(s-dt).lower());hi=max(hi,(s+dt).upper())
        s=cx*z.cos()-cy*z.sin();y=cx*z.sin()+cy*z.cos()
        g,angle=d.at(s);angle+=arb(0,ar('.000021'))
        q=[g[0]-rad*angle.sin(),y,g[1]+rad*angle.cos()]
        sphere=max(sphere,(norm([a-b for a,b in zip(q,O)])+dt+r0).upper())
        gate=min(gate,((ar('.24')+4*(q[0]+ar('2.795'))-abs(y))/ar(17).sqrt()-dt-r0).lower())
        assert nn[0]*z.sin()+nn[1]*z.cos()>ar('.89')
    assert lo > -d.l+8*d.w+ar('.00001') and hi< -d.l+17*d.w-ar('.00001')
    assert all(str(boundary.waist["k"][i])=="0.9995" for i in range(8,17)) and sphere<ar('3.5198') and gate>ar('.1')
    assert nn[1]*(cy-ylo)>hw
    # Bounds on the whole rectangle, including any exit which is fully past the source disk.
    totalmass=arb.pi()*hw**2/5
    M=2*hw*(r0+hw);DU=M+totalmass/2;Um=2*r0*DU
    C3=arb(32)/35
    Ader=8/arb(8).sqrt()*(ar(7)/8)**(arb(7)/2)*C3
    fx=Ader*(r0+hw)/(2*K);fz=2*hw/(2*K)
    f=M/(2*K);DW=DU+K*f+norm([fx,fz])+K*Um
    eps=scale**2*(DW**2+M**2/4)
    assert eps<ar('.000001')
    centerK=scale/(2*(1+scale*M/2));assert centerK>ar('.0024')
    # Integral of (1-z^2)^4 from -1 to 1 is 256/315.
    outlet=scale*hw*(arb(256)/315)/(2*K)
    report=dict(registered_error_upper=str(eps.upper()),common_saddle_at_center_below=str(-centerK.lower()),
        exit_normal_height_per_slope=str(ar('.045')),exit_scaled_slope=str(outlet),source_mass=str(totalmass),
        x_range=[str(lo),str(hi)],core_sphere_upper=str(sphere),gate=str(gate),physical_derivative_upper=str(DW.upper()),
        hard_normal_clearance=str((sd(cx,cy)-hw).lower()))
    out=Path(sys.argv[4]);out.mkdir(parents=True,exist_ok=True)
    (out/'directed-common-source.json').write_text(json.dumps(report,indent=2))
    print('COMPLETE',json.dumps(report),flush=True)
    c=np.array(cfg['center']);sz=cfg['source_radius'];a=cfg['amplitude'];base=ClosedCarrier(w,pg);harm=.9995
    points=np.vstack([c+[[0,0],[.014,-.01],[-.009,.013],[.025,.025],[-.026,.027],[0,.055]],np.array([[c[0],cfg['rectangle'][2]]])])
    stores=[]
    for ng in cfg['quadrature']:
        g,wi=np.polynomial.legendre.leggauss(ng);gn=(g+1)/2;wi=wi/2
        for ph in np.linspace(0,.86,9):
            v=np.array([np.cos(ph),-np.sin(ph)]);z=np.array([np.sin(ph),np.cos(ph)]);anchor=np.array([c[0],cfg['rectangle'][2]])
            def field(m):
                sh=m.shape;m=m.reshape(-1,2);q=m-c
                x=q@v/sz;y=q@z/sz;A,H=moments(x,y,4);_,I=moments(x,y,3)
                f=sz**2*H/(2*harm);df=(-8*sz*x*I)[:,None]*v/(2*harm)+(sz*A)[:,None]*z/(2*harm)
                _,h0=moments(q[:,0]/sz,q[:,1]/sz,4);h0=sz**2*h0;h1=sz**2*H
                C=np.zeros((len(m),2,2));C[:,0,0]=h0;C-=h1[:,None,None]*np.outer(v,v)
                omega=np.zeros(len(m))
                if ph>0:
                    l=np.clip(x,-1,1)
                    xj=l[:,None]+(1-l[:,None])*gn
                    ymax=(q[:,0,None]/sz-xj*np.cos(ph))/np.sin(ph)
                    A0,_=moments(xj,ymax,4)
                    omega=-.5*sz**2*(1-l)*(A0@wi)
                J=C*.5;J[:,0,1]-=omega;J[:,1,0]+=omega
                return J.reshape(sh[:-1]+(2,2)),f,df,h0
            def jets(m):
                q=m-anchor;sample=anchor+q[:,None,:]*gn[None,:,None]
                Jq=field(sample)[0];U=np.einsum('g,ngij,nj->ni',wi,Jq,q)
                J,f,df,h0=field(m);Q=rotating(ph);XY,F,k=coordinate(base,m@Q.T)
                T,E,N=F[:,:,0],F[:,:,1],F[:,:,2];B=F[:,:,:2]@Q
                V=(B@U[:,:,None])[:,:,0]+f[:,None]*N
                dV=B@J+harm*(f[:,None,None]*T[:,:,None]*v[None,None,:])-harm*(U@v)[:,None,None]*N[:,:,None]*v[None,None,:]+N[:,:,None]*df[:,None,:]
                return XY+a*V,B+a*dV,V,dV,h0
            m=np.vstack([points,c+.045*z]);Y,D,V,DV,h0=jets(m);h=2e-6
            fd=np.stack([(jets(m+h*b)[0]-jets(m-h*b)[0])/(2*h) for b in np.eye(2)],axis=2)
            G=D.transpose(0,2,1)@D;target=np.zeros_like(G);target[:,0,0]=(1+a*h0/2)**2;target[:,1,1]=1
            sc=np.ones((len(m),2));sc[:,0]=1/(1+a*h0/2)
            e=np.linalg.eigvalsh(sc[:,:,None]*(G-target)*sc[:,None,:])
            row=dict(n=ng,phase=ph,relative=float(abs(e).max()),fd=float(abs(D-fd).max()),max_shift=float(np.linalg.norm(a*V,axis=1).max()))
            print('ACTUAL',json.dumps(row),flush=True);stores.append((ng,ph,m,Y,D))
    np.savez_compressed(out/'true-open-rolling-world-and-physical-first-jets.npz',nodes=[q[0] for q in stores],
        phase=[q[1] for q in stores],material=[q[2] for q in stores],position=[q[3] for q in stores],derivative=[q[4] for q in stores])
if __name__=='__main__':main()
