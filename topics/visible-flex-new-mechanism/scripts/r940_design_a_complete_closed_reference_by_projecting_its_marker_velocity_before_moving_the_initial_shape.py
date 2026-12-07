"""Choose the full initial shape after eliminating the smooth material velocity.

Use the analytic entropy reference's physical six-jets. The eight material
positions, their velocities and their accelerations are fixed independently.
Only the initial shape varies during the outer search.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.sparse import block_diag, diags, hstack, vstack
from scipy.spatial import ConvexHull, cKDTree
from scipy.spatial.distance import pdist

from r940_parameterize_the_entire_closed_surface_by_smooth_ambient_partitions_and_exact_material_markers import (
    WholeAmbientBasis, ExactMarkerSpace,
)


def spectral_targets(z, times):
    ring = z["original_ring"]
    ids = z["material_marker_ids"]
    modes = np.fft.fftfreq(len(ring), 1 / len(ring))
    fourier = np.fft.fft(ring, axis=0) / len(ring)
    angle = 2 * np.pi * ids / len(ring)
    generator = np.array([[0., 1., 0.], [-1., 0., 0.], [0., 0., 0.]])
    states = []
    for t in times:
        c, s = np.cos(t), np.sin(t)
        rot = np.array([[c, s, 0.], [-s, c, 0.], [0., 0., 1.]])
        phase = np.exp(1j * (angle[:, None] + t) * modes)
        raw = [(phase @ ((1j * modes[:, None])**j * fourier)).real for j in range(3)]
        states.append(np.stack([raw[0] @ rot.T,
            (raw[1] + raw[0] @ generator.T) @ rot.T,
            (raw[2] + 2 * raw[1] @ generator.T + raw[0] @ generator.T @ generator.T) @ rot.T]))
    return np.stack(states)


def inner_geometry(Y):
    tangents = Y[:, 1:3]
    gram = tangents @ tangents.transpose(0, 2, 1)
    white = np.linalg.inv(np.linalg.cholesky(gram))
    return tangents, white, white @ tangents


def physical_geometry(Y, radius):
    tangents, white, orth = inner_geometry(Y)
    normal = np.cross(orth[:, 0], orth[:, 1])
    b = np.einsum("nki,ni->nk", Y[:, 3:6], normal)[:, [0, 1, 1, 2]].reshape(-1, 2, 2)
    curvature = np.linalg.eigvalsh(white @ b @ white.transpose(0, 2, 1))
    pos = Y[:, 0]
    inside, outside = pos - radius * normal, pos + radius * normal
    gap, ids = cKDTree(inside).query(outside)
    pick = int(np.argmin(gap))
    hull = ConvexHull(inside).vertices
    incr = float(pdist(inside[hull]).max() + 2 * radius)
    area = np.linalg.norm(np.cross(tangents[:, 0], tangents[:, 1]), axis=1)
    return dict(curvature=float(abs(curvature).max()), minimum_area=float(area.min()),
                opposite_margin=float(gap[pick] - 2 * radius), closest_pair=[pick, int(ids[pick])],
                inward_ball_diameter=incr, hull_vertices=len(hull))


def physical_strain(Y, V):
    _, white, orth = inner_geometry(Y)
    v = white @ V[:, 1:3]
    B = orth @ v.transpose(0, 2, 1)
    strain = B + B.transpose(0, 2, 1)
    return strain, np.linalg.eigvalsh(strain)


class ProjectedShape:
    def __init__(self, z, rho, marker_motion=spectral_targets):
        self.W = z["reference_six"]
        self.ids = z["work_ids"]
        self.rho = rho
        opts = dict(origin=z["basis_origin"], linear_scale=float(z["basis_linear_scale"]),
                    background=float(z["basis_background"]))
        centers = z["basis_centers"]
        def basis(w):
            return WholeAmbientBasis(w, centers, float(z["basis_support"]), **opts)
        self.all = basis(self.W)
        self.train = basis(self.W[self.ids])
        self.space = ExactMarkerSpace(basis(z["marker_reference"]), z["coefficient_scales"])
        self.k = self.all.size
        self.kinematics = marker_motion
        self.target = marker_motion(z, [0.])[0]
        self.initial = self.space.lift(self.target[0])
        self.constraints = block_diag([self.space.M] * 3).toarray()
        self.n = len(self.ids)
        self.reg = sum(weight * (self.train.matrices[j].T @ self.train.matrices[j])
                       for j, weight in ((3, 1.), (4, 2.), (5, 1.)))
        distance, self.near = cKDTree(centers).query(centers, k=35)
        self.smooth = np.exp(-(distance / float(z["basis_support"]))**2)
        self.smooth /= self.smooth.sum(axis=1)[:, None]

    def operators(self, Y, regularization):
        M1, M2 = self.train.matrices[1:3]
        tangents, white, orth = inner_geometry(Y)
        C1 = diags(white[:, 0, 0]) @ M1
        C2 = diags(white[:, 1, 0]) @ M1 + diags(white[:, 1, 1]) @ M2
        blocks = []
        for i in range(3):
            t1 = diags(orth[:, 0, i])
            t2 = diags(orth[:, 1, i])
            blocks.append(vstack((2*t1@C1, np.sqrt(2.)*(t1@C2+t2@C1), 2*t2@C2)))
        A = hstack(blocks, format="csr")
        # The ridge fixes the redundant partition and affine gauges. It uses
        # the coefficients of the physical velocity, not a shape-dependent norm.
        ridge = 1e-7
        K = (A.T @ A + regularization * block_diag([self.reg]*3)).toarray()
        K.flat[::len(K)+1] += ridge * self.n
        factor = cho_factor(K, check_finite=False)
        R = cho_solve(factor, self.constraints.T, check_finite=False)
        gram = self.constraints @ R
        def solve(rhs, values):
            unc = cho_solve(factor, rhs, check_finite=False)
            correction = np.linalg.solve(gram, values.T.ravel() - self.constraints @ unc)
            flat = unc + R @ correction
            stat = np.max(abs((K @ flat - rhs) - self.constraints.T @ correction))
            return flat.reshape(3, self.k).T, float(stat)
        return A, solve

    def evaluate(self, C, regularization, acceleration=False):
        Y = self.W[self.ids] + self.train.eval(C)
        A, solve = self.operators(Y, regularization)
        Vc, stat = solve(np.zeros(3*self.k), self.target[1])
        V = self.train.eval(Vc)
        strain, eig = physical_strain(Y, V)
        mem = float(np.sum(strain**2)/(2*self.n))
        smooth = float(np.sum(Vc * (self.reg @ Vc))/(2*self.n))
        objective = mem + regularization*smooth + 0.5e-7*np.sum(Vc**2)
        T, white, _ = inner_geometry(Y)
        inv = white.transpose(0, 2, 1) @ white
        v = V[:, 1:3]
        raw = T @ v.transpose(0, 2, 1) + v @ T.transpose(0, 2, 1)
        g1 = inv @ raw @ inv
        g2 = g1 @ raw @ inv
        loads = np.zeros_like(Y)
        loads[:, 1:3] = 2*(g1 @ v - g2 @ T)/self.n
        gradient = self.space.transpose(self.train.transpose(loads))
        info = dict(objective=float(objective), membrane=mem, reference_hessian_cost=smooth,
                    velocity_stationarity=stat, peak=float(np.max(abs(eig))),
                    first_rms=float(np.sqrt(2*mem)), shape_marker_error=float(np.max(abs(
                      self.space.reference + self.space.M @ C - self.target[0]))),
                    velocity_marker_error=float(np.max(abs(self.space.M @ Vc-self.target[1]))))
        Ac = None
        if acceleration:
            vw = white @ v
            rhs2 = -2*(vw @ vw.transpose(0, 2, 1))
            b = np.r_[rhs2[:, 0, 0], np.sqrt(2.)*rhs2[:, 0, 1], rhs2[:, 1, 1]]
            Ac, stat2 = solve(A.T @ b, self.target[2])
            info["acceleration_stationarity"] = stat2
        return info, gradient, Vc, Ac

    def candidates(self, grad):
        g = grad / max(np.linalg.norm(grad), 1e-30)
        options = [g.copy()]
        for n in (1, 3, 8):
            x = g.copy()
            for _ in range(n):
                x[4:-1] = np.einsum("ij,ijc->ic", self.smooth, x[4:-1][self.near])
            options.append(x)
        options.append(np.c_[g[:,0], 0*g[:,1], 0*g[:,2]])
        options.append(np.c_[0*g[:,0], g[:,1], g[:,2]])
        return [self.space.variation(-x) for x in options]

    def feasible(self, g, base):
        return (g["minimum_area"]>.82 and g["curvature"]<1/self.rho and
                g["opposite_margin"]>=min(-5e-10,base["opposite_margin"]-3e-11) and
                g["inward_ball_diameter"]<10*self.rho)


def certify_trial_samples(model, C, Vc, Ac, z, root, label):
    Y = model.W + model.all.eval(C)
    V = model.all.eval(Vc)
    A = model.all.eval(Ac)
    strain, eig = physical_strain(Y, V)
    _, white, orth = inner_geometry(Y)
    vv = white @ V[:, 1:3]
    aa = white @ A[:, 1:3]
    b = aa @ orth.transpose(0, 2, 1)
    second = b+b.transpose(0, 2, 1)+2*(vv @ vv.transpose(0, 2, 1))
    H = np.linalg.norm(V[:, 3:6], axis=2)
    fields = dict(initial_six=Y, first_velocity_six=V, acceleration_six=A,
                  first_strain=strain, second_strain=second, shape_coeff=C,
                  velocity_coeff=Vc, acceleration_coeff=Ac, training_ids=model.ids)
    report = dict(label=label, initial_geometry=physical_geometry(Y,model.rho),
                  first_peak=float(abs(eig).max()), first_rms=float(np.sqrt(np.sum(strain**2)/len(Y))),
                  velocity_peak=float(np.linalg.norm(V[:, 0],axis=1).max()),
                  first_reference_hessian_max=float(H.max()),
                  second_peak=float(abs(np.linalg.eigvalsh(second)).max()),
                  second_rms=float(np.sqrt(np.sum(second**2)/len(Y))), finite=[])
    times=[.001,.005,.01,.025,.05]
    targets=model.kinematics(z,times)
    for i,t in enumerate(times):
        Ct=C+t*Vc+t*t*Ac/2
        missed=targets[i,0]-(model.space.reference+model.space.M@Ct)
        Ct+=model.space.lift(model.space.reference+missed)
        Z=model.W+model.all.eval(Ct)
        tangent=white @ Z[:,1:3]
        gram=tangent@tangent.transpose(0,2,1)-np.eye(2)
        entry=dict(time=t, true_gram_spectral_max=float(abs(np.linalg.eigvalsh(gram)).max()),
                  true_gram_rms=float(np.sqrt(np.sum(gram**2)/len(gram))),
                  maximum_marker_error=float(np.max(abs(model.space.reference+model.space.M@Ct-targets[i,0]))),
                  geometry=physical_geometry(Z,model.rho))
        fields["coeff_time_"+str(i)]=Ct
        report["finite"].append(entry)
    np.savez_compressed(root/(label+"-whole-shape-first-speed-and-acceleration.npz"),**fields)
    return report


def main(input_dir, output_dir):
    output_dir=Path(output_dir)
    output_dir.mkdir(parents=True,exist_ok=True)
    fname=next(Path(input_dir).rglob("actual-analytic-complete-closed-reference-and-material-markers.npz"))
    data=np.load(fname)
    model=ProjectedShape(data,.815)
    Y0=model.W+model.all.eval(model.initial)
    base=physical_geometry(Y0,model.rho)
    C=model.initial.copy()
    history=[]
    rng=np.random.default_rng(9402026)
    audits=[]
    states=[]
    for stage,mu in enumerate([.001,.0001]):
        info,gradient,Vc,Ac=model.evaluate(C,mu,True)
        state=certify_trial_samples(model,C,Vc,Ac,data,output_dir,"stage"+str(stage)+"-initial")
        states.append(state)
        print("FULL_STATE",json.dumps(state),flush=True)
        for j in range(2):
            direction=model.space.project(rng.normal(size=gradient.shape))
            direction/=np.linalg.norm(direction)
            dc=model.space.variation(direction)
            pred=float(np.sum(gradient*direction))
            step=.0001
            plus=model.evaluate(C+step*dc,mu)[0]["objective"]
            minus=model.evaluate(C-step*dc,mu)[0]["objective"]
            fd=(plus-minus)/(2*step)
            item=dict(stage=stage,predicted=pred,finite_difference=fd,absolute_error=abs(fd-pred))
            if abs(fd-pred)>2e-7*max(1,abs(pred)):
                raise ArithmeticError("shape envelope derivative disagrees with independently resolved velocities: "+str(item))
            audits.append(item)
        for iteration in range(10):
            Y=model.W+model.all.eval(C)
            feasible=[]
            # The full differentiable geometry is independently recomputed on
            # all 5008 feet, including points held out of the strain fit.
            for j,dC in enumerate(model.candidates(gradient)):
                field=model.all.eval(dC)
                amp=max(np.linalg.norm(field[:,0],axis=1).max(),1.e-15)
                dC=dC/amp
                field=field/amp
                accepted=None
                for k in range(16):
                    step=.045*.55**k
                    g=physical_geometry(Y+step*field,model.rho)
                    if model.feasible(g,base):
                        accepted=(step,g)
                        break
                if accepted is None:
                    continue
                step,g=accepted
                candidate=C+step*dC
                cur=model.evaluate(candidate,mu)
                if cur[0]["objective"]>=info["objective"]:
                    # Shape feasibility alone does not imply a reduced descent.
                    step/=4
                    candidate=C+step*dC
                    cur=model.evaluate(candidate,mu)
                    g=physical_geometry(Y+step*field,model.rho)
                if cur[0]["objective"]<info["objective"] and model.feasible(g,base):
                    feasible.append((cur[0]["objective"],candidate,cur,dC,j,step,g))
            if not feasible:
                history.append(dict(stage=stage,iteration=iteration,stop="no verified descent in the tested directions"))
                break
            best=min(feasible,key=lambda item:item[0])
            _,C,values,_,j,step,g=best
            info,gradient,Vc,Ac=values
            entry=dict(stage=stage,iteration=iteration,direction=j,displacement_scale=step,
                       geometry=g,fit=info)
            history.append(entry)
            print("ACTUAL_REDUCED_STEP",json.dumps(entry),flush=True)
            if step<3e-5:
                break
        info,gradient,Vc,Ac=model.evaluate(C,mu,True)
        state=certify_trial_samples(model,C,Vc,Ac,data,output_dir,"stage"+str(stage)+"-final")
        states.append(state)
        print("FULL_STATE",json.dumps(state),flush=True)
    summary=dict(rho=model.rho,work=len(model.ids),whole=len(model.W),base=base,
                 audits=audits,states=states,history=history,keeps_entire_native_patch=False)
    (output_dir/"reduced-initial-shape-and-velocity-summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print("SHAPE_SUMMARY",json.dumps(dict(audits=audits,base=base,work=len(model.ids),whole=len(model.W))),flush=True)


if __name__=="__main__":
    main(*sys.argv[1:])
