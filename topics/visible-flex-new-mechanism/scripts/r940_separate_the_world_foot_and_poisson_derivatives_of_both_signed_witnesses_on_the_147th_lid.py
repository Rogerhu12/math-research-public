"""Separate the signed marking derivative into its world, moving foot, and Poisson responses."""
import json
import hashlib
import sys
from pathlib import Path
import numpy as np
import r940_optimize_the_complete_gram_in_the_solved_harmonic_chart_and_both_full_material_motion_signs as full
from r940_vary_the_true_single_moving_cap_over_its_stationary_shell_at_the_fixed_thick_high_excess_metric import inverse_marks
from r940_optimize_the_complete_gram_in_the_solved_harmonic_chart_and_both_full_material_motion_signs import marks,branch,disk,free,pair


def evaluate_at(ref,cfg,base,p,co,x):
    w=branch.state(ref,cfg,base,np.maximum(abs(x),1.e-13),np.angle(x))
    return w,w.evaluate(p,co)


def movie(pos):
    counts=48;n=len(pos);i=np.arange(n).reshape(-1,counts)
    i1=np.roll(i,-20,axis=1).ravel();i2=np.roll(i,-28,axis=1).ravel()
    phase1,phase2=2*np.pi*20/counts,2*np.pi*28/counts
    _,_,A=pair.fixedside(48);a=np.arange(24)*2*np.pi/24
    anchors=np.stack((A*np.cos(a),np.full(len(a),-.405),A*np.sin(a)),axis=1)
    return (np.vstack((pos,marks.mirror(pos),anchors)),
            np.vstack((marks.compensate(pos[i1],phase1),marks.mirror(marks.compensate(pos[i2],phase2)),anchors)))


def main():
    cp,rp,wp,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    cfg=json.loads(cp.read_text());raw=np.load(wp);sha=hashlib.sha256(wp.read_bytes()).hexdigest()
    if str(raw['predecessor'])!=cfg['parent_132_sha'] or len(json.loads(str(raw['history'])))!=15:raise ValueError('exact returned 147th input')
    ref=disk.FastProfile(rp,cfg['reference_parameters']);p=raw['pose'];co=raw['coefficients'];base=raw['base_coefficients']
    n,m=cfg['derivative_grid'];mesh,N=disk.polar_mesh(ref,n,m);r,t,q,vid,B,DB=mesh;inner=disk.inner_disk(m)
    w=branch.state(ref,cfg,base,r,t)
    def solve(pp,cc):
        F=w.evaluate(pp,cc)[:,1:3]
        return disk.functional(mesh,N,m,inner,F,False,solved_callback=lambda *args:args)
    area,inv,factor,v,U,gu=solve(p,co)
    invmap=marks.Inverse(mesh,N,m,v)
    rings=np.r_[np.geomspace(.0005,.10,7),np.linspace(.15,.965,12)]
    zi=(rings[:,None]*np.exp(2j*np.pi*np.arange(48)/48)).ravel()
    x,err=inverse_marks(invmap,zi);wx,J=evaluate_at(ref,cfg,base,p,co,x);X,Y=movie(J[:,0])
    seeds=np.r_[np.arange(0,len(x),43),len(x)+np.arange(0,len(x),43),2*len(x)+np.arange(0,24,3)]
    chosen=[marks.lower(X,Y,sign,seeds)[1:] for sign in (1,-1)]
    # Price by the existing derivative on precisely these weights. No changing active atoms during the audit.
    old,_,_=full.full_marks(mesh,N,m,v,ref,p,co,base,cfg,True,chosen)
    def weighted(pos):
        xx,yy=movie(pos)
        return np.array([np.sqrt(marks.align(xx,yy,ids,weights,sign)[0])
                         for sign,(ids,weights) in zip((1,-1),chosen)])
    def basis(w,p,d):
        J=sum(v*c for v,c in zip(d[:len(p)],w.columns(p)))
        return J+branch.core.delta(J,w.soft,d[len(p):])
    fields=[];k=len(p)+len(co);rng=np.random.default_rng(17)
    dd=np.zeros(k);dd[2]=1;fields.append(('horizontal_inner_pose',dd))
    dd=np.zeros(k);dd[4]=1;fields.append(('tilt',dd))
    dd=rng.normal(size=k);dd[:5]*=.2;dd=dd/abs(dd).max();fields.append(('dense_deterministic',dd))
    report=[]
    for name,d in fields:
        F=w.evaluate(p,co)[:,1:3];dF=basis(w,p,d)[:,1:3];dG=dF@F.transpose(0,2,1)+F@dF.transpose(0,2,1)
        trace=np.einsum('nij,nji->n',inv,dG)
        dA=area[:,None,None]*(.5*trace[:,None,None]*inv-inv@dG@inv)
        b=disk.scatter(vid,q[:,None]*np.einsum('nka,nab,nb->nk',DB,dA,gu),N)
        dv=np.r_[disk.solve_complex(factor,-b[:-m]),np.zeros(m)]
        records=[]
        for scale in [3e-6,3e-7]:
            h=scale;direct=[];mov=[];total=[];vs=[];xs=[]
            for sign in (-1.,1.):
                pp=p+sign*h*d[:5];cc=co+sign*h*d[5:]
                v2=solve(pp,cc)[3];xi,er=inverse_marks(marks.Inverse(mesh,N,m,v2),zi)
                direct.append(weighted(evaluate_at(ref,cfg,base,pp,cc,x)[1][:,0]))
                mov.append(weighted(evaluate_at(ref,cfg,base,p,co,xi)[1][:,0]))
                total.append(weighted(evaluate_at(ref,cfg,base,pp,cc,xi)[1][:,0]));vs.append(v2);xs.append(xi)
            fd=lambda a:(a[1]-a[0])/(2*h)
            dv_fd=fd(vs);dx_fd=fd(xs)
            _,ax,ay=invmap.at(x);deltaU=marks.Inverse(mesh,N,m,dv).at(x)[0]-x
            det=(ax.conj()*ay).imag
            dx_analytic=-((deltaU.conj()*ay).imag+1j*(ax.conj()*deltaU).imag)/det
            dr=(x.conj()*dx_analytic).real/abs(x);dt=(x.conj()*dx_analytic).imag/abs(x)**2
            displacement=J[:,1]*dr[:,None]+J[:,2]*dt[:,None]
            force_fd=(weighted(J[:,0]+h*displacement)-weighted(J[:,0]-h*displacement))/(2*h)
            testpos=basis(wx,p,d)[:,0]
            direct_grad=(weighted(J[:,0]+h*testpos)-weighted(J[:,0]-h*testpos))/(2*h)
            adj=[]
            for _,dw,rhs in old:
                lam=np.r_[disk.solve_complex(factor,rhs[:-m]),np.zeros(m)]
                true_measure=-np.sum(q*np.einsum('na,nab,nb->n',np.einsum('nka,nk->na',DB,lam[vid]).conj(),dA,gu).real)
                adj.append([float(dw@d),float(np.vdot(rhs,dv).real),float(true_measure)])
            records.append(dict(step=h,direct=fd(direct).tolist(),world_linear_direct=direct_grad.tolist(),
                    moving=fd(mov).tolist(),world_linear_moving=force_fd.tolist(),total=fd(total).tolist(),
                    coded_components=adj,relative_dv_error=float(abs(dv-dv_fd).max()/max(1e-9,abs(dv_fd).max())),
                    moving_foot_peak_error=float(abs(dx_analytic-dx_fd).max()),
                    max_dv=float(abs(dv).max()),max_dx=float(abs(dx_fd).max())))
        print('SIGNED_RESPONSE_COMPONENTS_ON_TRUE_147',name,json.dumps(records),flush=True);report.append((name,records))
    (out/'responses.json').write_text(json.dumps(dict(actual147_sha256=sha,parent=cfg['parent_132_sha'],grid=[n,m],items=report)))
    print('EXACT_147_INPUT_FOR_THE_SIGNED_AUDIT',sha,flush=True)

if __name__=='__main__':main()
