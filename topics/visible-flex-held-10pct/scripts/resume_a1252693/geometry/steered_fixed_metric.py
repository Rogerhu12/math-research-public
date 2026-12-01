"""Re-solve a selected physical q151 annulus on frozen geometry after radial/angular refinement."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from annulus_lobatto import Annulus,Q,R,W,fl,SOURCES,digest,polynomials,values,assemble,condensed_step,interpolated,physical,restrict_or_lift
from annulus_steer import curv

def grid(native,breaks,sub):
    # Use the exact metric knot when it already coincides with an old adaptive node.
    t=list(native)
    for k in breaks:
        idx=np.searchsorted(t,k)
        near=min((j for j in (idx-1,idx) if 0<=j<len(t)),key=lambda j:abs(t[j]-k))
        if abs(t[near]-k)<2e-12:t[near]=k
        else:t.insert(idx,k)
    t=np.asarray(t)
    return np.r_[(t[:-1,None]+np.diff(t)[:,None]*np.arange(sub)/sub).ravel(),t[-1]]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','geometry','native','port','tensor','cap','basis','out'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--exact-rim',type=Path,help='At the anchor scale impose the exact stored physical height bits from this accepted field.')
    p.add_argument('--stream',action='store_true',help='Stream local derivative pivots twice for a smaller RAM footprint.')
    p.add_argument('--tangent-predictor',action='store_true',help='Predict from the exact differentiated fixed-grid boundary system after an accepted root.')
    p.add_argument('--scales',help='Genuine fixed-geometry amplitude continuation, ending at the requested source amplitude.')
    p.add_argument('--modes',type=int,default=32);p.add_argument('--angles',type=int,default=264)
    p.add_argument('--sub',type=int,default=1);p.add_argument('--iterations',type=int,default=14)
    p.add_argument('--affine-boundary',type=Path,help='Optional genuine DN linearization at a separately documented anchor.')
    a=p.parse_args()
    stepper=condensed_step
    if a.stream:
        from streamed_lobatto import correction as stepper
    a.out.mkdir(exist_ok=True,parents=True)
    z=np.load(a.field);h=json.loads(a.geometry.read_text());assert tuple(h['source_sha256'])==SOURCES
    sha=z['geometry'].item();assert all(e['metric']==sha for e in h['history'])
    assert hashlib.sha256(json.dumps(h['geometry'],separators=(',',':')).encode()).hexdigest()==sha
    raw=json.loads((a.field.parent/'history.json').read_text());row=next(r for r in raw if r['accepted'] and r['field_sha256']==digest(a.field))
    port=json.loads(a.port.read_text());assert port['config_sha256']==fl.CONFIG and len(port['D'])>=a.modes
    if port['graph_sha256']!=fl.GRAPH:assert port['verified_prefix_graph_sha256']==fl.GRAPH and digest(a.port.with_name('graph.json.gz'))==port['graph_sha256']
    source=(a.tensor,a.cap,a.basis);assert tuple(digest(f) for f in source)==SOURCES
    pol,df=polynomials(*source);assert df['exact_common_cartesian_twojet']
    H=np.array([float(values(pol[2,2*i],Q(1))[0]) for i in range(1,a.modes+1)])
    s=float(z['scale']);over=min(len(H),len(z['Hphysical']));assert np.max(abs(s*H[:over]-z['Hphysical'][:over]))<1e-16
    denom=1.
    if a.exact_rim:
        rz=np.load(a.exact_rim);records=json.loads((a.exact_rim.parent/'history.json').read_text())
        assert any(rr['accepted'] and rr['field_sha256']==digest(a.exact_rim) for rr in records)
        assert rz['geometry'].item()==sha
        denom=float(rz['scale']);over=min(len(H),len(rz['Hphysical']));H*=denom
        assert np.max(abs(H[:over]-rz['Hphysical'][:over]))<1e-16
        H[:over]=rz['Hphysical'][:over]
    cells=[(Q(l),Q(u),list(map(Q,c))) for l,u,c in h['geometry']]
    if any(min(c)<=0 and fl.polynomial_range(c)[0]<=0 for l,u,c in cells):raise ValueError('Unverified positivity of a metric cell')
    fl.RO=Q(1,10**5);mesh=fl.numerical(cells)
    md=Annulus(mesh,H,np.array(port['D'][:a.modes]),a.angles);md.qr=True;md.scale=s
    ck=Annulus(mesh,H,np.array(port['D'][:a.modes]),max(a.angles*2,512))
    if a.affine_boundary:
        d=np.load(a.affine_boundary);m0=len(d['U']);assert m0<=a.modes and d['J'].shape==(m0+1,m0)
        # Original 1152-span inner profile and scale are unaltered by all controls.
        for mm in (md,ck):
            mm.U0[:m0]=d['U'];mm.P0[:m0+1]=d['P'];mm.J0[:m0+1,:m0]=d['J']
    native=np.load(a.native)['x'];assert abs(native[-1]-mesh[1])<1e-12 and native[0]==0
    t=grid(native,md.breaks,a.sub);sp=CubicHermiteSpline(z['x'],restrict_or_lift(z['y'].T,a.modes),restrict_or_lift(z['dy'].T,a.modes))
    last=np.column_stack((sp(t),sp(t,1)));lastS=s;before=None;rows=[];tangent=None
    scales=[s] if not a.scales else [float(k) for k in a.scales.split(',')]
    for index,s in enumerate(scales):
        x=last*s/lastS if before is None else last+(s-lastS)/(lastS-before[0])*(last-before[1])
        if tangent is not None:x=last+tangent*(s-lastS)
        norms=[];accepted=False
        for j in range(a.iterations):
            f,dom=assemble(md,t,x,s/denom);v=float(np.max(abs(f)));norms.append(v)
            if dom>0 and v<3e-9:accepted=True;break
            dx=stepper(md,t,x,s/denom);merit=f@f
            for i in range(12):
                x1=x-dx*2.**(-i);fz,dz=assemble(md,t,x1,s/denom)
                if dz>0 and fz@fz<merit:x=x1;break
            else:break
        y,v=np.split(x,2,axis=1);checks=[]
        for frac in (0.,.25,.5,.75,1.):
            yq,vq=interpolated(y,v,np.diff(t),frac);eq,detail=physical(ck,t[:-1]+frac*np.diff(t),yq,vq)
            checks.append(dict(fraction=frac,projected=float(np.max(abs(eq))),S=float(detail[0]),D=float(detail[1]),raw=float(detail[2]),physical_Darboux=float(detail[3])))
        K,S=curv(t,x,a.modes,md.background(t),129);path=a.out/f'field-{index:03d}.npz'
        np.savez_compressed(path,x=t,y=y.T,dy=v.T,scale=s,Hphysical=(s/denom)*H,geometry=sha)
        rec=dict(accepted=accepted,modes=a.modes,scale=s,radial_nodes=len(t),field_sha256=digest(path),input_sha256=digest(a.field),geometry_sha256=sha,
                 exact_rim_sha256=digest(a.exact_rim) if a.exact_rim else None,controls=row.get('controls'),source_sha256=SOURCES,port_sha256=digest(a.port),affine_boundary_sha256=digest(a.affine_boundary) if a.affine_boundary else None,
                 checks=checks,iterations=norms,minS=float(np.min(S)),sampled_local_principal=float(np.max(K)))
        rows.append(rec);(a.out/'history.json').write_text(json.dumps(rows,indent=2)+'\n')
        print(accepted,s,a.modes,len(t),norms[-1],rec['minS'],rec['sampled_local_principal'],flush=True)
        if not accepted:raise SystemExit(1)
        if abs(s-lastS)>1e-14:before=(lastS,last)
        lastS=s;last=x
        if a.tangent_predictor and index+1<len(scales):
            _,tangent=stepper(md,t,x,s/denom,True)
            tangent/=denom

if __name__=='__main__':main()
