"""Construct complete distinct height supports and two positive material coordinates on the saved polar world."""
import hashlib
import json
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from flint import arb, ctx
from scipy.spatial import cKDTree

import r938_develop_one_wide_surface_from_a_horizontal_support_under_both_principal_curvature_cones_and_intermediate_rim_distances as physical
import r938_evaluate_general_horizontal_support_sections_and_recover_the_true_spatial_jet_in_world_azimuth as section
import r938_fit_two_material_coordinates_and_the_physical_height_support_to_one_rotational_metric_on_the_lowered_polar_surface as fitting
import r938_update_the_full_lowered_polar_world_and_both_material_labels_on_a_frozen_nonconstant_metric_with_local_principal_bends as previous


class ProjectedCircle:
    """A separately labelled auxiliary convex section if the finite donor chart folds."""
    def __init__(self,z,W,reason):
        self.z=z;self.xy=W[0,:,:2]
        self.pilot=dict(construction='physical projected rim hull plus a disk',reason=reason)
    def read(self,theta):
        normals=np.stack((np.cos(theta),np.sin(theta)),axis=1)
        h=np.max(normals@self.xy.T,axis=1)
        # Its continuous support is Lipschitz even at vertices. In the fallback
        # only the support values are filtered, never the discontinuous derivative.
        return np.stack((h,0*h,0*h,0*h,0*h,0*h)),dict(projected_hull=True)


def bank(source,n,degree,width):
    theta=2*np.pi*np.arange(n)/n
    H,check=source.read(theta)
    freq=np.arange(degree+1)
    rho=np.fft.rfft(H[5])/n
    center=np.fft.rfft(H[0])/n
    rho[1:]*=2
    center[1:]*=2
    keep=(freq!=1)
    q=np.zeros((3,len(freq)),dtype=complex)
    q[0,keep]=rho[:len(freq)][keep]/(1-freq[keep]**2)
    q[0,1]=center[1]
    if isinstance(source,ProjectedCircle):
        q[0]=center[:len(freq)]
        q[0,0]+=.055
    q[0]*=np.maximum(0.,1-freq/(width+1))
    # Both near-donor bridges below blend into the unfiltered parent. These
    # auxiliary end rows only seed the central support and impose no donor jet.
    return SimpleNamespace(C=q,m=freq,z=source.z),dict(
        inverse=check,minimum_sampled_rho=float(H[5].min()),degree=degree,fejer_width=width,
        preserved_first_harmonic=[float(center[1].real),float(center[1].imag)])


def circle_certificate(obj,n=2048):
    """Outward inequalities on every angular cell of the frozen dyadic bank."""
    c=obj.C[0]
    coeff=[(arb(float(a.real)),arb(float(a.imag))) for a in c]
    pi=arb.pi()
    degrees=np.arange(len(c))
    result=[]
    for mult in (np.ones(len(c),int),1-degrees**2):
        ids=np.flatnonzero(abs(c*mult)>0)
        angular=np.exp(2j*np.pi*np.arange(n)[:,None]*degrees/n)
        samples=np.real(angular@(c*mult))
        rough=np.sum(np.abs(c*mult)*degrees)*np.pi/n
        target=int(np.floor(4096*(samples.min()-rough)))-2
        lower=arb(target)/4096
        series=[(i,coeff[i][0]*int(mult[i]),coeff[i][1]*int(mult[i])) for i in ids]
        lipschitz=sum(int(i)*(a*a+b*b).sqrt() for i,a,b in series)
        radius=pi*lipschitz/n
        for j in range(n):
            angle=2*pi*j/n
            v=sum(a*(int(i)*angle).cos()-b*(int(i)*angle).sin() for i,a,b in series)
            if not v-radius>lower:raise ArithmeticError('Circle interval certificate failed')
        result.append(target/4096)
    if min(result)<=0:raise ArithmeticError(('A physical support bank is not certified positive',result))
    return result


def retain_positive_control(model,proposed,certificates):
    lower=np.min(certificates,axis=0)
    # Each smoothstep endpoint weight is nonnegative and sums to one. The
    # clamped interior B splines form a subpartition. Bound every radial row.
    for attenuation in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,0.):
        c=attenuation*proposed
        rows=c.reshape(model.nrad,-1)
        upper=[]
        for multiplier in (np.ones(len(model.freq),int),1-model.freq**2):
            bounds=[sum(abs(arb(float(x)))*abs(int(m)) for x,m in zip(row,multiplier)) for row in rows]
            upper.append(bounds)
        if all(all(v<arb(float(lo))*.90 for v in col) for lo,col in zip(lower,upper)):
            return c,dict(attenuation=attenuation,endpoint_lower=lower.tolist(),
                body_lower=[float(np.nextafter(lo-max(float(v.upper()) for v in col),-np.inf)) for lo,col in zip(lower,upper)])
    raise ArithmeticError('The zero interior correction must preserve the two positive openings')


def balls(W,N,cloud,r):
    X=np.vstack((W[0],cloud[0]));Z=np.vstack((N,cloud[1]))
    flip=np.array([1.,1.,-1.]);X=np.vstack((X,X*flip));Z=np.vstack((Z,Z*flip))
    tree=cKDTree(X);ans=[]
    for sg in (-1,1):
        best=-np.inf;pair=None
        for start in range(0,len(X),10000):
            x=X[start:start+10000];n=Z[start:start+len(x)]
            d,j=tree.query(x+sg*r*n,k=10)
            chord=np.linalg.norm(x[:,None]-X[j],axis=2)
            val=np.where(chord>1e-6,r-d,-np.inf);i,k=np.unravel_index(val.argmax(),val.shape)
            if val[i,k]>best:best=float(val[i,k]);pair=[start+int(i),int(j[i,k]),float(chord[i,k])]
        ans.append(dict(sign=sg,penetration=best,pair=pair))
    return ans


def main():
    cfg,src,out=map(Path,sys.argv[1:4]);op=json.loads(cfg.read_text())['operator']
    r=op['tube_radius'];ctx.prec=100
    t0=time.perf_counter_ns();report=dict(construction=[],fits=[],held=[])
    def save():
        report['inner_ns']=time.perf_counter_ns()-t0
        p=out/'partial-summary.json';p.write_text(json.dumps(report,allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(key,value):
        print('POLAR_HORIZONTAL_SUPPORT',key,json.dumps(value,allow_nan=False),flush=True)
    def archive(name,**data):
        p=out/name;np.savez_compressed(p,**data)
        with p.open('rb') as f:return dict(name=name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
    world,_,cloud,collar,_,_,d,parent_error=previous.reconstruct(src,op)
    metric=world.selected;geom=previous.restore.joint.geom
    b,q,h,_,_=d['parameters'][:5];S=b/h;alpha=h*q;H=op['height'];xh=world.xh
    def right(s,u):return geom.cap_six(S,h,H,alpha-s/S,u)
    uu=np.arange(2048)*2*np.pi/2048
    left_end=collar.evaluate(np.full(len(uu),xh),uu);right_end=right(np.zeros(len(uu)),uu)
    zl=left_end[0,:,2];zr=right_end[0,:,2]
    # The cuts lie on the original donor sides of both seams. The shoulder
    # collar is addressed only on its already integrated .30 to .50 interval.
    pad=.003
    zlo=float(zl.min()-pad);zhi=float(zr.max()+pad)
    def make(source,low,high,z,ring):
        try:
            sec=section.Section(source,low,high,z,1024)
            sec.read(2*np.pi*np.arange(op['bank_samples'])/op['bank_samples'])
            return sec
        except (ArithmeticError,ValueError) as err:
            return ProjectedCircle(z,ring,str(err))
    lo=make(collar.evaluate,max(0.,xh-.085),xh,zlo,left_end)
    hi=make(right,0.,.93*alpha*S,zhi,right_end)
    trans=[op['transition_widths'][0],op['transition_widths'][1],float(zl.max()+pad),float(zr.min()-pad)]
    if trans[2]+trans[0]>=trans[3]-trans[1]:raise ArithmeticError('The two blend collars intersect')
    report['old_world_six_check']=parent_error
    report['cuts']=dict(z=[zlo,zhi],protect=trans,actual_ends=[float(zl.min()),float(zl.max()),float(zr.min()),float(zr.max())],
                        section_pilots=[lo.pilot,hi.pilot])
    emit('cuts',report['cuts']);save()
    mz=np.linspace(zlo,zhi,33);uz=2*np.pi*(np.arange(71)+.269)/71
    knots=op['support_knots'];modes=op['support_modes'];nb=op['bank_samples'];degree=op['bank_degree']
    nodes,weights=np.polynomial.legendre.leggauss(60);ss=xh+(1-xh)*(1+nodes)/2
    L=(1-xh)/2*(weights@metric.first(ss)[1])
    objects=[];controls=[];definitions={}
    for k,width in enumerate(op['fejer_widths']):
        lb,la=bank(lo,nb,degree,width);rb,ra=bank(hi,nb,degree,width)
        model=physical.Model(lb,rb,knots,modes,0.)
        cert=[];lifts=[]
        for endpoint in (lb,rb):
            # Add a fixed disk only when the conservative all-angle estimate
            # calls for it. This is part of the stored auxiliary end support.
            grid=2*np.pi*np.arange(2048)/2048;f=endpoint.m
            wave=np.exp(1j*grid[:,None]*f);cc=endpoint.C[0]
            low=min((wave@(cc*m)).real.min()-np.pi/2048*np.sum(abs(cc*m)*f)
                    for m in (np.ones(len(f)),1-f*f))
            lift=max(0.,.105-low)
            endpoint.C[0,0]+=lift;lifts.append(lift)
            cert.append(circle_certificate(endpoint))
        c,trace,selected=physical.fit(model,mz,uz,[left_end[0,::16],right_end[0,::16]],float(L),r,4,37)
        c,bound=retain_positive_control(model,c,cert)
        obj=dict(width=width,section_disk_lifts=lifts,sections=[la,ra],certified_end_lower=cert,guard=bound,solver=trace,selected=selected)
        objects.append(model);controls.append(c);report['construction'].append(obj)
        definitions['left_'+str(k)]=lb.C;definitions['right_'+str(k)]=rb.C;definitions['control_'+str(k)]=c
        emit('physical_support',dict(index=k,guard=bound,lp_count=len(trace)));save()
    basis=fitting.CoordinateBasis(op['coordinate_knots'],op['coordinate_modes'])
    state=np.zeros(basis.size)
    def get(tau):
        return fitting.CombinedSupport(objects[0],objects[1],controls[0],controls[1],tau)
    def select(st,ids):
        return [z[:,ids] for z in st[:3]]+[z[ids] for z in st[3:]]
    sites=[]
    for specs in op['last_surfaces']:
        path=src/specs['name']
        with path.open('rb') as stream:
            if path.stat().st_size!=specs['bytes'] or hashlib.file_digest(stream,'sha256').hexdigest()!=specs['sha256']:raise ValueError(path)
        with np.load(path) as f:
            sites.append([f['working_six'],f['material_x_jet'],f['material_u_jet'],f['working_x'],f['working_u']])
    rng=np.random.default_rng(28761)
    work,guard=[select(st,np.sort(rng.choice(len(st[3]),size=n,replace=False))) for n,st in zip((1703,2519),sites)]
    def geometry(st,tau):
        body=get(tau);W,v=section.apply_to_material(st[0],body,body.controls,trans,geom)
        Z,det=section.material_jets(W,st[1],st[2])
        return W,Z,v
    def read(st,tau,c,details=False,prepared=None):
        W,Z,v=geometry(st,tau) if prepared is None else prepared
        Q,A=basis.evaluate(st[1][0],st[2][0],c)
        Y,j=section.material_jets(Z,Q,A)
        vals,_=fitting.metric_read(Y,metric,Q[0])
        phys,N,g=fitting.physical_measures(W,r)
        vals.update(phys);vals.update(new_jac=float(j.min()),position_change=float(np.linalg.norm(W[0]-st[0][0],axis=1).max()),
            gaussian_defect=float(abs(g-metric.fields(Q[0])[5]).max()))
        if details:return vals,(W,Y,N,g,Q,A,v)
        return vals
    def cost(v):return v['log_error']+.10*max(0.,r*v['k']-1)+2.*max(0.,v['radius']-5*r)+max(0.,-v['support'])
    starts=[]
    for tau in (0.,.5,1.):
        a=read(work,tau,state);b0=read(guard,tau,state);starts.append((max(cost(a),cost(b0)),tau,a,b0))
    score,tau,_,_=min(starts,key=lambda v:v[0]);report['initial_physical_and_material']=starts
    emit('initial',starts);save()
    B=basis.design(work[1][0],work[2][0],0);Az=basis.design(work[1][0],work[2][0],1)
    for turn in range(4):
        wr=geometry(work,tau);Q,A=basis.evaluate(work[1][0],work[2][0],state);Z,_=section.material_jets(wr[1],Q,A)
        left=max(0.,tau-1e-4);right_t=min(1.,tau+1e-4)
        sh=(geometry(work,right_t)[1]-geometry(work,left)[1])/(right_t-left)
        _,rows=fitting.metric_derivative(Z,metric,Q,A,B,Az,sh)
        dx,obj=fitting.update_step(rows,basis,state,tau,[.30,.010,.036])
        trace=dict(step=turn,objective=obj,direction=float(np.max(abs(dx))),trials=[])
        accepted=None
        for step in (1.,.5,.22,.08):
            a=tau+step*dx[0];c=state+step*dx[1:];bound=basis.global_bound(c)
            if bound>=.84:trace['trials'].append(dict(amplitude=step,derivative_bound=bound));continue
            x=read(work,a,c);y=read(guard,a,c);val=max(cost(x),cost(y))
            trace['trials'].append(dict(amplitude=step,derivative_bound=bound,merit=val,work=x,guard=y))
            if val<score-2e-7 and (accepted is None or val<accepted[0]):accepted=(val,a,c,step)
        if accepted is not None:score,tau,state,trace['accepted']=accepted
        report['fits'].append(trace);emit('two_coordinates_and_shape',trace);save()
        if accepted is None:break
    definitions.update(m=objects[0].lo.m,cut_heights=np.array([zlo,zhi]),collars=trans,
        support_knots=knots,support_modes=modes,decay=0.,tau=tau,
        label_knots=op['coordinate_knots'],label_modes=op['coordinate_modes'],label_control=state,
        frozen_clock_sha256=op['clock']['sha256'],source_names=[r['name'] for r in op['last_surfaces']],
        source_hashes=[r['sha256'] for r in op['last_surfaces']])
    report['definition']=archive('complete-support-world-and-two-label-functions.npz',**definitions)
    for side,st in enumerate(sites):
        # Evaluate on both complete layouts, including every old hot angular and radial station.
        fields=[]
        for i in range(0,len(st[3]),2048):
            part=select(st,np.arange(i,min(i+2048,len(st[3]))))
            vals,data=read(part,tau,state,True)
            W,Y,N,g,Q,A,v=data
            fields.append((W,Y,N,g,fitting.compose(Q,part[1],part[2]),fitting.compose(A,part[1],part[2]),v))
        W,Y,N,g,Q,A,v=[np.concatenate(group,axis=dim) for group,dim in zip(zip(*fields),(1,1,0,0,1,1,0))]
        z,j=section.material_jets(W,Q,A)
        val,_=fitting.metric_read(Y,metric,Q[0]);phys,_,_=fitting.physical_measures(W,r);val.update(phys)
        val.update(gauss_error=float(abs(g-metric.fields(Q[0])[5]).max()),composed_inversion_error=float(abs(z-Y).max()),
            minimum_composed_jacobian=float(j.min()),new_chart_derivative_bound=basis.global_bound(state),
            max_displacement=float(np.linalg.norm(W[0]-st[0][0],axis=1).max()),points=len(st[3]),balls=balls(W,N,cloud,r))
        val['object']=archive('complete-horizontal-support-polar-world-and-material-coordinates-'+str(side)+'.npz',
            working_x=st[3],working_u=st[4],working_six=W,material_six=Y,material_x_jet=Q,material_u_jet=A,
            actual_normal=N,gaussian_curvature=g,normal_angle=v,shape_mix=tau,material_control=state,
            target_P=metric.first(Q[0])[0],target_lapse=metric.first(Q[0])[1],definition_hash=report['definition']['sha256'])
        report['held'].append(val);emit('held',val);save()
    report['scope']='Finite six-jet, principal-curvature and ordered-ball readings on one reconstructable immersed candidate. The two positive circle tests and subpartition estimates certify the interior section chart of each stored support and their convex mixture. The transition and embedding, true reference approximation, and all-space normal tube remain subject to separate checks.'
    save();emit('complete',dict(definition=report['definition'],held=report['held'],inner_ns=report['inner_ns']))

if __name__=='__main__':main()
