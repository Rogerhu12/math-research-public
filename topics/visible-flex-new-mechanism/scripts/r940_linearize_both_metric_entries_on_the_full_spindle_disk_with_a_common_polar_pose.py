"""Joint matrix-free Gauss--Newton fit of both remaining full-disk metric entries.

The physical positions have two tangent angles, free initial data, a common
angular density, rigid polar frames and an integrated front meridian clock.
The validation grid includes time midpoints and twice as many spatial panels.
"""
import argparse
import hashlib
import json
import numpy as np
import torch
import r940_integrate_the_front_meridian_clock_in_the_full_spindle_cap_position_solve as impl


class Residual:
    def __init__(self,model):
        self.m=model
        self.nang=3*2*model.m*model.n

    def unpack(self,z):
        ang=z[:self.nang].reshape(3,2,self.m.m,self.m.n)
        params=z[self.nang:].reshape(3,6,self.m.m)
        return ang,params

    def fields(self,z):
        ang,params=self.unpack(z)
        P,T,C,H,N,F,G,B=self.m.data(ang,params)
        h=torch.clamp(H,min=.12)
        logh=h.log()
        du=logh-logh.mean(0)
        ds=(F-F.mean(0))/logh.mean(0).exp()
        u,b,c=B
        v=(b-F*u)/h
        w=(c-2*F*b+F.square()*u)/h.square()
        center=(u+w)*.5
        diff=torch.sqrt((.5*(u-w)).square()+v.square()+1e-12)
        bounds=[torch.relu(.203*abs(center-diff)-.92),
                torch.relu(.203*abs(center+diff)-.92)]
        return P,N,C,H,ds,du,bounds

    def reset(self,z,expo):
        with torch.no_grad():
            p,n,c,h,ds,du,curv=self.fields(z)
            self.m.sample_pairs(p)
            base=torch.sqrt(self.m.cell)
            base[-2:]=0
            v=torch.sqrt(ds.square()+2*du.square()+1e-7)
            high=torch.amax(v,dim=0)
            factor=1+3*(high/torch.clamp(high.max(),min=.015)).pow(expo)
            self.material=base*factor
            self.rate=base*(1+2*torch.clamp(torch.maximum(curv[0],curv[1]),max=2).sqrt())
            self.w=base

    def __call__(self,z):
        p,n,c,h,ds,du,k=self.fields(z)
        out=[]
        add=lambda a:out.append(a.reshape(-1)/np.sqrt(a.numel()))
        add(self.material*ds);add(self.material*du*1.5)
        add(.75*self.rate*k[0]);add(.75*self.rate*k[1])
        add(self.w*torch.relu(.38-h)*2.)
        add(70*c)
        add(self.w*torch.relu(torch.linalg.vector_norm(p[0],dim=-1)-1.002)*9.0)
        for j,(ind,other,sign) in enumerate(self.m.close_pairs):
            pos=p[j].reshape(-1,3);norm=n[j].reshape(-1,3)
            dp=pos[other]*sign-pos[ind]
            d=dp.square().sum(-1)
            ndot=torch.maximum(abs((norm[ind]*dp).sum(-1)),abs((norm[other]*sign*dp).sum(-1)))
            add(.65*torch.relu((.406*ndot-d)/torch.clamp(d,min=.003)))
        add(.01*z)
        return torch.cat(out)

    def coupled_step(self,x,lam,max_cg):
        work=x.detach().requires_grad_()
        r=self(work)
        def vjp(y):
            return torch.autograd.grad(r,work,grad_outputs=y,retain_graph=True)[0].detach()
        def mat(v):
            _,d=torch.autograd.functional.jvp(self,work.detach(),v,create_graph=False)
            return vjp(d)+lam*v
        g=-vjp(r.detach())
        rr=torch.dot(g,g)
        goal=rr*1e-6
        delta=torch.zeros_like(g)
        direction=g
        for j in range(max_cg):
            D=mat(direction)
            q=rr/torch.clamp(torch.dot(direction,D),min=1e-25)
            delta=delta+q*direction
            g=g-q*D
            new=torch.dot(g,g)
            if new<goal:break
            direction=g+(new/torch.clamp(rr,min=1e-25))*direction
            rr=new
        val=float(r.detach().square().sum())
        # Metric, principal rates, immersion margin and rolling conditions are
        # all checked on the nonlinear position after the simultaneous update.
        with torch.no_grad():
            for scale in (1.,.5,.25,.125,.0625):
                trial=x+scale*delta
                cost=float(self(trial).square().sum())
                if cost<val*(1-1e-9):
                    return trial.detach(),cost,scale,j+1
        return x,val,0,j+1


def main(a):
    impl.cap.COMMON_RADIUS=a.shared_radius
    impl.cap.SHARED_SHAPE=a.shared_shape
    impl.cap.FLAT=a.flat_start
    impl.cap.LOGSPAN=5.
    train=impl.MovingCap(a.angular,a.latitude,np.linspace(0,1,5),a.v_controls,a.s_controls)
    fine=impl.MovingCap(2*a.angular-1,2*a.latitude-1,np.linspace(0,1,9),a.v_controls,a.s_controls)
    loss=Residual(train)
    torch.manual_seed(479)
    ang=.0005*torch.randn(3,2,train.m,train.n)
    params=torch.zeros(3,6,train.m)
    x=torch.cat([ang.reshape(-1),params.reshape(-1)])
    reports=[]
    def audit(step):
        with torch.no_grad():
            test=fine.diagnostics(*loss.unpack(x))
            reports.append(dict(step=step,rows=test))
            print("COUPLED_CAP_AUDIT",json.dumps(reports[-1]),flush=True)
    audit(0)
    x=torch.nn.Parameter(x)
    opt=torch.optim.Adam([x],lr=.006)
    for j in range(54):
        if j%9==0:loss.reset(x,1)
        opt.zero_grad()
        r=loss(x)
        score=r.square().sum()
        score.backward()
        torch.nn.utils.clip_grad_norm_([x],2.)
        opt.step()
    x=x.detach()
    audit(54)
    lam=.013
    history=[]
    for it in range(a.steps):
        loss.reset(x,1.+it/a.steps)
        x,obj,sc,cg=loss.coupled_step(x,lam,a.cg)
        history.append([it,obj,sc,cg,lam])
        print("GN",*history[-1],flush=True)
        lam=max(.00001,min(2.,lam*(.69 if sc>=.5 else 2.8)))
        if it+1 in (a.steps//2,a.steps):audit(54+it+1)
    y,w=loss.unpack(x)
    np.savez_compressed("tangent-return.npz",angular=y.numpy(),parameters=w.numpy())
    sha=hashlib.sha256(open("tangent-return.npz","rb").read()).hexdigest()
    open("tangent-return-summary.json","w").write(json.dumps(dict(args=vars(a),audits=reports,
             history=history,sha256=sha),indent=2))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("angular","latitude","v-controls","s-controls","steps","cg"):
        p.add_argument("--"+k,type=int,required=True)
    for k in ("flat-start","shared-radius","shared-shape"):
        p.add_argument("--"+k,type=float,required=True)
    main(p.parse_args())
