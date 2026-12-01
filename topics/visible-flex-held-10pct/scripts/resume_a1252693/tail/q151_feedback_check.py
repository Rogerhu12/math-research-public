"""Evaluate every original coupled residual at exactly the deep nonlinear reference height."""
import argparse,gzip,json
from pathlib import Path
import numpy as np
from scipy.integrate._bvp import collocation_fun,estimate_rms_residuals
from scipy.interpolate import PPoly
from q151_annulus import Annulus,Q,R,fl,digest,SOURCES

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('field','history','return','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--outer',default='.00001');a=parser.parse_args();retpath=getattr(a,'return');dn=json.loads(retpath.read_text());his=json.loads(a.history.read_text());sha=digest(a.field)
    assert dn['verified'] and dn['field']==sha and his['source_sha256']==list(SOURCES)
    if 'packet' in dn:
        packet=retpath.with_name('response.json.gz');assert digest(packet)==dn['packet'];body=json.loads(gzip.decompress(packet.read_bytes()));resp=body['response'];assert resp['converged'] and max(resp['blocks'].values())==dn['residual']<1e-9 and body['source']['annulus_sha256']==sha
        dn['root_blocks']=resp['blocks'];dn['saved_root']=dn['packet']
    rr=next(r for r in his['history'] if r.get('accepted') and r.get('field_sha256')==sha)
    fn=retpath.with_name('boundary.npz');assert digest(fn)==dn['boundary_sha256']
    z=np.load(fn);f=np.load(a.field);t=f['x'];y=f['y'];m=(len(y)-1)//2;pp=PPoly(f['c'],t);assert z['geometry'].item()==rr['metric'] and z['source_field'].item()==sha
    fl.RO=Q(a.outer);cs=[(Q(i),Q(j),list(map(Q,c))) for i,j,c in his['geometry']];geom=fl.numerical(cs);model=Annulus(geom,f['Hphysical'],np.zeros(m),rr['angles']);assert abs(geom[1]-t[-1])<1e-12
    U,P,J,second=(z[k] for k in ('U','P','J','physical_second'));assert np.array_equal(y[:m,0],U) and J.shape==(m+1,m) and np.isfinite(J).all()
    model.U0=U;model.P0=P;model.J0=J;model.scale=1.;val=model.bc(y[:,0],y[:,-1]);rms=0.;colmax=0.;S=D=1.
    def rhs(x,z,unused):return model.rhs(x,z)
    def spline(x,k=0):return pp(x,k).T
    for i in range(0,len(t)-1,24):
        sl=slice(i,min(i+25,len(t)));xx=t[sl];dy=np.diff(xx);res,ym,_,fm=collocation_fun(rhs,y[:,sl],None,xx,dy);rm=1.5*res/dy
        rms=max(rms,float(np.max(estimate_rms_residuals(rhs,spline,xx,dy,None,rm,fm))));colmax=max(colmax,float(np.max(abs(res))))
        A,E,w,s,p,ut,utt,B,v=model.point(xx,y[:,sl]);S=min(S,float(s.min()));D=min(D,float((1-w*w*(ut*ut+(1+p)**2/E)).min()))
    phi=np.array([0.]);A=model.background(phi)[2][0];at=y[:,0:1];d2=model.wi/model.ri*(model.rhs(phi,at)[m:,0]+A*at[m:,0]);
    result=dict(source=sha,deep_root=dn['saved_root'],deep_boundary=dn['boundary_sha256'],metric=rr['metric'],scale=rr['scale'],collocation_nodes=len(t),modes=m,
                physical_H_exact_reference=True,inner_normalized_height_difference=0.,inner_slope_delta_normalized=float(max(abs(y[m:,0]-P))),
                inner_slope_delta_physical=float(model.wi*max(abs(y[m:,0]-P))),inner_second_delta_physical=float(max(abs(d2-second))),
                angular_projection_minimum=S,height_graph_minimum=D,annulus_collocation_max=colmax,annulus_RMS=rms,annulus_BC=float(max(abs(val))),deep_blocks=dn['root_blocks'],
                complete_finite_tolerance_check=bool(rms<=rr['root_tolerance'] and max(abs(val))<1e-10 and max(dn['root_blocks'].values())<1e-9 and min(S,D)>0),
                scope='The returned original annulus is evaluated without changing its height at the true nonlinear deep solution. Residual and jet checks at that exact pair do not use a linearization to approximate the deep value.')
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(result,flush=True)
if __name__=='__main__':main()
