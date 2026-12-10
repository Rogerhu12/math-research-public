"""Cauchy development and whole-boundary tests for a spatial protected Beta waist."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import linprog
from scipy.special import betainc
from r940_seek_a_nonconstant_negative_profile_on_the_unchanged_swept_beta_waist_with_the_polar_height_constraint import solve

def dot(a,b):
    return np.sum(a*b,axis=-1)

def primitive(fields,theta):
    return cumulative_simpson(fields,x=theta,axis=0,initial=0)

def curve(seed):
    theta=np.linspace(0,2*np.pi,65537)
    si,co=np.sin(theta),np.cos(theta)
    q=np.clip((np.arcsin(abs(co))-.205)/.04,0,1)
    ease=q**4*(35+q*(-84+q*(70-20*q)))
    f=1+(betainc(55,5,si*si)-1)*ease
    quarter=(len(theta)-1)//4
    amp=.8845/primitive(f[:quarter+1]*(si[:quarter+1]-co[:quarter+1]),theta[:quarter+1])[-1]
    rho=.315+amp*f
    arc=primitive(rho,theta)
    x=np.remainder(theta+np.pi/2,np.pi)-np.pi/2
    edge=1.315;inner=.74;span=edge-inner
    u=np.clip((edge-abs(x))/span,0,1)
    c=betainc(6,6,u);cu=2772*u**5*(1-u)**5
    c1=-np.sign(x)*cu/span
    c2=13860*u**4*(1-u)**4*(1-2*u)/span**2
    trig=np.zeros_like(x);trig1=trig.copy();trig2=trig.copy()
    for n,mag,phase in seed['terms']:
        a=n*x+phase
        trig+=mag*np.sin(a);trig1+=n*mag*np.cos(a);trig2-=n*n*mag*np.sin(a)
    sign=np.sign(co);f=sign*c*trig;df=sign*(c1*trig+c*trig1);ddf=sign*(c2*trig+2*c1*trig1+c*trig2)
    scale=seed.get('scale')
    if scale is None:scale=seed['torsion']/np.max(abs((ddf+f)/rho))
    phi=scale*f;dphi=scale*df;ddphi=scale*ddf
    e=np.c_[-si,co,0*si];b=np.c_[-co,-si,0*si];up=np.array([0.,0.,1.])
    cs=np.cos(phi)[:,None];sn=np.sin(phi)[:,None];T=cs*e+sn*up;U=-sn*e+cs*up
    tp=cs*b+dphi[:,None]*U
    tpp=-cs*e-2*(sn*dphi[:,None])*b-(dphi*dphi)[:,None]*T+ddphi[:,None]*U
    speed=np.linalg.norm(tp,axis=1)
    N=-tp/speed[:,None];V=np.cross(N,T);k=speed/rho;m=-dot(tpp,V)/(rho*speed)
    X=primitive(rho[:,None]*T,theta);X-=.5*X[2*quarter].copy()
    values=np.column_stack([k,m,X,T,V,N]);values[-1]=values[0]
    ftab=CubicSpline(arc,values,axis=0,bc_type='periodic')
    witness=np.linalg.norm(X[0])-np.linalg.norm(X[quarter])
    return lambda n:(ftab(arc[-1]*np.arange(n)/n),arc[-1]),dict(
        scale=float(scale),material_witness=float(witness),waist_diameter_bound=float(2*np.linalg.norm(X,axis=1).max()),
        maximum_tilt=float(abs(phi).max()),maximum_torsion=float(abs(m).max()),circle_axis=(X[quarter]-np.array([0,rho[quarter],0])).tolist())

def index(field):
    n=len(field);tests=[]
    for i in sorted(set(np.round(np.linspace(1,n//2,97)).astype(int))):
        diff=field-np.roll(field,-i);s=np.maximum(abs(diff),1e-16);ang=np.angle(np.roll(diff,-1)*np.conj(diff))
        tests.append([int(i),float(s.min()),float(abs(ang).max()),int(np.rint(ang.sum()/(2*np.pi)))])
    good=[v for v in tests if v[1]>.00005 and v[2]<.8]
    bad=[v for v in good if v[3]>(-3 if v[0]*2==n else -2)]
    return dict(robust_tests=len(good),violations=len(bad),worst_margin=max([v[1] for v in bad]+[0]),half=tests[-1],worst=max(bad,key=lambda v:v[1]) if bad else None)

def exposure(z,r):
    n=len(z['k']);take=np.arange(0,n,max(1,n//384))
    X=z['X'][take];N=z['N'][take];Y=X-r*N
    ds=Y[:,None,:]-Y[None,:,:]
    den=dot(ds,ds);np.fill_diagonal(den,1.)
    rat=dot(ds,N[:,None,:])/den;np.fill_diagonal(rat,np.inf)
    return float(rat.min())

def fields(seed,n,cfg):
    initial,init=curve(seed)
    rec,z=solve(n,seed['radial'],cfg,initializer=initial)
    rec.update(init);rec['seed']=dict(seed,scale=init['scale'])
    if z is None:return rec,None
    rec['shift_index']=index(z['k']+1j*z['m'])
    rec['exposure']=exposure(z,.296)
    rec['negative_y_fraction']=np.mean(z['omega'][z['X'][:,1]>.005,1]<-.003)
    rec['lower_partner_defect']=float(np.max(abs(initial(n)[0][:,2:5]+np.roll(initial(n)[0][:,2:5],n//2,axis=0))))
    return rec,z

def seven(z,r):
    idx=np.arange(0,len(z['k']),max(1,len(z['k'])//256))
    X=z['X'][idx];Y=z['omega'][idx];N=z['N'][idx];W=z['T'][idx]*r
    C=W-np.cross(Y,X);H=dot(Y,W);n=len(X)
    cols=np.c_[np.ones(n),Y,C,H].T
    # Write each nonnegative boundary weight as weight_i + t/n. Maximize t.
    M=np.column_stack([cols,cols.mean(axis=1),np.zeros((8,3))])
    ineq=np.zeros((n,n+4));ineq[:,-3:]=N;rhs=dot(X,N)
    bounds=[(0,None)]*n+[(0,1),(-.25,.25),(-.25,.25),(.70,1.42)]
    obj=np.r_[np.zeros(n),-1,0,0,0]
    out=[]
    for xx in (-.07,0,.07):
        for yy in (-.07,0,.07):
            nu=np.array([xx,yy,np.sqrt(1-xx**2-yy**2)])
            M[4:7,-3:]=np.cross(nu,np.eye(3)).T
            b=np.r_[1.,nu,0,0,0,0]
            v=linprog(obj,A_eq=M,b_eq=b,A_ub=ineq,b_ub=rhs,bounds=bounds,method='highs')
            if v.success:out.append(dict(normal=nu.tolist(),point=v.x[-3:].tolist(),uniform_mass=float(v.x[-4]),distance=float(np.linalg.norm(v.x[-3:]))))
    return sorted(out,key=lambda v:-v['uniform_mass'])

def score(rec):
    if 'failed_depth' in rec:return 1e4
    ridx=rec['shift_index']
    return (12*max(0,rec['focal']-.985)+10*max(0,rec['actual_rim_focal']-.99)
            +7*max(0,rec['observed_diameter']-rec['material_witness']/.3)
            +4*max(0,.006-rec['exposure'])+15*max(0,-rec['weighted_support'])
            +2*min(.4,abs(ridx['worst_margin']))+.01*ridx['violations']
            - .5*min(.15,abs(min(0,rec['minimum_y']))) + .04*max(0,.005-rec['negative_y_fraction']))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    rows=[]
    for seed in cfg['seeds']:
        a,z=fields(seed,cfg['coarse'],cfg);rows.append(a)
    viable=[v for v in rows if 'failed_depth' not in v]
    ranks=[sorted(viable,key=score),sorted(viable,key=lambda v:(v['shift_index']['violations'],score(v))),sorted(viable,key=lambda v:score(v)+v['minimum_y']*.5)]
    selected={tuple([s['seed']['id']]):s for group in ranks for s in group[:3]}
    mid=[]
    for v in selected.values():
        a,z=fields(v['seed'],cfg['middle'],cfg)
        if z is not None:
            a['pole']=seven(z,a['radius']);mid.append(a)
    winner=min(mid,key=lambda v:score(v)+.05*(not v['pole']))
    a,z=fields(winner['seed'],cfg['fine'],cfg);a['pole']=seven(z,a['radius'])
    name='centrally-glued-space-beta-waist-with-swept-circle-and-nonplanar-rim.npz'
    np.savez_compressed(out/name,**z,**{'fixed_seed':json.dumps(a['seed']),'material_witness':a['material_witness']})
    a['member']=hashlib.sha256((out/name).read_bytes()).hexdigest()
    (out/'actual-spatial-profile-prices.json').write_text(json.dumps(dict(coarse=rows,middle=mid,fine=a)))
    print(json.dumps(dict(attempted=len(rows),middle=[[v['seed']['id'],v['shift_index']['violations'],v['minimum_y'],v['exposure'],v['focal']] for v in mid],fine=a)),flush=True)
if __name__=='__main__':main()
