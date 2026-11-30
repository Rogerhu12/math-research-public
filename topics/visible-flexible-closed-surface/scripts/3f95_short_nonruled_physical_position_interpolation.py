"""Interpolate complete physical 73be positions while carrying the full planar grip rigidly."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("nonruled_states", HERE / "3f95_short_nonruled_continuous_phase_positions.py")
states = importlib.util.module_from_spec(spec)
spec.loader.exec_module(states)
N, C, D = states.N, states.C, states.D


def anchors(path, n):
    result = {}
    for line in path.read_text().splitlines():
        if '"stage": "genuine_shifted_height_position"' not in line:
            continue
        event = json.loads(line[line.index("{"):])
        digest = event["sha"]
        if digest not in states.CHILD:
            continue
        k = states.CHILD.index(digest)
        control = np.array(event["controls"], dtype="<f8")
        if event["t"] != np.linspace(0., np.pi, 17)[k] or control.shape != (n, 3) or N.sha(control) != digest:
            raise ArithmeticError("historical 17-phase position identity")
        result[k] = control
    if set(result) != set(range(17)):
        raise ArithmeticError("all seventeen accepted states are required")
    return result


def taper(x, flat, end):
    """The quintic equals one on the closed central interval and zero past the outer endpoints."""
    radius = np.abs(x)
    z = np.clip((radius - flat) / (end - flat), 0., 1.)
    f = 1. - z**3 * (10. + z * (-15. + 6.*z))
    d = -30. * z**2 * (1.-z)**2 * np.sign(x) / (end-flat)
    dd = -60. * z*(1.-z)*(1.-2.*z) / (end-flat)**2
    return f, d, dd


def weight(grid):
    x, y = np.meshgrid(grid.x, grid.y, indexing="ij")
    x, y = x.ravel(), y.ravel()-.005
    a, ax, axx = taper(x, .111, .42)
    b, by, byy = taper(y, .00045, .029)
    return np.stack((a*y*b, ax*y*b, a*(b+y*by), axx*y*b, ax*(b+y*by), a*(2.*by+y*byy)))


def arc(theta):
    return np.array([0., np.cos(theta), np.sin(theta)])


def interpolate(left, right, alpha, beta, w, f):
    if f == 0.:
        return left
    if f == 1.:
        return right
    delta = arc((1.-f)*alpha+f*beta) - (1.-f)*arc(alpha) - f*arc(beta)
    return (1.-f)*left + f*right + w[:,:,None]*delta


def true_metrics(jet, g):
    _, v, u, a, b, c = jet
    e, f, h = D.dot(v,v), D.dot(v,u), D.dot(u,u)
    refk = g.f/g.e
    refd = g.g - refk*g.f
    strain = C.whiten(e-g.e, f-g.f, h-g.g, g.e, refk, refd)
    normal = np.cross(v,u)
    normal /= np.linalg.norm(normal,axis=1)[:,None]
    k = f/e
    curv = C.whiten(D.dot(a,normal),D.dot(b,normal),D.dot(c,normal),e,k,h-k*f)
    return C.hi(strain), C.hi(-strain), C.norm(curv)


def time_cell(old, new, angle, w, g, lplus, lminus, rplus, rminus):
    # The Frobenius Gram of the chord between two actual endpoint tangents has an
    # exact negative semidefinite variance. The grip correction is additional.
    k = g.f / g.e
    d = g.g - k*g.f
    dv, du = new[1]-old[1], new[2]-old[2]
    variance = .25*C.hi(C.whiten(D.dot(dv,dv),D.dot(dv,du),D.dot(du,du),g.e,k,d))
    dw = np.sqrt(w[1]**2/g.e + (w[2]-k*w[1])**2/d)
    eta = (angle**2/8.) * dw
    top = np.maximum(lplus,rplus)
    perturbation = 2.*np.sqrt(np.maximum(0.,1.+top))*eta + eta**2
    return np.maximum(top,np.maximum(lminus,rminus)+variance)+perturbation


def check_grip(grid, physical, center, direction):
    x, y = np.meshgrid(grid.x,grid.y,indexing="ij")
    x, y = x.ravel(), y.ravel()
    ids = np.flatnonzero((np.abs(x)<=.111) & (y>=.00465) & (y<=.00505))
    if not len(ids):
        raise ValueError("the original material grip must contain audit points")
    expected = center[None,:]+np.column_stack((x[ids],0.*x[ids],0.*x[ids]))+(y[ids,None]-.005)*direction
    mismatch = [np.max(np.abs(physical[0,ids]-expected)),np.max(np.abs(physical[1,ids]-[1.,0.,0.])),
                np.max(np.abs(physical[2,ids]-direction)),np.max(np.abs(physical[3:,ids]))]
    return float(max(mismatch))


def main(args):
    seed = D.SEED.build()
    space = N.Fixed(7)
    mesh = D.Grid(seed,space,2)
    controls = anchors(args.seventeen,mesh.n)
    w = weight(mesh)
    worst = dict(gram=0.,K=0.,time_interval_bound=0.,grip=0.)
    poses = []
    max_endpoint = 0.
    previous = None
    for k,t in enumerate(np.linspace(0.,np.pi,17)):
        jets, pose = N.read_fields(float(t),[mesh])
        field = mesh.position(jets[0],controls[k])
        center = np.asarray(pose["center"])
        theta = np.arctan2(pose["basis"][1][2],pose["basis"][1][1])
        poses.append([center.tolist(),theta])
        endvalues = true_metrics(field,mesh.g)
        max_endpoint = max(max_endpoint,float(max(np.max(endvalues[0]),np.max(endvalues[1]))))
        if previous is not None:
            left,alpha,oc = previous
            last = left
            lp,lm,_ = true_metrics(left,mesh.g)
            peak = np.zeros(4)
            for r in range(1,args.divisions+1):
                f = r/args.divisions
                p = interpolate(left,field,alpha,theta,w,f)
                v,m,cur = true_metrics(p,mesh.g)
                upper = time_cell(last,p,(theta-alpha)/args.divisions,w,mesh.g,lp,lm,v,m)
                grip = check_grip(mesh,p,(1.-f)*oc+f*center,arc((1.-f)*alpha+f*theta))
                values = np.array([max(v.max(),m.max()),cur.max(),upper.max(),grip])
                peak = np.maximum(peak,values)
                for key,z in zip(worst,values):
                    if z > worst[key]:
                        worst[key] = float(z)
                last,lp,lm = p,v,m
            print(json.dumps(dict(stage="actual_position_interval",left=k-1,right=k,angle_change=theta-alpha,
                                  endpoint_hash=states.CHILD[k],maximum=peak.tolist())),flush=True)
        previous=field,theta,center
    z,ai=poses[0]; zz,af=poses[-1]; ang=ai-af
    held=(.70960-z[1])*np.sin(ang)-.228056473465*2.*np.sin(ang/2)**2+z[2]*np.cos(ang)-zz[2]
    if worst["grip"]>2e-7:
        raise ArithmeticError(("true source 6-jet grip",worst["grip"]))
    print(json.dumps(dict(stage="whole_position_time_blend",reference="original R407 48 phases",controls=states.CHILD,
            spatial=[len(mesh.x),len(mesh.y)],intervals=16,divisions=args.divisions,endpoint_peak=max_endpoint,
            measured=worst,held=held,source_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--seventeen",type=Path,required=True)
    p.add_argument("--divisions",type=int,default=16)
    main(p.parse_args())
