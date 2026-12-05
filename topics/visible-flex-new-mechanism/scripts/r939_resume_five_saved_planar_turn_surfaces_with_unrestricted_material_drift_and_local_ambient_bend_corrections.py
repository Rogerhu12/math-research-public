"""Extend five saved physical meridian fields with the mean angular drift, full material parities and live bend corrections."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.interpolate import NdBSpline
from numpy.polynomial import Polynomial
import r939_fit_five_complete_curvature_controlled_meridian_worlds_and_their_material_labels_to_one_metric as paid
import r939_release_both_parities_and_the_true_mean_rotation_of_two_material_coordinates_while_changing_selected_physical_bends as release

curve=paid.curve
family=paid.family
G=paid.G
moving=paid.moving
parent=paid.parent
narrow=paid.narrow
PER=paid.PER


class Radius:
    """Broad interior radius reduction. Its complete two-jet vanishes at either end."""
    def __init__(self,raw,amount):
        self.raw=raw;self.amount=amount
        self.w=Polynomial([0.,0.,0.,64.,-192.,192.,-64.])
        self.ws=[self.w,self.w.deriv(),self.w.deriv(2)]

    def __call__(self,pts,nu):
        n,k=nu;t=pts[:,0];s=1-self.amount*self.ws[0](t)
        v=s*self.raw(pts,nu=(n,k))
        if n:v-=n*self.amount*self.ws[1](t)*self.raw(pts,nu=(n-1,k))
        if n==2:v-=self.amount*self.ws[2](t)*self.raw(pts,nu=(0,k))
        return v


def recover(rim,original,S,h,H,alpha,tau,saved,settings):
    f=curve.TurnGraph.__new__(curve.TurnGraph);f.original=original;f.L=original.L
    f.lower=original.lower;f.upper=original.upper;f.bound=settings['containing_radius']
    f.width=settings['width_at_start']+tau*settings['width_slope']
    u=PER*np.arange(settings['turn_rim_labels'])/settings['turn_rim_labels'];A=rim.at(u)
    left=np.stack((A[0,0],A[1,0],A[0,1],A[2,0],A[1,1],A[0,2]))
    f.edges=[G.Edge(u,left),G.Edge(u,G.cap_six(S,h,H,alpha,u))]
    f.chart=G.Cylinder(*f.edges,f.L,[.2,.2],settings['turn_phase_widths'],settings['turn_density_widths'])
    f.strip=settings['turn_exact_collar']
    f.controls=saved['controls'];f.surface=NdBSpline((saved['radial_knots'],saved['angular_knots']),
                                                        saved['radial_spline'],(5,5))
    return f


def horizontal(W,N,B):
    T=W[1:3].transpose(1,0,2);I=T@T.transpose(0,2,1);det=np.linalg.det(I)
    form=-np.einsum('ai,rai->ar',N,W[3:])
    II=np.stack((form[:,[0,1]],form[:,[1,2]]),axis=1)
    speed=np.sqrt(np.maximum(1.-N[:,2]**2,1.e-22))
    z=T[:,:,2];E=np.column_stack((-z[:,1],z[:,0]))/(np.sqrt(det)*speed)[:,None]
    V=np.linalg.solve(I,z[...,None])[...,0]/speed[:,None]
    def bil(a,b):return np.einsum('ai,aij,aj->a',a,II,b)
    k,m,n=bil(E,E),bil(E,V),bil(V,V)
    eig=np.linalg.eigvalsh(II*0+np.stack((np.stack((k,m),axis=1),np.stack((m,n),axis=1)),axis=1))
    site=int(np.argmax(abs(eig).max(axis=1)));az=np.hypot(k,m)
    W0=W[0,:,:2];support=np.sum(W0*N[:,:2],axis=1)/speed**2
    return dict(peak_components=[float(v[site]) for v in (k,m,n)],meridian_entry=float(abs(n).max()),
                angular_column_norm=float(az.max()),azimuth_condition_failed=int((az>B).sum()),
                feasible_azimuth_count=int((az<=B).sum()),min_horizontal_tube_radius=float(support.min()))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    fit=cfg['joint_step'];opt=cfg['operator'];clock=parent.inlet.Clock(opt)
    b,h0,q,H=opt['cap'];S=b/h0;alpha=h0*q
    oldturn=json.loads((src/'first-turn-summary.json').read_text())
    init=json.loads((src/'registered-initial-worlds.json').read_text());L=float(init['length'])
    base={**opt,'cap':[S*fit['starting_h'],fit['starting_h'],alpha/fit['starting_h'],H],'bridge_length':L}
    ref=narrow.JointClock(clock,base,fit);F=[];C=[];source=[];clouds=[];start=time.perf_counter_ns()
    book=dict(length=L,chosen=[],stages=[],reads=[],broad_first_phase=[],parent=cfg['turn_parent_defs'])
    def emit(key,val):print('RELEASED_TURN_WORLD',key,json.dumps(parent.inlet.plain(val),allow_nan=False),flush=True)
    def save():
        book['inner_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(parent.inlet.plain(book),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def file(name,**data):
        p=out/name;np.savez_compressed(p,**data);return parent.inlet.file_info(p)
    train=moving.grid(*fit['work_grid'],0,fit['extra_stations']);guard=moving.grid(*fit['guard_grid'],1,fit['extra_stations'])
    bend=moving.grid(*fit['shape_grid'],1,fit['extra_stations'])
    xsite,usite=moving.grid(*fit['release_peak_grid'],2,fit['held_extra'])
    for i,rec in enumerate(cfg['hard_inputs']):
        with np.load(src/rec['name']) as z:
            tau=float(z['beta'])/.33;h=fit['starting_h']+tau*(fit['terminal_h']-fit['starting_h'])
            shoulder=narrow.analytic.Shoulder(z['u'],z['s'],z['source'],z['means'])
            rim=shoulder.traces(opt['end']);cloud=(z['hardX'].copy(),z['hardN'].copy())
        options={**base,'cap':[S*h,h,alpha/h,H]}
        params={**fit,'physical_lower_distance':init['phases'][i]['lower_distance']}
        original=family.bearing.RegisteredSections(rim,L,S,h,H,alpha,params)
        with np.load(src/cfg['turn_parent_defs'][i]['name']) as saved:
            old=saved['material_seed'].copy()
            leg=recover(rim,original,S,h,H,alpha,tau,saved,params)
        raw=leg.surface;prev=family.bearing.LayeredSurface(leg,clock,options,tau,params);prev.ref=ref
        hd=moving.hard_sample(prev,cloud,options,PER*np.arange(163)/163,alpha)
        si=np.arange(0,len(hd[0]),max(1,len(hd[0])//fit['work_hard_points']))
        wh=(hd[0][si],hd[1][si])
        if wh[0].ndim!=2 or wh[0].shape!=wh[1].shape:raise ArithmeticError('Each phase needs its own Cartesian hard cloud')
        amount=0.
        if i==0:
            r0=oldturn['chosen'][0]
            best=(r0['k']+12*max(r0['balls']),0.)
            for a in fit['initial_inner_reductions']:
                leg.surface=Radius(raw,a)
                field=family.forms(prev,old,xsite,usite,False)
                geo,(_,k,n)=parent.entire(field['W'],xsite,usite,clock,options,cloud)
                score=geo['k']+12*max(geo['ordered_ball_depth'])
                row=dict(amount=a,score=score,geometry=geo,components=horizontal(field['W'],n,1/fit['tube_radius']))
                book['broad_first_phase'].append(row);emit('broad',row);save()
                if score<best[0]:best=(score,a)
            amount=best[1]
        leg.surface=Radius(raw,amount) if amount else raw
        sites=release.sites_from_previous(prev,old,wh,xsite,usite,params)
        f=release.Released(prev,old,sites,params);c=np.zeros(f.size)
        # One finite-difference of the complete new second-order shape operator plus the pure mean angular motion.
        probe=np.arange(17,min(397,len(xsite)),19);x=xsite[probe];u=usite[probe];rng=np.random.default_rng(933+i)
        d=rng.standard_normal(f.size);d/=np.linalg.norm(d);eps=1e-7
        W,_,J=f.material(x,u,c,True);a=f.material(x,u,c+eps*d)[0];b1=f.material(x,u,c-eps*d)[0]
        observed=(a[1:3]-b1[1:3])/(2*eps)
        metric_fd=float(abs(J@d-observed).max()/max(1.,abs(observed).max()))
        kk=f.geometry(x,u,c,True);kp=f.geometry(x,u,c+eps*d,False)[2];km=f.geometry(x,u,c-eps*d,False)[2]
        simple=abs(kk[2][:,1]-kk[2][:,0])>1.e-4
        derivative=(kp-km)/(2*eps)
        bend_fd=float(abs((kk[3]@d-derivative)[simple]).max()/max(1.,abs(derivative[simple]).max())) if simple.any() else 0.
        row=dict(time=tau,reduction=amount,patches=len(sites),variables=f.size,material_fd=metric_fd,curvature_fd=bend_fd)
        book['chosen'].append(row);emit('restored',row);save()
        if max(metric_fd,bend_fd)>.003:raise ArithmeticError('New full material/physical derivative failed '+str(row))
        F.append(f);C.append(c);source.append(wh);clouds.append(cloud)
    def read(label,grids):
        for j,gr in enumerate(grids):
            x,u=moving.grid(*gr,j,fit['held_extra'])
            fs=[family.forms(f,c,x,u,False) for f,c in zip(F,C)]
            M,gate=family.shared(fs,x,fit);li=np.linalg.inv(np.linalg.cholesky(M));sc=ref.scale(x)
            ref_file=file('coupled-turn-metric-'+label+'-'+str(j)+'.npz',x=x,u=u,
                reference=sc[:,:,None]*M*sc[:,None,:],hard_weight=1.-gate)
            for i,(f,field) in enumerate(zip(F,fs)):
                mu=np.linalg.eigvalsh(li@field['I']@li.transpose(0,2,1));geo,(raw,k,n)=parent.entire(field['W'],x,u,clock,f.options,clouds[i])
                row=dict(stage=label,layout=j,time=f.tau,eigen=[float(mu.min()),float(mu.max())],gram=float(abs(mu-1).max()),
                  k=geo['k'],curvature_site=geo['curvature_site'],balls=geo['ordered_ball_depth'],D=geo['diameter_on_antipodal_sample'],
                  height_jac=float(field['gj'].min()),material_jac=float(field['J'].min()),max_abs_y=geo['max_abs_y'],reference=ref_file)
                if label=='frozen':
                    row['horizontal']=horizontal(field['W'],n,1/fit['tube_radius'])
                    row['field']=file(f'bounded-turn-held-{i}-{j}.npz',x=x,u=u,six=field['W'],N=n,curvature=k,
                        joint_eigen=mu,height_jac=field['gj'],label_jac=field['J'])
                book['reads'].append(row);emit('held',row);save()
    for stage in range(fit['rebase_rounds']):
        blocklog=[];book['stages'].append(blocklog)
        for i in fit['update_order']:
            row=dict(time=F[i].tau,history=[]);blocklog.append(row)
            def checkpoint(hist,c,fd):
                row['history']=hist;row['fd']=fd
                file('current-full-label-'+str(i)+'.npz',controls=c,layers=np.asarray(F[i].layers));save()
            c,history,fd=family.block(F,C,source[i],i,train,guard,bend,checkpoint,stage);C[i]=c
            emit('update',dict(stage=stage,time=F[i].tau,tried=len(history),taken=sum(h['accepted'] for h in history),fd=fd))
        for i,f in enumerate(F):C[i]=f.freeze_shape_layer(C[i])
    for i,(f,c) in enumerate(zip(F,C)):
        row=book['chosen'][i]
        centres=np.stack([q[0] for q in f.sites]);axes=np.stack([q[1] for q in f.sites])
        row['definition']=file(f'complete-released-material-polar-world-{i}.npz',controls=c,layers=np.stack(f.layers),
             time=f.tau,cap=f.options['cap'],source=cfg['turn_parent_defs'][i]['sha256'],previous_controls=f.old,
             centres=centres,axes=axes,radii=[q[2] for q in f.sites],orders=[q[3] for q in f.sites],
             reduction=row['reduction'],length=L,reference_weights=fit['tensor_weights'])
    read('frozen',fit['held_layouts']);save();emit('complete',dict(inner_ns=book['inner_ns'],definitions=[v['definition'] for v in book['chosen']]))


if __name__=='__main__':main()
