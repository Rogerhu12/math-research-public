"""Transfer earned fixed-g shoulder node variations to physical Cartesian Hermite/Fourier coefficients."""
import argparse,json
from pathlib import Path
import numpy as np
from cartesian_band_domain import read,sha
from shoulder_only_dn import audit,install_recorded
from smallcut_c2_representative import SharedJetQuintic


def nodal_jets(flow,s,y,p):
    # Exact formulas used by the instance's bound adapt_c2_interpolant before its binary64 PPoly serialization.
    # Its real cast inside the constructor is excluded when differentiating the physical two jets.
    d=flow.adapt_fun(s,y,p);fr,_,dw=flow.velocity_s(s,y,d);dd=flow.project(dw-fr['geo']['s2'],flow.B)/flow.q
    return np.stack([y,d,dd])


def meantangent(flow,base,ds,k,angular,order,scale):
    _,b1,b2=flow.basis(angular);g,w=np.polynomial.legendre.leggauss(order);h=np.diff(k);at=((k[:-1]+k[1:])[:,None]+h[:,None]*g)/2;ar=at.ravel();vel=np.empty(len(ar))
    for i in range(0,len(ar),8):
        x=ar[i:i+8];y=base(x)+1j*scale*ds(x);c=flow.base(x)+flow.q*y;fr=flow.frame(x,c,b1,b2);vel[i:i+len(x)]=fr['V'][:,:,2].imag.mean(axis=1)/scale
    value=np.r_[0.,np.cumsum(h/2*(vel.reshape(-1,order)@w))];first=np.empty(len(k));second=np.empty(len(k))
    for i in range(0,len(k),8):
        x=k[i:i+8];y=base(x)+1j*scale*ds(x);yp=base(x,1)+1j*scale*ds(x,1);fr,_,dw=flow.velocity_s(x,y,yp,b1,b2)
        first[i:i+len(x)]=fr['V'][:,:,2].imag.mean(axis=1)/scale;second[i:i+len(x)]=dw[:,:,2].imag.mean(axis=1)/scale
    return np.stack([value,first,second])


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for v in ('shoulder','source','tensor','out'):ap.add_argument('--'+v,type=Path,required=True)
    ap.add_argument('--directions',type=Path);ap.add_argument('--receipt',type=Path);ap.add_argument('--heights',default='0,1,2,3');ap.add_argument('--angular',type=int,default=256);ap.add_argument('--order',type=int,default=6);a=ap.parse_args();sh=read(a.shoulder/'summary.json');install_recorded(a.shoulder.parent/'regular-port-48.json',sh['port_file_sha256']);_,obj,flow,sol=audit.read_field(a.source.resolve(),a.shoulder);base=SharedJetQuintic.from_ppoly(sol.sol)
    with np.load(a.shoulder/'state.npz') as z:x=z['x'];y=z['y'];p=z['p']
    with np.load(a.tensor) as z:k=z['knots'];odd=z['odd'];even=z['even'];sj=z['jets'];warp=z['chart_warp'].item();width=float(z['lift_width'])
    bind=read(a.tensor.with_name('tensor-binding.json'));assert bind['tensor_sha256']==sha(a.tensor) and bind['source_raw_sha256']==sha(a.shoulder/'state.npz') and bind['source_physical_sha256']==sha(a.shoulder/'physical.npz')
    assert np.array_equal(obj.chart(x,p[0])[0],sol.x) and np.array_equal(sol.y,y);n,nn=y.shape;assert n==1+3*len(even) and len(k)>=nn
    # Audit each physical knot against the genuinely stored PPoly, including the last possible left-limit rounding.
    diff=np.zeros(3)
    for i in range(0,nn,8):
        sl=slice(i,min(i+8,nn));ss=sol.x[sl];jj=nodal_jets(flow,ss,y[:,sl].astype(np.longdouble),p);test=np.stack([sol.sol(ss,j) for j in range(3)]);diff=np.maximum(diff,np.max(abs(jj-test),axis=(1,2)))
    assert np.max(diff)<1e-7
    out=a.out;out.parent.mkdir(parents=True,exist_ok=True);head=dict(source=sha(Path(__file__)),state=sha(a.shoulder/'state.npz'),physical=sha(a.shoulder/'physical.npz'),tensor=sha(a.tensor),fixed_chart_warp=warp,base_nodal_physical_jet_max=np.asarray(diff,dtype=float).tolist())
    if not a.directions:out.write_text(json.dumps({**head,'scope':'Base physical two-jet correspondence only.'},indent=2)+'\n');print(head);return
    proof=read(a.receipt);assert proof['directions']==sha(a.directions) and proof['raw_state']==head['state'] and proof['physical_polynomial']==head['physical']
    indices=[int(x) for x in a.heights.split(',')];assert indices and all(0<=x<len(even) for x in indices)
    with np.load(a.directions) as z:
        assert np.array_equal(z['x'],x) and np.array_equal(z['physical_s'],sol.x) and np.array_equal(z['base_parameters'],p)
        directions=z['node_state_dH'][:,:,indices];params=z['parameters_dH'][:,indices];end=z['endpoint_dH'][:,indices]
    data=np.zeros((len(indices),3,len(sj[0]),len(k)));M=len(even);m=len(odd);scale=1e-20
    for j,idx in enumerate(indices):
        dy=directions[:,:,j].T;jets=np.empty((3,n,nn));assert np.array_equal(dy[:,-1],end[:,j]);pp=p+1j*scale*params[:,j]
        for i in range(0,nn,8):
            sl=slice(i,min(i+8,nn));yy=y[:,sl]+1j*scale*dy[:,sl];jets[:,:,sl]=nodal_jets(flow,sol.x[sl],yy,pp).imag/scale
        rep=SharedJetQuintic(sol.x,jets);Y=np.stack([rep(k,i) for i in range(3)])*obj.q;dst=data[j];dst[:,0]+=Y[:,0];dst[:,m]+=Y[:,0]
        for h,mode in enumerate(even):
            R=Y[:,1+h];T=Y[:,M+1+h];lo=(int(mode)-2)//2;hi=int(mode)//2
            dst[:,lo]+=(R-T)/2;dst[:,hi]+=(R+T)/2;dst[:,m+lo]+=(T-R)/2;dst[:,m+hi]+=(R+T)/2;dst[:,2*m+1+h]=Y[:,2*M+1+h]
        dst[:,2*m]=meantangent(flow,base,rep,k,a.angular,a.order,scale)
        assert np.all(np.isfinite(dst)) and abs(dst[0,2*m+1+idx,-1]+1)<2e-7
        print('physical H index',idx,'stored',flush=True)
    raw=out.with_suffix('.npz');np.savez_compressed(raw,knots=k,odd=odd,even=even,indices=indices,cartesian_jets=data,core_lift_width=width)
    out.write_text(json.dumps({**head,'directions':sha(a.directions),'return':sha(a.receipt),'arrays':sha(raw),'height_indices':indices,'vertical_mean_angles':a.angular,'vertical_mean_order':a.order,'scope':'Full exterior Cartesian tensor directions with shared radial two-jets. Center analytic lift is excluded and must be matched to zero by a smooth interior cutoff if used as corrections.'},indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
