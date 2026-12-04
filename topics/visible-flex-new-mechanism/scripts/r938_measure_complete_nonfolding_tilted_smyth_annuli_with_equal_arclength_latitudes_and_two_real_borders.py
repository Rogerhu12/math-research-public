"""Measure the single tilted graph in true six-trace coordinates and read the same frozen metric twice."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_simpson
from scipy.spatial import cKDTree
from r938_construct_the_four_quadrant_smoothed_space_helix_and_its_true_flat_material_strip import Helix,dot,mag
from r938_connect_the_actual_translated_smyth_rim_to_a_nonplanar_flat_helical_waist_and_measure_the_full_world import hard_cloud,diameter,maxcross,pen,clean,mass_shell
from r938_join_the_true_smyth_and_helical_mouths_by_a_tilted_regular_graph_at_every_physical_longitude import Graph,ProjectionGate,PER,sc

def actual(shape,t,phi,L,charge=False):
    (x,xt),(xp,xtp),(xpp,_)=shape.transport(t,phi,L)
    pc=np.broadcast_to(phi[None,:],x.shape)
    X,T,U,tt,tu,uu=shape.xyz(x,pc)
    xp0=xp[...,None];edge=U+T*xp0;vel=T*xt[...,None]
    mixed=(tu+tt*xp0)*xt[...,None]+T*xtp[...,None]
    speed=mag(edge)
    speed_t=dot(edge,mixed)/speed
    zz=cumulative_simpson(speed,x=phi,axis=1,initial=0)
    dzz=cumulative_simpson(speed_t,x=phi,axis=1,initial=0)
    P=zz[:,-1]/PER;Pt=dzz[:,-1]/PER;mat=zz/P[:,None]
    phit=(Pt[:,None]*mat-dzz)/speed
    true_t=vel+edge*phit[...,None]
    E=dot(true_t,true_t);F=dot(true_t,edge)/speed
    cc=np.cross(T,U);area=mag(cc);N=cc/area[...,None]
    e=dot(T,T);f=dot(T,U);g=dot(U,U);det=area**2
    h,m,n=[-dot(N,w) for w in (tt,tu,uu)]
    tr=(h*g+n*e-2*m*f)/det;K=(h*n-m*m)/det
    kappa=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*K)))/2
    floor=np.zeros(len(P));ceil=np.ones(len(P))
    def box(z):
        z=z[:,None];lo=np.max((E+F**2/z)/(1+z),axis=1)
        hi=np.min((E-F**2/z)/np.maximum(1-z,1e-15),axis=1)
        return lo,hi
    for _ in range(34):
        mid=(floor+ceil)/2;a,b=box(mid);ok=a<=b
        ceil=np.where(ok,mid,ceil);floor=np.where(ok,floor,mid)
    a,b=box(ceil);good=(a<=b)&(ceil<1-1e-8)
    lapse=np.sqrt(np.where(good,np.maximum((a+b)/2,1e-14),np.maximum(E.mean(axis=1),1e-14)))
    gram=(abs(E/lapse[:,None]**2-1)+np.sqrt((E/lapse[:,None]**2-1)**2+4*(F/lapse[:,None])**2))/2
    ij=np.unravel_index(np.argmax(kappa),kappa.shape);ijg=np.unravel_index(np.argmax(gram),gram.shape)
    R=np.linalg.norm(X[...,:2],axis=-1)
    report=dict(gram=float(gram.max()),mean_gram=float(gram.mean()),max_curvature=float(kappa[ij]),
         curvature_at=[float(t[ij[0]]),float(phi[ij[1]])],gram_at=[float(t[ijg[0]]),float(phi[ijg[1]])],
         min_log_graph_radius=float(R.min()),min_world_area=float(area.min()),min_t_density=float(xt.min()),
         min_registered_area=float(np.min(xt*area)),P_range=[float(P.min()),float(P.max())],
         lapse_range=[float(lapse.min()),float(lapse.max())],near_isotropic_rings=int(good.sum()),
         max_position_norm=float(mag(X).max()),end_P=P[[0,-1]].tolist(),end_lapse=lapse[[0,-1]].tolist())
    full=dict(X=X,N=N,mat=mat,phi=phi,P=P,lapse=lapse,E=E,F=F,kappa=kappa,gram=gram,t=t,graph_x=x)
    return report,full

def frozen(data,splines):
    t=data['t'];p,lam=[np.exp(z(t))[:,None] for z in splines]
    gg=data['P'][:,None]/p
    A=data['E']/lam**2-1;B=data['F']*gg/lam;C=gg*gg-1
    return float(((abs(A+C)+np.sqrt((A-C)**2+4*B**2))/2).max())

def compare_hard(data,hard,r):
    x,n=mass_shell(data['X'][:,:-1].reshape(-1,3),data['N'][:,:-1].reshape(-1,3))
    clip=max(1,len(x)//2900);p=x[::clip];m=n[::clip];xh,nh=hard
    return dict(self_signed=pen(x,n,p,r),hard_to_free=pen(xh,nh,p,r),free_to_hard=pen(x,n,xh,r),
             D_lower=max(diameter(p),maxcross(p,xh)),center_required_D_lower=max(diameter(p-r*m),maxcross(p-r*m,xh-r*nh))+2*r)

def short_quarter(data,r):
    u=data['mat'];X=data['X'];keep=np.arange(0,len(u),max(1,len(u)//23))
    v=PER*np.arange(64)/64
    p=np.asarray([np.column_stack([np.interp(v,u[i],X[i,:,a]) for a in range(3)]) for i in keep])
    q=np.roll(p,-16,axis=1);p=p.reshape(-1,3);q=q.reshape(-1,3);a=mass_shell(p,p)[0];b=mass_shell(q,q)[0]
    from scipy.spatial.distance import cdist
    peak=0.
    for i in range(0,len(a),72):
        d=cdist(a[i:i+72],a);z=cdist(b[i:i+72],b);mask=d<2*r
        peak=max(peak,float(np.max(z[mask]-1.000002*2*r*np.arcsin(np.minimum(1,d[mask]/(2*r))))))
    return peak

def layout(n,sh):
    u=PER*np.arange(n+1)/n
    if sh:
        # Nonuniform extra points test the narrow helix transitions while the
        # common full angular endpoints remain exactly 0 and 2pi.
        q=np.r_[-.028,-.012,-.0087,-.005,-.0021,.0015,.0043,.0079,.0126,.0231]*sh
        u=np.unique(np.r_[u,np.mod((PER*np.arange(4)/4)[:,None]+q[None,:],PER).ravel()])
    return u

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());out=Path(sys.argv[2]);start=time.perf_counter_ns()
    raw=Path('restored-fine.npz').read_bytes();assert len(raw)==cfg['fine_bytes'] and hashlib.sha256(raw).hexdigest()==cfg['fine_sha256']
    z=np.load('restored-fine.npz');u=z['u'];source=x0=z['X'];H=cfg['H'];r=cfg['r'];L=cfg['L']
    X0=x0.copy();X0[:,2]+=H-1.06;T,E,N=[z['F'][:,:,j] for j in range(3)];P=float(z['P']);v=float(z['v'])
    left=(X0,T,P*E,-sc(z['n'],N),v*E-P*sc(z['m'],N),-P*v*T-P**2*sc(z['ell'],N))
    waist=Helix(cfg['A'],cfg['c'],cfg['seam_fraction']);wm=waist.mark()
    wu=PER*np.arange(cfg['waist_angles'])/cfg['waist_angles'];W=waist.at(wu,waist.sleeve)
    right=(W[0],-W[1],W[2],W[3],-W[4],W[5])
    xx,nn=hard_cloud(z,H-1.06);wc=[]
    for ss in (-waist.sleeve,0.,waist.sleeve):
        ww=waist.at(wu[::11],ss);nz=np.cross(ww[2],ww[1]);wc.append((ww[0],nz/mag(nz)[:,None]))
    hard=(np.concatenate([xx]+[x for x,n in wc]),np.concatenate([nn]+[n for x,n in wc]))
    rows=[];selected=[];rank=[];receipt=dict(waist=wm,H=H,r=r,L=L,worlds=rows,selected=selected,previous_full_fits=0)
    def save():
        receipt['elapsed_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp';p.write_text(json.dumps(receipt,default=clean,indent=2)+'\n');p.replace(out/'summary.json')
    save()
    for j,(ew,shape) in enumerate(cfg['profiles']):
        row=dict(index=j,profile=shape,edge_width=ew);rows.append(row)
        try:
            obj=Graph(left,right,cfg['clock_angles'],shape,ew,cfg['longitude_smoothing']);row['hard']=obj.diagnostics
            obj.choose_width(L)
            # Each complete candidate has a fixed regular physical graph
            # irrespective of material reparameterization.
            tt=np.linspace(0,1,cfg['screen'][0]);ph=layout(cfg['screen'][1],0)
            reader,full=actual(obj,tt,ph,L);row['initial']=reader
            row['both_balls']=compare_hard(full,hard,r);row['quarter_excess']=short_quarter(full,r)
            score=max(reader['gram'],r*reader['max_curvature']-1,4*row['quarter_excess'],
                     12*max(*row['both_balls']['self_signed'],*row['both_balls']['free_to_hard'],*row['both_balls']['hard_to_free']))
            rank.append((score,j,obj));row['score']=score
        except ProjectionGate as e:
            row['unavailable']=str(e);receipt['common_hard_gate']=str(e);save();print('TILTED_HELIX_HARD_GATE',str(e),flush=True);break
        except (ValueError,ArithmeticError) as e:
            row['unavailable']=str(e)
        save();print('TILTED_HELIX_CANDIDATE',json.dumps(row,default=clean),flush=True)
    rank.sort(key=lambda a:a[0])
    for _,j,obj in rank[:cfg['num_selected']]:
        test_u=wu[1::15];W=waist.at(test_u,waist.sleeve)
        rr=(W[0],-W[1],W[2],W[3],-W[4],W[5])
        row=dict(index=j,rim_six=[obj.end_error(left,0),obj.end_error(rr,1)],held=[])
        selected.append(row);save()
        t=np.linspace(0,1,cfg['freeze'][0]);phi=layout(cfg['freeze'][1],1.)
        src,dat=actual(obj,t,phi,L);row['clock_fit']=src
        spline=[CubicSpline(t,np.log(dat[k])) for k in ('P','lapse')]
        np.savez_compressed(out/('frozen-clock-'+str(j)+'.npz'),t=t,P=dat['P'],lapse=dat['lapse'],H=H,r=r,L=L,
            A=cfg['A'],c=cfg['c'],profile=np.array(cfg['profiles'][j][1]),edge_width=cfg['profiles'][j][0])
        save()
        for nr,nu,sg in cfg['held']:
            t=np.unique(np.r_[0.,(np.arange(nr)+sg)/nr,1.,np.linspace(0,.035,8),np.linspace(.965,1.,8)])
            rp,dt=actual(obj,t,layout(nu,1+sg),L);rp['frozen_gram']=frozen(dt,spline)
            rp['hard_and_free']=compare_hard(dt,hard,r);rp['quarter_excess']=short_quarter(dt,r)
            row['held'].append(rp);save()
            np.savez_compressed(out/('position-'+str(j)+'-'+str(nr)+'.npz'),**dt)
        print('TILTED_HELIX_SELECTED',json.dumps(row,default=clean),flush=True)
    receipt['status']='complete';save()
    print('TILTED_HELIX_TOTAL',json.dumps(dict(candidates=len(rows),completed=len(rank),selected=len(selected),elapsed_ns=receipt['elapsed_ns'])),flush=True)
if __name__=='__main__':main()
