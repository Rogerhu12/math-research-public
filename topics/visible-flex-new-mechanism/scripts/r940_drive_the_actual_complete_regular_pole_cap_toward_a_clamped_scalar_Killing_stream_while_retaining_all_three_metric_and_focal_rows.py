"""Apply the clamped scalar Killing-stream objective to one saved complete physical Gamma20 cap."""
from pathlib import Path
import time,json
import numpy as np
from scipy.optimize import linprog
from r940_eliminate_a_clamped_Hamiltonian_Killing_stream_on_the_whole_actual_disk_and_differentiate_all_its_world_jets import potential,flat_jets,quadrature
from r940_move_the_actual_focal_repaired_world_together_with_a_positive_two_dimensional_disk_chart_and_its_complete_clamped_radial_metric import prepare,parent,edge,Added,Local,Warp,TrueTable,World

OUT="true-clamped-stream-and-Killing-cap-world"
class Stream:
    def __init__(self,F,rim,nr,nt,nb,modes):
        self.S=F.S;self.rim=rim;self.r,self.u,self.w=quadrature(nr,nt);self.m=modes
        e=np.linspace(0,1,nb);self.knots=np.r_[np.repeat(0.,3),e,np.repeat(1.,3)];s=F.S*(1-self.r);b=[];d=[]
        for i in np.array_split(np.arange(len(s)),max(1,(len(s)+139)//140)):
            d.append(F.new(s[i],self.u[i]));b.append(parent.raw(F.w,F.x,self.r[i],self.u[i]))
        self.V=np.concatenate(b);self.D=np.concatenate(d)
    def evaluate(self,y,gradient=False):
        o,c,d1,d2=potential(self.V+self.D@y,self.r,self.u,self.w,self.S,self.rim,self.knots,self.m)
        if not gradient:return o
        w1,w2=flat_jets(self.D,self.r,self.S)
        grad=np.einsum("nij,nijk->k",d1,w1)+np.einsum("nij,nijk->k",d2,w2)
        return o,c,grad
def main():
    st=time.perf_counter();w,x,H,q0,q1,q,h,reg,pa,clk,K,sh,jet=prepare();K=float(K)
    f,=Path("installed-wider").rglob("*.npz")
    with np.load(f) as a:
        w.C=Added(w.C,a["positive_radial_difference"],float(a["positive_half_width"]),1,0);sh=Added(sh,a["negative_radial_difference"],float(a["negative_half_width"]),-1,sh.S);inner=float(a["material_compression"])
    f,=Path("fourth").rglob("*.npz")
    with np.load(f) as a:base=parent.Physical(w,x,parent.Open(w.S),a["clamped_modes"]);base.weight=a["physical_weights"]
    f,=Path("local-world").rglob("*.npz")
    with np.load(f) as a:
        modes=list(zip(a["centers"],a["support"],a["linear"],a["quadratic"],a["directions"]));y=a["physical_weights"];c=a["radial_warp_controls"]
    F=Local(base,modes);F.weight=y.copy();warp=Warp(w,H,h,clk,K);model=TrueTable(w,F,H,h,clk,K,reg,q0,q1,q,inner)

    rim=float(clk.radius);streams=[Stream(F,rim,*v) for v in [(27,59,7,5),(43,87,10,8),(67,131,13,10)]]
    vals=[a.evaluate(y,True) for a in streams];d=np.cos(.23+np.arange(len(y)));d/=np.linalg.norm(d)
    cs=[]
    for ep in (1e-5,2e-6):
        pp=streams[0].evaluate(y+ep*d)['energy'];mm=streams[0].evaluate(y-ep*d)['energy']
        exact=vals[0][2]@d;cs.append(float(abs((pp-mm)/(2*ep)-exact)/max(abs(exact),1e-10)))
    print('REAL CLAMPED STREAM ENERGY AND SHAPE LOAD',json.dumps(dict(variation=cs,initial=[v[0] for v in vals]),separators=(',',':')),flush=True)
    if min(cs)>3e-5:raise ArithmeticError("full coupled stream envelope derivative failed")
    r,u=parent.grid(83,143);rb,ub=parent.grid(155,237);banks=[World(model,F,warp,R,U) for R,U in [(r,u),(rb,ub)]]
    empty=np.empty(0)
    for b in banks:
        b.dp=np.empty((len(b.x),2,0));b.dj=np.empty((len(b.x),2,2,0))
    # The new hot contact belongs to actual material s (not disk radius r).
    sf=np.r_[F.S*(1-rb),.5650684931506849];uf=np.r_[ub,6.072869480997843];rr=1-sf/F.S
    dV=[];v=[]
    for i in np.array_split(np.arange(len(rr)),max(1,(len(rr)+139)//140)):
        dV.append(F.new(sf[i],uf[i]));v.append(parent.raw(w,x,rr[i],uf[i]))
    D=np.concatenate(dV);V=np.concatenate(v);history=[]
    for j in range(4):
        before=[b.evaluate(y,True) for b in streams];logs=[b.all(y,c,empty) for b in banks]
        peak=max(float(abs(l).max()) for l in logs);now=V+D@y;cur=parent.sr(now)
        bound=float(abs(cur).max());hot=abs(cur).max(1)>.945;sub=now[hot];de=D[hot];ep=1e-6
        dk=np.stack([(parent.sr(sub+ep*de[...,k])-parent.sr(sub-ep*de[...,k]))/(2*ep) for k in range(len(y))],axis=-1)
        rows=[];rhs=[]
        for b,l in zip(banks,logs):
            ids=np.argsort(-abs(l).max(1))[:1250];ell,dw,*_=b.geometry(y,c,empty,ids,True)
            for sign in (-1,1):rows.append(sign*dw.reshape(-1,len(y)));rhs.append(peak+6e-5-sign*ell.ravel())
        for sign in (-1,1):rows.append(sign*dk.reshape(-1,len(y)));rhs.append(max(.99992,bound-.00009)-sign*cur[hot].ravel())
        grad=before[1][2]/max(1e-12,np.linalg.norm(before[1][2]))+before[2][2]/max(1e-12,np.linalg.norm(before[2][2]))
        sol=linprog(grad,A_ub=np.vstack(rows),b_ub=np.hstack(rhs),bounds=[(-.018,.018)]*len(y),method='highs')
        row=dict(iteration=j,start_stream=[v[0] for v in before],metric_peak=peak,focal=bound,model=sol.message,trials=[]);history.append(row)
        if not sol.success:break
        accepted=False
        for a in (1.,.5,.25,.125):
            t=y+a*sol.x;focal=float(abs(parent.sr(V+D@t)).max());lp=[float(abs(b.all(t,c,empty)).max()) for b in banks]
            obj=[b.evaluate(t) for b in streams];trial=dict(alpha=a,focal=focal,log=lp,energy=[o['energy'] for o in obj]);row['trials'].append(trial)
            if max(lp)>peak+9e-5 or focal>max(1.,bound-1e-7) or obj[-1]['energy']>=before[-1][0]['energy']-1e-8:continue
            F.weight=t;geo=edge.two_geometry(F,np.zeros(1),sh,jet);trial['geometry']=geo
            if geo['cap']['max_focal']>=max(1.,bound-1e-7) or max(geo['four_sampled_ball_ratios'])>=1 or geo['sampled_centered_diameter']>=10.09998:continue
            y=t;accepted=True;row['accepted']=a;break
        F.weight=y
        np.savez_compressed(OUT+".npz",physical_weights=y,radial_warp_controls=c,stream=streams[-1].evaluate(y,True)[1])
        Path(OUT+".json").write_text(json.dumps(dict(history=history,fd=cs),separators=(',',':'),allow_nan=False));print('CLAMPED STREAM TRUE SPATIAL STEP',json.dumps(row,separators=(',',':')),flush=True)
        if not accepted:break
    F.weight=y;np.savez_compressed(OUT+".npz",physical_weights=y,radial_warp_controls=c,stream=streams[-1].evaluate(y,True)[1])
    final=dict(fd=cs,history=history,final=[b.evaluate(y) for b in streams],elapsed=time.perf_counter()-st)
    Path(OUT+".json").write_text(json.dumps(final,separators=(',',':'),allow_nan=False))
if __name__=='__main__':main()
