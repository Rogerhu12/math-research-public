"""Joint physical radius and material-coordinate variations on the saved complete signed polar annulus."""
import hashlib
import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, eye, hstack, vstack

import r938_build_the_full_positive_radius_world_at_both_new_meridians_using_transverse_curvature_at_constant_physical_height as shell
import r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder as geom
import r938_change_the_whole_larger_waist_height_graph_and_its_two_material_coordinates_under_true_principal_curvature_and_normal_support as forms


class FixedWorld(shell.World):
    def material_chart(self, x, u):
        height, angle = super().material_chart(x, u)
        return height, angle, None


class PhysicalBasis:
    """Even angle fields with vanishing value, slope and curvature on both spatial mirrors."""
    def __init__(self, knots, harmonics, widths):
        self.radial = forms.Basis(knots, 0, False).B
        self.harmonics = list(range(harmonics + 1))
        self.widths = widths
        self.count = len(self.harmonics) + 2 * len(widths)
        self.size = self.radial.c.shape[1] * self.count

    def angular(self, phi):
        u = geom.Jet(phi, 1., 0.)
        axis_zero = (2 * u).sin().power(4)
        functions = [axis_zero * (2 * k * u).cos() for k in self.harmonics]
        for origin in (0., np.pi / 2):
            d = shell.angular_distance(u, origin)
            for w in self.widths:
                t = d / w
                z = t.power(2)
                # z^2(1-z)^4 is C3 at its support boundary, and has zero two-jet at its axis.
                field = (729 / 16) * z.power(2) * (1-z).power(4)
                field.a[:, abs(t.a[0]) >= 1] = 0.
                functions.append(field)
        return [np.stack([f.a[j] for f in functions], axis=1) for j in (0, 1, 3)]

    def fields(self, x, phi, coef=None, all_six=True):
        b = [self.radial(x, nu=i) for i in range(3 if all_six else 2)]
        f = self.angular(phi)
        orders = forms.orders if all_six else forms.orders[:3]
        if coef is None:
            return np.stack([np.einsum('ni,nj->nij', b[i], f[j]).reshape(len(x), self.size) for i,j in orders])
        c = coef.reshape(b[0].shape[1], self.count)
        return np.stack([np.einsum('ni,ni->n', b[i] @ c, f[j]) for i,j in orders])


class JointWorld(forms.World):
    def __init__(self, base, model, opt):
        super().__init__(base, lambda x: np.log(model.p(x)[0]), opt['label_knots'], opt['modes'])
        self.B = PhysicalBasis(opt['shape_knots'], opt['modes'][0], opt['angle_widths'])
        self.ns = self.B.size
        self.size = self.ns + self.nx + self.nu


def orbit_angles(alpha):
    a = np.asarray(alpha)
    return np.unique(np.round(np.mod(np.r_[a, -a, np.pi+a, np.pi-a], 2*np.pi), 13))


def hot_sites(val, x, phi):
    radial = np.searchsorted([.006,.013,.022,.035,.053,.08,.125,.195,.295,.415,.57,.73,.86,.94],x)
    a = np.arccos(np.clip(abs(np.cos(phi)),0,1))
    angle = np.searchsorted([.012,.025,.045,.075,.12,.21,.35,.56,.82,1.1,1.34,1.48,1.54],a)
    order = np.argsort(val)[::-1]
    boxes = radial*15 + angle
    return order[np.sort(np.unique(boxes[order], return_index=True)[1])]


def objective(r, w):
    b = max(0., *(x[1] for x in r['ordered_balls']))
    c = [r['gram'],max(0.,r['shape_excess']),b,max(0.,r['max_norm']/.344-5.)]
    return float(np.dot(c,w) + .06*r['gram_rms'])


def direction(world, y, rows, opt, weights, trust):
    n=world.size
    mats=[]; rhs=[]
    for v,a,i in rows:
        # Layout places origin support, then origin radius, in the same group. Only radius is used here.
        if i == 3 and not len(mats):
            raise ValueError('Unexpected operating row order')
        e=np.zeros((len(v),4)); e[:,i]=-1.
        mats.append(hstack((csr_matrix(a),csr_matrix(e)),format='csr'))
        rhs.extend(-v)
    mat=vstack(mats,format='csr')
    # Derivative bounds apply to changes of the physical logarithmic radius at a grid that resolves each compact mode.
    xr=np.unique(np.r_[np.linspace(0,1,38),opt['shape_knots'],opt['hot_radial']])
    ap=np.unique(np.r_[np.linspace(0,np.pi/2,25),opt['hot_angle'],np.pi/2-np.array(opt['hot_angle'])])
    a,b=np.meshgrid(xr,ap,indexing='ij')
    basis=world.B.fields(a.ravel(),b.ravel())
    maxcol=np.max(abs(basis),axis=1)
    shape_limit=np.min(np.asarray(opt['shape_trust'])[:,None]/np.maximum(maxcol,1.e-7),axis=0)
    bound=trust*np.r_[shape_limit,np.full(world.nx,opt['label_trust'][0]),np.full(world.nu,opt['label_trust'][1])]
    assert np.all(bound>0)
    # Scale coefficients before HiGHS. The L1 cost resolves weakly observed shape/label combinations.
    scaled=hstack((mat[:,:n].multiply(bound),mat[:,n:],csr_matrix((mat.shape[0],n))),format='csr')
    I=eye(n,format='csr');Z=csr_matrix((n,4))
    A=vstack((scaled,hstack((I,Z,-I)),hstack((-I,Z,-I))),format='csr')
    c=np.r_[np.zeros(n),weights,np.full(n,opt['l1_cost']/n)]
    bounds=[(-1.,1.)]*n+[(0.,None)]*4+[(0.,1.)]*n
    sol=linprog(c,A_ub=A,b_ub=np.r_[rhs,np.zeros(2*n)],bounds=bounds,method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    step=bound*sol.x[:n]
    return step,dict(rows=int(mat.shape[0]),dimension=n,nonzero=int(np.count_nonzero(abs(step)>1.e-13)),
                     predicted=sol.x[n:n+4].tolist(),normalized_l1=float(np.sum(abs(sol.x[:n]))),trust=float(trust))


def assemble_cloud(src, o, d):
    pts=[];norm=[]
    for k in o['cloud_stations']:
        with np.load(src/f'larger-shoulder-16384-station-{k:03}.npz') as ff:
            pts.append(ff['frame'][0,::o['cloud_stride']]);norm.append(-ff['frame'][3,::o['cloud_stride']])
    b,q,h,H,L=d['parameters'][:5]
    rad,u=np.meshgrid(h*q*np.linspace(.028,1,15),2*np.pi*(np.arange(183)+.271)/183,indexing='ij')
    c=geom.cap_six(b/h,h,H,rad.ravel(),u.ravel())
    N=np.cross(c[2],c[1]);N/=np.linalg.norm(N,axis=1)[:,None]
    return np.vstack([*pts,c[0],[[0,0,H]]]),np.vstack([*norm,N,[[0,0,1.]]])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    src=Path(sys.argv[2]);out=Path(sys.argv[3]);o=cfg['operator'];start=time.perf_counter_ns()
    record=dict(status='entered',steps=[],checked=[])
    def save():
        record['inner_ns']=time.perf_counter_ns()-start
        f=out/'pending.json';f.write_text(json.dumps(record,allow_nan=False)+'\n');f.replace(out/'summary.json')
    def emit(key,q):
        print('JOINT_SIGNED_POLAR_WORLD', key, json.dumps(q,allow_nan=False),flush=True)
    def write(filename,**a):
        f=out/filename;np.savez_compressed(f,**a)
        return dict(name=filename,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest())
    try:
        save();data=o['parent_world'];file=src/data['name']
        assert file.stat().st_size==data['bytes'] and hashlib.sha256(file.read_bytes()).hexdigest()==data['sha256']
        with np.load(file) as F:
            d={key:F[key] for key in ('parameters','hard_left','hard_right','heading_knots','heading_controls','radius_knots','weights')}
            x0,u0=F['x'],F['u']
            ids=np.unique(np.linspace(0,len(x0)*len(u0)-1,67,dtype=int))
            oldphysical,oldmaterial=F['world_six'][:,ids,:],F['registered_six'][:,ids,:]
            widths=F['widths'];aw=float(F['axis_width']);scale=float(F['scale']);n=int(F['axis_samples'])
        with np.load(src/o['restart']) as F:
            U,A,ui,ai=F['u'],F['native_six_physical_jets'],F['registered_u'],F['registered_six_physical_jets']
        b,q,h,H,L=d['parameters'][:5];cut=h*q
        capu=np.arange(o['cap_angles'])*2*np.pi/o['cap_angles'];cap=geom.cap_six(b/h,h,H,cut,capu)
        M=shell.Model(d);base=FixedWorld(M,geom.Edge(U,A),geom.Edge(capu,cap),widths,aw,scale,n)
        w=JointWorld(base,M,o)
        y=np.zeros(w.size);hard=assemble_cloud(src,o,d);forms.sites=hot_sites
        xx=x0[ids//len(u0)];uu=u0[ids%len(u0)]
        errs=[float(np.max(abs(w.physical(xx,uu,y)-oldphysical))),float(np.max(abs(w.material(xx,uu,y)[0]-oldmaterial)))]
        assert max(errs)<2.e-7,errs
        record['recovery']=dict(residual=errs,samples=len(ids),shape=w.ns,material_radial=w.nx,material_angular=w.nu)
        def grid(kind, offset=0.):
            rg,an,frac=kind
            x=np.unique(np.r_[np.linspace(0,1,rg),M.rk])
            ang=2*np.pi*(np.arange(an)+frac)/an
            # All four mirror neighborhoods at two resolutions. Material coordinates are independently sampled.
            hotx=np.array(o['hot_radial'])*(1+offset)
            hota=np.array(o['hot_angle'])*(1+offset)
            px=np.unique(np.r_[x,hotx]);pa=np.unique(np.r_[ang,np.arange(4)*np.pi/2,orbit_angles(np.r_[hota,np.pi/2-hota])])
            ua=np.unique(np.r_[2*np.pi*(np.arange(an)+frac+.083)/an,np.arange(4)*np.pi/2])
            return forms.Layout(w,.344,hard,(px,pa),(x,ua))
        work=grid(o['work_grid']);guard=grid(o['guard_grid'],.135)
        original,cache=work.read(y);guard0,_=guard.read(y)
        record['initial']=[original,guard0];save();emit('initial',record['initial'])
        history=[y.copy()];last_rejected=False
        for index,weights in enumerate(o['weights']):
            rep,cache=work.read(y) if index else (original,cache)
            rows=work.rows(y,cache)
            id3=[j for j,row in enumerate(rows) if row[2]==3]
            assert len(id3)==2
            del rows[id3[0]]
            trust=o['trusts'][index]
            if last_rejected:trust*=.45
            weights=np.asarray(weights);dy,info=direction(w,y,rows,o,weights,trust)
            digest=hashlib.sha256(dy.tobytes()).hexdigest()
            rec=dict(index=index,direction=digest,base=hashlib.sha256(y.tobytes()).hexdigest(),weights=weights.tolist(),linear=info,trials=[])
            if any(s['direction']==digest and s['base']==rec['base'] for s in record['steps']):break
            old=objective(rep,weights)
            # The second grid checks the aggregate merit and independently limits deterioration in physical bends.
            gbase=guard0 if index==0 else guard.read(y)[0];best=None
            for amp in o['amplitudes']:
                co=y+amp*dy
                if w.control_bound(co)>=o['chart_bound']:
                    rec['trials'].append(dict(amplitude=amp,chart_bound=w.control_bound(co)));continue
                rr,_=work.read(co);v=objective(rr,weights)
                t=dict(amplitude=amp,work=rr,merit=v)
                rec['trials'].append(t)
                if v>=old-1e-7 or rr['minimum_material_jac']<=0:continue
                gr,_=guard.read(co);t['guard']=gr
                gval=objective(gr,weights);t['guard_merit']=gval
                if gval>=objective(gbase,weights)-1e-7 or gr['minimum_material_jac']<=0:continue
                if gr['curvature']>gbase['curvature']*1.025 or gr['max_norm']>max(1.72,gbase['max_norm']+1e-5):continue
                if best is None or gval<best[0]:best=(gval,amp,co)
            last_rejected=best is None
            if best is not None:
                y=best[2];history.append(y.copy());rec['accepted']=best[1]
            record['steps'].append(rec);record['controls']=write('complete-signed-polar-world-control-history.npz',history=np.array(history),current=y,latest_direction=dy)
            save();emit('step',dict(index=index,accepted=rec.get('accepted'),linear=info,work_start=old,guard_end=None if best is None else best[0],direction=digest))
            if len(record['steps'])>=2 and all('accepted' not in s for s in record['steps'][-2:]):break
        recs=[]
        for name,rv,av,F0 in [('native_left',0.,U,A),('independent_left',0.,ui,ai),('right',1.,capu,cap)]:
            # Process the original 16k samples in blocks to keep the complete physical and material six-column arrays bounded.
            e=np.zeros(6)
            for i in range(0,len(av),512):
                ang=av[i:i+512];zz,_=w.material(np.full(len(ang),rv),ang,y)
                zz/=np.array([1,L,1,L**2,L,1])[:,None,None]
                e=np.maximum(e,np.max(abs(zz-F0[:,i:i+len(ang)]),axis=(1,2)))
            recs.append([name,e.tolist()])
        record['seams']=recs
        for i,spec in enumerate(o['held_grids']):
            layout=grid(spec,o['held_offsets'][i])
            rr,cache=layout.read(y);F,N=cache[:2];Z=cache[7]
            rr['object']=write(f'joint-complete-signed-polar-physical-and-material-{i}.npz',**d,widths=widths,axis_width=aw,scale=scale,axis_samples=n,
                shape_knots=o['shape_knots'],label_knots=o['label_knots'],angle_widths=o['angle_widths'],modes=o['modes'],control=y,material_x=layout.x,
                material_u=layout.u,physical_y=layout.s,physical_phi=layout.ph,physical_six=F,material_six=Z,normals=N,native_restart_sha256=o['restart_sha256'])
            record['checked'].append(rr);save();emit('independent',rr)
        record['status']='complete';save()
    except BaseException as exc:
        record.update(status='partial',error=repr(exc),trace=traceback.format_exc());save();raise


if __name__=='__main__':
    main()
