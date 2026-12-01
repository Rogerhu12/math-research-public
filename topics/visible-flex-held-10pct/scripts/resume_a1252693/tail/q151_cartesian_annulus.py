"""Develop and measure the Cartesian twofold annulus in a stated inner frame.

At the current inner endpoint use X+iY=r_i exp(i theta), radial phase zero.
The microscopic solution supplies the final common inner frame separately.
"""
import argparse
import json
import hashlib
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly,PPoly
from q151_annulus import Annulus,Q,R,fl,digest,SOURCES
from threefold_micro_development import integ,spectral


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('field','history','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--angles',type=int,default=512);parser.add_argument('--per-span',type=int,default=4)
    parser.add_argument('--accepted-history',type=Path,help='Original physical state receipts when the exact implicit geometry was stored separately')
    parser.add_argument('--rim',type=Path,help='Save all six physical Cartesian rim jets')
    parser.add_argument('--compare-rim',type=Path,help='Compare with the measured full q151 original external shoulder after rigid alignment')
    parser.add_argument('--native-nodes',type=Path,help='Every verified physical native circle and its fixed material background')
    parser.add_argument('--native-stride',type=int,default=1)
    parser.add_argument('--outer',default='.00001');a=parser.parse_args()
    h=json.loads(a.history.read_text());assert tuple(h['source_sha256'])==SOURCES
    sha=digest(a.field)
    if a.accepted_history:
        records=json.loads(a.accepted_history.read_text());rec=next(v for v in records if v['accepted'] and v['field_sha256']==sha);fixed=hashlib.sha256(json.dumps(h['geometry'],separators=(',',':')).encode()).hexdigest();assert any(v['accepted'] and v['metric']==fixed and v['scale']==rec['scale'] for v in h['history']);rec={**rec,'metric':fixed}
    else:rec=next(v for v in h['history'] if v.get('accepted') and v.get('field_sha256')==sha)
    f=np.load(a.field);t=f['x'];y=f['y'];M=len(f['Hphysical']);yp=PPoly(f['c'],t)(t,1).T if 'c' in f.files else f['dy'];assert yp.shape==y.shape and f['geometry'].item()==rec['metric']
    fl.RO=Q(a.outer);c=[(Q(i),Q(j),list(map(Q,v))) for i,j,v in h['geometry']];mesh=fl.numerical(c)
    assert abs(t[-1]-mesh[1])<1e-12 and len(y)==2*M+1
    model=Annulus(mesh,f['Hphysical'],np.zeros(M),a.angles)
    r0,w,A=model.background(t);r0[-1]=R
    # Define a C2 scalar height from one value and two physical radial derivatives at every knot.
    H=(r0*w)[:,None]*y[:M].T;Hr=w[:,None]*y[M+1:].T;Hrr=(w/r0)[:,None]*(yp[M+1:]+A*y[M+1:]).T
    jets=np.stack([H,Hr,Hrr],axis=1);means=np.stack([w*y[M],(w/r0)*(yp[M]+A*y[M])],axis=1)
    source=None;native_geo=None;knots=r0;seam=None;cuff=None;lo=None
    if a.native_nodes:
        report=json.loads(a.native_nodes.with_name('physical.json').read_text());assert report['physical']==digest(a.native_nodes) and report['field']==sha and report['metric']==rec['metric']
        z=np.load(a.native_nodes);raw=z['nodes'][::-1];native_geo=z['background'];lo=float(z['rotational']);cuff=float(z['cuff']);source=z['source'].item();assert M in (24,32) and raw.shape[1]==3*M+4 and abs(raw[-1,0]/r0[0]-1)<2e-13 and 0<cuff<lo<raw[0,0] and a.native_stride>=1
        # Common radius uses the actual annulus endpoint for each of its jets.
        # Keep the discrepancy before replacing the microscopically close native values.
        native=raw[:,2:2+3*M].reshape(-1,3,M);nm=raw[:,-2:];seam=np.max(abs(native[-1]-jets[0]),axis=1).tolist()+abs(nm[-1]-means[0]).tolist()
        knots=np.r_[lo,raw[:-1,0],r0];jets=np.concatenate([np.zeros((1,3,M)),native[:-1],jets]);means=np.concatenate([np.zeros((1,2)),nm[:-1],means]);assert np.all(np.diff(knots)>0)
    height=BPoly.from_derivatives(knots,jets);mean=BPoly.from_derivatives(knots,means)
    theta=2*np.pi*np.arange(a.angles)/a.angles;m=2*np.arange(1,M+1)[:,None];co=np.cos(m*theta);dt=-m*np.sin(m*theta);dtt=-m*m*co
    ts=np.r_[np.ravel(t[:-1,None]+np.diff(t)[:,None]*np.arange(a.per_span)[None,:]/a.per_span),t[-1]]
    rad,w,A=model.background(ts);rad[-1]=R;wp=w*A/rad
    if native_geo is not None:
        ns=native_geo[(native_geo[:,0]>=lo)&(native_geo[:,0]<r0[0]*(1-1e-14))][::a.native_stride];assert abs(ns[0,0]/lo-1)<1e-12;ns[0,0]=lo
        rad=np.r_[ns[:,0],rad];w=np.r_[ns[:,1],w];wp=np.r_[ns[:,2],wp];assert np.all(np.diff(rad)>0)
    H,Hr,Hrr=[height(rad,i) for i in range(3)];mp=mean(rad);mpp=mean(rad,1)
    # For numerically tiny radii retain the horizontal perturbation C rather than subtracting r after integration.
    C=np.empty((3,len(rad),a.angles),dtype=complex)
    for start in range(0,a.angles,16):
        sl=slice(start,min(start+16,a.angles));wb=w[:,None];E=1+wb**2
        p=mp[:,None]+Hr@co[:,sl];fr=wb+p;frr=wp[:,None]+mpp[:,None]+Hrr@co[:,sl];P=(H@dt[:,sl])/rad[:,None]
        g=-(2*wb*p+p*p);speed=np.sqrt(1+g);D=1-P*P-fr*fr/E
        if D.min()<=0 or speed.min()<=0:raise ValueError('The horizontal projection is singular')
        phir=-P*np.sqrt(E)*(frr-wb*wp[:,None]*fr/E)/(speed**2*np.sqrt(D));phi=integ(phir,rad)
        ei=np.exp(1j*phi);v=(g/(speed+1))*ei+np.expm1(1j*phi)
        C[0,:,sl]=integ(v,rad);C[1,:,sl]=v;C[2,:,sl]=((wb*wp[:,None]-fr*frr)/speed+1j*speed*phir)*ei
    phase=np.exp(1j*theta);maxK=maxmetric=0.;minjac=np.inf;worst=None
    def stack(x,z):return np.stack([x.real,x.imag,z],axis=-1)
    def dot(x,y):return np.einsum('ijk,ijk->ij',x,y)
    for start in range(0,len(rad),32):
        sl=slice(start,min(start+32,len(rad)));r=rad[sl,None];v,vr,vrr=C[:,sl];vt=spectral(v,1);vtt=spectral(v,2);vrt=spectral(vr,1)
        ur=phase*(1+vr);ut=phase*(1j*(1+v/r)+vt/r);zr=w[sl,None]+mp[sl,None]+Hr[sl]@co;zt=(H[sl]@dt)/r
        Xr=stack(ur,zr);Xt=stack(ut,zt);normal=np.cross(Xr,Xt);normal/=np.linalg.norm(normal,axis=-1)[:,:,None]
        Xrr=stack(phase*vrr,wp[sl,None]+mpp[sl,None]+Hrr[sl]@co)
        # Subtract the planar Cartesian background algebraically before dividing by r.
        Xrt=stack(phase*(1j*(vr-v/r)+vrt-vt/r)/r,(Hr[sl]@dt-zt)/r)
        Xtt=stack(phase*(vr+(-v+2j*vt+vtt)/r)/r,((H[sl]@dtt)/r+zr)/r)
        g11,g12,g22=dot(Xr,Xr),dot(Xr,Xt),dot(Xt,Xt);b11,b12,b22=dot(normal,Xrr),dot(normal,Xrt),dot(normal,Xtt)
        det=g11*g22-g12*g12;tr=(b11*g22+b22*g11-2*b12*g12)/det;kg=(b11*b22-b12*b12)/det
        K=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*kg)))/2;idx=np.unravel_index(np.argmax(K),K.shape)
        if K[idx]>maxK:maxK=float(K[idx]);worst=[float(r[idx[0],0]),float(theta[idx[1]])]
        E=1+w[sl,None]**2;x=g11/E-1;y1=g22-1;F=g12/np.sqrt(E);maxmetric=max(maxmetric,float(np.max((abs(x+y1)+np.hypot(x-y1,2*F))/2)));minjac=min(minjac,float(np.min((ur.conj()*ut).imag)))
    result=dict(field_sha256=sha,geometry=rec['metric'],scale=rec['scale'],angles=a.angles,radial=len(rad),inner_frame='X+iY=ri exp(i theta), phi=0',
                sampled_cartesian_principal=maxK,worst_r_theta=worst,sampled_cartesian_relative_metric=maxmetric,minimum_horizontal_jacobian=minjac,
                span_definition='C2 quintic Hermite for nonconstant height and cubic Hermite for physical mean slope. The raw deep frame and seam require separate binding.')
    if native_geo is not None:
        if not np.isfinite([maxK,minjac,maxmetric]).all() or not minjac>0:raise ArithmeticError('Nonfinite or singular cap')
        result.update(inner_frame='Canonical fixed rotational frame from the positive-radius unmoved subdisk',native_source=source,physical_cuff=cuff,rotation_through=lo,native_common_jet_gaps=seam,span_definition='All nonconstant angular height jets use one C2 radial quintic Hermite field. Mean radial correction uses one cubic Hermite. Inside the stated rotational radius the immersion equals the exact surface of revolution of this same metric, including the flat open disk.')
    if a.rim or a.compare_rim:
        rv=R;v,vr,vrr=C[:,-1];phase=np.exp(1j*theta);xy=phase*(rv+v);xyr=phase*(1+vr);z=integ(w+mp,rad)[-1]+H[-1]@co;zr=w[-1]+mp[-1]+Hr[-1]@co;zrr=wp[-1]+mpp[-1]+Hrr[-1]@co
        der=lambda x,k:spectral(x[None,:],k)[0];pack=lambda v,z:np.stack([v.real,v.imag,z],axis=-1)
        ring=dict(X=pack(xy,z),Xr=pack(xyr,zr),Xt=pack(der(xy,1),der(z,1)),Xrr=pack(phase*vrr,zrr),Xrt=pack(der(xyr,1),der(zr,1)),Xtt=pack(der(xy,2),der(z,2)))
        if a.rim:np.savez_compressed(a.rim,theta=theta,**ring)
        if a.compare_rim:
            from scipy.signal import resample
            assert digest(a.compare_rim)=='e4be5c10213fb03bd02f437129efc266f41c9a940f7e18a01c3d32d03f01529f'
            original=np.load(a.compare_rim);target={name:resample(original[name],len(theta),axis=0) for name in ring};x=ring['X']-ring['X'].mean(axis=0);y=target['X']-target['X'].mean(axis=0);left,_,right=np.linalg.svd(x[:,:2].T@y[:,:2]);rot=left@right;deltas={}
            for key,current in ring.items():
                v=current.copy();v[:,:2]=v[:,:2]@rot;v[:,2]*=-1
                if key=='X':v+=target[key].mean(axis=0)-v.mean(axis=0)
                d=v-target[key];deltas[key]=dict(sup=float(np.max(np.linalg.norm(d,axis=1))),per_coordinate=np.max(abs(d),axis=0).tolist())
            result.update(original_shoulder=digest(a.compare_rim),external_twojet=deltas,alignment_planar_det=float(np.linalg.det(rot)),alignment_vertical_sign=-1)
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(result,flush=True)

if __name__=='__main__':main()
