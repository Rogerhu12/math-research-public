"""Solve the 49-state nonlinear Darboux annulus on the fixed seven-cycle twofold metric."""
import argparse,json,math
from pathlib import Path
import numpy as np
from scipy.integrate import solve_bvp
from threefold_micro_annulus import Annulus as PhysicalAnnulus
from regular_cap_darboux import R,W,digest,write
from twofold_micro_floquet import MODES,AA,fixed_cells,numerical

class Annulus(PhysicalAnnulus):
    def __init__(self,initial,record,native=None,angles=512):
        self.M=24;self.n=angles;self.ms=np.r_[0,MODES];self.H=initial['source_H'].copy()
        self.ri,self.L,self.at,self.breaks=numerical(fixed_cells());self.wi=self.ri*float(AA)
        assert record['config']['ri']==self.ri and np.array_equal(initial['r'][0],self.ri)
        t=2*np.pi*np.arange(angles)/angles
        self.co=np.cos(self.ms[:,None]*t);self.si=np.sin(self.ms[:,None]*t)
        self.dt=-self.ms[:,None]*self.si;self.dtt=-self.ms[:,None]**2*self.co
        self.project=self.co*np.r_[1,np.full(24,2)][:,None]/angles
        self.U0=np.zeros(24);self.P0=np.zeros(25);self.J0=np.zeros((25,24));self.J0[1:]=np.diag(R*initial['source_D'])
        self.native=None;self.scale=1.
        if native is not None:
            n=native['response'];req=native['request'];self.native=n
            assert native['source']['floquet_field_sha']==record['field_sha'] and n['converged']
            J=np.array(n['heightJetJacobian']).reshape(74,24)
            self.U0=np.array(req['height'])/(self.ri*self.wi)
            self.P0=np.r_[n['jets']['meanSlopeCorrection'],n['jets']['slope']]/self.wi
            self.J0=self.ri*np.vstack([J[48],J[:24]])
        self.cache={}
    def point(self,t,y):
        try:return super().point(t,y)
        except ValueError as err:
            if str(err)!='Annular positive projection lost':raise
            raise FloatingPointError(str(err)) from err
    def background(self,t):
        # solve_bvp evaluates fixed meshes repeatedly, including their midpoints.
        from hashlib import blake2b
        key=blake2b(t.tobytes(),digest_size=16).digest()
        if key in self.cache:return self.cache[key]
        r=self.ri*np.exp(t);a,da=np.array([self.at(v) for v in t]).T
        data=r,r*a,1+da/a
        if len(self.cache)>160:self.cache.clear()
        self.cache[key]=data
        return data
    def bc(self,lo,hi):
        return np.r_[hi[:24]-self.scale*self.H/(R*W),lo[24:]-(self.P0+self.J0@(lo[:24]-self.U0))]
    def report(self,sol):
        t=np.unique(np.r_[sol.x,(sol.x[1:]+sol.x[:-1])/2,np.linspace(0,self.L,1601)])
        f=j=kin=0.;mina=mind=1.
        for i in range(0,len(t),48):
            x=t[i:i+48];y=sol.sol(x);dy=sol.sol(x,1)
            A,E,w,S,p,ut,utt,B,v=self.point(x,y);r=self.background(x)[0][:,None]
            f=max(f,float(np.max(abs((dy[24:].T@self.co-v)*S/E*(w/r)**2))))
            kin=max(kin,float(np.max(abs(dy[:24]-self.rhs(x,y)[:24]))))
            j=max(j,float(np.max(abs(dy[24:]-self.project@v.T))))
            mina=min(mina,float(np.min(S)));mind=min(mind,float(np.min(1-w*w*((1+p)**2/E+ut*ut))))
        H=self.ri*self.wi*sol.y[:24,0];sl=self.wi*sol.y[24:,0]
        return dict(sampled_unprojected_Darboux=f,sampled_projected_rhs=j,sampled_kinematic=kin,min_A=mina,min_D=mind,
            inner_H=H.tolist(),inner_delta_from_tangent_U_max=float(np.max(abs(sol.y[:24,0]-self.U0))),
            inner_slope=sl.tolist(),outer_slope=(W*sol.y[24:,-1]).tolist(),bc=float(np.max(abs(self.bc(sol.y[:,0],sol.y[:,-1])))))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('seed','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--domain-newton',type=Path);p.add_argument('--packet',type=Path);p.add_argument('--restart',type=Path);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    guard=None
    if a.domain_newton:
        import importlib.util
        if digest(a.domain_newton)!='6cb269210e609e1f49c20004be0ce3f9f68e43e47ab57eaf16bb9e56fa3be654':raise ValueError('Different full-domain Newton')
        sp=importlib.util.spec_from_file_location('real_annular_domain',a.domain_newton);mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
        guard=mod.install()
    rec=json.loads((a.seed/'return.json').read_bytes());file=a.seed/'linear-whole-field.npz';assert digest(file)==rec['field_sha']
    with np.load(file) as v:d={k:v[k] for k in v}
    packet=None
    if a.packet:
        import gzip
        packet=json.loads(gzip.decompress(a.packet.read_bytes()))
    model=Annulus(d,rec,packet);check=Annulus(d,rec,packet,1024)
    rstep=.085
    t=np.unique(np.r_[0.,np.linspace(0,model.L,math.ceil(model.L/rstep)+1),model.breaks])
    def linear_seed(t,f):
        u=d['H_over_r2']/d['a'][:,None];dp=d['Hx_over_mr2']*MODES/d['a'][:,None]
        mean=d['sampled_nonlinear_mean1024']-1
        values=np.vstack((u.T*f,mean[None,:]*f*f,dp.T*f))
        return np.asarray([np.interp(t,d['x'],row) for row in values])
    accepted=None;older=None;history=[]
    queue=[(.0625,2e-5),(.125,2e-5),(.25,2e-5),(.5,2e-5),(.75,2e-5),(1.,2e-5),(1.,1e-6),(1.,1e-8)]
    if a.restart:
        with np.load(a.restart) as old:
            assert old['source'].item()==rec['field_sha']
            accepted=(float(old['scale']),old['x'].copy(),old['y'].copy())
        start=accepted[0];queue=[(start,min(1e-5,2e-5)),*[(v,1e-5) for v in (.21,.22,.25,.3,.4,.55,.7,.85,1.) if v>start],(1.,1e-6),(1.,1e-8)]
    for i in range(1,45):
        if not queue:break
        scale,tol=queue.pop(0);model.scale=check.scale=scale
        if accepted is None:y=linear_seed(t,scale);before=0.
        else:
            before,t,y0=accepted
            y=y0+linear_seed(t,scale)-linear_seed(t,before)
            if older is not None and before!=older[0]:
                k,x,z=older;y=y0+(scale-before)/(before-k)*(y0-np.array([np.interp(t,x,b) for b in z]))
        folder=a.out/f'trial-{i:03d}';folder.mkdir();row=dict(scale=scale,tol=tol,before=before,source=rec['field_sha'])
        try:
            sol=solve_bvp(model.rhs,model.bc,t,y,fun_jac=model.jac,bc_jac=model.bc_jac,
                tol=tol,bc_tol=min(1e-10,tol/100),max_nodes=2500,verbose=1)
            fn=folder/'full-annulus.npz';np.savez_compressed(fn,x=sol.x,y=sol.y,c=sol.sol.c,scale=scale,source=rec['field_sha'],
                outer_H=scale*model.H,inner_H=model.ri*model.wi*sol.y[:24,0],angles=model.n)
            row.update(status=sol.message,rms=float(sol.rms_residuals.max()),nodes=len(sol.x),iterations=sol.niter,
                full_field=digest(fn),audit1024=check.report(sol))
            passed=bool(sol.success and row['rms']<=tol and row['audit1024']['bc']<=min(1e-10,tol/100) and row['audit1024']['min_D']>0)
        except (ValueError,FloatingPointError,np.linalg.LinAlgError,RuntimeError) as exc:
            passed=False;row['error']=repr(exc)
        if guard is not None:row['newton']=guard.copy()
        row['accepted']=passed
        write(folder/'return.json',row);(folder/'ready').write_text(rec['field_sha']+'\n')
        history.append(row);write(a.out/'history.json',history)
        print('NONLINEAR-M2-ANNULUS',json.dumps({k:v for k,v in row.items() if k!='audit1024'} |
            ({k:row['audit1024'][k] for k in ('sampled_unprojected_Darboux','min_A','min_D','inner_delta_from_tangent_U_max')} if 'audit1024' in row else {})),flush=True)
        if passed:
            if accepted is None or scale!=before:older=accepted
            accepted=scale,sol.x,sol.y
        elif scale>before and scale-before>2**-13:
            queue[:0]=[((before+scale)/2,tol),(scale,tol)]
        else:break

if __name__=='__main__':main()
