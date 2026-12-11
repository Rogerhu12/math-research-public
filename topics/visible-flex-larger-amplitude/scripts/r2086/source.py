"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r2054/source.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,417],
    "    k=jax.nn.softplus(6600*(r[3:]-2.978))*.19/6600",
    [418,466],
    "    def adj(self,y):\n        count=self.weights.shape[0];nc=len(self.goal);idx=0\n        grad=np.zeros((count,self.n))\n        u=np.zeros((count,nc,self.dim))\n        for a,(h,A,B,D) in enumerate(self.table):\n            if a==count-1:\n                grad[0]+=y[idx]*self.dc[0];grad[-1]-=y[idx]*self.dc[-1]\n                idx+=1\n            if a:\n                w=y[idx:idx+3*nc].reshape(nc,3)*self.factor\n                idx+=3*nc\n                u[a,:,:3]=np.einsum('ij,ijk->ik',w,A)\n                u[0,:,:3]+=np.einsum('ij,ijk->ik',w,B)\n            end=idx+nc*(self.dim-3)\n            u[a,:,3:]=y[idx:end].reshape(nc,-1)*self.factor;idx=end\n        assert idx==len(y)\n        jets=np.stack([np.einsum('ij,ijkl->ikl',u[a],h) for a,(h,*_) in enumerate(self.table)])\n        for k,s in enumerate(self.col):\n            grad[:,s]+=jets[:,:,:,k].transpose(0,2,1).reshape(count,-1)@self.I[k].reshape(-1,s.stop-s.start)\n        p=sum(D.T@g for g,(_,_,_,D) in zip(grad,self.table))\n        return np.r_[(self.weights.T@grad).ravel(),p]",
    [466,476],
    "        if normal:self.table=[];self.weights=weights;self.dc=[]",
    [476,505],
    "            if a==0:d0=dc;AU=AV=None\n            self.table.append((h,AU,AV,deriv));self.dc.append(dc);self.dim=F.shape[1]",
    [506,670],
    "        (22,19,10,49,30,31,15,98,.000003,0.,0,12),\n        (21,19,10,49,32,31,18,85,.0000018,0.,0,15),\n        (25,23,11,55,33,36,14,68,.000003,0.,0,10)][part]",
    [674,690],
    "    adjerror=np.linalg.norm(model.adj(y)-g)/(1e-14+np.linalg.norm(g))\n    dualerror=abs(model.adj(diff)@vec-diff@diff)/(1+diff@diff)\n    print('ADJOINT',adjerror,dualerror,flush=True)\n    assert adjerror<1e-6 and dualerror<1e-4\n    history=[];damping=[5e-9,2e-9,1e-8][part];st=time.monotonic()",
    [691,697],
    "            del HH,H,C\n            y,H,g=go(z,True)\n        diag=np.maximum(H.diagonal(),1.e-9)\n        rr=float(y@y);paid=0\n        for trial in range(15):\n            HH=H.copy(order='F');HH.flat[::HH.shape[0]+1]+=damping*diag\n            try:C=cho_factor(HH,lower=True,overwrite_a=True,check_finite=False)\n            except np.linalg.LinAlgError:\n                damping*=10\n                continue\n            def solve(v):return cho_solve(C,v,check_finite=False)\n            repeat=0\n            while repeat<9:\n                p=solve(-g)\n                pred=-g@p+damping*((p*p)@diag)\n                value=np.inf\n                for step in ([1.,.33,.09] if repeat==0 else [1.,.45]):\n                    x=step*p\n                    a=go(z+x)\n                    cost=a@a\n                    estimate=step*(-(2-step)*(g@p)+step*damping*((p*p)@diag))\n                    if cost<value:value=cost;best=x;Y=a;modeldec=estimate;which=step\n                    if cost<rr+50*estimate and cost>rr-.94*estimate:\n                        # Correct bending in the residual at this step. Keep its damping center.\n                        for cut in range(3):\n                            d=solve(-model.adj(a)-damping*diag*x+(1-step)*g)\n                            b=go(z+x+d);cost2=b@b\n                            if cost2>=cost:break\n                            x=x+d;cost,a=cost2,b\n                            if cost<value:value=cost;best=x;Y=a;modeldec=estimate;which=step\n                            if cost<rr-.93*estimate:break\n                    if value<rr-.18*estimate:break\n                if not value<rr:break\n                ratio=(rr-value)/max(modeldec,1.e-40)\n                z+=best;rr=value;paid+=1;repeat+=1\n                if repeat==1:first=ratio*which\n                history.append(dict(it=it+1,cost=float(rr),pred=float(modeldec),mu=damping))\n                if ratio<.2 or which<.5 or repeat==9:break\n                g=model.adj(Y)\n            if paid:\n                damping=max(1.e-15,damping*(.24 if paid>=6 and first>.66 else .55 if paid>=3 and first>.55 else 3.5 if first<.18 else 1.))\n                break\n            damping*=14\n        print('CYCLE',it+1,paid,len(history),rr,damping,trial+1,round(time.monotonic()-st,3),flush=True)\n        if not paid:break\n        save()\n    del model,H,HH,C",
    [716,723]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
