"""Reconstruct a whole moving torus on the released endpoint markers and fit one positive metric."""
from fractions import Fraction as F
from pathlib import Path
import itertools,json
import numpy as np
from flint import ctx
from scipy.sparse.csgraph import dijkstra
import r940_change_both_actual_torus_endpoint_shapes_at_their_parabolic_curves_and_price_the_entire_negative_curvature_mass as phys
import r940_release_the_two_physical_torus_markers_and_find_connected_macroscopic_corridors_across_the_true_endpoint_distance as move
import r940_measure_one_fixed_C2_parallel_torus_metric_at_all_movie_times_and_release_the_two_witness_tangent_frames as marks
import r940_fit_a_single_smooth_periodic_common_metric_to_the_registered_torus_with_positive_coefficients_and_full_matrix_cuts as fit
old=phys.previous;chart=old.chart;ph=old.ph;repair=old.repair
def wrap(x):return (x+.5)%1.-.5
def forward(m,t,p):
    return (p+chart.basis(p)[2]@ph.linear(m.co,t)-ph.linear(m.origins,t))%1
def wave(q,d):
    a=np.stack([np.cos(2*np.pi*q),np.sin(2*np.pi*q)],axis=1)
    w=a[1]-a[0];den=w@w
    if den<1e-8:return None
    out=[]
    for h in range(-1,2):
        for k in range(-1,2):
            v=wrap(d)+[h,k];b=((v[1]-v[0])/den)*w
            c=v.mean()-.5*(a[0]+a[1])@b
            out.append((abs(c)*.12+2*np.pi*np.linalg.norm(b),np.r_[c,b]))
    return sorted(out,key=lambda a:a[0])[:3]
def transport(z,t,Q,f,g):
    U=z@Q.T;D=np.broadcast_to(Q.T,(len(z),2,2)).copy().astype(float)
    for j,c in [(0,f),(1,g)]:
        k=1-j;a=2*np.pi*U[:,k];v=c[0]+c[1]*np.cos(a)+c[2]*np.sin(a)
        der=2*np.pi*(-c[1]*np.sin(a)+c[2]*np.cos(a));U[:,j]+=float(t)*v
        D[:,:,j]+=float(t)*der[:,None]*D[:,:,k]
    inv=np.linalg.inv(Q).T
    return (U@inv)%1,D@inv
def match(a,b):
    out=[]
    for ll in itertools.product(range(-1,2),repeat=4):
        Q=np.array(ll).reshape(2,2)
        if round(np.linalg.det(Q))!=1:continue
        x=a@Q.T;y=b@Q.T
        f=wave(x[:,1],y[:,0]-x[:,0]);g=wave(y[:,0],y[:,1]-x[:,1])
        if f is None or g is None:continue
        U,D=transport(a,1,Q,f[1],g[1])
        if abs(wrap(U-b)).max()>2e-9:continue
        z=chart.grid(23,13,(.31,.62));rr=[]
        for t in np.linspace(0,1,9):
            _,J=transport(z,t,Q,f[1],g[1]);rr.append(np.linalg.svd(J,compute_uv=False)[:,0].max())
        out.append((max(rr)+.02*(f[0]+g[0]),Q,f[1],g[1]))
    if not out:raise ArithmeticError('two-shear interpolation')
    return min(out,key=lambda a:a[0])
def select(m,obs,raw,proposal,steps):
    n,b=proposal['resolution'];positions=old.points(n,b,0,0)
    _,terminal_graph=move.graph(move.Moved(obs[1],raw,1,steps[1]),n,b)
    by_src={}
    result=[]
    test=chart.grid(13,7,(.331,.583))
    initial_chart,I,_=chart.invert(ph.linear(m.co,F(0)),test+ph.linear(m.origins,F(0)))
    aa=move.Moved(obs[0],raw,0,steps[0]).world(initial_chart)
    T=I@aa[:,1:3];base=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    end_object=move.Moved(obs[1],raw,1,steps[1])
    used=set()
    for score,r in proposal['selected']:
        ids=r['initial'];start=r['terminal_source'];q=np.asarray(r['corridor']);x0=positions[ids];v0=forward(m,F(0),x0)
        if start not in by_src:by_src[start]=dijkstra(terminal_graph,indices=start)
        ds=by_src[start][q]-r['target']
        for k in np.flatnonzero(ds[:-1]*ds[1:]<=0):
            frac=abs(ds[k])/(abs(ds[k])+abs(ds[k+1])+1e-16)
            end=np.vstack((positions[start],(positions[q[k]]+frac*wrap(positions[q[k+1]]-positions[q[k]]))%1))
            for ports in (end,end[::-1]):
                v1=forward(m,F(1),ports)
                for o in match(v0,v1):
                    sig=tuple(np.round(np.r_[o[1].ravel(),o[2],o[3]],10))
                    if sig in used:continue
                    used.add(sig)
                    test_end,J=transport(test,F(1),*o[1:])
                    pp,E,_=chart.invert(ph.linear(m.co,F(1)),test_end+ph.linear(m.origins,F(1)))
                    Y=end_object.world(pp);tangent=base@J@E@Y[:,1:3]
                    err=abs(np.log(np.linalg.eigvalsh(tangent@tangent.swapaxes(1,2))))
                    physical_score=.5*float(err.max())+.0001*o[0]
                    result.append((physical_score,score,r,x0,ports.copy(),v0,v1,o[1:]))
    if not result:raise ArithmeticError('no geodesic-corridor sample crosses initial price')
    return min(result,key=lambda a:(a[0],-a[1]))
class FixedMaterialGuide(marks.local.LocalChart):
    """The finite normal lattice and the time law are fixed for the whole movie."""
    def __init__(self,raw,pins):
        from types import SimpleNamespace
        self.raw=raw;self.pins=pins.copy()
        self.n=192;self.m=96
        layout=old.points(self.n,self.m,0,0);table=[]
        for p in np.array_split(layout,18):
            x=raw(p);cross=np.cross(x[:,1],x[:,2])
            table.append(raw.sign*cross/np.linalg.norm(cross,axis=1)[:,None])
        self.coefficients=np.vstack(table);self.field=SimpleNamespace(samples=self.coefficients)
        wp=raw(pins);C=np.cross(wp[:,1],wp[:,2])
        N=raw.sign*C/np.linalg.norm(C,axis=1)[:,None]
        self.diff=N-fit.design(pins,self.n,self.m)@self.coefficients
        separation=np.linalg.norm(2*np.sin(np.pi*(pins[1]-pins[0])))
        self.eta=min(.25,separation/4)
        if self.eta<1e-7:raise ArithmeticError('crossing true markers')
    def guide(self,p):
        W=self.raw(p);V=np.stack([f@self.coefficients for f in fit.spline_all(p,self.n,self.m)],axis=1)
        for pin,delta in zip(self.pins,self.diff):
            angle=2*np.pi*(p-pin)
            distance=np.sum(2-2*np.cos(angle),axis=1)
            h=np.maximum(0,1-distance/self.eta**2)
            dh=-4*np.pi*np.sin(angle)/self.eta**2
            d2h=-8*np.pi**2*np.cos(angle)/self.eta**2
            jet=np.empty((len(p),6))
            jet[:,0]=h**5;jet[:,1:3]=5*h[:,None]**4*dh
            jet[:,3:]=20*h[:,None]**3*dh[:,[0,0,1]]*dh[:,[0,1,1]]
            jet[:,3]+=5*h**4*d2h[:,0];jet[:,5]+=5*h**4*d2h[:,1]
            V+=jet[:,:,None]*delta
        return V,W,(np.ones(len(p),bool),np.zeros(len(p),bool))

def correct(w,sites,coef,t):
    f=float(t)*32;k=min(31,int(f));h=f-k;out=w.copy()
    for j,a in ((k,1-h),(k+1,h)):
        if a and np.any(coef[j]):out+=a*(repair.columns(w,sites[j])@coef[j])
    return out
def main():
    ctx.prec=128;m=old.ray.FastMovie();m.s.m.outward=m.s.gauge
    raw=np.load(next(Path('fresh-curvature').rglob('released-endpoint-parabolic-shape-controls.npz')))
    proposal=json.loads(next(Path('released-marks').rglob('released-two-mark-geodesic-corridors.json')).read_text())
    if not proposal['selected']:raise ArithmeticError('finite marker search found no bracket')
    a=np.load(next(Path('new-repair').rglob('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz')))
    m.anchor=a['world_centers'];m.direction=a['world_directions'];co=a['coef'];coef=a['repair_proposal']
    sites=list(zip(a['focal_centers'],a['focal_normals'],a['focal_tangents']))
    obs=[old.Endpoint(m,np.zeros_like(co),None,F(0)),old.Endpoint(m,co,(sites[-1],coef[-1]),F(1))]
    steps=proposal['shape_step'];stress,score,pair,P0,P1,v0,v1,pars=select(m,obs,raw,proposal,steps)
    Q,f,g=pars
    tgrid=chart.grid(31,17,(.37,.67));held=chart.grid(37,19,(.43,.229));z=np.vstack((v0,tgrid,held))
    outputs={'material':z,'P0':P0,'P1':P1,'source_harmonic':v0,'terminal_harmonic':v1,'unimodular_chart':Q,'shear_first':f,'shear_second':g,'physical_steps':steps}
    filename='whole-continuous-shear-and-genuine-shape-six-jets-on-released-torus-markers.npz'
    G=[];X=[];geom=[];mtlist=[];coar=[];timegrid=[F(j,24) for j in range(25)]
    states=[tuple(raw[q+str(i)] for q in ('centers','normals','tangents')) for i in (0,1)]
    for j,t in enumerate(timegrid):
        pz,J=transport(z,t,Q,f,g)
        p,I,_=chart.invert(ph.linear(m.co,t),pz+ph.linear(m.origins,t))
        loc=FixedMaterialGuide(m.phase(t),p[:2])
        W,guide_qa=loc.evaluate(p)
        post=ph.state(m,t,(W,I,p),co)['W']
        ref=chart.grid(99,57,(.339,.163));wr=m.geo(t,ref)
        wr=ph.state(m,t,(wr,np.broadcast_to(np.eye(2),(len(wr),2,2)),ref),co)['W']
        scale=np.sqrt(m.s.area/ph.areas(correct(wr,sites,coef,t)).mean())
        base=scale*correct(post,sites,coef,t);Y=base.copy()
        for i,v in enumerate([1-float(t),float(t)]):
            if v:Y+=v*steps[i]*(phys.values(base,states[i],float(raw['width']))@raw['coeff'+str(i)])
        T=J@I@Y[:,1:3];gram=T@T.swapaxes(1,2)
        _,N,_,_,K,_=phys.geometry(Y)
        rr=ph.par.signed_radii(Y[:,0],m.s.gauge*N,p,np.sort(m.s.gauge*K,axis=1))
        geom.append(dict(t=float(t),guide_min_speed=guide_qa["min_speed"],guide_level_error=guide_qa["level_residual"],guide_pin_correction=float(np.linalg.norm(loc.diff,axis=1).max()),det_shear=[float(np.linalg.det(J).min()),float(np.linalg.det(J).max())],curvature=float(abs(K).max()),balls=float(min(rr)),diameter=phys.diameter(Y[:,0]),marked_chord=float(np.linalg.norm(Y[0,0]-Y[1,0]))))
        G.append(gram);X.append(Y);coar.append(p);mtlist.append(J@I)
        if j%4==0 or j==len(timegrid)-1:
            np.savez_compressed(filename,**outputs,phase=np.array([float(v) for v in timegrid[:j+1]]),G=G,world_six=X,raw_labels=coar,material_first=mtlist)
            print('TRUE C2 FAMILY',j,geom[-1],flush=True)
    G=np.array(G);X=np.array(X);nt=len(tgrid)
    control=np.arange(0,25,3)
    H=marks.center(G[control,2:2+nt]);frame,offset=fit.frame_coefficients(tgrid,np.linalg.inv(np.linalg.cholesky(H)))
    V=fit.explicit_whitener(z,frame,offset)
    measure=V[None]@G@V.swapaxes(1,2)[None]
    result=dict(shape_steps=steps,endpoint_relative_tensor_selection_score=stress,actual_initial_raw=P0.tolist(),actual_terminal_raw=P1.tolist(),coarse_intrinsic_price=pair['target'],
                macro=abs(geom[-1]['marked_chord']-geom[0]['marked_chord'])/2,
                common_target_fit_controls=fit.price(measure[control,2:2+nt]),independent_all=fit.price(measure[:,2+nt:]),geometry=geom)
    np.savez_compressed(filename,**outputs,phase=np.arange(25)/24,G=G,world_six=X,raw_labels=coar,material_first=mtlist,common_positive_log_cholesky=frame,common_origin=offset)
    Path('released-torus-markers-actual-whole-movie-and-one-smooth-common-target.json').write_text(json.dumps(result,indent=2))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
