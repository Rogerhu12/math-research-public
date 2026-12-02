"""Transfer the actual cap to the analytic common terminal jet with interval-controlled collar geometry."""
import argparse,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from fixed_cuff_modes import bend_bounds
from rotational_core import read,sha,deriv,size,upper,lower
from affine_macro_cartan import field_data,fl
from affine_macro_polynomials import atoms,background

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cap','finite','geometry','field','port','terminal','raw','shape','out'):
        p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();cert=read(a.finite);geo=read(a.shape);wi=read(a.terminal);m=read(a.cap.with_suffix('.json'))
    assert sha(a.cap)==cert['cap']==geo['cap']==m['arrays'] and sha(a.finite)==geo['certificate']
    assert sha(a.port)==wi['port']==cert['port']==geo['port'] and sha(a.raw)==wi['raw']==cert['ideal_raw']
    assert sha(a.geometry)==m['geometry'] and sha(a.field)==m['field'] and cert['metric']==m['fixed_metric']
    assert geo['positive'] and geo['marked_metric']==cert['marked_metric']
    D=[list(map(F,row)) for row in wi['terminal_difference_L1_by_radial_and_angular_order']]
    with np.load(a.cap) as z,np.load(a.port) as pp:
        l,R=map(F,z['knots'][-2:]);N=len(z['odd']);oo=list(map(int,z['odd']));ee=list(map(int,z['even']));axes=[0]*N+[1]*N+[2]*(N+1);freq=oo+oo+[0]+ee
        # The exact endpoint convention is P; use those words in the base physical Hessian bound.
        B=bend_bounds(l,R-l,z['jets'][:,:,-2],pp['jets'],freq,axes,F(z['pole'].item()),{})
    H=[list(map(F,t)) for t in [(0,0,0,10,-15,6),(0,0,0,-4,7,-3),(0,0,0,F(1,2),-1,F(1,2))]]
    h=R-l
    def derivative_bound(rad,angle):
        val=F(0)
        for b,C in enumerate(H):
            for _ in range(rad): C=deriv(C)
            val+=D[b][angle]*size(C)*h**(b-rad)
        return val
    pos=derivative_bound(0,0);dr=derivative_bound(1,0);dt=derivative_bound(0,1)
    d1=dr+dt/l
    d2=max(derivative_bound(2,0),derivative_bound(0,2)/l**2+dr/l)+derivative_bound(1,1)/l+dt/l**2
    h0=max(sum(v[b] for v in B) for b in (3,5))+sum(v[4] for v in B)
    _,_,t,*_=field_data(a.field,a.geometry);wabs=F(0)
    for x,y in atoms(l,R):
        w,_=background(x,y,fl.K,R,t);wabs=max(wabs,size([F(v,w.den) for v in w.a[:,0]]))
    eps=F(cert['whole_continuous_cap_metric']);old=geo['shape_bounds']
    assert eps<1 and wabs<1 and d1<1-eps
    minsv=1-eps;maxsv=(1+eps)*(1+wabs)
    area=minsv**2;normal=2*(maxsv*d1+d1**2)/area
    # For a unit material direction, |II_new-II_old| <= |D²dX| + |n_new-n_old| |D²X_old|.
    knew=F(old['K'])/(1-d1/minsv)**2+(d2+normal*h0)/(minsv-d1)**2
    e=eps+2*(1+eps)*d1+d1**2
    sup=F(old['support'])-F(old['radius'])*normal-pos;rad=F(old['radius'])+pos
    out=dict(source=sha(Path(__file__)),cap=sha(a.cap),finite=sha(a.finite),shape=sha(a.shape),terminal=sha(a.terminal),port=sha(a.port),raw=sha(a.raw),fixed_marked_metric=cert['marked_metric'],
             physical_interval=[str(l),str(R)],endpoint='Arclength-normalized X, signed Frenet V, Gauss U of raw, prior to any finite projection.',
             ambient_C0=upper(pos),ambient_D1=upper(d1),ambient_D2=upper(d2),previous_chart_D2=upper(h0),normal_change=upper(normal),
             full_cap_metric=upper(e),unmarked_K=upper(knew),unmarked_support=lower(sup),unmarked_radius=upper(rad),
             normalized_area=lower(min(F(geo['full_cap_area_lower']),(minsv-d1)**2)))
    a.out.write_text(json.dumps(out,indent=2)+'\n');print(out,flush=True)
if __name__=='__main__':main()
