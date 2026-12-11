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

_saved=Path("../audit/whole-movie-integrals-and-balls.npz")
assert hashlib.sha256(_saved.read_bytes()).hexdigest()==[
"d9cd480f6c7a73428751789fc37d09036e735eabe7372366e5ee5ea7bdc08c2e",
"3b9dda5d4b06920eb1b41c5bf1efcc4729b663fdcdc38e71e87ef7776583d3cb",
"0a402a3b1d46b3960eef05c11f25a80975219ea601fbdf6cce246a93dd78b958",
"288b758d354bf92230069af5b19240ce572a45408b44c3d2b432f36bdda4c058"][_audit_case]
_tables=np.load(_saved)
for _order in [6,10]:
    _A=_tables["integrals"];_A=_A[_A[:,0]==_order]
    print("INVARIANT_RANGE",_audit_case,_order,*np.ptp(_A[:,3:7],axis=0),
          np.max(abs(_A[:,5]-4*np.pi)),flush=True)
for _rho in [.32,.30,.28]:
    _A=_tables["normal_balls"];_A=_A[_A[:,1]==_rho]
    print("BALL_WORST",_audit_case,*_A[np.argmin(_A[:,3])],flush=True)
_records=[]
for _order,_nq in [(10,320),(16,480)]:
    _nodes,_weights=leggauss(_order)
    _breaks=np.unique(np.r_[edges,.65,.73,1.8,length,np.linspace(8.5,15.,14)])
    _left,_right=_breaks[:-1],_breaks[1:]
    _ys=((_left[:,None]+_right[:,None])/2+(_right-_left)[:,None]*_nodes/2).ravel()
    _qw=2*((_right-_left)[:,None]*_weights/2).ravel()[:,None]*(2*np.pi/_nq)
    _R=Whole(_ys,_nq,False)
    def total(controls):
        _Z=position(_R,.37,controls)
        _X,_area,_N,_H,_K,_C=geometric_quantities(_Z)
        return np.sum(_qw*_area*_H),_Z,(_area,_N,_H,_K)
    _value,_Z,(_area,_N,_H,_K)=total(_controls)
    _scaling=-np.sum(_qw*_area*_K*dot(_Z[0],_N))
    _rotation=-np.sum((_qw*_area*_K)[...,None]*np.cross(_Z[0],_N),axis=(0,1))
    print("MINKOWSKI",_audit_case,_order,_value,_scaling,abs(_value-_scaling),*_rotation,flush=True)
    _rng=np.random.default_rng(1846)
    _direction=_rng.normal(size=_controls.shape)
    _direction/=np.linalg.norm(_direction)
    _delta=position(_R,.37,_direction)-_R.ref
    _physical=float(np.max(np.linalg.norm(_delta,axis=-1)))
    print("ORIGINAL_DIRECTION",_audit_case,_order,_physical,
          *np.max(np.linalg.norm(_delta,axis=-1),axis=(1,2)),float(np.max(abs(_controls))),flush=True)
    _direction/=max(1.,_physical);_delta/=max(1.,_physical)
    _X,_U,_V,_B,_C,_D=_Z
    _dX,_dU,_dV,_dB,_dC,_dD=_delta
    _e,_f,_g=dot(_U,_U),dot(_U,_V),dot(_V,_V)
    _de=2*dot(_U,_dU)
    _df=dot(_dU,_V)+dot(_U,_dV)
    _dg=2*dot(_V,_dV)
    _ddet=_g*_de+_e*_dg-2*_f*_df
    _darea=_ddet/(2*_area)
    _dnormal=(np.cross(_dV,_U)+np.cross(_V,_dU)-_N*_darea[...,None])/_area[...,None]
    _l,_m,_n=[dot(_N,b) for b in [_B,_C,_D]]
    _dl=dot(_dnormal,_B)+dot(_N,_dB)
    _dm=dot(_dnormal,_C)+dot(_N,_dC)
    _dn=dot(_dnormal,_D)+dot(_N,_dD)
    _normal=-np.sum(_qw*_area*_K*dot(_N,_dX))
    _cofactor=np.sum(_qw*(_n*_de-2*_m*_df+_l*_dg)/(4*_area))
    _direct=np.sum(_qw*((_dg*_l+_g*_dl-2*_df*_m-2*_f*_dm+_de*_n+_e*_dn)/(2*_area)
                -(_g*_l-2*_f*_m+_e*_n)*_darea/(2*_area**2)))
    print("THREE_VARIATIONS",_audit_case,_order,_normal,_cofactor,_direct,flush=True)
    for _step in [1.e-3,3.e-4,1.e-4,3.e-5,1.e-5,3.e-6,1.e-6]:
        _plus,_Zp,_=total(_controls+_step*_direction)
        _minus,_Zm,_=total(_controls-_step*_direction)
        _finite=(_plus-_minus)/(2*_step)
        _jerr=np.max(abs((_Zp-_Zm)/(2*_step)-_delta),axis=(1,2,3))
        _row=np.r_[_order,_step,_finite,_normal,_cofactor,_direct,_jerr]
        _records.append(_row)
        print("NORMALIZED_VARIATION",_audit_case,*_row,flush=True)
# Independent meridional derivatives of the actual position at off-knot points.
_yy=np.array([.027,.129,.347,.611,.697,.789,1.137,1.77,2.63,4.37])
_eps=2.e-5
_R0=Whole(_yy,128,False)
_Rm=Whole(_yy-_eps,128,False)
_Rp=Whole(_yy+_eps,128,False)
_Z0=position(_R0,.37,_controls)
_Zm=position(_Rm,.37,_controls)
_Zp=position(_Rp,.37,_controls)
_err1=np.max(abs((_Zp[0]-_Zm[0])/(2*_eps)-_Z0[1]),axis=(1,2))
_err2=np.max(abs((_Zp[1]-_Zm[1])/(2*_eps)-_Z0[3]),axis=(1,2))
for yy,e1,e2 in zip(_yy,_err1,_err2):
    print("TRUE_POSITION_DERIVATIVES",_audit_case,yy,e1,e2,flush=True)
file="closed-mean-curvature-variation-calibration.npz"
np.savez_compressed(file,case=_audit_case,variations=_records,y=_yy,first_error=_err1,second_error=_err2)
raw=Path(file).read_bytes()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
