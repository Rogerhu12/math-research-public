"""Fit the full spindle return with two physical angles and two material coordinates.

The objective evaluates all three pullback entries. The hard spindle is fixed in material coordinates and a complete polar neighborhood is excluded from both material displacements. Numbers from the independent verification mesh are sampled diagnostics.
"""
import argparse
import hashlib
import json
import numpy as np
import torch
import r940_integrate_the_front_meridian_clock_in_the_full_spindle_cap_position_solve as prior
from r940_solve_the_two_remaining_spindle_metric_entries_with_nonplanar_unit_tangents import array

class Pulled:
    def __init__(self,model):
        self.model=model
        self.s=array(model.s)[None,None,:]
        self.v=array(model.v)[None,:,None]
        vr=np.minimum(model.v,1.025)
        sv=np.arccos(np.clip((-.157+.29*(np.sqrt(np.sin(vr)**2+.0001)-.01))/np.cos(vr),-1,1))
        self.av=array(np.cos(2*np.outer(model.v,np.arange(model.m))))
        self.az=array(np.cos(np.outer(model.s,np.arange(model.n))))
        gs=prior.cap.smooth((model.s[None,:]-sv[:,None]-.0005)/.24)
        gv=prior.cap.smooth((model.v-1.026)/.19)[:,None]
        self.gate=array((1-(1-gs)*(1-gv))*(1-prior.cap.smooth((model.v-1.337)/.12))[:,None])
        self.c0=torch.clamp(torch.cos(self.v),min=.024)
        self.t=array(model.t)[:,None,None]
        self.weight=torch.sqrt(model.cell.clone())
        self.weight[-2:]=0.

    def sample(self,x,v,s):
        m=self.model
        v=torch.clamp(v/m.dv,0.,len(m.v)-1.)
        s=torch.clamp(s/m.ds,0.,len(m.s)-1.)
        iv=torch.clamp(v.floor().long(),max=len(m.v)-2)
        ix=torch.clamp(s.floor().long(),max=len(m.s)-2)
        u=v-iv;w=s-ix
        t=torch.arange(len(m.t))[:,None,None]
        return (1-u)*((1-w)*x[t,iv,ix]+w*x[t,iv,ix+1])+u*((1-w)*x[t,iv+1,ix]+w*x[t,iv+1,ix+1])

    def evaluate(self,ang,pr,marks):
        m=self.model
        p,t,closing,h,n,f,g,b=m.data(ang,pr)
        # The cubic material coefficients vanish at the initial time. Each
        # displacement component is odd on its own mirror; free meridians can slide.
        shape=torch.einsum("tk,kcmn,vm,sn->tcvs",m.ct,marks,self.av,self.az)
        ds=.48*self.t*self.gate*torch.sin(self.s)*torch.tanh(shape[:,0])
        dv=.30*self.t*self.gate*torch.sin(2*self.v)*torch.tanh(shape[:,1])
        sv=self.s+ds; vv=self.v+dv
        ds_s=1+m.gradients(ds,2,m.ds);ds_v=m.gradients(ds,1,m.dv)
        dv_s=m.gradients(dv,2,m.ds);dv_v=1+m.gradients(dv,1,m.dv)
        det=ds_s*dv_v-dv_s*ds_v
        raw=m.cv.expand_as(f)
        a=self.sample(raw.square(),vv,sv)
        b1=self.sample(raw*f,vv,sv)
        d=self.sample(h.square()+f.square(),vv,sv)
        A=(a*ds_s.square()+2*b1*ds_s*dv_s+d*dv_s.square())/self.c0.square()
        B=(a*ds_s*ds_v+b1*(ds_s*dv_v+dv_s*ds_v)+d*dv_s*dv_v)/self.c0
        C=a*ds_v.square()+2*b1*ds_v*dv_v+d*dv_v.square()
        ids=np.array([int(np.argmin(abs(m.t-y))) for y in np.linspace(0,1,5)])
        aa=A[ids].mean(0).clamp(min=.06)
        bb=B[ids].mean(0);cc=C[ids].mean(0)
        delta=(cc-bb.square()/aa).clamp(min=.04)
        df0=(A-aa)/aa;df1=(B-bb-bb*df0)/torch.sqrt(aa*delta)
        df2=(C-cc-2*(bb/aa)*(B-bb)+(bb.square()/aa)*df0)/delta
        center=(df0+df2)/2
        spread=torch.sqrt(((df0-df2)/2).square()+df1.square()+1e-12)
        metric=torch.maximum(abs(center-spread),abs(center+spread))
        u,mix,vraw=b
        height=h.clamp(min=.10)
        vorth=(mix-f*u)/height
        worth=(vraw-2*f*mix+f.square()*u)/height.square()
        z1=(u+worth)/2;z2=torch.sqrt(((u-worth)/2).square()+vorth.square()+1e-12)
        focus=.203*torch.maximum(abs(z1-z2),abs(z1+z2))
        return p,n,closing,h,det,metric,focus,(df0,df1,df2)

    def loss(self,ang,pr,marks,iteration):
        p,n,closing,h,det,metric,focus,d=self.evaluate(ang,pr,marks)
        hw=self.weight;valid=hw.square()
        def cost(q):
            t=q*valid
            return t.square().mean()+.12*torch.topk(t.flatten(),max(1,t.numel()//50)).values.square().mean()
        loss=sum(cost(abs(x)) for x in d)
        loss+=.5*cost(torch.relu(focus-.92))+1.8*cost(torch.relu(.5-h))
        loss+=5*cost(torch.relu(.65-det))+2*cost(torch.relu(det-1.7))
        loss+=70*closing.square().mean()+36*cost(torch.relu(torch.linalg.vector_norm(p[0],dim=-1)-1.021))
        if iteration%9==0:self.model.sample_pairs(p)
        for j,(i,k,sign) in enumerate(self.model.close_pairs):
            q=p[j].reshape(-1,3);normal=n[j].reshape(-1,3);dp=q[k]*sign-q[i];dd=dp.square().sum(-1)
            nd=torch.maximum(abs((normal[i]*dp).sum(-1)),abs((normal[k]*sign*dp).sum(-1)))
            roll=torch.relu((.413*nd-dd)/dd.clamp(min=.003))
            loss+=.04*(roll.square().mean()+.1*torch.topk(roll,max(1,roll.numel()//35)).values.square().mean())
        return loss+.00008*(ang.square().mean()+pr.square().mean()+marks.square().mean())

    @torch.no_grad()
    def audit(self,ang,pr,marks):
        p,n,closing,h,det,metric,focus,d=self.evaluate(ang,pr,marks)
        self.model.sample_pairs(p)
        out=[]
        for j,(i,k,sign) in enumerate(self.model.close_pairs):
            q=p[j].reshape(-1,3);nn=n[j].reshape(-1,3)
            dp=q[k]*sign-q[i];dd=dp.square().sum(-1)
            nd=torch.maximum(abs((nn[i]*dp).sum(-1)),abs((nn[k]*sign*dp).sum(-1)))
            rel=metric[j,:-2];ij=np.unravel_index(int(rel.argmax()),rel.shape)
            out.append(dict(t=float(self.model.t[j]),peak=float(rel.max()),worst=[float(self.model.v[ij[0]]),float(self.model.s[ij[1]])],
                  jac_min=float(det[j,:-2].min()),jac_max=float(det[j,:-2].max()),focus=float(focus[j,:-2].max()),
                  ball=float((dd/(2*nd.clamp(min=1e-15))).min()),closure=float(abs(closing[j]).max()),
                  outer=float(torch.linalg.vector_norm(q,dim=-1).max())))
        return out


def main(a):
    prior.cap.COMMON_RADIUS=a.radius;prior.cap.SHARED_SHAPE=a.shape;prior.cap.FLAT=a.flat;prior.cap.LOGSPAN=5.
    torch.set_num_threads(2)
    models=[Pulled(prior.MovingCap((a.ns-1)*k+1,(a.nv-1)*k+1,np.linspace(0,1,4*k+1),a.m,a.n)) for k in (1,2)]
    warm=np.load(a.start)
    ang=torch.nn.Parameter(array(warm["angular"]).clone());pr=torch.nn.Parameter(array(warm["parameters"]).clone())
    marks=torch.nn.Parameter(torch.zeros_like(ang))
    weights=[ang,pr,marks]
    opt=torch.optim.Adam([dict(params=[ang,pr],lr=.0015),dict(params=[marks],lr=.0019)])
    checks=[]
    for j in range(a.steps+1):
        if j in (0,a.steps//3,2*a.steps//3,a.steps):
            rep=models[1].audit(*weights)
            print("DOUBLE_DISK",j,json.dumps(rep),flush=True);checks.append([j,rep])
        if j==a.steps:break
        if j in (90,185):
            for group in opt.param_groups:group["lr"]*=.6
        for index,v in enumerate(weights):v.requires_grad_(j>=30 or index==2)
        opt.zero_grad();val=models[0].loss(*weights,j);val.backward()
        torch.nn.utils.clip_grad_norm_(weights,6.);opt.step()
        if j%25==24:print("TRIAL",j+1,float(val),flush=True)
    fn="spindle-material-return.npz"
    np.savez_compressed(fn,angular=ang.detach().numpy(),parameters=pr.detach().numpy(),material=marks.detach().numpy())
    open("spindle-material-return.json","w").write(json.dumps(dict(args=vars(a),checks=checks,sha=hashlib.sha256(open(fn,"rb").read()).hexdigest()),indent=2))
if __name__=="__main__":
    arg=argparse.ArgumentParser(description=__doc__)
    for key in ["m","n","ns","nv","steps"]:arg.add_argument("--"+key,type=int,required=True)
    for key in ["radius","shape","flat"]:arg.add_argument("--"+key,type=float,required=True)
    arg.add_argument("--start",required=True)
    main(arg.parse_args())
