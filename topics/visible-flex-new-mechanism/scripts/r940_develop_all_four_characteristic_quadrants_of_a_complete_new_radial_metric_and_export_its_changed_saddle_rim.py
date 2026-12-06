import json
import pathlib
import subprocess

import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial.transform import Rotation

Q = .865766
WIDTH = .0004
ETA = .0007
AMP = .0002

class LabelChart:
    """The four signed characteristic tables share their axis data."""
    def __init__(self, prefix, level):
        self.quadrants = {}
        self.h = (Q+WIDTH)/level
        for sx in (-1, 1):
            for sy in (-1, 1):
                path = str(prefix) + f"-{sx}-{sy}"
                rows = np.loadtxt(path+".rows", dtype=int, ndmin=2)
                if not np.array_equal(rows[:,0], np.arange(len(rows))):
                    raise ValueError("characteristic table row indices")
                offsets = np.concatenate(([0],np.cumsum(rows[:,2]-rows[:,1]+1)))
                raw = np.fromfile(path+".bin",dtype="<f8").reshape(-1,6)
                if len(raw)!=offsets[-1]:
                    raise ValueError("characteristic table size")
                # Positive-quadrant storage uses X,B,Q,Y,A,P. Undo both
                # domain reflections before interpolation or inversion.
                data = raw[:,[0,3,4,1,5,2]].copy()
                data *= np.array([sx,sy,sx*sy,sx*sy,1,1])
                self.quadrants[sx,sy]=(rows[:,1],offsets,data)

    def values(self, alpha, beta):
        shape = alpha.shape
        al, be = alpha.ravel(), beta.ravel()
        result = np.zeros((len(al), 6))
        for (sx, sy), (lo, offsets, data) in self.quadrants.items():
            select = ((al >= 0) == (sx > 0)) & ((be >= 0) == (sy > 0))
            if not np.any(select):
                continue
            x, y = abs(al[select]) / self.h, abs(be[select]) / self.h
            i0, j0 = np.floor(x).astype(int), np.floor(y).astype(int)
            ix, jy = x - i0, y - j0
            out = np.zeros((len(x), 6))
            for di, wi in ((0, 1 - ix), (1, ix)):
                for dj, wj in ((0, 1-jy), (1, jy)):
                    i, j = i0 + di, j0 + dj
                    row = np.column_stack((sx*i*self.h, sy*j*self.h,
                                           np.zeros((len(x), 2)), np.ones((len(x), 2))))
                    mask = j >= lo[i]
                    ind = offsets[i[mask]] + j[mask] - lo[i[mask]]
                    if np.any(ind >= offsets[i[mask]+1]):
                        raise ValueError("query left covered characteristic rows")
                    row[mask] = data[ind]
                    out += (wi * wj)[:, None] * row
            result[select] = out
        return result.reshape(shape + (6,))

    def physical(self, x, y):
        a, b = x.copy(), y.copy()
        for _ in range(12):
            v = self.values(a,b)
            a += x-v[...,0]
            b += y-v[...,1]
        v = self.values(a,b)
        e = np.max(np.hypot(x-v[...,0], y-v[...,1]))
        if e > 2e-12:
            raise RuntimeError("inverse residual %.4g" % e)
        return v, np.stack((a,b),axis=-1)

def density(p):
    x = np.clip((np.asarray(p)-Q)/WIDTH, 0, 1)
    one = np.zeros_like(x)
    inside = (x>0)&(x<1)
    w = x[inside]
    l = -1/w + 1/(1-w)
    b = np.exp(-abs(l))
    one[inside] = np.where(l>=0,1/(1+b),b/(1+b))
    one[x>=1] = 1.
    return 2*np.exp(-AMP*one)

def radial_metric():
    def rhs(p, y):
        return [y[1]/p, p*float(density(p))**2*np.exp(-2*y[0])]
    r = solve_ivp(rhs,(Q,Q+WIDTH+1e-8),[np.log1p(Q**2), 2*Q**2/(1+Q**2)],
                  method="DOP853",max_step=WIDTH/128,rtol=3e-14,atol=3e-15,dense_output=True)
    if not r.success:
        raise RuntimeError(r.message)
    return r.sol

def saddle_frame(u):
    p=Q
    e, f = np.exp(1j*u), np.exp(-3j*u)
    def xyz(h,z):
        return np.stack((h.real,h.imag,z),axis=-1)
    y=xyz(p*e-p**3*f/3,p*p*np.cos(2*u))
    y[:,2]+=2.119942
    radial=xyz(e-p*p*f,2*p*np.cos(2*u))/(1+p*p)
    tangent=xyz(1j*(e+p*p*f),-2*p*np.sin(2*u))/(1+p*p)
    return y,np.stack((radial,tangent,np.cross(radial,tangent)),axis=-1)

def shape(chart, metric, p, u):
    theta=u+np.pi/4
    co,si=np.cos(theta),np.sin(theta)
    data,labels=chart.physical(p*co,p*si)
    a,b=data[...,2],data[...,3]
    sig,pds=metric(p)
    scale=np.exp(sig)
    f=density(p)/((1-a*b)*scale**2)
    l,m,n=2*a*f,(1+a*b)*f,2*b*f
    ss=l*co**2+2*m*co*si+n*si**2
    st=(n-l)*si*co+m*(co**2-si**2)
    tt=l*si**2-2*m*co*si+n*co**2
    return ss,st,tt,scale,1+pds,data,labels

def solve_world(chart, radial, angular):
    p=np.linspace(Q,Q+WIDTH,radial+1)
    u=np.arange(angular)*2*np.pi/angular
    metric=radial_metric()
    position,frame=saddle_frame(u)
    out={key:[] for key in ("xyz","six","shape","labels","abpq","radius","radius_s")}
    for i,pi in enumerate(p):
        ss,st,tt,scale,radius_s,data,labels=shape(chart,metric,pi,u)
        radius=pi*scale
        e,t,n=np.moveaxis(frame,-1,0)
        six=np.stack((position,e,radius*t,ss[:,None]*n,
                      radius_s*t+radius*st[:,None]*n,
                      -radius*radius_s*e+radius**2*tt[:,None]*n))
        for key,item in (("xyz",position),("six",six),("shape",np.stack((ss,st,tt),-1)),
                         ("labels",labels),("abpq",data[...,2:]),("radius",radius),("radius_s",radius_s)):
            out[key].append(item)
        if i==radial:
            break
        h=p[i+1]-pi
        sm,tm,_,scale,_,_,_=shape(chart,metric,pi+h/2,u)
        vec=np.stack((tm,-sm,np.zeros_like(sm)),axis=-1)*scale*h
        half=np.einsum("nij,njk->nik",frame,Rotation.from_rotvec(vec/2).as_matrix())
        position=position+h*scale*half[:,:,0]
        frame=np.einsum("nij,njk->nik",frame,Rotation.from_rotvec(vec).as_matrix())
    out={key:np.stack(vals) for key,vals in out.items()}
    out["material_radius"]=p
    out["material_angle"]=u
    return out

def diagnostic(out):
    six=out["six"]
    angle=np.fft.fftfreq(six.shape[2],1/six.shape[2])[None,:,None]
    dtheta=np.fft.ifft(np.fft.fft(out["xyz"],axis=1)*1j*angle,axis=1).real
    err_u=np.max(np.linalg.norm(dtheta-six[:,2],axis=-1))
    ss,st,tt=np.moveaxis(out["shape"],-1,0)
    lam=(ss+tt)/2
    rad=np.hypot((ss-tt)/2,st)
    return dict(max_position_angle_differentiation_error=float(err_u),
                curvature_upper=float(np.max(np.abs(lam)+rad)),
                mean_peak=float(np.max(np.abs(lam))),
                least_characteristic_jacobian=float(np.min((1-out["abpq"][...,0]*out["abpq"][...,1])*
                                                          out["abpq"][...,2]*out["abpq"][...,3])),
                outer_gauss=float(np.mean(ss[-1]*tt[-1]-st[-1]**2)),
                outer_original_gauss=float(-4/(1+(Q+WIDTH)**2)**4))

def main(cfgfile, output):
    cfg=json.loads(pathlib.Path(cfgfile).read_text())
    output=pathlib.Path(output);output.mkdir(parents=True,exist_ok=True)
    exe=pathlib.Path("goursat_signed_characteristics").resolve()
    prior=None
    records=[]
    for level in cfg["levels"]:
        prefix=output/("characteristics-%s" % level)
        for sx in (-1,1):
            for sy in (-1,1):
                subprocess.run([str(exe),str(prefix)+f"-{sx}-{sy}",str(Q),str(WIDTH),
                                str(AMP),str(level),str(sx),str(sy)],check=True)
        chart=LabelChart(prefix,level)
        out=solve_world(chart,cfg["radial"],cfg["angular"])
        np.savez_compressed(output/("whole-disk-collar-%s.npz"%level),**out)
        ans=diagnostic(out)
        if prior is not None:
            ans["interlevel_max_six"]=np.max(np.linalg.norm(out["six"]-prior,axis=-1),axis=(0,2)).tolist()
        prior=out["six"]
        ans["level"]=level
        records.append(ans)
        (output/"summary.json").write_text(json.dumps(records,indent=2)+"\n")
        print("NEW_PRESCRIBED_RADIAL_METRIC",json.dumps(ans),flush=True)

if __name__=="__main__":
    import sys
    main(*sys.argv[1:])
