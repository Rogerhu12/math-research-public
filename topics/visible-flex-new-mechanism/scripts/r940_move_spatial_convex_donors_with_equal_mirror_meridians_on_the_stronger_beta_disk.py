"""Move convex interior supports of the stronger Beta disk while preserving its two reflection meridians."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, minimize
from scipy.spatial import ConvexHull
from r940_construct_and_price_complete_thermal_caps_on_the_actual_exposed_transverse_beta_rim import step
from r940_construct_the_full_equal_meridian_beta_cap_with_recessed_balls_and_bracket_its_spatial_rays import Body, frame
from r940_fit_the_complete_equal_meridian_beta_cap_in_its_actual_harmonic_disk_with_both_axes_preserved import PhysicalRim, full_disk


def input_file(folder, name, digest=None):
    path = next(folder.rglob(name))
    if digest and hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(name)
    return np.load(path)


def donors(box, initial, radius, gap, shapes):
    lo, hi = box['lower'], box['upper']
    # Componentwise lower bound for Y.N on each whole true material interval.
    Y, N = (lo[:, :3], hi[:, :3]), (lo[:, 3:6], hi[:, 3:6])
    support = np.min([a*b for a in Y for b in N], axis=0).sum(axis=1)
    horizontal = np.maximum(abs(N[0][:, :2]), abs(N[1][:, :2]))
    phi = np.linspace(0, np.pi/2, 39)
    dirs = np.stack([np.cos(phi), np.sin(phi)], axis=1)
    axis = horizontal@dirs.T
    clouds = [initial['lower'], initial['upper']]
    margins = []
    for height, xscale, yscale in shapes:
        points = []
        for z in np.linspace(.035, height, 13):
            limit = (support-gap-z*N[1][:, 2]-1e-7)[:, None]
            if np.min(limit) <= 0:
                continue
            h = np.minimum((limit/np.maximum(axis, 1e-16)).min(axis=0), np.sqrt(radius**2-z**2)-2e-7)
            h *= 1/np.sqrt((dirs[:, 0]/xscale)**2+(dirs[:, 1]/yscale)**2)
            xy = h[:, None]*dirs
            for sx, sy in ((1,1),(-1,1),(1,-1),(-1,-1)):
                points.extend(np.c_[xy*np.array([sx, sy]), np.full(len(h), z)])
        points = np.asarray(points)
        points = points[ConvexHull(points).vertices]
        g = np.inf
        for start in range(0, len(points), 64):
            row = points[start:start+64]
            g = min(g, float(np.min(support[:, None]-horizontal@abs(row[:, :2]).T-N[1][:, 2, None]*row[:, 2])))
        if g < gap+2e-9 or np.linalg.norm(points, axis=1).max() >= radius:
            raise ValueError(('invalid enclosed donor', g))
        margins.append(g)
        clouds.append(points)
    return clouds, margins


def mirror_lengths(body, count):
    L = np.empty((len(body.clouds), 2))
    for i, ang in enumerate((0., np.pi/2)):
        x,n,*_ = body.r.data(np.array([ang]))
        a = np.arctan2(n[0,1], n[0,0])
        b = np.arcsin(n[0,2])
        t = b+(np.arange(count)+.5)*(np.pi/2-b)/count
        X,N = body.component(np.full(count,a), t)
        offset = x[0]@np.array([-np.sin(b)*np.cos(a), -np.sin(b)*np.sin(a), np.cos(b)])
        L[:,i] = np.einsum('nac,nc->a',X,N)*(np.pi/2-b)/count-offset
    return L


def whole_meridian_boxes(box, clouds, cfg):
    from r940_certify_the_stronger_beta_rolling_rim_by_two_orders_of_arclength_integration import data_axis
    lo,hi = box['lower'],box['upper']
    e, gamma, bank = cfg['e'], cfg['gamma'], cfg['bank']
    # Enclose each true Y-eN in the same parameter cell by interval subtraction.
    el,eu = lo.copy(),hi.copy()
    el[:,:3] -= e*hi[:,3:6]+2e-9
    eu[:,:3] -= e*lo[:,3:6]-2e-9
    Cmax = np.max(np.maximum(abs(lo[:,12]),abs(hi[:,12])))
    cmax = np.sqrt((8/9)*(1/lo[:,13].min())*(1+Cmax*Cmax)**1.5/(4718592/25))+2e-8
    cusp = cmax*1.5*np.sqrt(.00006)*.325
    # The uniformly material-spaced satellites are uniformly spaced in physical rim arclength.
    miss = hi[:,18].max()*(1+(.296+e)*(.942201/.296))/(2*bank)+2e-7
    L = np.empty((len(clouds),2,2))
    for i in (0,1):
        b = data_axis(lo,hi,i,.296,3072,box['axis_limits'])
        z = data_axis(el,eu,i,.296,3072,box['axis_limits'])
        minbase = np.maximum(b['low'], z['low']+e*(1-gamma)-miss)
        maxbase = np.maximum(b['up'], z['up']+e*(1-gamma)+e*gamma/5)+e*gamma*.18
        # All comparison functions used in midpoint quadrature are maxima of linear or
        # constant supports with center norm below 1.20. The cusp is bounded separately.
        arc = np.pi/2-np.mean(b['b'])
        quad = (b['b'][1]-b['b'][0])*1.6/2+1.22*arc*b['w']/4+5e-7
        for j,P in enumerate(clouds):
            hd = np.maximum(.001,np.max(b['nx'][:,None]*P[None,:,i]+b['nz'][:,None]*P[None,:,2],axis=1))
            amin = .296+np.maximum(minbase,hd-2e-8)
            amax = .296+np.maximum(maxbase,hd+.00009*np.log(1+len(P))+2e-8)+.0003+cusp
            L[j,i,0] = b['w']*sum(amin)-b['dh']-quad
            L[j,i,1] = b['w']*sum(amax)-b['dl']+quad
    return L

class RayDisk:
    def __init__(self, body, m, k, nr, na, metric, energy_weight):
        self.na, self.metric, self.ew = na, metric, energy_weight
        ss = 2*np.pi*np.arange(k)/k
        _,n,_,_,Y,*_ = body.r.data(ss)
        _,ve = frame(n)
        self.balls = [Y+.296*(n*np.cos(a)-ve*np.sin(a)) for a in (.012,.06,.16,.32)]
        ph = np.arctan2(n[:,1], n[:,0])
        b = np.arcsin(n[:,2])
        t = np.arange(m)/m
        lat = b+t[:,None]**2*(2-t[:,None])*(np.pi/2-b)
        az = np.broadcast_to(ph, (m,k))
        X,N = body.component(np.r_[az.ravel(), 0.], np.r_[lat.ravel(), np.pi/2])
        self.bank = X
        self.norm = N
        self.h = np.einsum('nac,nc->na', X, N)
        phi = 2*np.pi*np.arange(na)/na
        self.rim = body.r.data(phi)[0]
        z0 = np.arctan2(self.rim[:,2], np.linalg.norm(self.rim[:,:2], axis=1))
        angles = np.unwrap(np.arctan2(self.rim[:,1],self.rim[:,0]))
        u = np.arange(nr)[:,None]/nr
        f,_ = step((u-.1)/.65)
        pp = (1-f)*angles+f*(phi+angles[0])
        l = z0+u*(np.pi/2-z0)
        self.v = np.vstack([np.c_[(np.cos(l)*np.cos(pp)).ravel(),(np.cos(l)*np.sin(pp)).ravel(),np.sin(l).ravel()], [0.,0.,1.]])
        ii = np.arange((nr-1)*na).reshape(nr-1,na)
        jj = np.roll(ii,-1,axis=1)
        self.tri = np.vstack([np.stack([ii,jj,ii+na],-1).reshape(-1,3),np.stack([jj,jj+na,ii+na],-1).reshape(-1,3),
            np.c_[np.arange(na)+(nr-1)*na,np.roll(np.arange(na),-1)+(nr-1)*na,np.full(na,nr*na)]])

    def evaluate(self, weights, gradients=False, bracket=False, reference=None):
        h = self.h@weights
        radii, ids, denom = [], [], []
        for j in range(0,len(self.v),64):
            d = self.v[j:j+64]@self.norm.T
            rs = np.where(d>1e-10,h/np.maximum(d,1e-10),np.inf)
            i = np.argmin(rs,axis=1)
            ids.extend(i)
            radii.extend(rs[np.arange(len(i)),i])
            denom.extend(d[np.arange(len(i)),i])
        upper = np.array(radii)
        pos = upper[:,None]*self.v
        pos[:self.na] = self.rim
        dirs = None
        if gradients:
            rates = self.h[ids]/np.array(denom)[:,None]
            dirs = self.v[:,:,None]*rates[:,None,:]
            dirs[:self.na] = 0
        ans = full_disk(pos,self.v,self.tri,self.na,dirs,reference,rim_metric=self.metric,energy_weight=self.ew)
        if not bracket:
            return ans
        samples = np.einsum('nac,a->nc',self.bank,weights)
        planes = ConvexHull(np.vstack([[0.,0.,0.],samples,*self.balls])).equations
        lower = []
        for j in range(0,len(self.v),64):
            d = self.v[j:j+64]@planes[:,:3].T
            lower.extend(np.min(np.where(d>1e-10,-planes[:,3]/np.maximum(d,1e-10),np.inf),axis=1))
        lower = np.asarray(lower)
        midpoint = (upper+lower)[:,None]*self.v*.5
        midpoint[:self.na] = self.rim
        mid = full_disk(midpoint,self.v,self.tri,self.na,rim_metric=self.metric,energy_weight=self.ew)
        out = dict(v=self.v,tri=self.tri,lower=lower,upper=upper,X=midpoint,H=mid[2],radial_log=mid[1],energy=mid[3])
        gap = upper-lower
        roll = np.clip(gap*np.array(denom)/.294,0,2)
        normal_angle = np.arccos(1-roll)
        out['upper_contact'] = self.norm[np.array(ids)]
        out['rolling_normal_angle'] = normal_angle
        key = dict(upper_mesh=ans[0],midpoint=mid[0],gap_max=float(gap[self.na:].max()),gap_min=float(gap.min()),
                   rolling_angle_max=float(normal_angle[self.na:].max()),rolling_angle_quantiles=np.quantile(normal_angle[self.na:],[.5,.9,.99]).tolist())
        return key,out


def optimize(disk, weights, differences, iterations, book):
    n = len(weights)
    A = np.vstack([np.ones(n), differences])
    for it in range(iterations):
        rec,ref,_,_,R,J = disk.evaluate(weights,True)
        # Eliminate the free radial log-density increments by orthogonal projection.
        D, radial = J[:,:n], J[:,n:]
        Q = np.linalg.qr(radial, mode='reduced')[0]
        D = D-Q@(Q.T@D)
        b = R-Q@(Q.T@R)
        lin = D.T@b
        hess = D.T@D+5e-5*np.eye(n)
        floors = np.zeros(n)
        floors[:2] = .001
        lower = np.maximum(floors-weights,-.24)
        upper = np.minimum(1-weights,.24)
        result = minimize(lambda dw:lin@dw+.5*dw@hess@dw,np.zeros(n),jac=lambda dw:lin+hess@dw,
            method='SLSQP',bounds=Bounds(lower,upper),constraints=[LinearConstraint(A,0,0)],options={'ftol':1e-12,'maxiter':180})
        accepted = False
        for frac in (1.,.5,.25,.125,.0625,.03125,.015625):
            a = np.maximum(weights+frac*result.x,0)
            remain = 1-sum(a[2:])
            a[1] = (-a[2:]@differences[2:]-remain*differences[0])/(differences[1]-differences[0])
            a[0] = remain-a[1]
            if min(a[:2])<.00099 or min(a)<0 or abs(sum(a)-1)>3e-9 or abs(a@differences)>1e-9:
                continue
            test = disk.evaluate(a)[0]
            ok = (test['full_three_channel_rms'] < rec['full_three_channel_rms']-1e-9 and test['harmonic_fold_fraction']==0
                  and test['metric_energy_objective']<rec['metric_energy_objective']-1e-9 and test['minimum_oriented_face']>.02)
            book.append(dict(iteration=it,weights=a.tolist(),fraction=frac,accepted=ok,**test))
            if ok:
                print(json.dumps(dict(accepted=frac,iteration=it,**test)),flush=True)
                weights = a
                accepted = True
                break
        if not accepted:
            break
    return weights

def main():
    cfg = json.loads(Path(sys.argv[1]).read_text())
    out = Path(sys.argv[2])
    out.mkdir(parents=True,exist_ok=True)
    folder = Path(sys.argv[3])
    raw = input_file(folder,cfg['member'],cfg['sha'])
    box = input_file(folder,cfg['box_member'],cfg['box_sha'])
    initial = input_file(folder,'actual-certified-point-donor-carriers-for-the-two-reflection-meridians.npz')
    previous = input_file(folder,cfg['previous_member'],cfg['previous_sha'])
    rim = PhysicalRim(raw)
    clouds,margins = donors(box,initial,cfg['center_radius'],cfg['gap'],cfg['shapes'])
    body = Body(rim,clouds,cfg['e'],cfg['gamma'],cfg['bank'])
    L = mirror_lengths(body,cfg['length_nodes'])
    boxes = whole_meridian_boxes(box,clouds,cfg)
    interval_diff = np.stack([boxes[:,0,0]-boxes[:,1,1],boxes[:,0,1]-boxes[:,1,0]],axis=1)
    d = L[:,0]-L[:,1]
    weights = np.zeros(len(d))
    weights[1] = -d[0]/(d[1]-d[0])
    weights[0] = 1-weights[1]
    assert min(weights[:2])>.001 and abs(weights[1]-float(previous['mixture'])) < 1e-10
    initial_weights = weights.copy()
    j, jp = float(raw['J'].ravel()[-1]),float(raw['Jprime'].ravel()[-1])
    metric = [rim.period*j/(2*np.pi),rim.period*jp/(2*np.pi),4718592/25,cfg['width']]
    print(json.dumps(dict(weights=weights.tolist(),lengths=L.tolist(),contact_gap_min=min(margins),rim_metric_parameters=metric)),flush=True)
    book = []
    for m,k,nr,na,nsteps in cfg['stages']:
        disk = RayDisk(body,m,k,nr,na,metric,cfg['energy_weight'])
        initial_record = disk.evaluate(weights)[0]
        if not book:
            from scipy.linalg import null_space
            dirs = null_space(np.vstack([np.ones(len(d)),d]))
            v = dirs[:,0]
            _,ref,_,_,res,jac = disk.evaluate(weights,True)
            h = 2e-7
            plus = disk.evaluate(weights+h*v,True,reference=ref)[4]
            minus = disk.evaluate(weights-h*v,True,reference=ref)[4]
            err = (plus-minus)/(2*h)-jac[:,:len(d)]@v
            print(json.dumps(dict(donor_direction_error_max=float(abs(err).max()),donor_direction_error_l2=float(np.linalg.norm(err)))),flush=True)
        print(json.dumps(dict(grid=[m,k,nr,na],initial=initial_record)),flush=True)
        weights = optimize(disk,weights,d,nsteps,book)
    m,k,nr,na = cfg['test']
    test = RayDisk(body,m,k,nr,na,metric,cfg['energy_weight'])
    initial_test,_ = test.evaluate(initial_weights,bracket=True)
    final_test,fields = test.evaluate(weights,bracket=True)
    final = dict(initial=initial_test,final=final_test,meridians=(weights@L).tolist(),accepted=sum(v['accepted'] for v in book),
                 weights=weights.tolist(),candidates=len(book),true_terminal_support_integral_difference_interval=(weights@interval_diff).tolist(),true_anchor_difference_intervals=interval_diff[:2].tolist())
    print(json.dumps(final),flush=True)
    z = out/'stronger-beta-convex-donor-mixture-and-metric.npz'
    np.savez_compressed(z,**fields,weights=weights,meridians=L,true_meridian_intervals=boxes,geometry_controls=cfg['shapes'],rim_metric=metric)
    (out/'actual-convex-donor-trials-and-independent-spatial-ray-prices.json').write_text(json.dumps(dict(history=book,**final)))
    print(json.dumps(dict(member=hashlib.sha256(z.read_bytes()).hexdigest())),flush=True)


if __name__=='__main__':
    main()
