"""Compute a positive full material flow, all three Gram entries, and continuous-profile moment controls."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import svdvals
from r940_fit_a_common_radius_budget_on_three_whole_reciprocal_spheres_by_actual_mark_and_signed_curvature_constraints import Model,evaluated
from r940_construct_hersch_centered_green_charts_on_the_three_complete_nonconvex_rolling_spheres import sphere,unit,local_frame
from r940_select_signed_material_measures_inside_the_exposed_part_of_the_two_moment_rolling_closure import witnesses


def quad(n):
    z,w=np.polynomial.legendre.leggauss(n);ang=np.arange(2*n)*np.pi/n
    ss=np.sqrt(1-z**2)[:,None];d=np.stack((ss*np.cos(ang),ss*np.sin(ang),np.broadcast_to(z[:,None],(n,2*n))),axis=2).reshape(-1,3)
    return d,np.repeat(w,2*n)*np.pi/n


def physical(model,c,p,gauge=None):
    # The table is evaluated at the genuine incoming material direction p.
    a,grad,S,ev,_,w=evaluated(model.tab(p) if gauge is None else gauge,c)
    E=local_frame(p);q=np.einsum('nij,nj->ni',E,grad);N=(a[:,None]*p+q)/w[:,None]
    rho=1/a;X=p*rho[:,None]
    dx=E*rho[:,None,None]-p[:,:,None]*grad[:,None,:]/a[:,None,None]**2
    dN=(np.eye(3)-N[:,:,None]*N[:,None,:])@E@S/w[:,None,None]
    B=a[:,None,None]**2*np.eye(2)+grad[:,:,None]*grad[:,None,:];bi=np.linalg.inv(B)
    da=w/a**3;mean=.5*np.einsum('nij,nji->n',bi,S)
    L=np.linalg.inv(np.linalg.cholesky(B));k=np.linalg.eigvalsh(L@S@L.transpose(0,2,1))*(a**3/w)[:,None]
    return X,N,dx,dN,E,da,mean,k,1/w


def flow(p,J,start,end,ts):
    n=len(p);sl=slice(0,3*n);v0=end-start
    def rhs(t,state):
        pts=state[sl].reshape(n,3);D=state[sl.stop:].reshape(n,3,2);m=start+t*v0
        ell=np.linalg.norm(m,axis=1);m=m/ell[:,None]
        vel=(v0-m*np.einsum('ni,ni->n',m,v0)[:,None])/ell[:,None]
        K=np.exp(4*(m@m.T-1));weights=np.linalg.solve(K,vel)
        h=np.exp(4*(pts@m.T-1));v=h@weights;grad=4*np.einsum('ij,jk,jl->ikl',h,weights,m)
        P=np.eye(3)-pts[:,:,None]*pts[:,None,:]
        ydot=np.einsum('nij,nj->ni',P,v)
        dfield=P@grad-np.einsum('ni,ni->n',pts,v)[:,None,None]*np.eye(3)-pts[:,:,None]*v[:,None,:]
        return np.r_[ydot.ravel(),(dfield@D).ravel()]
    fit=solve_ivp(rhs,(0,1),np.r_[p.ravel(),J.ravel()],t_eval=ts,method='DOP853',rtol=3e-9,atol=2e-11)
    assert fit.success
    pts=[];jac=[]
    for y in fit.y.T:
        x=y[sl].reshape(n,3);D=y[sl.stop:].reshape(n,3,2);nrm=np.linalg.norm(x,axis=1);x=x/nrm[:,None]
        D=(np.eye(3)-x[:,:,None]*x[:,None,:])@D/nrm[:,None,None]
        pts.append(x);jac.append(D)
    return pts,jac


def markfit(a,b,weights):
    ret=[]
    for sg,un in zip((1,-1),weights):
        w=np.asarray(un);w=w/w.sum();A=a[:len(w)] if sg==1 else a[-len(w):];B=b[:len(w)] if sg==1 else b[-len(w):]
        xa=A-w@A;xb=B-w@B;U,d,V=np.linalg.svd((xa*w[:,None]).T@xb)
        O=U@np.diag([1,1,sg*np.linalg.det(U@V)])@V
        ret.append(float(np.sqrt(w@(np.sum((xa@O-xb)**2,axis=1)))))
    return ret


def main():
    q=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    deg=q['degree'];data=[np.load(next(Path(sys.argv[2]).rglob(f'analytic-reciprocal-sphere-{deg}-{j}.npz'))) for j in range(3)]
    M=Model(deg);M.centers=list(np.split(data[0]['axes'],np.cumsum([2*i+1 for i in range(deg)])))
    c=np.stack([x['coeff'] for x in data]);d=sphere(q['material_level'])[0];m=[np.vstack((unit(v['marks']),unit(v['saddle'][None]))) for v in data]
    p=np.vstack((d,m[0]));D=local_frame(p);times=np.linspace(0,1,q['times_per_segment']);pp=[p];jj=[D]
    for j in range(2):
        x,J=flow(pp[-1],jj[-1],m[j],m[j+1],times[1:]);pp+=x;jj+=J
    phases=np.linspace(0,1,len(pp));coeff=[]
    for t in phases:
        k=min(1,int(2*t));v=2*t-k;coeff.append((1-v)*c[k]+v*c[k+1])
    tables=[]
    for n in q['quadratures']:
        dirs,wt=quad(n);s=M.tab(dirs);rows=[]
        for ct in coeff:
            _,_,_,_,_,da,h,_,_=physical(M,ct,dirs,s)
            a=wt@da;me=wt@h;rows.append([a,me,me**2-4*np.pi*a])
        tables.append(np.array(rows))
    moments=tables[-1];A,H,e=moments.T
    print('TRUE ANALYTIC AREA AND SIGNED MEAN',json.dumps(dict(endpoints=moments[[0,len(phases)//2,-1]].tolist(),range=np.vstack((moments.min(0),moments.max(0))).tolist(),
        two_mesh_change=np.max(abs(tables[-1]-tables[-2]),axis=0).tolist())),flush=True)
    raw=[];Xlist=[];Nlist=[];DXlist=[];DNlist=[];marks=[];K=[];support=[];jac=[];nodes=[];checks=[]
    angdir,w=quad(q['quadratures'][-1]);stab=M.tab(angdir)
    for k,(t,ct,dirs,J) in enumerate(zip(phases,coeff,pp,jj)):
        sec=min(1,int(2*t));u=2*t-sec;expected=unit((1-u)*m[sec]+u*m[sec+1])
        marks.append(np.max(np.linalg.norm(dirs[-len(m[0]):]-expected,axis=1)))
        X,N,DX,DN,E,_,_,_,_=physical(M,ct,dirs);A0=E.transpose(0,2,1)@J
        D1=DX@A0;D2=DN@A0;G=D1.transpose(0,2,1)@D1
        if k==0:base=np.linalg.inv(np.linalg.cholesky(G))
        eig=np.linalg.eigvalsh(base@G@base.transpose(0,2,1))
        jac.append(float(np.linalg.det(A0).min()));raw.append([float(eig.min()),float(eig.max())])
        Xlist.append(X);Nlist.append(N);DXlist.append(D1);DNlist.append(D2)
        xx,nn,_,_,_,_,_,ks,sup=physical(M,ct,angdir,stab)
        nodes.append((xx,nn));K.append((ks.min(),ks.max()));support.append(sup.min())
    sc=np.sqrt(e[0]/e) if np.all(e>0) else None
    if sc is None:corr=[]
    else:
        const=(H[0]-sc*H)/(4*np.pi);corr=[]
        for delta in q['parallel_trials']:
            df=const+delta;g0=DXlist[0]+delta*DNlist[0];L=np.linalg.inv(np.linalg.cholesky(g0.transpose(0,2,1)@g0))
            mins=[];maxs=[];rstar=[];X0=Xlist[0]+delta*Nlist[0];last=sc[-1]*Xlist[-1]+df[-1]*Nlist[-1]
            x0=nodes[0][0]+delta*nodes[0][1];center=(x0.max(axis=0)+x0.min(axis=0))/2;D0=2*np.max(np.linalg.norm(x0-center,axis=1))
            for i in range(len(pp)):
                D=sc[i]*DXlist[i]+df[i]*DNlist[i];g=D.transpose(0,2,1)@D
                eig=np.linalg.eigvalsh(L@g@L.transpose(0,2,1));mins.append(eig.min());maxs.append(eig.max())
                lo,hi=K[i];ra=sc[i]/hi+df[i] if hi>0 else np.inf
                rb=-sc[i]/lo-df[i] if lo<0 else np.inf
                rstar.append(min(ra,rb,sc[i]*support[i]+df[i]))
            signed=markfit(X0[-11:-1],last[-11:-1],q['measures'])
            p=unit(data[-1]['width']);xx,nn,*rest=physical(M,c[-1],p);width=(sc[-1]*xx+df[-1]*nn)[:,1];width=width[0]-width[1]
            corr.append(dict(delta=delta,min_radius=float(min(rstar)),sample_initial_diameter_upper=float(D0),
                             signed=signed,width=float(width),metric=[float(min(mins)),float(max(maxs))]))
        print('TWO MOMENT PHYSICAL CORRECTIONS',json.dumps(dict(scale_range=[float(sc.min()),float(sc.max())],offset_range=[float(const.min()),float(const.max())],trials=corr)),flush=True)
    raw=np.array(raw)
    print('ANALYTIC COMPLETE SMOOTH MATERIAL PRICES',json.dumps(dict(initial_half_terminal=raw[[0,len(pp)//2,-1]].tolist(),whole=raw.min(0).tolist()+raw.max(0).tolist(),
          min_angular_jac=float(min(jac)),hard_position_error=float(max(marks)),signed=markfit(Xlist[0][-11:-1],Xlist[-1][-11:-1],q['measures']))),flush=True)
    np.savez_compressed(out/'degree-six-complete-physical-and-material-data.npz',directions=np.array(pp),derivatives=np.array(jj),base=d,phases=phases,coeff=coeff,scale=sc,
                         offsets=(H[0]-sc*H)/(4*np.pi) if sc is not None else [],area_mean_excess=moments,raw_metric=raw,positive_jacobian=jac)
    (out/'two-moment-geometry-and-full-material-metric.json').write_text(json.dumps(corr,indent=2))


if __name__=='__main__':main()
