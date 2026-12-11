"""Enclose whole angle/time cells on the actual continued spherical worlds, including the connector to the old implicit endpoint."""
import sys,json
from pathlib import Path
import numpy as np
from numba import njit
from flint import arb,ctx
import r940_change_the_true_terminal_sphere_to_lengthen_every_retained_shortcut_between_its_two_actual_macro_marks as first
import r940_recheck_both_second_form_pencils_on_only_the_remaining_angles_of_the_explicit_595_segment_spherical_motion as cert
mass=cert.mass

@njit
def region(verts,idx,ms,L,H,n):
    failed=[];marg=np.full(3,1e9);h=np.pi/n
    qp=min(10.,1/max(1e-16,-L))-2e-8;qm=min(10.,1/max(1e-16,H))-2e-8
    for k in range(len(idx)):
        x=np.empty((6,2))
        for j in range(6):
            lo=1e10;hi=-1e10
            for pos in idx[k]:
                for t in range(len(verts)):
                    val=verts[t,pos,j];lo=min(lo,val);hi=max(hi,val)
            er=9*h*h*ms[j]+3e-9;x[j,0]=lo-er;x[j,1]=hi+er
        raw=cert.stage.signed_curv(x)
        p=max(qp-raw[0],cert.pencil.lower(x,qp));star=1/raw[2]+L-3e-8
        for j in range(3,6):
            z=x[j,0];x[j,0]=-x[j,1];x[j,1]=-z
        m=max(qm-raw[1],cert.pencil.lower(x,qm))
        marg[0]=min(marg[0],p);marg[1]=min(marg[1],m);marg[2]=min(marg[2],star)
        if min(m,p,star)<=0:failed.append(k)
    return np.array(failed,dtype=np.int64),marg

def main():
    q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=160
    get=lambda name:np.load(next(root.rglob(name)))
    oa=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz');ax=get('analytic-reciprocal-sphere-6-0.npz')['axes']
    wr=get('physical-shortcut-exchange-on-the-terminal-three-integral-sphere.npz')['coefficients']
    c20=np.load(root/'projected-chord'/'projected-terminal-physical-coefficients-and-independent-addresses.npz')['coefficients']
    c42=np.load(root/'focus'/'projected-terminal-physical-coefficients-and-independent-addresses.npz')['coefficients']
    dual=get('after-twenty-true-dual-distance-calibration.npz')
    m=first.joint.Model(6);m.centers=list(np.split(ax,np.cumsum([2*j+1 for j in range(6)])))
    ang,w=first.joint.quad(q['quad']);tab=m.tab(ang);v=oa['donor'];rr=first.last.RawGeometry(ax,ang);z=rr.B@oa['coeff'][0]
    _,_,A,M,_=first.geo.moments(z,np.zeros_like(z),rr.B@v,w,0.,0.,True);ref=np.array([M,M*M-4*np.pi*A])
    coeff=[];scales=[];ds=[]
    for raw in np.vstack((wr,c20[1:],c42[1:])):
        cc=first.prev.fit_mass(raw,v,tab,w,float(oa['target']))[0];ss=first.prev.Section(m,cc,float(bal['offset']),tab,w,v,ref)
        coeff.append(ss.c);scales.append(ss.s);ds.append(ss.d)
    assert len(coeff)==43
    # Use the exact binary physical member for which the global potential was enclosed.
    coeff[20]=dual['coefficients'];scales[20]=float(dual['scale']);ds[20]=float(dual['offset'])
    coeff=np.array(coeff);scales=np.array(scales);ds=np.array(ds)
    np.savez_compressed(out/'actual-physical-spherical-changes-and-linear-Steiner-clock.npz',coeff=coeff,s=scales,d=ds,axes=ax,radius=q['radius'])
    base=mass.build_samples(ax,np.vstack((coeff,oa['coeff'][-1],v)));data=np.moveaxis(base,2,0);R=mass.dy(q['radius'])
    bmin,bmax=q['beta'];S=arb(str(q['s'][0])).union(arb(str(q['s'][1])));D=arb(str(q['d'][0])).union(arb(str(q['d'][1])))
    lo=lambda s,d:(d-R)/s
    hi=lambda s,d:(d+R)/s
    I96=mass.WorldGrid.axes(None,192,False,False);rules={};remain=[];hist=[];windows=[];maxsplit=q['split']
    def test(j,cur,oth,S0,D0,S1,D1,it):
        aa=it/maxsplit;bb=(it+1)/maxsplit;vertices=[];LL=[];HH=[]
        for tt in (aa,bb):
            for cp in cur:vertices.append((1-tt)*cp+tt*oth)
            t=mass.dy(tt);sd=(1-t)*S0+t*S1;dd=(1-t)*D0+t*D1
            LL.append(lo(sd,dd));HH.append(hi(sd,dd))
        L=float(min(z.lower() for z in LL))-1e-9;H=float(max(z.upper() for z in HH))+1e-9
        bounds=np.max([mass.bounds(mass.grid(V,I96),96) for V in vertices],axis=0)+1e-7
        n=q['levels'][0];cells=np.arange(2*n*n);windows.append([j,it,L,H])
        for lev,n in enumerate(q['levels']):
            if not len(cells):break
            if lev:
                a=2*(cells//n);b=2*(cells%n);cells=np.stack([(a+k)*2*n+b+l for k in (0,1) for l in (0,1)],1).ravel()
            if n not in rules:rules[n]=mass.WorldGrid.axes(None,2*n,False,False)
            a=cells//(2*n);b=cells%(2*n)
            ids=np.stack([(a+k)*2*n+(b+l)%(2*n) for k in (0,1) for l in (0,1)],1)
            vs,inv=np.unique(ids.ravel(),return_inverse=True);iv=inv.reshape(-1,4)
            arr=np.array([cert.sample.sparse_grid(rules[n],vs,V,n) for V in vertices])
            bad,gap=region(arr,iv,bounds,L,H,n);hist.append([j,it,n,len(cells),len(bad),*gap]);cells=cells[bad]
            if len(cells)>q['max_left'] and n>=768:break
        if len(cells):
            cells=np.sort(cells);s=np.r_[0,np.flatnonzero(np.diff(cells)!=1)+1];e=np.r_[s[1:],len(cells)]
            remain.extend([j,it,n,int(cells[i]),int(k-i)] for i,k in zip(s,e))
        return len(cells)
    for j in range(-1,len(coeff)-1):
        if j<0:
            # The full previous beta/s/d intervals are retained, although each comes from one common root.
            cur=[data[-2]+z*data[-1] for z in (bmin-2e-12,bmax+2e-12)];S0,D0=S,D
        else:cur=[data[j]];S0,D0=mass.dy(scales[j]),mass.dy(ds[j])
        S1,D1=mass.dy(scales[j+1]),mass.dy(ds[j+1]);cnt=sum(test(j,cur,data[j+1],S0,D0,S1,D1,it) for it in range(maxsplit))
        print('COMPLETE CONNECTOR OR ACCUMULATED PHYSICAL TERMINAL SEGMENT',j,cnt,flush=True)
        np.savez_compressed(out/'all-focal-and-radial-support-cells-on-the-continued-physical-sphere.npz',angular=hist,remaining=remain,windows=windows,radius=q['radius'])
if __name__=='__main__':main()
