"""Compose stored physical time segments as one cap position and audit the positive chart on that same image."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.interpolate import BSpline
from r940_evaluate_all_six_physical_jets_of_the_attained_fifth_cap_movie_at_paired_material_sites_and_on_its_saved_depth_continuation import ScatteredWorld,basis,raw,normalized,unique,report
from r940_fit_positive_time_dependent_complete_material_disks_to_the_true_scattered_cap_worlds_with_one_fixed_initial_metric import HardChart,inverse_frame,verify_parent,TAU,pole
from r940_correct_the_actual_extended_cap_in_both_finite_tangent_gram_cones_with_local_focal_loads_and_its_whole_area_response import spatial,price,metrics

class Connected:
    def __init__(self,root,aux):
        self.S=ScatteredWorld(root);self.aux=aux
        z=np.load(unique(aux,'selected-local-frames-full-cap-movie.npz'))
        self.knots=z['times'];self.centers=z['centers']
        self.L=BSpline(self.knots,np.concatenate((np.zeros_like(z['coeff'][:1]),z['coeff'])),3)
        if not np.array_equal(self.knots,self.S.parent.timebasis.t):raise ValueError('old time basis differs')
        f=np.load(unique(aux,'selected-physical-correction-of-the-attained-forward-movie.npz'))
        if float(f['start'])!=self.S.T or float(f['end'])!=self.S.extended:raise ValueError('different updated interval')
        self.future=f['coeff'];self.axis=self.S.parent.pole
        self.ch=HardChart(self.S.window[0])
        v=np.load(unique(aux,'selected-positive-whole-time-material-disk.npz'))
        if not np.array_equal(v['grid'],self.ch.shape):raise ValueError('changed saved chart')
        self.tc=v['times'];self.cc=v['coeff']
    def coeff(self,t):
        j=min(np.searchsorted(self.tc,t,side='right')-1,len(self.tc)-2)
        b=(t-self.tc[j])/(self.tc[j+1]-self.tc[j])
        return (1-b)*self.cc[j]+b*self.cc[j+1]
    def weights(self,t,lam,reach):
        S=self.S;q=max(0.,(t-S.T)/(S.extended-S.T))
        x=min(1.,q/reach);f=lam*(1-x)**2*(1+2*x)
        return f*self.L(min(1.,t/S.T)),q*self.future[0]+4*q*(1-q)*self.future[1]
    def frame(self,t,lam,h,ep):
        old,forward=self.weights(t,lam,h)
        return pole(self.S,t)+self.axis@old+ep@forward
    def sample(self,y,u):
        return ConnectedSamples(self,y,u)

class ConnectedSamples:
    def __init__(self,Z,y,u):
        self.Z=Z;self.Q=Z.S.patch(y,u)
        P=self.Q.sites
        ph=basis(P,Z.S.world.d,slice(None),6,Z.centers)
        w=raw(P.w,ph);x=np.clip((y-Z.S.window[0])/.07,0,1)
        h=x**3*(10+x*(-15+6*x));hp=30*x*x*(1-x)**2/.07;hpp=60*x*(1-x)*(1-2*x)/.07**2
        add=h[:,None,None]*w
        add[:,1]+=hp[:,None]*w[:,0];add[:,3]+=2*hp[:,None]*w[:,1]+hpp[:,None]*w[:,0];add[:,4]+=hp[:,None]*w[:,2]
        self.pre=normalized(P.w,add)
        self.post,self.ep=spatial(P,Z.S,5)
    def at(self,t,lam,h,base=None):
        a,b=self.Z.weights(t,lam,h)
        return (self.Q.at(t) if base is None else base)+self.pre@a+self.post@b

def shape_price(Z,t,x,left,ep,lam,h,balls,y,u):
    p,e,f=price(np.stack((left,x)),Z.S.world.D/10,balls)
    P=inverse_frame(pole(Z.S,0))@Z.frame(t,lam,h,ep)
    pe=float(abs(np.linalg.eigvalsh(P@P.T)-1).max());i=int(e.argmax());j=int(f[1].argmax())
    p.update(s=float(t),where=[float(y[i]),float(u[i])],curvature_where=[float(y[j]),float(u[j])])
    if pe>p['peak']:p.update(peak=pe,where=[1.,0.])
    return p

def chart_values(Z,t,weights,C,y,u):
    lam,h=weights;ans=[]
    for j in range(0,len(y),112):
        yy=y[j:j+112];uu=u[j:j+112]
        old=Z.S.patch(yy,uu)
        init=old.disk(old.left)[1];L=inverse_frame(init)
        z,b,g=Z.ch.fields(yy,uu);v=b@C
        Y=yy-2*np.einsum('ij,ij->i',z,v)-np.einsum('ij,ij->i',v,v)
        U=uu+np.arctan2(z[:,0]*v[:,1]-z[:,1]*v[:,0],np.einsum('ij,ij->i',z,z+v))
        if Y.min()<-4e-14 or Y.max()>=1:raise ArithmeticError('material map lost regular chart')
        site=Z.sample(np.maximum(Y,0.),U)
        x=site.at(t,lam,h)
        T=site.Q.disk(x)[1];E=L@(np.eye(2)+g@C)@T
        ans.extend(np.max(abs(np.linalg.eigvalsh(E@E.swapaxes(1,2))-1),axis=1))
    P=inverse_frame(pole(Z.S,0))@(np.eye(2)+Z.ch.d0@C)@Z.frame(t,lam,h,site.ep)
    ans.append(float(abs(np.linalg.eigvalsh(P@P.T)-1).max()))
    return np.array(ans)

def linesearch(Z,seed,kind,params):
    t,y,u=seed
    if y>=1:return None
    lam,h=params
    def value(points):
        ts,ys,us=points.T
        values=np.zeros(len(ts))
        for tt in np.unique(ts):
            ix=np.flatnonzero(ts==tt);site=Z.sample(ys[ix],us[ix])
            x=site.at(tt,lam,h)
            _,e,f=price(np.stack((site.Q.left,x)),Z.S.world.D/10,False)
            values[ix]=f[1] if kind else e
        return values
    best=0.
    for it in range(8):
        scale=.55**it
        # Preserve exact radial knots as an independent angular slice, and include all temporal joins.
        hy=.010*scale;hu=.075*scale;ht=(.003 if t<Z.S.T else .0005)*scale
        sy=np.unique(np.clip([y-hy,y,y+hy,np.floor(512*y)/512,np.ceil(512*y)/512],0,1-1e-8))
        st=np.unique(np.clip([t-ht,t,t+ht],0,Z.S.extended))
        st=np.unique(np.r_[st,[v for v in (.15,Z.S.T,Z.S.extended) if abs(v-t)<=ht]])
        tt,yy,uu=np.meshgrid(st,sy,u+hu*np.arange(-1,2),indexing='ij')
        points=np.column_stack((tt.ravel(),yy.ravel(),uu.ravel()%TAU))
        scores=value(points);i=int(scores.argmax())
        if scores[i]+1e-12<best:raise ArithmeticError('lost previous true extremum')
        best=float(scores[i]);t,y,u=points[i]
    return [best,float(t),float(y),float(u)]

def main(root,aux,out):
    out.mkdir(exist_ok=True)
    Z=Connected(root,aux);S=Z.S;cali=verify_parent(S)
    ext=report(root,'actual-depth-dependent-forward-full-cap-world.json')
    nar=report(root,'actual-third-waist-jet-collar-on-the-same-initial-metric.json')
    fr=report(aux,'actual-local-frames-full-cap-movie.json')
    times=np.unique(np.r_[np.linspace(0,.15,20),[.07942139227894736,.08722,.15],
        np.linspace(.15,S.T,8),np.linspace(S.T,S.extended,19),S.T*np.asarray(nar['phases'])[::5],
        S.T*np.array([x[1] for x in fr['new_time_peaks']])])
    ys=np.unique(np.r_[0.,(np.arange(75)+.41)/75,np.arange(0,512,5)/512,(np.arange(40)+.5)/400,
        [v['where'][0] for v in ext['retained']],[v['focal_where'][0] for v in ext['retained']],1-5e-7])
    us=np.unique(np.r_[TAU*(np.arange(101)+.331)/101,[v['where'][1] for v in ext['retained']],
        [v['focal_where'][1] for v in ext['retained']]])
    yy,uu=np.meshgrid(ys,us,indexing='ij');y=yy.ravel();u=uu.ravel()
    options=[(0.,1.)]+[(lam,h) for lam in (.5,1.) for h in (.20,.55,1.)]
    rows=[[] for z in options];ep=None
    # Only the two new displacements are evaluated for each option. The saved geometric parent
    # and the literal waist frame are evaluated once per time/site, equally for all seven.
    sites=[Z.sample(y[i:i+140],u[i:i+140]) for i in range(0,len(y),140)]
    left=np.concatenate([site.Q.left for site in sites]);ep=sites[0].ep
    for s in times:
        xs=[[] for z in options]
        for site in sites:
            base=site.Q.at(s)
            cache={}
            for j,(lam,h) in enumerate(options):
                key=(lam,0 if s<=S.T else h)
                if key not in cache:cache[key]=site.at(s,lam,h,base)
                xs[j].extend(cache[key])
        tmp={}
        for j,(lam,h) in enumerate(options):
            key=(lam,0 if s<=S.T else h)
            if key not in tmp:tmp[key]=shape_price(Z,s,np.array(xs[j]),left,ep,lam,h,True,y,u)
            rows[j].append(tmp[key])
    table=[]
    for j,rs in enumerate(rows):
        p,tip,g=metrics(rs);ex=max(0.,g[0]-1,g[2]-1.000003,.999997-g[3],-g[1])
        pre=max(v['peak'] for v in rs if v['s']<=S.T)
        table.append((ex,p,pre,j,tip,g))
    choices=sorted(table)
    audited=[];selected=None
    for exc,p,pre,j,tip,g in choices:
        if selected is not None and (exc>selected[0]+1e-15 or (selected[0]==0 and exc==0 and p>selected[1])):break
        rs=rows[j];distinct=[]
        for kind,key in [(1,'curvature_where'),(0,'where')]:
            rr=sorted(rs,key=lambda v:-(max(v['focal']) if kind else v['peak']))
            for v in rr:
                t=v['s'];y0,u0=v[key]
                if y0<1 and all(k!=kind or abs(t-t0)>.001 or abs(y0-yy0)>.01 or abs(np.angle(np.exp(1j*(u0-u00))))>.05 for k,(t0,yy0,u00) in distinct):
                    distinct.append((kind,(t,y0,u0)))
                if sum(k==kind for k,_ in distinct)>=4:break
        peaks={k:[] for k in (0,1)}
        for k,q in distinct:peaks[k].append(linesearch(Z,q,k,options[j]))
        top=max([p]+[v[0] for v in peaks[0]]);focal=max([g[0]]+[v[0] for v in peaks[1]])
        excess=max(exc,focal-1)
        rank=(excess,top,pre,j)
        audited.append((j,rank,peaks))
        print('TRUE INTERIOR AND KNOT EXTREMA',audited[-1],flush=True)
        if selected is None or rank<selected:selected=rank

    j=selected[-1];params=options[j]
    np.savez_compressed(out/'actual-continuous-coupling-of-the-two-attained-spatial-segments.npz',
        strength=params[0],fade=params[1],start=S.T,end=S.extended,physical_gate=(selected[0]==0))
    (out/'actual-spatial-time-exchange.json').write_text(json.dumps(dict(options=options,table=table,audited=audited,selected=selected,shape=yy.shape,times=times.tolist())))
    # Geometry is an image property. Re-evaluate the full metric after the positive chart;
    # material warp of a different sibling has no transferred spectral bound.
    ct=np.unique(np.r_[Z.tc,(Z.tc[:-1]+Z.tc[1:])/2,np.linspace(0,S.extended,17),
        [q[1] for a,r,pk in audited if a==j for q in pk[0]]])
    y2,u2=np.meshgrid((np.arange(27)+.593)/27,TAU*(np.arange(37)+.4151)/37,indexing='ij')
    hot=np.array([x for a,r,pk in audited if a==j for x in pk[0]+pk[1]])
    pts=np.r_[np.column_stack((y2.ravel(),u2.ravel())),hot[:,2:],[v['where'] for v in rows[j] if v['where'][0]<1]]
    comp=[]
    for f in (0.,.5,1.):
        scores=[]
        for t in ct:
            e=chart_values(Z,t,params,f*Z.coeff(t),pts[:,0],pts[:,1]);i=int(e.argmax())
            scores.append([float(e[i]),float(t),[1.,0.] if i==len(pts) else pts[i].tolist()])
        comp.append([f,max(scores,key=lambda x:x[0]),scores[-1]])
        print('REPRICE COMPLETE MATERIAL CHART',comp[-1],flush=True)
    chosen=min(comp,key=lambda x:x[1][0])
    np.savez_compressed(out/'selected-spatial-and-material-coupling.npz',strength=params[0],fade=params[1],
        chart_fraction=chosen[0],physical_gate=(selected[0]==0),end=S.extended)
    (out/'full-spatial-and-material-coupling.json').write_text(json.dumps(dict(parent_calibration=cali,physical=selected,registered=chosen,table=comp,marked_times=ct.tolist())))
    print('ACTUAL CONNECTED WHOLE INTERVAL',json.dumps(dict(physical=selected,registered=chosen,pre=table[j],first_material=comp[0])),flush=True)

if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
