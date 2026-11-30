"""True spectral exchange in the complete physical waist strain norm at one frozen Parseval target."""
import argparse,hashlib,importlib.util,json
from pathlib import Path
import numpy as np
from scipy.linalg import cholesky_banded,cho_solve_banded
def mod(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'));v=importlib.util.module_from_spec(s);s.loader.exec_module(v);return v
N=mod('3f95_short_waist_direct_metric_newton');P=mod('3f95_short_waist_true_peak_positions');J2=mod('3f95_short_waist_exact_numeric_jets')

def collapse(z,physics):
    s=physics.S;out=np.zeros((len(z),s.nr,physics.n))
    for j,(k,t) in enumerate(physics.desc):
        if t=='z':out[:,:,j]=z[:,:,k,2]
        else:out[:,:,j]=z[:,:,k,0]+(1 if t=='+' else -1)*z[:,:,len(s.ks)+k,1]
    return out.reshape(len(z),-1)

class Inverse:
    def __init__(self,h,d,mu,line):
        mat=h.copy();mat[0]+=mu
        self.f=(cholesky_banded(mat,lower=True),True);self.d=d
        self.z=cho_solve_banded(self.f,line/d)/d
        self.line=line;self.den=self.z@line
    def apply(self,J):
        Z=cho_solve_banded(self.f,(J/self.d).T).T/self.d
        return Z-((Z@self.line)/self.den)[:,None]*self.z[None,:]

def main():
    q=argparse.ArgumentParser();q.add_argument('--warm',type=Path,required=True);q.add_argument('--reference',type=Path,required=True)
    q.add_argument('--spans',type=int,default=64);q.add_argument('--degree',type=int,default=19)
    q.add_argument('--sample',type=int,default=82);q.add_argument('--angles',type=int,default=120)
    q.add_argument('--steps',type=int,default=16);q.add_argument('--sites',type=int,default=14);q.add_argument('--out',type=Path,required=True)
    o=q.parse_args();o.out.mkdir(exist_ok=True,parents=True)
    A=N.A;m=A.O.Outer();S=N.Eq.space(A,m,o.spans,np.arange(1,o.degree+1),3)
    c=N.Eq.load(o.warm,S);ref=N.Eq.load(o.reference,S);physics=N.Physical(S)
    grids=[A.Grid(S,o.sample+dr,o.angles+du,offset) for dr,du,offset in [(0,0,.37),(9,12,.73),(17,30,.11),(5,24,0.)]]
    for g in grids:J2.replace(g);N.D.install(g,ref)
    def see(v):return [g.evaluate(v) for g in grids]
    def select(gg,point_walls,limits,peak):
        out=[]
        for pp,qq in zip(gg,point_walls):
            for J,b in pp.metric(qq,limits):
                out.append((collapse(J,physics),b))
        return out
    init=see(c);history=[]
    for it in range(o.steps):
        p=[P.Data(g,c) for g in grids];old=see(c);peak=max(row['peak'] for row in old)
        H,_,_=physics.linear(grids[0],c,ref,0.)
        d=np.sqrt(np.maximum(H[0],1e-16));h=H.copy();h[0]/=d*d
        for j in range(1,len(h)):h[j,:-j]/=d[j:]*d[:-j]
        base=select(p,p,o.sites,peak)
        for mesh in p:
            for J,b in mesh.walls(4,2.692,peak):base.append((collapse(J,physics),b))
        winner=None
        for mu in (.0001,.002,.02,1e-6):
            R=Inverse(h,d,mu,physics.constraint);parts=base[:]
            for exchange in range(3):
                J=np.concatenate([z[0] for z in parts]);bb=np.concatenate([z[1] for z in parts])
                Z=R.apply(J);cov=J@Z.T;scale=max(1e-20,np.median(np.diag(cov)))
                for trust in (.5,2.,6.):
                    dual,info=P.Green.pairwise_simplex(cov/scale,bb/peak,trust)
                    z=(-trust*peak/scale)*(dual@Z)
                    dc=physics.pack(z.reshape(S.nr,physics.n))
                    if abs(z@physics.constraint)>max(1e-11,np.max(abs(z))*1e-8):raise ArithmeticError('fixed equator amplitude')
                    for a in (1.,.65,.4,.23,.12,.06,.025,.01):
                        y=c+a*dc;rows=see(y);pk=max(r['peak'] for r in rows)
                        if winner is not None and pk>=winner[0]:continue
                        if max(r['K'] for r in rows)>=2.699 or not all(r['peak']<r0['peak'] for r,r0 in zip(rows,old)):continue
                        hold=grids[1].compare(y)
                        if hold['held_sample']<=.19 or hold['D_sample']>=3.699:continue
                        winner=(pk,y,rows,dict(mu=mu,exchange=exchange,trust=trust,scale=a,hold=hold))
                    if trust==2.:proposed=[P.Data(g,c+dc) for g in grids]
                if exchange<2:parts+=select(p,proposed,max(4,o.sites//2),peak)
            if winner:break
        if not winner:break
        pk,c,rows,detail=winner
        history.append(dict(rows=rows,detail=detail));print('true physical peak step',it+1,pk,detail,flush=True)
    np.savez(o.out/'field.npz',c=c,spans=S.spans,ks=S.ks,eps=m.eps,roots=m.bs,equator_multiplicity=3)
    sha=lambda v:hashlib.sha256(v.tobytes()).hexdigest()
    out=dict(parent=sha(np.load(o.warm)['c']),target=sha(np.load(o.reference)['c']),field=sha(c),start=init,final=see(c),
        actual_geometry=grids[1].compare(c),accepted=len(history),history=history)
    (o.out/'actual.json').write_text(json.dumps(out,default=float));print('final',json.dumps({k:v for k,v in out.items() if k!='history'},default=float),flush=True)
if __name__=='__main__':main()
