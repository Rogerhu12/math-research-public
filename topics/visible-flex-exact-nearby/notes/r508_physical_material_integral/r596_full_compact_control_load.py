"""The signed full meridional d1 column from the original physical material bank."""
import json
import sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball
from material_terminal_moments import Bank
from r596_selected_meridian_adjoint import gauss10
from r596_full_physical_trial_load import sel,stack


def run(root):
    notes=Path(__file__).resolve().parents[1]
    proof=notes/'2026-12-07-e68bc6c3-R577-interior-shell-response.py'
    env=dict(__file__=str(proof))
    argv=sys.argv[:]
    sys.argv=[str(proof),str(root),'models']
    exec(compile(proof.read_text().split('def prepare():')[0],str(proof),'exec'),env)
    sys.argv=argv
    bump=env['Bump']()
    lower,upper=env['lower'],env['upper']
    A=env['held'][:4,None]
    B=Bank(list(root.rglob('rows.bin')),next(root.rglob('ritz-clock.json')),next(root.rglob('directional-head.json')))
    nodes=np.load(next(root.rglob('nodes.npy')))
    n=len(nodes)-1;out=np.zeros((n,7,355))
    ang=np.arange(355);ii=np.arange(4);om=(1+9*ang*ang)[:,None]
    m=np.where(ang,.5,1.)[:,None]
    plus=ang[:,None]+ii;minus=abs(ii-ang[:,None]);sg=np.sign(ii-ang[:,None]);Aa=-A*(3*ii[:,None])
    g,w=gauss10();nA=np.sqrt(A[0,0]**2+np.sum(A[1:,0]**2)/2)*(1+2e-15)
    nAa=np.sqrt(np.sum(Aa[:,0]**2)/2)*(1+2e-15)
    def mag(x):return x.mag()*(1+2e-12)+1e-145
    cuts=np.unique(np.r_[lower,upper,nodes[(nodes>lower)&(nodes<upper)],
             B.starts[(np.array(B.starts)>lower)&(np.array(B.starts)<upper)] if isinstance(B.starts,np.ndarray) else np.array(B.starts)[(np.array(B.starts)>lower)&(np.array(B.starts)<upper)],
             np.linspace(lower,upper,1+int(np.ceil((upper-lower)*2**19)))])
    beg=np.searchsorted(nodes,lower,'right')-1;end=np.searchsorted(nodes,upper,'left')
    one=np.ones_like(g.c);model=0.;num=0.;zero=0.;headmodel=0.;highmodel=0.
    for i in range(beg,end):
        aa=max(lower,nodes[i]);bb=min(upper,nodes[i+1]);l=cuts[np.searchsorted(cuts,aa):np.searchsorted(cuts,bb)+1]
        assert l[0]==aa and l[-1]==bb
        fp,pp=bump.models(l[:-1],l[1:])
        mm=Ball(np.zeros((7,355,1)));pm=Ball(np.zeros((6,355,1)));qm=Ball(np.zeros((5,355,1)));px=Ball(0.);qx=Ball(0.)
        h=Ball(nodes[i+1])-nodes[i]
        for t,(left,right) in enumerate(zip(l[:-1],l[1:])):
            k=np.searchsorted(B.starts,left,'right')-1;a,b,*eps=B.rows[k][0]
            assert right<=b;dh=Ball(right)-left
            loc=lambda t0,t1:((Ball(left)-t0)+(Ball(right)-t1)+dh*g)/(Ball(t1)-t0)
            x=loc(nodes[i],nodes[i+1]);s=sel(loc(a,b),(slice(None),slice(None),0));bank=B.data(k);fc=[]
            for chan in range(7):
                c=Ball(bank[3,chan,:358])
                for d in (2,1,0):c=c*s+bank[d,chan,:358]
                fc.append(c)
            mat=[]
            for chan in range(4):
                u=sel(fc[chan],(slice(None),plus));v=sel(fc[chan],(slice(None),minus))
                if chan==1:v=v*sg
                mat.append(((u+v)/2,(u-v)/2))
            def times(c,vec):return (c*vec[:,0]).sum(axis=2)
            def col(x):return Ball(x.c[:,:,None],np.broadcast_to(x.r,x.c.shape)[:,:,None])
            rr=[sel(z,(slice(None),slice(355))) for z in fc[4:]]
            p1=col(rr[0]-times(mat[0][0],A));p0=col(-times(mat[1][0],Aa))
            q1=col(rr[2]+times(mat[1][1],A)*(3*ang))
            q0=col(rr[1]-times(mat[3][0],A)-times(mat[2][1],Aa)*(3*ang))
            def eval_shape(v):
                z=Ball(v.c[-1][t,0,0])
                for c in reversed(v.c[:-1]):z=z*g+c[t,0,0]
                return z
            d0,dt=eval_shape(fp),eval_shape(pp)
            P=p1*dt+p0*d0;Q=q1*dt+q0*d0
            leg=[Ball(one),x]
            for j in range(2,7):leg.append(((2*j-1)*x*leg[-1]-(j-1)*leg[-2])/j)
            shapes=[(1-x)/2,(1+x)/2]+[(leg[j]-leg[j-2])/(2*j-1) for j in range(2,7)]
            ds=[-Ball(one)/h,Ball(one)/h]+[2*z/h for z in leg[1:6]]
            mm=mm+stack([((P*u+Q*v)*w).sum(axis=0)*dh/2 for u,v in zip(ds,shapes)])
            pm=pm+stack([(P*w*z).sum(axis=0)*dh/2 for z in leg[:6]])
            qm=qm+stack([(Q*w*z).sum(axis=0)*dh/2 for z in leg[:5]])
            px=px+((P*P*w/m).sum()*dh/2);qx=qx+((Q*Q*w/m).sum()*dh/2)
            def rms(z):return float(np.sqrt(mag((z*z*w/m).sum()/2)))*(1+2e-13)
            E0=float(fp.e[t,0,0]);E1=float(pp.e[t,0,0])
            em=rms(p1)*E1+rms(p0)*E0+rms(q1/np.sqrt(om))*E1+rms(q0/np.sqrt(om))*E0
            dmax=sum(abs(z[t,0,0]) for z in fp.c)+E0
            pmax=sum(abs(z[t,0,0]) for z in pp.c)+E1
            # The operator and three physical column errors act on arbitrary
            # angular tests, not once for each of their 355 coefficients.
            em+=(eps[4]+eps[6]+nA*(eps[0]+eps[1]))*pmax
            em+=(eps[5]+nAa*(eps[1]+eps[2])+nA*eps[3])*dmax
            model+=float(mag(dh))*em**2*(1+3e-12)
        out[i]=mm.c[:,:,0]
        weight=np.stack([m*h.mag()*om/56]*2+[4*m/(h.mag()*(2*j-1)) for j in range(2,7)])
        num+=np.sum(mm.r**2/weight)*(1+1e-11)
        def projection(s):
            low=np.maximum(0.,abs(s.c)-s.r)*(1-1e-12)
            return max(0.,np.sum(low**2/m*(2*np.arange(len(low))[:,None,None]+1))*(1-3e-12)/h.mag()
        zero+=(np.sqrt(max(0.,mag(px)-projection(pm)))+h.mag()/11*np.sqrt(max(0.,mag(qx)-projection(qm))))**2*(1+1e-11)
    np.save(root/'full-d1-physical.npy',out[beg:end])
    result=dict(first=int(beg),end=int(end),cells=len(cuts)-1,nodes=nodes[beg:end+1].tolist(),numeric=np.sqrt(num)*(1+1e-9)+1e-100,
          model=np.sqrt(model)*(1+1e-9)+1e-100,complement=np.sqrt(zero)*(1+1e-9)+1e-100)
    (root/'full-d1-physical.json').write_text(json.dumps(result))
    print('R596_D1_FULL_LOAD',json.dumps(result),flush=True)

if __name__=='__main__':run(Path(sys.argv[1]))
