"""Keep one swept circle and four arclength labels exactly while changing the physical curvature of the opposite seat."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.special import betainc
from r940_seek_a_nonconstant_negative_profile_on_the_unchanged_swept_beta_waist_with_the_polar_height_constraint import solve
from r940_develop_nonplanar_beta_waists_with_exact_protected_circular_arcs_and_central_gluing import exposure,seven
from r940_change_the_spatial_beta_torsion_with_a_full_shifted_curvature_winding_atlas import winding_atlas
from r940_change_the_negative_profile_of_a_closed_odd_support_waist_with_a_full_equal_curvature_ordering_test import levels

P2=2*np.pi
def threshold_cone(k):
    n=len(k);s=P2*np.arange(n)/n;end=np.roll(k,-1);rows=[]
    for t in np.linspace(np.min(k),np.max(k),97)[1:-1]:
        start=k>t;finish=end>t
        l=s.copy();r=s+P2/n
        cut=start!=finish
        c=s[cut]+(P2/n)*(t-k[cut])/(end[cut]-k[cut]);l[cut&~start]=c[~start[cut]];r[cut&start]=c[start[cut]]
        ok=start|finish
        z=np.sum((np.exp(1j*r[ok])-np.exp(1j*l[ok]))/1j)
        if abs(z)>1e-10:rows.append([t,z.real,z.imag])
    z=np.array(rows);ang=np.sort(np.angle(z[:,1]+1j*z[:,2]))
    return dict(max_direction_gap=float(np.diff(np.r_[ang,ang[0]+P2]).max()),large_vector=float(np.hypot(z[:,1],z[:,2]).max()),thresholds=len(z))

class Waists:
    def __init__(self,count):
        a=self.a=np.linspace(0,P2,count+1);n=count//4
        si=np.sin(a);co=np.cos(a)
        x=np.clip((np.arcsin(abs(co))-.205)/.04,0,1)
        ff=1+(betainc(55,5,si*si)-1)*x**4*(35+x*(-84+x*(70-20*x)))
        def I(v):return cumulative_simpson(v,x=a,initial=0)
        self.I=I
        self.rho=.315+(.8845/I(ff*(si-co))[n])*ff
        self.x=I(-self.rho*si);self.x-=self.x[n];self.y=I(self.rho*co)
        self.ds=I(self.rho);self.base=np.c_[self.x,self.y]
        # Each support derivative is taken from a primitive having a triple zero at any covered cardinal mark.
        self.terms=[(1.5*np.pi,.50,3),(1.5*np.pi,.37,4),(1.5*np.pi,.58,5),
                (0,.58,3),(0,.52,4),(np.pi,.61,3),(np.pi,.53,4),
                (1.25*np.pi,.54,0),(1.74*np.pi,.48,1),(.75*np.pi,.48,0),(.28*np.pi,.41,1)]
        self.bank=[]
        for center,width,p in self.terms:
            t=((a-center+np.pi)%P2-np.pi)/width;active=abs(t)<1
            t=np.clip(t,-1,1);v=np.maximum(0,1-t*t)
            b=[v**12,-24*t*v**11,-24*v**11+528*t*t*v**10,1584*t*v**10-10560*t**3*v**9]
            from math import comb, factorial
            def deriv(j):
                res=np.zeros_like(t)
                for d in range(min(j,p)+1):
                    res+=comb(j,d)*factorial(p)/factorial(p-d)*t**(p-d)*b[j-d]
                return np.where(active,res/width**j,0.)
            g,gp,gpp,gppp=(deriv(i) for i in range(4))
            scale=np.max(abs((gp+gppp)/self.rho))
            self.bank.append(np.stack([g,gp,gpp,gppp])/scale)
        self.bank=np.stack(self.bank)
    def build(self,params):
        a=self.a;u=np.array(params['weights']);g,f,d,dd=np.einsum('i,ijn->jn',u,self.bank)
        dr=f+dd
        safe=np.min(np.where(dr<0,(self.rho-.3005)/np.maximum(1e-40,-dr),1e30))
        lim=.75/np.max(abs(dr)/self.rho)
        scale=min(safe,lim)*params['amplitude']
        f*=scale;d*=scale;dr*=scale
        rho=self.rho+dr;arc=self.ds+scale*g+d  # integral of f+f'' is g+f'
        X=self.x+f*np.cos(a)-d*np.sin(a);Y=self.y+f*np.sin(a)+d*np.cos(a)
        Z=0*a;field=np.stack([1/rho,Z,X,Y,Z,-np.sin(a),np.cos(a),Z,Z,Z,Z+1,np.cos(a),np.sin(a),Z],axis=1)
        field[-1]=field[0];it=CubicSpline(arc,field,axis=0,bc_type='periodic')
        protected=abs((a-.5*np.pi+np.pi)%P2-np.pi)<.205
        other=abs((a-1.5*np.pi+np.pi)%P2-np.pi)<.205
        marks=np.arange(4)*(len(a)-1)//4;old=self.base[marks];now=np.c_[X,Y][marks]
        meta=dict(waist_radius_min=float(rho.min()),material_witness=float(.5*(np.linalg.norm(now[0]-now[2])-np.linalg.norm(now[1]-now[3]))),
                  opposite_circle_radius_range=[float(rho[other].min()),float(rho[other].max())],
                  protected_difference=float(np.max(abs(dr[protected]))),four_mark_position_difference=float(np.max(abs(now-old))),
                  four_mark_arcs_difference=float(np.max(abs(arc[marks]-self.ds[marks]))))
        return lambda n:(it(np.arange(n)*arc[-1]/n),arc[-1]),meta

def actual(W,row,n,full=False):
    f,meta=W.build(row);r,z=solve(n,row['radial'],{},initializer=f)
    if z is None:return None,None
    r.update(meta);r['parameters']=row;r['exposure']=exposure(z,.296)
    r['level']=levels(z);r['auxiliary_curvature_cone']=threshold_cone(z['k'])
    a=winding_atlas(z['k']+1j*z['m']);r['atlas']={k:v for k,v in a.items() if k!='intervals'}
    if full:r['poles']=seven(z,r['radius'])
    return r,z

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    W=Waists(32768);gen=np.random.default_rng(6249);rows=[]
    for i in range(cfg['waists']):
        u=gen.normal(size=len(W.terms));u[3:]*=.10 if i%2==0 else .025
        u[0]=(-1)**i*(.6+abs(u[0]));u[1:3]*=.45
        for law in cfg['profiles']:
            p=dict(weights=u.tolist(),radial=law,amplitude=[.42,.68,.90][i%3])
            row,z=actual(W,p,cfg['coarse'])
            if row:rows.append(row)
    def score(q):
        a=q['atlas'];co=q['auxiliary_curvature_cone'];e=q['level']
        return (22*max(0,q['focal']-.988)+22*max(0,q['actual_rim_focal']-.99)+10*max(0,q['observed_diameter']-2.941)+10*max(0,.016-q['exposure'])
               +4*a['largest_bad_gap']+.3*a['bad_width']+.035*e['max_reverse']+.22*max(0,co['max_direction_gap']-3.10)+.5*max(0,.012+q['minimum_y']))
    picks=[]
    for key in [score,lambda q:score(q)+q['atlas']['bad_width'],lambda q:score(q)+.06*q['level']['max_reverse'],lambda q:score(q)+.002*max(0,q['minimum_y']+.01)*2200]:
        for q in sorted(rows,key=key)[:3]:
            if q not in picks:picks.append(q)
    mid=[]
    for q in picks:
        r,z=actual(W,q['parameters'],cfg['middle'])
        if r:mid.append(r)
    selected=min(mid,key=score);r,z=actual(W,selected['parameters'],cfg['fine'],True)
    f=out/'one-swept-circular-arc-on-a-physically-deformed-opposite-beta-waist-and-complete-shoulder.npz'
    np.savez_compressed(f,**z,fixed_seed=json.dumps(r['parameters']));r['member']=hashlib.sha256(f.read_bytes()).hexdigest()
    (out/'all-single-seat-closed-physical-waists-and-full-shoulder-comparisons.json').write_text(json.dumps(dict(coarse=rows,middle=mid,final=r)))
    print(json.dumps(dict(coarse=len(rows),middle=len(mid),final={k:v for k,v in r.items() if k not in ('parameters','poles')},poles=len(r['poles']))),flush=True)
if __name__=='__main__':main()
