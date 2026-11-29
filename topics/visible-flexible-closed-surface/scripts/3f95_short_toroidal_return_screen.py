#!/usr/bin/env python3
"""Screen physical upper return annuli between the complete gentle donor and a genuine toroidal cuff."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np

HERE = Path(__file__).resolve().parent


def module(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


inc = module("3f95_short_arc_incoming_cut")
cuff = module("3f95_r262_toroidal_return_port")
free = module("3f95_r262_toroidal_free_shape_port")
turning = module("3f95_r262_r351_turning_return_port")
design = inc.design
KEYS = tuple(inc.core.arc.api.KEYS)
GAUSS_X, GAUSS_W = np.polynomial.legendre.leggauss(36)
GAUSS_X, GAUSS_W = (GAUSS_X + 1) / 2, GAUSS_W / 2


def smooth(t):
    return t**3 * (10 + t * (-15 + 6*t))


def primitive(t):
    """Analytic integrals from 0 to t of sin(pi S5) and cos(pi S5), evaluated by Gauss."""
    t = np.asarray(t, dtype=float)
    x = t[:, None] * GAUSS_X
    angle = np.pi * smooth(x)
    return t * (np.sin(angle) @ GAUSS_W), t * (np.cos(angle) @ GAUSS_W)


SIN_INTEGRAL = float(primitive([1.])[0][0])


def cylindrical(radial, vertical, u, angular_derivative):
    out = np.zeros((len(radial), len(u), 3))
    if angular_derivative == 0:
        out[:, :, 0] = radial[:, None]
        out[:, :, 2] = vertical[:, None]
    elif angular_derivative == 1:
        out[:, :, 1] = radial[:, None]
    elif angular_derivative == 2:
        out[:, :, 0] = -radial[:, None]
    else:
        raise ValueError("Only the physical two-jet is used")
    return out


class ReturnPorts:
    """Every six-jet is a derivative of the one physical position formula."""
    def __init__(self, donor, inlet_radius, inlet_height, cuff_height, fraction, family, shape=None, tau=None):
        self.donor = donor
        self.inlet_radius, self.inlet_height = inlet_radius, inlet_height
        self.height, self.fraction = cuff_height, fraction
        self.family = family
        self.inner, self.center = map(float, cuff.FAMILIES[family])
        if not (0 < cuff_height <= 1 and inlet_radius > self.inner and 0 < fraction <= 1):
            raise ValueError("The initial certified cuff is on its true straight inner cylinder")
        self.length = (inlet_radius - self.inner) / SIN_INTEGRAL
        self.d = (cuff_height, 1., 0., self.length)
        self.tau=tau
        if tau is not None and (shape is not None or family!="wide"):
            raise ValueError("The exact R351 turning sleeve uses one shape coordinate and its own toroidal core")
        self.shape_parameters = None if shape is None else tuple(map(float,shape))
        if shape is not None and family != "wide":
            raise ValueError("The exact noncircular receiver uses the original wide material radius")
        self.receiver = cuff.RightPort(family) if shape is None else free.RightPort(*self.shape_parameters)
        if tau is not None:
            self.receiver=turning.RightPort(donor,tau)
            self.center=turning.CORE_RADIUS

    def __getattr__(self, name):
        return getattr(self.donor, name)

    def left(self, u):
        # Bound transient angular-table size even for the full-angle observer.
        if len(u) > 128:
            pieces = [self.donor.left(u[j:j+128]) for j in range(0, len(u), 128)]
            return np.concatenate(pieces, axis=2)
        return self.donor.left(u)

    def right(self, end, scale, shift, u):
        return self.receiver.right(end, scale, shift, u)

    def direct_right(self, u):
        if self.tau is not None:
            return self.receiver.physical_jets(self.height,u)
        if self.shape_parameters is None:
            return cuff.physical_jets(self.height, u, self.family)
        return free.physical_jets(self.height, u, *self.shape_parameters)

    def shape_column(self, t, u, dp, dq):
        """Actual full bridge derivatives with respect to the isometric cuff shape."""
        if self.tau is not None and dq==0 and dp in (1,2):
            edge=self.receiver.parameter_jets(self.height,u,dp)
        elif self.shape_parameters is not None and dp+dq in (1,2):
            edge=self.receiver.parameter_jets(self.height,u,dp,dq)
        else:
            raise ValueError("Require a genuine first or second free-cuff variation")
        out={}
        for a,b in KEYS:
            w=design.base.upper.polynomials(t,a)[:,3:]*self.length**(np.arange(3)-a)
            out[a,b]=np.einsum("tj,juc->tuc",w,edge[:,b],optimize=True)
        return out

    def meridian(self, t):
        t = np.asarray(t, float)
        a = np.pi * smooth(t)
        dsmooth = 30*t*t*(1-t)**2
        ddsmooth = 60*t*(1-t)*(1-2*t)
        si, co = primitive(t)
        # cos(pi S(t)) is odd about one half. Its full integral vanishes.
        co = np.where((t == 0) | (t == 1), 0., co)
        si = np.where(t == 1, SIN_INTEGRAL, si)
        L = self.length
        span = self.inlet_radius - self.inner
        c = span / (L * SIN_INTEGRAL)
        dh = self.inlet_height - self.height
        r = self.inner + span*(1-si/SIN_INTEGRAL)
        z = self.height + L*co + dh*(1-smooth(t))
        v = -c*np.sin(a), np.cos(a) - dh*dsmooth/L
        acc = -c*np.cos(a)*np.pi*dsmooth/L, -np.sin(a)*np.pi*dsmooth/L - dh*ddsmooth/L**2
        return ((r, z), v, acc)

    def left_field(self, t, u, length):
        if length != self.length:
            raise ValueError("Inconsistent actual meridian parameter")
        mer = self.meridian(t)
        origin = self.meridian([0.])
        A = self.left(u)
        # Subtract only the circular reference.  The complete Field adds
        # the actual free cuff, leaving its genuine Hermite shape variation.
        B = cuff.physical_jets(self.height, u, self.family)
        window = self.fraction*length
        x = np.minimum(t/self.fraction, 1.)
        field = {}
        for a, b in KEYS:
            val = cylindrical(*mer[a], u, b)
            # Quintic Hermite differences from the actual inlet.  The
            # correction and its first two radial derivatives vanish at x=1.
            h = design.base.upper.polynomials(x, a)[:, :3] * window**(np.arange(3)-a)
            h[t >= self.fraction] = 0
            delta = np.stack([A[j, b] - cylindrical(*origin[j], u, b)[0] for j in range(3)])
            val += np.einsum("tj,juc->tuc", h, delta, optimize=True)
            # The existing design.Field adds the actual right Hermite table.
            right = design.base.upper.polynomials(t, a)[:, 3:] * length**(np.arange(3)-a)
            field[a, b] = val - np.einsum("tj,juc->tuc", right, B[:, b], optimize=True)
        return field


def physical_observation(ports, t, train_u, test_u):
    mean = design.Field(ports, ports.d, t, train_u, 4, 2, False)
    g = design.mean_metric(mean, None)
    check = design.Field(ports, ports.d, t, test_u, 4, 2, False)
    return observe_field(ports,check,None,g)


def observe_field(ports,check,x,g,reach=.115):
    obs = design.observe(check, x, g, {"L": ports.length})
    P,V,U,A0,B0,D0=(v.reshape(*check.shape,3) for v in check.jets(x,KEYS))
    normal = np.cross(U, V)
    normal /= np.linalg.norm(normal, axis=2)[:, :, None]
    rho = np.linalg.norm(P[:, :, :2], axis=2)
    z = P[:, :, 2]
    w = np.sum(normal[:, :, :2]*P[:, :, :2], axis=2)*(1-ports.center/rho)
    w += normal[:, :, 2]*design.r347_axial(z)
    near = z <= .348
    # Along the normal segment v in [-r,r], the derivative of W(p+vn).n
    # is B + Lambda' n_z^2 - R J^2/rho_v^3. It is always at most 1.
    # The local lower derivative gate and the full DW gate can be used pointwise.
    inner=lambda a,b:np.einsum("...c,...c->...",a,b)
    e,g0,f=inner(V,V),inner(U,U),inner(V,U)
    den=e*g0-f*f
    l,m,n=inner(normal,A0),inner(normal,B0),inner(normal,D0)
    tr=(l*g0+n*e-2*m*f)/den
    curv=abs(tr)/2+np.sqrt(np.maximum(0.,tr*tr/4-(l*n-m*m)/den))
    ik,jk=np.unravel_index(curv.argmax(),curv.shape)
    if abs(float(curv[ik,jk])-obs["k"])>1e-8*max(1.,obs["k"]):
        raise ArithmeticError("Explicit toroidal normal curvature differs from the physical evaluator")
    obs["curvature_peak"]=dict(t=float(check.t[ik]),u=float(check.u[jk]),meridian_normal=float((l/e)[ik,jk]),
                               angular_normal=float((n/g0)[ik,jk]),mixed_normal=float((m/np.sqrt(e*g0))[ik,jk]))
    planar=P[:,:,:2];nh=normal[:,:,:2]
    A=np.sum(planar*nh,axis=2)
    B=np.sum(nh*nh,axis=2)
    v=np.clip(np.divide(-A,B,out=np.zeros_like(A),where=B>0.),-reach,reach)
    rho_v=np.linalg.norm(planar+v[:,:,None]*nh,axis=2)
    J=planar[:,:,0]*nh[:,:,1]-planar[:,:,1]*nh[:,:,0]
    ratio=np.divide(ports.center*J**2,(1+B)*rho_v**3,out=np.full_like(J,np.inf),where=rho_v>0)
    offset_violation=np.minimum((ports.center/2+reach)/rho-1,ratio-1)
    obs["normal_segment_excess"]=float(max(0.,np.max(offset_violation)))
    obs["minimum_offset_radius"]=float(rho_v.min())
    obs["support"] = float(w.min())
    obs["minimum_radius"] = float(rho.min())
    obs["low_height_maximum_radius"] = float(rho[near].max()) if near.any() else 0.
    obs["geometry_violations"] = {key: float(max(value, 0.)) for key, value in {
        "curvature": reach*obs["k"]-1, "support": 1-obs["support"]/reach,
        "tube_offset": obs["normal_segment_excess"],
        "normal_axis": float(1.e-10-rho_v.min()),
        "initial_size": obs["norm"]/1.879-1, "mixed_diameter": obs["mixed"]/3.759-1,
        "low_return_clearance": obs["low_height_maximum_radius"]/.65-1,
        "upper_half_height": -obs["zmin"], "immersion": .015-obs["area"],
    }.items()}
    obs["target_array"] = design.arrsha(g)
    return obs


def seam(ports, u):
    m = design.Field(ports, ports.d, np.array([0., 1.]), u, 4, 2, False)
    left = ports.left(u)
    right = ports.direct_right(u)
    l, r = [], []
    for (a,b), v in zip(KEYS, m.jets(None, KEYS)):
        y = v.reshape(2, len(u), 3)
        l.append(float(np.max(np.linalg.norm(y[0]-left[a,b], axis=1))))
        r.append(float(np.max(np.linalg.norm(y[1]-right[a,b], axis=1))))
    if max(l+r) > 2e-11:
        raise ArithmeticError(("Physical toroidal seam lost", l, r))
    return dict(left=l, right=r)



def position_derivative_check(ports):
    # Convert the position itself from the rotating frame to global XYZ,
    # and differentiate this independent two-dimensional stencil.
    hs, hu = 2e-4, 2e-4
    offset = np.arange(-2,3)
    weights = np.asarray(((0,0,1,0,0),(1,-8,0,8,-1),(-1,16,-30,16,-1)),float)
    weights[1:] /= 12.
    errors = np.zeros(len(KEYS))
    for center, angle in ((.173,.247),(.582,.713),(.931,.985)):
        t = center + hs*offset/ports.length
        u = angle + hu*offset
        m = design.Field(ports,ports.d,t,u,4,2,False)
        jets = [v.reshape(5,5,3) for v in m.jets(None,KEYS)]
        def cartesian(v, direction):
            c, s = np.cos(direction), np.sin(direction)
            return np.stack((c*v[...,0]-s*v[...,1],s*v[...,0]+c*v[...,1],v[...,2]),axis=-1)
        pos = cartesian(jets[KEYS.index((0,0))],u)
        for i,(a,b) in enumerate(KEYS):
            expected = cartesian(jets[i][2,2],angle)
            observed = np.einsum("i,j,ijc->c",weights[a],weights[b],pos)/hs**a/hu**b
            errors[i] = max(errors[i],np.linalg.norm(observed-expected)/max(1.,np.linalg.norm(expected)))
    if errors.max()>3e-5:
        raise ArithmeticError(("Actual return two-jet differs from differentiated position",errors))
    return errors.tolist()

def grid(n, angles, ports, full=False):
    t = np.unique(np.r_[0., 1., ports.fraction, (np.arange(n)+.381)/n])
    train = (np.arange(181)+.5)*np.pi/(3*181)
    period = 2*np.pi if full else np.pi/3
    test = np.unique(np.r_[0., period, (np.arange(angles)+.237)*period/angles,
                           ports.u0, ports.u0+ports.w])
    return t, train, test


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--manifest", type=Path, required=True)
    p.add_argument("--data", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--family", choices=tuple(cuff.FAMILIES), default="wide")
    p.add_argument("--free-cuff",action="store_true",help="Test the two exact isometric shape coordinates of the inner sleeve")
    p.add_argument("--turning-cuff",action="store_true",help="Also screen the exact arc-turn interpolation ending at the whole R351 curve")
    p.add_argument("--expected-donor", default="5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90")
    o = p.parse_args()
    o.out.mkdir(parents=True, exist_ok=False)
    source = inc.IncomingCuts(o.manifest, o.data)
    if source.original.payload_sha != o.expected_donor:
        raise ValueError(("The actual donor does not match the explicitly requested input", source.original.payload_sha))
    rows = []
    axes = np.linspace(0., np.pi/3, 181)
    base_u = (np.arange(181)+.5)*np.pi/(3*181)
    donors={cut:source.at(cut,0) for cut in (.65,.7292,source.end)}
    for cut,donor in donors.items():
        actual = np.concatenate([donor.left(base_u[j:j+96])[0,0] for j in range(0,len(base_u),96)])
        rad = float(np.mean(actual[:,0]))
        height = float(np.mean(actual[:,2]))
        for r in (rad-.035, rad, rad+.035):
            for cuff_z in (.72, .84, .96):
                for fraction in (.44, .68, .88, 1.):
                    field = ReturnPorts(donor, r, height, cuff_z, fraction, o.family)
                    obs = physical_observation(field, *grid(37, 59, field))
                    row = dict(cut=cut, inlet_radius=r, inlet_height=height, cuff_height=cuff_z,
                               fraction=fraction, physical_length=field.length, coarse=obs)
                    row["loss"] = max(obs["geometry_violations"].values())
                    rows.append(row)
    if o.free_cuff or o.turning_cuff:
        if o.family!="wide":
            raise ValueError("Only the proved wide free-cuff family is registered")
        # Select base placements first, then compare all 15 genuine cuff
        # shapes on exactly the same coarse physical observer at each.
        parents=sorted(rows,key=lambda x:(x["loss"],x["coarse"]["gram"]))[:12]
        shaped=[]
        for row in parents:
            inputs=[]
            if o.free_cuff:
                inputs.extend(((pp,qq),None) for pp in (-.14,-.07,0.,.07,.14) for qq in (-.02,0.,.02))
            if o.turning_cuff:
                inputs.extend((None,tau) for tau in (0.,.2,.4,.6,.8,1.))
            for shape,tau in inputs:
                trial=ReturnPorts(donors[row["cut"]],row["inlet_radius"],row["inlet_height"],
                                  row["cuff_height"],row["fraction"],o.family,shape,tau)
                obs=physical_observation(trial,*grid(37,59,trial))
                shaped.append(dict(row,shape=shape,tau=tau,coarse=obs,loss=max(obs["geometry_violations"].values())))
        rows=shaped
    def physical(row):
        return ReturnPorts(donors[row["cut"]],row["inlet_radius"],row["inlet_height"],
                           row["cuff_height"],row["fraction"],o.family,row.get("shape"),row.get("tau"))
    final = []
    order=sorted(rows, key=lambda x: (x["loss"],x["coarse"]["gram"]))
    choices=order[:8]
    if o.turning_cuff:
        for group in ([r for r in order if r.get("tau")==1.], [r for r in order if r.get("shape") is not None]):
            if group and group[0] not in choices:choices.append(group[0])
    for r in choices:
        field = physical(r)
        obs = physical_observation(field, *grid(139, 631, field, full=True))
        row = dict(r, fine=obs, seams=seam(field, axes))
        final.append(row)
    final.sort(key=lambda x: (max(x["fine"]["geometry_violations"].values()),x["fine"]["gram"]))
    picked=final[0]
    field=physical(picked)
    picked["position_stencil_six_relative"]=position_derivative_check(field)
    if picked.get("shape") is not None:
        p0,q0=picked["shape"]
        e=2.**-16
        tcheck=np.array([0.,.17,.53,.88,1.])
        ucheck=np.linspace(0.,2*np.pi/3,21,endpoint=False)
        error=[]
        for k,(dp,dq) in enumerate(((1,0),(0,1))):
            direction=-1 if ((p0,q0)[k]>0) else 1
            jets=[]
            for step in (0.,1.,2.):
                a=physical(dict(picked,shape=[p0+direction*step*e*dp,q0+direction*step*e*dq]))
                m=design.Field(a,a.d,tcheck,ucheck,4,2,False)
                jets.append(m.jets(None,KEYS))
            exact=field.shape_column(tcheck,ucheck,dp,dq)
            error.append(max(float(np.max(np.abs(direction*(-3*j0+4*j1-j2)/(2*e)-exact[key].reshape(-1,3))))
                             for key,j0,j1,j2 in zip(KEYS,*jets)))
        if max(error)>3e-7:raise ArithmeticError(("Free-cuff physical columns or reference cancellation",error))
        picked["actual_shape_two_column_fd"]=error
        picked["zero_shape_same_placement"]=physical_observation(physical(dict(picked,shape=[0.,0.])),*grid(139,631,field,full=True))
    if picked.get("tau") is not None:
        tcheck=np.array([0.,.17,.53,.88,1.]); ucheck=np.linspace(0.,2*np.pi/3,21,endpoint=False)
        tau=picked["tau"];h=2.**-16;direction=1 if tau<.5 else -1
        samples=[]
        for k in (0.,1.,2.):
            a=physical(dict(picked,tau=tau+k*h*direction))
            m=design.Field(a,a.d,tcheck,ucheck,4,2,False)
            samples.append(m.jets(None,KEYS))
        column=field.shape_column(tcheck,ucheck,1,0)
        err=max(float(np.max(abs(direction*(-3*j0+4*j1-j2)/(2*h)-column[key].reshape(-1,3))))
                for key,j0,j1,j2 in zip(KEYS,*samples))
        if err>3e-7:raise ArithmeticError(("Actual whole-curve variation",err))
        picked["actual_turning_column_fd"]=err
        picked["zero_turning_same_placement"]=physical_observation(physical(dict(picked,tau=0.)),*grid(139,631,field,full=True))
    rec = dict(input=source.original.payload_sha,free_cuff=o.free_cuff,turning_cuff=o.turning_cuff,
               turning_source=inc.core.arc.hashfile(Path(turning.__file__)),free_source=inc.core.arc.hashfile(Path(free.__file__)),manifest=inc.core.arc.hashfile(o.manifest),
               source_sha=inc.core.arc.hashfile(Path(__file__)),cuff_sha=inc.core.arc.hashfile(Path(cuff.__file__)),
               family=o.family, sampled_coarse=rows, independent_full_angles=final,
               metric="candidate-specific 181-angle induced means; no frozen bridge metric")
    raw = (json.dumps(rec,allow_nan=False,sort_keys=True,separators=(",",":"))+"\n").encode()
    (o.out/"return-screen.json").write_bytes(raw)
    print(json.dumps(dict(stage="genuine_toroidal_return_screen",case_count=len(rows),independent=len(final),
                          receipt=hashlib.sha256(raw).hexdigest(),actual=final[0]),allow_nan=False),flush=True)


if __name__ == "__main__":
    main()
