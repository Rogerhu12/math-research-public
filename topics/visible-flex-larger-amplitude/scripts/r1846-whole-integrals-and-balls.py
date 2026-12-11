"""Independent integral and normal-ball audits of the four completed movies.
No optimizer or previously paid fitting iteration is invoked.
"""
from pathlib import Path
import os,hashlib
_audit_case=int(os.environ["HIGHER_POWER"])
_source=Path("../intermediate/source.py").read_bytes()
assert hashlib.sha256(_source).hexdigest()==[
"2b1290b3a7fae5b547376caf904a97d65ab79c008c15989acfab72dfd6403e4e",
"9ba834aaf5f9c37b97fde9fc08095ce5bcc066487f157108712301895a3eee89"][_audit_case>=2]
_prefix=_source.decode().split("\nassert hashlib.sha256(p.read_bytes()).hexdigest()==expected")[0]
_prefix=_prefix.replace('Path("../continued/source.py")','Path("r1830-rank-one-polar-film.py")')
exec(compile(_prefix,"saved-movie-definitions.py","exec"))
_file=Path("../intermediate/free-intermediate-film.npz")
assert hashlib.sha256(_file.read_bytes()).hexdigest()==[
"8554a8389dba859a53be5807d4f99703fd092f8b8d11d21a1cbc02305b134d5b",
"8dd63a00bbe4019637ea81b4b38c9e2e0f6cb145486db8f24a1af283e81dc412",
"21b66281ecf26c2d14058ffc543a2a1145bb72cd7448fa04cd4756de7e4e733d",
"e38a4b794618d35cfc5d6d1b9fb53557b2fcdae917f313649fa3307c17f08ddb"][_audit_case]
_controls=np.load(_file)["controls"]
from numpy.polynomial.legendre import leggauss
from scipy.spatial import cKDTree
def position(R,t,controls):
    R.set(float(t))
    return R.xyz((controls@tsp(t)).reshape(M,3,dof))
def geometric_quantities(Z):
    X,U,V,B,C,D=Z
    e,f,g=dot(U,U),dot(U,V),dot(V,V)
    det=e*g-f*f
    area=np.sqrt(det)
    N=np.cross(V,U)/area[...,None]
    l,o,h=[dot(N,b) for b in [B,C,D]]
    mean=(g*l-2*f*o+e*h)/(2*det)
    gauss=(l*h-o*o)/det
    curvature=abs(mean)+np.sqrt(np.maximum(0,mean*mean-gauss))
    return X,area,N,mean,gauss,curvature
all_integrals=[];ball_rows=[];derivatives=[]
for _order,_nq in [(6,192),(10,320)]:
    _gauss,_weights=leggauss(_order)
    _breaks=np.unique(np.r_[edges,.65,.73,1.8,length,np.linspace(8.5,15.,14)])
    _left,_right=_breaks[:-1],_breaks[1:]
    _ys=((_left[:,None]+_right[:,None])/2+(_right-_left)[:,None]*_gauss/2).ravel()
    _w=((_right-_left)[:,None]*_weights/2).ravel()
    _R=Whole(_ys,_nq,False)
    def integrals(t,controls):
        Z=position(_R,t,controls)
        X,area,N,H,K,C=geometric_quantities(Z)
        w=2*_w[:,None]*(2*np.pi/_nq)
        result=np.array([np.sum(w*area),np.sum(w*area*H),
                         np.sum(w*area*K),np.sum(w*area*dot(X,N))/3,
                         C.max(),np.linalg.norm(X,axis=-1).max()])
        return result,Z,(area,N,H,K,w)
    for _time in (1-np.cos(np.arange(13)*np.pi/12))/2:
        _vals,_Z,_q=integrals(_time,_controls)
        _row=np.r_[_order,_nq,_time,_vals]
        all_integrals.append(_row)
        print("INTEGRAL",_audit_case,*_row,flush=True)
    _rng=np.random.default_rng(1846)
    _direction=_rng.normal(size=_controls.shape)
    _direction/=np.linalg.norm(_direction)
    _time=.37;_step=2.e-5
    _base,_Z,(_area,_N,_H,_K,_w)=integrals(_time,_controls)
    _delta=position(_R,_time,_direction)-_R.ref
    _predicted=-np.sum(_w*_area*_K*dot(_N,_delta[0]))
    _plus=integrals(_time,_controls+_step*_direction)[0][1]
    _minus=integrals(_time,_controls-_step*_direction)[0][1]
    _observed=(_plus-_minus)/(2*_step)
    _row=[_order,_observed,_predicted,abs(_observed-_predicted)]
    derivatives.append(_row)
    print("MEAN_CURVATURE_VARIATION",_audit_case,*_row,flush=True)
_y=np.r_[rows(5),np.linspace(8.54,14.8,22)]
_R=Whole(_y,128,False)
for _time in np.linspace(0,1,17):
    _Z=position(_R,_time,_controls)
    _X,_area,_N,_H,_K,_C=geometric_quantities(_Z)
    _points=np.concatenate([_X.reshape(-1,3),-_X.reshape(-1,3)])
    _normals=np.concatenate([_N.reshape(-1,3),-_N.reshape(-1,3)])
    _tree=cKDTree(_points)
    for _rho in [.32,.30,.28]:
        for _side in [-1,1]:
            _centers=_points+_side*_rho*_normals
            _distance,_nearest=_tree.query(_centers,k=1,workers=1)
            _at=int(_distance.argmin())
            _other=int(_nearest[_at])
            _sep=np.linalg.norm(_points[_at]-_points[_other])
            _row=[_time,_rho,_side,_distance[_at]-_rho,_sep,_at,_other,
                  _C.max(),np.linalg.norm(_X,axis=-1).max()]
            ball_rows.append(_row)
            print("NORMAL_BALL",_audit_case,*_row,flush=True)
file="whole-movie-integrals-and-balls.npz"
np.savez_compressed(file,case=_audit_case,integrals=all_integrals,
                   normal_balls=ball_rows,mean_curvature_variations=derivatives)
raw=Path(file).read_bytes()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
