"""First whole-metric readings of a finite-curvature-spectrum thick closed carrier.

This is a new physical object. It is neither the old bff waist nor an old
warped-metric cap. The support has precisely 22 nonconstant even Fourier
terms. A true smooth convex core, its parallel surface, the entire negative
ring and the true middle waist are all constructed before the Green solve.
Only the mesh/elliptic readings here are numerical evidence.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import time
import traceback

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.sparse.linalg import spsolve

import r938_read_the_three_saved_wide_metrics_in_bipolar_Green_coordinates as green


def number(s):
    return float(Fraction(s))


class Carrier:
    def __init__(self, parameters, quadrature):
        self.par = parameters
        self.r0 = number(parameters["waist_radius"])
        self.R = number(parameters["parallel_radius"])
        self.half = number(parameters["belt_half_height"])
        self.ring = number(parameters["ring_height"])
        self.bulge = number(parameters["ring_bulge"])
        self.delta = number(parameters["flat_step_width"])
        self.top = number(parameters["core_half_height"])
        self.a0 = number(parameters["round_core_offset"])
        self.c0 = number(parameters["round_core_quadratic"])
        self.eps = number(parameters["convex_max_half_width"])
        self.tf = self.top/(1-self.a0)
        m = int(parameters["Fejer_order"])
        weights = np.r_[np.arange(1, m), m, np.arange(m-1, 0, -1)]
        square = np.convolve(weights, weights)
        center = 2*(m-1)
        self.integer_autocorrelation = square[center:].copy()
        self.denominator = int(square[center])
        self.freq = 2*np.arange(1, len(self.integer_autocorrelation))
        rr = Fraction(parameters["waist_radius"])
        rho = [2*(1-rr)*int(x)*(-1)**k/Fraction(self.denominator)
               for k, x in enumerate(self.integer_autocorrelation[1:], 1)]
        self.rho = np.array([float(x) for x in rho])
        self.h = np.array([float(v/(1-int(k)**2)) for v, k in zip(rho, self.freq)])
        self.nodes, self.weights = leggauss(quadrature)
        if m != 12 or self.denominator != 1156 or self.freq[-1] != 44:
            raise ValueError("Different exact finite-spectrum waist")
        if not self.r0 > self.R > 0 or not 0 < self.eps < self.a0/4:
            raise ValueError("Invalid smooth convex core parameters")

    @staticmethod
    def step(x):
        x = np.asarray(x, float)
        out = np.zeros_like(x)
        out[x >= 1] = 1.
        use = (x > 0) & (x < 1)
        if np.any(use):
            z = 1/(1-x[use])-1/x[use]
            pos = z >= 0
            v = np.empty_like(z)
            v[pos] = 1/(1+np.exp(-z[pos]))
            ez = np.exp(z[~pos])
            v[~pos] = ez/(1+ez)
            out[use] = v
        return out

    def integral_step(self, x):
        """The defining integral, with exact affine continuation after 1."""
        x = np.asarray(x, float)
        out = np.maximum(0., x-.5)
        out[x <= 0] = 0.
        use = (x > 0) & (x < 1)
        if np.any(use):
            a = x[use]
            sites = a[:, None]*(self.nodes[None, :]+1)/2
            out[use] = a/2*(self.step(sites)@self.weights)
        return out

    def f(self, a):
        return self.delta*self.integral_step(np.asarray(a)/self.delta)

    def waist(self, theta):
        theta = np.asarray(theta)
        phase = theta[..., None]*self.freq
        h = 1+np.cos(phase)@self.h
        ht = -np.sin(phase)@(self.h*self.freq)
        rho = 1+np.cos(phase)@self.rho
        n = np.stack((np.cos(theta), np.sin(theta)), axis=-1)
        tang = np.stack((-np.sin(theta), np.cos(theta)), axis=-1)
        point = h[..., None]*n+ht[..., None]*tang
        core = point-self.R*n
        return point, core, h-self.R, rho, n

    def angles(self, n, rays):
        """Resolve both the waist normal angle and every inner core ray."""
        if n % 4 or rays % 4:
            raise ValueError("Missing true mirror axes")
        target = np.pi/2*np.arange(1, rays//4)/(rays//4)
        left = np.zeros_like(target)
        right = np.full_like(target, np.pi/2)
        for _ in range(58):
            mid = (left+right)/2
            core = self.waist(mid)[1]
            angle = np.arctan2(core[:, 1], core[:, 0])
            choose = angle < target
            left = np.where(choose, mid, left)
            right = np.where(choose, right, mid)
        q = np.sort(np.r_[np.linspace(0, np.pi/2, n//4+1), (left+right)/2])
        q = q[np.r_[True, np.diff(q) > 2e-13]]
        q[0] = 0.; q[-1] = np.pi/2
        theta = np.r_[q[:-1], np.pi-q[:0:-1], np.pi+q[:-1], 2*np.pi-q[:0:-1]]
        if np.min(np.diff(theta)) <= 0 or len(theta) % 4:
            raise ArithmeticError("Nonincreasing symmetric angular mesh")
        return theta

    def smooth_max(self, a, norm2):
        gauge = self.f(a)
        parabola = self.a0+self.c0*a*a*norm2
        difference = gauge-parabola
        xi = (difference+self.eps)/(2*self.eps)
        weight = self.step(xi)
        lift = np.where(difference >= self.eps, difference, 0.)
        use = (difference > -self.eps) & (difference < self.eps)
        if np.any(use):
            lift[use] = 2*self.eps*self.integral_step(xi[use])
        return parabola+lift, weight

    def level(self, c, core, support, normal):
        """A complete physical horizontal core section G(x)=c."""
        norm2 = np.sum(core*core, axis=-1)
        upper = np.minimum(np.full(len(core), c+self.delta/2),
                           np.sqrt(max(0., c-self.a0)/(self.c0*norm2)))
        value, weight = self.smooth_max(upper, norm2)
        live = (value > c+4*np.finfo(float).eps)
        alpha = upper.copy()
        if np.any(live):
            lo = np.zeros(np.count_nonzero(live))
            hi = upper[live].copy()
            ns = norm2[live]
            for _ in range(56):
                mid = (lo+hi)/2
                g, _ = self.smooth_max(mid, ns)
                below = g < c
                lo = np.where(below, mid, lo)
                hi = np.where(below, hi, mid)
            alpha[live] = (lo+hi)/2
        value, weight = self.smooth_max(alpha, norm2)
        x = alpha[:, None]*core
        grad = (weight*self.step(alpha/self.delta)/support)[:, None]*normal
        grad += (1-weight)[:, None]*(2*self.c0*x)
        vertical = np.full(len(core), 1/self.tf)
        N = np.column_stack((grad, vertical))
        N /= green.norm(N)[:, None]
        X = np.column_stack((x, np.full(len(core), self.tf*(1-c))))
        X += self.R*N
        X[:, 2] += self.half+self.ring
        return X, N, float(np.max(abs(value-c))), bool(np.all(weight == 0.))

    def mesh(self, opt):
        theta = self.angles(opt["normal_angles"], opt["core_ray_angles"])
        gamma, core, support, rho, normal = self.waist(theta)
        if np.min(support) <= 0 or np.min(rho-self.R) <= 0:
            raise ArithmeticError("The true planar inner parallel lost positive curvature")
        X = []; N = []; kind = []
        for z in np.linspace(0, self.half, 5):
            X.append(np.column_stack((gamma, np.full(len(theta), z))))
            N.append(np.column_stack((normal, np.zeros(len(theta)))))
            kind.append("waist")
        for z in np.linspace(0, self.ring, opt["ring_rows"]+1)[1:]:
            s = np.pi*z/self.ring
            b = self.bulge*np.sin(s)**4
            bz = 4*np.pi/self.ring*self.bulge*np.sin(s)**3*np.cos(s)
            X.append(np.column_stack((gamma+b*normal, np.full(len(theta), self.half+z))))
            nn = np.column_stack((normal, np.full(len(theta), -bz)))
            N.append(nn/green.norm(nn)[:, None]); kind.append("ring")
        # Resolve the complete change from a horizontal equatorial normal to
        # the normal of the straight part of the convex core, for every angle.
        for beta in self.delta*np.linspace(0, 1, opt["equatorial_rows"]+1)[1:]:
            a = float(1-self.f(np.array([beta]))[0])
            nn = np.column_stack((normal/support[:, None],
                                  np.full(len(theta), self.step(np.array([beta/self.delta]))[0]/self.tf)))
            nn /= green.norm(nn)[:, None]
            xx = np.column_stack((a*core, np.full(len(theta), self.tf*beta)))+self.R*nn
            xx[:, 2] += self.half+self.ring
            X.append(xx); N.append(nn); kind.append("equatorial-core")
        # c=G(x) is the real convex horizontal-section value. Its small-level
        # region is a truly rotational paraboloid, not a nominal polar formula.
        hi = 1-self.delta
        grid = self.a0+(hi-self.a0)*np.linspace(0, 1, opt["core_rows"]+1)**2
        low = self.a0+np.geomspace(1e-8, .015, opt["round_rows"])
        cs = np.unique(np.r_[grid[1:-1], low[(low>self.a0)&(low<hi)]])[::-1]
        worst = 0.; round_levels = []
        for c in cs:
            xx, nn, err, round_disk = self.level(float(c), core, support, normal)
            worst = max(worst, err)
            X.append(xx); N.append(nn); kind.append("regular-core")
            if round_disk:
                round_levels.append(dict(c=float(c),minimum_horizontal_radius=float(green.norm(xx[:, :2]).min()),
                                         maximum_horizontal_radius=float(green.norm(xx[:, :2]).max())))
        rings = np.asarray(X); normals = np.asarray(N)
        pole = np.array([0., 0., self.half+self.ring+self.top+self.R])
        points = np.vstack((rings.reshape(-1, 3), pole))
        point_normals = np.vstack((normals.reshape(-1, 3), [0., 0., 1.]))
        faces = green.mesh_faces(len(rings), len(theta))
        _, _, axis_h, _, _ = self.waist(np.array([0., np.pi/2]))
        return dict(theta=theta, X=rings, normals=point_normals, points=points,
                    faces=faces, kind=np.array(kind), pole=pole,
                    geometry=dict(vertices=len(points),triangles=len(faces),rings=len(rings),angles=len(theta),
                     maximum_core_level_residual=worst,
                     smallest_sampled_inner_support=float(support.min()),
                     smallest_sampled_waist_curvature_radius=float(rho.min()),
                     largest_sampled_waist_curvature_radius=float(rho.max()),
                     A=float(axis_h[0]+self.R),B=float(axis_h[1]+self.R),
                     true_axis_half_chord_difference=float(axis_h[0]-axis_h[1]),
                     twice_sampled_origin_radius=float(2*green.norm(points).max()),
                     convex_core_round_section_count=len(round_levels),
                     outermost_sampled_entire_round_section=round_levels[0] if round_levels else None,
                     pole_height=float(pole[2]),not_a_new_isometric_solution=True))


def reading(mesh, out, index, cfg):
    points=mesh["points"]; faces=mesh["faces"]; normals=mesh["normals"]
    n=len(mesh["theta"]); nr=len(mesh["X"])
    K, basis, area=green.matrix(points,faces)
    free=np.arange(n,len(points)); rhs=np.zeros(len(free)); rhs[-1]=-2*np.pi
    H=np.zeros(len(points)); H[free]=spsolve(K[free][:,free],rhs)
    reaction=K@H
    if not np.isfinite(H).all():
        raise ArithmeticError("Nonfinite bipolar Green solution")
    grad=np.einsum("fa,fai->fi",H[faces],basis); Qface=np.sum(grad*grad,axis=1)
    acc=np.zeros_like(points); mass=np.zeros(len(points))
    for j in range(3):
        np.add.at(acc,faces[:,j],area[:,None]*grad); np.add.at(mass,faces[:,j],area)
    avg=acc/mass[:,None]
    avg-=np.sum(avg*normals,axis=1)[:,None]*normals
    Qnode=np.sum(avg*avg,axis=1)
    rings=H[:-1].reshape(nr,n)
    mirror=max(float(np.max(abs(rings-rings[:,(-np.arange(n))%n]))),
               float(np.max(abs(rings-np.roll(rings,n//2,axis=1)))))
    last=nr-3; cut=float(np.max(rings[last]))
    allowed=np.all(faces<=(last+1)*n-1,axis=1)
    af=faces[allowed]; values=H[af]
    bands=[("full_resolved_band",cut)]
    bands += [("H_from_minus_"+str(w),-w) for w in cfg["H_bands"] if -w>=cut]
    sweep=green.face_level_sweep(values,Qface[allowed],cut,bands)
    levels=np.unique(np.r_[np.linspace(cut+1e-8,-1e-8,cfg["level_samples"]),
                          [v["H"] for v in sweep.values() if v is not None]])
    recovered=[]
    for level in levels:
        v=green.recovered_level(values,Qnode[af],float(level))
        if v is not None: recovered.append(v)
    recovered_bands={}
    for name,edge in bands:
        live=[v for v in recovered if v["H"]>=edge]
        recovered_bands[name]=max(live,key=lambda v:v["log_oscillation"]) if live else None
    field=green.save_npz(out/f"new-fejer-round-cap-Green-{index}.npz",
        H=H,point_Q=Qnode,face_Q=Qface,face_area=area,
        level_H=np.array([v["H"] for v in recovered]),
        level_oscillation=np.array([v["log_oscillation"] for v in recovered]),
        face_band=np.array(cut))
    return dict(new_scalar_Green_solves=1,
        free_equation_max_residual=float(np.max(abs(reaction[free]-rhs))),
        equatorial_flux=float(reaction[:n].sum()),
        flux_error=float(abs(reaction[:n].sum()-2*np.pi)),mirror_departure=mirror,
        pole_H=float(H[-1]),full_resolved_H_range=[cut,0.],
        maximum_forward_parameter_H_difference=float(np.diff(rings,axis=0).max()),
        minimum_triangle_twice_area=float(2*area.min()),
        piecewise_flat_FE_level_sweep=sweep,
        projected_area_gradient_readings_at_sampled_levels=recovered_bands,
        omitted_polar_rows=2,fields=field,
        continuum_uniformization_or_metric_error_certified=False,
        complete_polar_disk_uniform_error_certified=False)


def main():
    p=argparse.ArgumentParser()
    for key in ("config","out"): p.add_argument("--"+key,type=Path,required=True)
    a=p.parse_args(); cfg=json.loads(a.config.read_bytes()); out=a.out;out.mkdir(parents=True,exist_ok=True)
    tic=time.perf_counter_ns()
    doc=dict(status="entered",object="new finite Fejer-square waist with the true smooth convex round-pole core and entire negative ring",
        original_bff_object_repeated=False,old_Green_solves=0,old_PDE_steps=0,old_fits=0,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        configuration_sha256=hashlib.sha256(a.config.read_bytes()).hexdigest(),parameters=cfg["parameters"],levels=[])
    def save():
        doc["contained_ns"]=time.perf_counter_ns()-tic
        green.save_json(out/"summary.json",doc)
    save()
    try:
        for i,opt in enumerate(cfg["levels"]):
            row=dict(settings=opt,status="entered");doc["levels"].append(row);save()
            shape=Carrier(cfg["parameters"],opt["quadrature"]); mesh=shape.mesh(opt)
            row["geometry"]=mesh["geometry"]
            row["position"]=green.save_npz(out/f"new-fejer-round-cap-position-{i}.npz",
                points=mesh["points"],faces=mesh["faces"],normals=mesh["normals"],
                theta=mesh["theta"],ring_kind=mesh["kind"],
                rho_coefficients=shape.rho,support_coefficients=shape.h,
                exact_integer_kernel_coefficients=shape.integer_autocorrelation,
                exact_kernel_denominator=np.array(shape.denominator),parameters_json=np.array(json.dumps(cfg["parameters"])))
            save()
            row["Green"]=reading(mesh,out,i,cfg);row["status"]="complete";save()
            print("NEW_WHOLE_FEJER_METRIC",i,json.dumps(row,allow_nan=False),flush=True)
            del mesh
        doc["status"]="three new whole geometric carriers measured on one fixed smooth definition";save()
    except Exception as exc:
        doc.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":
    main()
