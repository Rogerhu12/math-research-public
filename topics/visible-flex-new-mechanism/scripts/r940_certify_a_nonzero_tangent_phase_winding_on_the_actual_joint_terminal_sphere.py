"""Enclose an actual closed material phase in overlapping half-planes and count the winding by integer arithmetic."""
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
import r940_enclose_the_true_material_tangent_phase_on_a_whole_closed_curve_without_inverting_the_gauss_differential as reg
old=reg.old
dy=reg.dy
class Winding(reg.Price):
    def pair(self,phi):
        x=self.a[0].copy()
        for j in range(1,len(self.a)):x+=self.a[j]*(j*phi).cos()+self.b[j]*(j*phi).sin()
        rp=[old.jetunit(x[s:s+3],x[s+3:s+9].reshape(3,2)) for s in (0,9)]
        o=self.loop
        _,D=old.unit_normal_and_position(*rp[0],o.axes,o.co[0],o.scale,o.offset)
        N,J=old.unit_normal_and_position(*rp[1],o.axes,o.co[1]);d1,d2=D[:,0],D[:,1]
        v=reg.norm(d2);a=reg.norm(reg.cross(d1,d2))
        if not(v>0 and a>0):raise ArithmeticError("unresolved initial tangent frame")
        h=reg.dot(d1,d2)/reg.norm2(d2);L1=(J[:,0]-h*J[:,1])*v/a;L2=J[:,1]/v
        plus=L1-reg.cross(N,L2);minus=L1+reg.cross(N,L2)
        dr=rp[1][1][:,1];e2=reg.unit(dr-N*reg.dot(N,dr));e1=reg.cross(e2,N)
        # The reference is the polar rotation of the radial-chart derivative projected to N-perp.
        # Its GS frame in the boundary tangent direction rotates by < pi/2 from that polar factor.
        return [reg.dot(e1,plus),reg.dot(e2,plus)],reg.norm(plus),reg.norm(minus)

def prove(field,pieces,depth,goal):
    verts=[];sides=[];rat=[];margins=[];maxdepth=0;unit=2**38
    def panel(l,h,n):
        nonlocal maxdepth
        try:
            xy,a,b=field.pair(l.union(h))
            opts=[(sg*q.lower() if sg==1 else -q.upper(),j,sg) for j,q in enumerate(xy) for sg in [1,-1]]
            best,j,sign=max(opts,key=lambda z:float(z[0]));r=a.lower()/max(dy(1e-30),b.upper())
            accept=(best>0 and r>goal)
        except ArithmeticError:accept=False
        if not accept and n:
            m=(l+h)/2;panel(l,m,n-1);panel(m,h,n-1);return
        if not accept:raise ArithmeticError("unresolved half-plane or requested ratio")
        at=field.pair(l)[0];vertex=[round(float(q.mid())*unit) for q in at]
        assert vertex[j]*sign>0
        verts.append(vertex);sides.append((j,sign));rat.append(r);margins.append((a.lower()-arb(1)/1000000*b.upper())/2);maxdepth=max(maxdepth,depth-n)
    for i in range(pieces):panel(2*arb.pi()*i/pieces,2*arb.pi()*(i+1)/pieces,depth)
    wind=0
    for i,((x,y),(k,s)) in enumerate(zip(verts,sides)):
        vx,vy=verts[(i+1)%len(verts)];assert (vx,vy)[k]*s>0
        det=x*vy-y*vx
        if y<=0<vy and det>0:wind+=1
        if vy<=0<y and det<0:wind-=1
    return dict(winding=wind,leaves=len(verts),min_ratio_lower=str(min(rat).lower()),one_ppm_normal_jet_change_lower=str(min(margins).lower()),deepest=maxdepth,vertices=verts,sides=sides)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=160
    get=lambda f:np.load(next(root.rglob(f)))
    x=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    frozen=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    changed=get('actual-global-sphere-after-joint-positive-mass-normal-loop-and-marked-constraints.npz')
    data=dict(x);data['physical']=changed['physical'];data['field']=frozen['field'];data['material']=np.zeros_like(x['material'])
    assert np.array_equal(data['physical'][0],frozen['physical'][0])
    orig=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    off=dy(float(get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')['offset']))+dy(float(frozen['offset']))
    S=old.exact.mass.build_samples(x['axes'],np.vstack((data['physical'][[0]],orig['coeff'][[0]])))
    (A0,M0),_,_=old.exact.initial.price.true_moments(S[:,:,1]);(Ai,Mi),_,_=old.exact.initial.price.true_moments(S[:,:,0])
    scale=((M0*M0-4*arb.pi()*A0)/(Mi*Mi-4*arb.pi()*Ai)).sqrt();off+=(M0-scale*Mi)/(4*arb.pi())
    source=json.loads(next(root.rglob('actual-normal-phase-zeros-windings-and-position-circulations.json')).read_text())
    rows=next(c['loops'] for c in source if c['t']==1)
    row=max((z for z in rows if z[2] and z[6]<1),key=lambda z:z[3])
    f=Winding(data,row[0],row[1],[1.,0.,0.],scale,off)
    for eps in cfg['floors']:
        try:result=prove(f,cfg['pieces'],cfg['depth'],dy(eps))
        except ArithmeticError as exc:
            print('ADAPTIVE MATERIAL PHASE NEEDS A LOWER CERTIFICATE TARGET',eps,str(exc),flush=True);continue
        result.update(center=row[0],radius=row[1],numerical_winding=row[2],goal=eps)
        assert result['winding']!=0
        print('DIRECTED NONZERO MATERIAL TANGENT WINDING AND FIXED-NORMAL FLOOR',{k:v for k,v in result.items() if k not in ['vertices','sides']},flush=True)
        (out/'whole-circle-directed-normal-phase-winding-and-signed-dyadic-polygon.json').write_text(json.dumps(result));return
    raise ArithmeticError('no complete winding cover on the requested panel depths')
if __name__=='__main__':main()
