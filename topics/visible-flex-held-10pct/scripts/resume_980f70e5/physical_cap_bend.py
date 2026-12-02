"""Differentiate the true cap Cartesian integration in paid original fixed-metric height directions."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly,CubicHermiteSpline
from cartesian_band_domain import sha,read
from cartesian_collar_family import nodal_rule
from affine_macro_cartan import field_data
from axisymmetric_cap_bend import background


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('field','geometry','tensor','band','columns','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--directions',default='0,1,2');p.add_argument('--cut',type=float,default=.0001);p.add_argument('--order',type=int,default=8);a=p.parse_args()
    indices=[int(x) for x in a.directions.split(',')];assert all(0<=x<32 for x in indices) and len(set(indices))==len(indices)
    parent=read(a.band.with_suffix('.json'));assert sha(a.band)==parent['arrays'] and parent['field']==sha(a.field) and parent['tensor']==sha(a.tensor)
    cr=read(a.columns/'receipt.json');nod=a.columns/'all-node-tangents.npz';assert sha(nod)==cr['nodal_tangent_file'] and cr['field']==parent['field']
    with np.load(a.band) as z:th=z['theta'];th=th[:len(th)//4+1];assert th[0]==0.
    with np.load(a.tensor) as z:rs=z['radius_jets'][1,0,-1];assert z['radius_jets'][2,0,-1]==0
    f,_,_,r,jj,mm,hsha=field_data(a.field,a.geometry);R=float(r[-1]);wds=a.cut;coef=f['coefficients'];i=np.flatnonzero(r>=1e-5)[0];r=r[i:];n=len(r)
    w,wp=background(r,R,coef)
    h=BPoly.from_derivatives(r,np.stack([np.asarray(x[i:]) for x in jj],axis=1));mean=CubicHermiteSpline(r,mm[0][i:],mm[1][i:]);fr=2*np.arange(1,len(f['Hphysical'])+1)
    theta=th+1e-19j;co=np.cos(np.outer(fr,theta));si=-fr[:,None]*np.sin(np.outer(fr,theta));qn,wg,I=nodal_rule(a.order);dh=np.diff(r);rq=r[:-1,None]+dh[:,None]*qn;flat=rq.ravel()
    def base(rr):
        zw,zp=background(rr,R,coef);zw=zw[:,None];zp=zp[:,None];p=zw+mean(rr)[:,None]+h(rr,1)@co;pr=zp+mean(rr,1)[:,None]+h(rr,2)@co;q=h(rr)@si;E=1+zw**2;D=1-p**2/E-(q/rr[:,None])**2;A=np.sqrt(E-p*p);ar=(zw*zp-p*pr)/A
        den=A*A*np.sqrt(E*D);yl=zw*zp*p-E*pr;om=(q/rr[:,None])*yl/den
        return zw,zp,p,pr,q,E,D,A,ar,den,yl,om
    ng=base(r);gg=base(flat)
    def integrate(y):
        g=y.reshape(n-1,a.order,-1);return np.vstack([np.zeros((1,g.shape[2])),np.cumsum(dh[:,None]*np.einsum('ioj,o->ij',g,wg),axis=0)])
    def midpoint(nod,gg):return nod[:-1,None,:]+dh[:,None,None]*np.einsum('pq,iqj->ipj',I,gg.reshape(n-1,a.order,-1))
    phi=integrate(gg[-1]);phase=theta+phi;mid=theta+midpoint(phi,gg[-1]).reshape(len(flat),len(th));cn,sn=np.cos(phase),np.sin(phase);cq,sq=np.cos(mid),np.sin(mid)
    init=[r[0]*np.cos(theta),r[0]*np.sin(theta)];x,y=init[0]+integrate(gg[7]*cq),init[1]+integrate(gg[7]*sq)
    xt=np.stack([x.imag/1e-19,y.imag/1e-19,-ng[4].real],-1);xr=np.stack([(ng[7]*cn).real,(ng[7]*sn).real,-ng[2].real],-1)
    def gates(rr):
        t=np.clip((rr-wds)/wds,0,1);return [x[:,None] for x in (t**3*(10-15*t+6*t**2),30*t*t*(1-t)**2/wds,60*t*(1-t)*(1-2*t)/wds**2)]
    def angular(z):return z.imag/1e-19
    dr=[];dt=[];edge=[];edge_t=[];spectral=[];angular_mismatch=[]
    with np.load(nod) as z:
        assert z['macro_count'].item()==13 and np.array_equal(z['x'],f['x']) and z['metric'].item()==cr['metric']==f['geometry'].item()
        # Keeping only selected original H variations limits memory; no regenerated variational rows enter.
        Y=z['y_tangent'][i:,:,13+np.array(indices)];V=z['dy_tangent'][i:,:,13+np.array(indices)]
    for col in range(len(indices)):
        yn=Y[:,:,col];vn=V[:,:,col];dy0=(r*w)[:,None]*yn[:,:32];dy1=w[:,None]*yn[:,33:];dy2=(w/r)[:,None]*vn[:,33:]+wp[:,None]*yn[:,33:]
        H=BPoly.from_derivatives(r,np.stack([dy0,dy1,dy2],axis=1));m=CubicHermiteSpline(r,w*yn[:,32],(w/r)*vn[:,32]+wp*yn[:,32])
        def variation(rr,b):
            zw,zp,p,pr,q,E,D,A,ar,den,yl,om=b;bb,bp,bpp=gates(rr)
            HH=H(rr);H1=H(rr,1);H2=H(rr,2);mv=m(rr)[:,None];v0=HH@co;v1=H1@co;v2=H2@co
            vp=bb*(v1+mv)+bp*v0;vpr=bb*(v2+m(rr,1)[:,None])+bp*(2*v1+mv)+bpp*v0;vq=bb*(HH@si)
            dA=-p*vp/A;dD=-2*(p*vp/E+q*vq/rr[:,None]**2);dar=-(vp*pr+p*vpr+ar*dA)/A
            dow=(vq*yl+q*(zw*zp*vp-E*vpr))/(rr[:,None]*den)-om*(2*dA/A+dD/(2*D))
            return vp,vpr,dA,dar,dow
        gn=variation(r,ng);gq=variation(flat,gg);dphi=integrate(gq[-1]);qphi=midpoint(dphi,gq[-1]).reshape(len(flat),len(th));A=gg[7]
        dx=integrate(gq[2]*cq-A*sq*qphi);dy=integrate(gq[2]*sq+A*cq*qphi);dz=-integrate(gq[0]);A=ng[7];ar=ng[8];om=ng[-1]
        sx=gn[2]*cn-A*sn*dphi;sy=gn[2]*sn+A*cn*dphi;sz=-gn[0]
        v1=gn[3]-A*om*dphi;v2=ar*dphi+gn[2]*om+A*gn[-1];ssx=v1*cn-v2*sn;ssy=v1*sn+v2*cn;ssz=-gn[1]
        pos=np.stack([dx,dy,dz],-1);first=np.stack([sx,sy,sz],-1);second=np.stack([ssx,ssy,ssz],-1)
        terminal=np.stack([pos[-1],rs*first[-1],rs**2*second[-1]],axis=1)
        # Freeze a finite Cartesian Hermite/Fourier direction using actual positions and both radial jets.
        # The polar vector has fixed x cosine-odd, y sine-odd and z cosine-even symmetry.
        phi=th;nn=len(phi)-1;odd=np.arange(1,2*nn,2);even=np.arange(0,2*nn+1,2)
        angles=np.outer(phi,odd);even_angles=np.outer(phi,even)
        bX=np.cos(angles);bY=np.sin(angles);bZ=np.cos(even_angles)
        CX=[];CY=[];CZ=[];angread=[];angle_edge=[]
        for jj in (pos,first,second):
            cjx=np.linalg.solve(bX[:-1],jj[:,:-1,0].real.T);cjy=np.linalg.solve(bY[1:],jj[:,1:,1].real.T);cjz=np.linalg.solve(bZ,jj[:,:,2].real.T)
            CX.append(cjx);CY.append(cjy);CZ.append(cjz)
            ds0=np.stack([(-np.sin(angles)*odd)@cjx,(np.cos(angles)*odd)@cjy,(-np.sin(even_angles)*even)@cjz],axis=-1)
            angread.append(ds0);angle_edge.append(ds0[:,-1]);angular_mismatch.append(np.max(abs(ds0-jj.imag.transpose(1,0,2)/1e-19)))
        spectral.append(np.concatenate([np.stack(CX),np.stack(CY),np.stack(CZ)],axis=1))
        # The fit now uses the derivative of the given finite angular polynomial.
        dr.append(first.real.transpose(1,0,2));dt.append(angread[0]);edge.append(terminal.real);edge_t.append(np.stack(angle_edge,axis=1)*np.array([1.,rs,rs**2])[None,:,None])
    dr=np.stack(dr,axis=2);dt=np.stack(dt,axis=2);ej=np.stack(edge,axis=2);etj=np.stack(edge_t,axis=2)
    xr=xr.transpose(1,0,2);xt=xt.transpose(1,0,2);E=(1+w*w)
    lin=np.stack((2*np.einsum('trk,trmk->trm',xr,dr)/E[None,:,None],(np.einsum('trk,trmk->trm',xr,dt)+np.einsum('trk,trmk->trm',xt,dr))/(r*np.sqrt(E))[None,:,None],2*np.einsum('trk,trmk->trm',xt,dt)/(r*r)[None,:,None]),axis=2)
    original=np.stack([np.sum(xr*xr,-1)/E-1,np.sum(xr*xt,-1)/(r*np.sqrt(E)),np.sum(xt*xt,-1)/r**2-1],-1)
    raw=a.out.with_suffix('.npz');raw.parent.mkdir(parents=True,exist_ok=True);np.savez_compressed(raw,theta=th,r=r,vr=xr,vt=xt,E=E,dr=dr,dt=dt,edge=ej,edge_theta=etj,cartesian_cap_jets=np.stack(spectral),odd=odd,even_including_mean=even)
    out=dict(source=sha(Path(__file__)),arrays=sha(raw),field=sha(a.field),geometry=sha(a.geometry),cap=parent['cap'],tensor=sha(a.tensor),band=sha(a.band),original_columns=sha(nod),original_return=sha(a.columns/'receipt.json'),physical_height_column_indices=indices,physical_height_jets=hsha,cutoff=wds,quadrature=a.order,actual_cap_grid_relative_rows=np.max(abs(original),axis=(0,1)).tolist(),actual_linear_response_rows_per_unit_height=np.max(abs(lin),axis=(0,1)).tolist(),centered_cap_edge_position_xaxis=ej[0,0].tolist(),scalar_direct_vs_frozen_Fourier_angular_max=float(max(angular_mismatch)),scope='Fixed original metric and physical H tangents only. Finite Cartesian perturbations defined with a fixed inner mask; numerical radial integration is ordinary design evidence.')
    a.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n');print(json.dumps({k:out[k] for k in ('actual_cap_grid_relative_rows','actual_linear_response_rows_per_unit_height','centered_cap_edge_position_xaxis')}))
if __name__=='__main__':main()
