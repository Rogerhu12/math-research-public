"""Read the combined finite shell and cap on independent physical material cells without the fitting arrays."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly,BSpline,CubicHermiteSpline
from cartesian_band_domain import sha,read
from cartesian_collar_family import nodal_rule,shapes
from physical_center_jet import lift
from true_profile import TrueTurns,v as mp_exact
from smallcut_c2_representative import SharedJetQuintic
from affine_macro_cartan import field_data
from axisymmetric_cap_bend import background


def dot(x,y):return np.sum(x*y,axis=-1)
def scale(x,k):return x*k[...,None]
def unit(x):return scale(x,1/np.sqrt(dot(x,x)))


def coeff_field(jj,theta,odd,even,even_mean,j):
    freq=(odd,odd,even if even_mean else np.r_[0,even]);m=len(odd);sels=(slice(0,m),slice(m,2*m),slice(2*m,None));result=[]
    for i,ff in enumerate(freq):
        phase=np.outer(theta,ff);order=(j-int(i==1))%4;z=(np.cos,np.sin,np.cos,np.sin)[order](phase)
        z*=((1,-1,-1,1)[order])*ff**j;result.append(z@jj[sels[i]])
    return np.stack(result,-1)


def eval_field(rep,radial,derivative,theta,odd,even,even_mean,angle_order):
    # SharedJetQuintic uses long-double Horner evaluation of six coefficient layers.
    # Process contiguous blocks to bound peak memory independently of refinement.
    blocks=[]
    for start in range(0,len(radial),128):
        values=rep(radial[start:start+128],derivative)
        blocks.append(coeff_field(values,theta,odd,even,even_mean,angle_order))
    return np.concatenate(blocks,axis=1)


def sample_grid(k,sub):return np.r_[((k[:-1,None]+np.diff(k)[:,None]*np.arange(sub)/sub).ravel()),k[-1]]


def geometry(Xs,Xt,Xss,Xst,Xtt,X,g):
    normal=np.cross(Xt,Xs);area=np.linalg.norm(normal,axis=-1);n=normal/area[...,None];support=dot(X,n)
    if support.mean()<0:n=-n;support=-support
    l,m,z=[dot(a,n) for a in (Xss,Xst,Xtt)];e,f,v=dot(Xs,Xs),dot(Xs,Xt),dot(Xt,Xt);det=e*v-f*f;tr=(v*l-2*f*m+e*z)/det;prod=(l*z-m*m)/det
    K=abs(tr)/2+np.sqrt(np.maximum(0,tr**2/4-prod));ge,gf,gg=g;gd=ge*gg-gf*gf;ee,ff,gv=e-ge,f-gf,v-gg;tr=(gg*ee+ge*gv-2*gf*ff)/gd;dp=(ee*gv-ff*ff)/gd
    r=np.sqrt(np.maximum(0.,tr*tr/4-dp));err=np.maximum(abs(tr/2-r),abs(tr/2+r));return err,K,support,np.linalg.norm(X,axis=-1),area


def update(acc,gg,r,th):
    err,K,s,R,area=gg
    for name,mat in [('metric',err),('curvature',K),('support',-s),('radius',R),('area',-area)]:
        i,j=np.unravel_index(np.argmax(mat),mat.shape);val=float(mat[i,j]);cur=acc.get(name)
        if cur is None or val>cur[0]:acc[name]=[val,float(r[j]),float(th[i])]


def cap_base(h,mean,orig_r,coef,r,theta,order,rz,rs):
    # Independent smooth Cartan quadrature; the deliberately small origin start is disclosed in the numerical report.
    R=orig_r[-1];fr=2*np.arange(1,h.c.shape[-1]+1);eps=1e-20;th=theta+1j*eps;co=np.cos(np.outer(fr,th));si=-fr[:,None]*np.sin(np.outer(fr,th))
    qn,wg,I=nodal_rule(order);ww=np.diff(r);rq=r[:-1,None]+ww[:,None]*qn;flat=rq.ravel()
    def fields(x):
        w,wp=background(x,R,coef);w=w[:,None];wp=wp[:,None];p=w+mean(x)[:,None]+h(x,1)@co;pr=wp+mean(x,1)[:,None]+h(x,2)@co;q=h(x)@si;E=1+w*w;A=np.sqrt(E-p*p);D=1-p*p/E-(q/x[:,None])**2
        om=(q/x[:,None])*(p*w*wp-E*pr)/(A*A*np.sqrt(E*D));ar=(w*wp-p*pr)/A
        return p,pr,q,A,ar,om
    fut=fields(flat);nd=fields(r);om=fut[-1].reshape(len(ww),order,-1)
    def integrate(f):return np.vstack([np.zeros((1,len(th))),np.cumsum(ww[:,None]*np.einsum('ioj,o->ij',f.reshape(len(ww),order,-1),wg),axis=0)])
    phi=integrate(fut[-1]);mid=th+phi[:-1,None,:]+ww[:,None,None]*np.einsum('pq,iqj->ipj',I,om);c=np.cos(th+phi);s=np.sin(th+phi)
    hx=r[0]*np.cos(th)+integrate(fut[3]*np.cos(mid).reshape(len(flat),-1));hy=r[0]*np.sin(th)+integrate(fut[3]*np.sin(mid).reshape(len(flat),-1));zint=integrate(fut[0]);z=rz-h(R)@co+zint[-1]-zint
    X=np.stack([hx,hy,z],-1).transpose(1,0,2);v=np.stack([nd[3]*c,nd[3]*s,-nd[0]],-1).transpose(1,0,2);a=np.stack([nd[4]*c-nd[3]*nd[5]*s,nd[4]*s+nd[3]*nd[5]*c,-nd[1]],-1).transpose(1,0,2)
    return (X.real,v.real,X.imag/eps,a.real,v.imag/eps),[X[:,-1],rs*v[:,-1],rs**2*a[:,-1]]


def true_band(s,theta,rep,odd,even,kcut,params,term,rs,order):
    # Reintegrate the R199 velocity on the requested material subdivision independently of its stored numerical shooting table.
    width=s[-1]-kcut;in_band=s>=kcut;ks=s[in_band];h=np.diff(ks);qn,wg,_=nodal_rule(order);sq=ks[:-1,None]+h[:,None]*qn;rq=sq.ravel();eps=1e-20
    T=coeff_field(rep(ks[-1:],1),theta,odd,even,False,0)[:,0];D=coeff_field(rep(ks[-1:],2),theta,odd,even,False,0)[:,0];V,A=term[1:];u,v=unit(T),unit(V);n0=np.sqrt(dot(T,T));n1=np.sqrt(dot(V,V));du=scale(D-scale(u,dot(D,u)),1/n0);dv=scale(A-scale(v,dot(A,v)),1/n1)
    den=1+dot(u,v);qe=scale(np.cross(u,v),1/den);qd=scale(np.cross(du,v)+np.cross(u,dv)-scale(qe,dot(du,v)+dot(u,dv)),1/den);lam=n1/n0;ld=lam*(dot(V,A)/n1**2-dot(T,D)/n0**2)
    P=np.zeros((len(theta),3),complex)
    for m,x,y,z in params['coefficients_hex']:
        P[:,:2]+=np.cos(m*theta)[:,None]*np.array([float.fromhex(x),float.fromhex(y)]);P[:,2]+=np.sin(m*theta)*float.fromhex(z)
    et=np.stack([-np.sin(theta),np.cos(theta),theta*0],-1);ez=np.array([0.,0.,1.])
    def velocity(rad,vs):
        t=(rad-kcut)/width;H,L,U,B=shapes(t);l=1+(lam[:,None]-1)*H+width*ld[:,None]*L
        q=qe[:,None,:]*H[None,:,None]+width*qd[:,None,:]*L[None,:,None]-(P[:,0,None]*U+P[:,1,None]*B)[:,:,None]*et[:,None,:]+(P[:,2,None]*U)[:,:,None]*ez;f=np.cross(q,vs)
        return scale(vs,l-1)+scale(f+np.cross(q,f),2*l/(1+dot(q,q)))
    Vq=eval_field(rep,rq,1,theta,odd,even,False,0);integ=velocity(rq,Vq).reshape(len(theta),len(h),len(qn),3)
    pre=np.zeros((len(theta),len(ks),3),complex);pre[:,1:]=np.cumsum(h[None,:,None]*np.einsum('troc,o->trc',integ,wg),axis=1)
    endpoint=coeff_field(rep(ks[-1:]),theta,odd,even,False,0)[:,0];d=term[0]-endpoint-pre[:,-1]
    t=(ks-kcut)/width;b=t**3*(10-15*t+6*t*t);bp=30*t*t*(1-t)**2/width;bpp=60*t*(1-t)*(1-2*t)/width**2
    source=eval_field(rep,ks,1,theta,odd,even,False,0);source2=eval_field(rep,ks,2,theta,odd,even,False,0);raw=velocity(ks,source)
    dv_s=(velocity(ks+1j*eps,source+1j*eps*source2.real).imag-raw.imag)/eps
    return pre+b[None,:,None]*d[:,None,:],raw+bp[None,:,None]*d[:,None,:],dv_s+bpp[None,:,None]*d[:,None,:].real


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('trial','field','geometry','tensor','params','fixed','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--boxes',type=int,default=64);p.add_argument('--angle-shift',type=float,default=.5);p.add_argument('--radial-sub',type=int,default=2);p.add_argument('--order',type=int,default=8);p.add_argument('--batch',type=int,default=4);a=p.parse_args();rec=read(a.trial.with_suffix('.json'));assert sha(a.trial)==rec['arrays'] and sha(a.field)==rec['base_field'] and rec['original_shoulder']==sha(a.tensor) and sha(a.fixed)==rec['same_fixed_profile'];par=read(a.params);assert par['field']==sha(a.field) and par['tensor']==sha(a.tensor)
    with np.load(a.trial) as z:
        k=z['shoulder_s'];odd=z['shoulder_odd'];even=z['shoulder_even'];srep=SharedJetQuintic(k,z['shoulder_jets']);dc=z['core_direction'];c0=z['core0'];ck=z['core_frequencies'];sk=z['spline_knots'];Q=z['spline_coefficients'];m=z['spline_modes'].item();pole=z['pole_vertical'].item();cr=z['cap_r'];codd=z['cap_odd'];ce=z['cap_even'];crep=SharedJetQuintic(cr,z['cap_jets']);rs=z['shoulder_atlas_rs'].item()
    with np.load(a.tensor) as z:
        org=SharedJetQuintic(k,z['jets']);width=z['lift_width'].item();warp=z['chart_warp'].item();model=TrueTurns(read(a.fixed),z);rz=z['jets'][0,2*len(odd),-1];assert np.array_equal(ck,z['core_frequencies']) and np.array_equal(c0,z['core_coefficients'])
    s=sample_grid(k,a.radial_sub);gcap=sample_grid(cr,a.radial_sub);cut=k[-241];inside=s>=cut;w=s[-1]-cut
    hp=np.array([float(model.coordinate(mp_exact(x))[1].mid) for x in s]);radius=np.array([float(model.jets(mp_exact(x))[0].mid) for x in s]);uu=np.clip(4*s/k[-1]-3,0,1);ee=warp*(1-uu**3*(10-15*uu+6*uu*uu));ep=-warp*30*uu*uu*(1-uu)**2*4/k[-1]
    fd,_,_,orig_r,jets,means,_=field_data(a.field,a.geometry);sel=orig_r>=cr[0];assert np.array_equal(cr,orig_r[sel]);hh=BPoly.from_derivatives(cr,np.stack([np.asarray(x[sel]) for x in jets],axis=1));mm=CubicHermiteSpline(cr,means[0][sel],means[1][sel]);coef=fd['coefficients'];w0,_=background(gcap,cr[-1],coef)
    phase=np.pi/2*(np.arange(a.boxes)+a.angle_shift)/a.boxes;eps=1e-20;dif=1e-5;indices=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    spline=BSpline(sk,np.eye(len(sk)-6),5);P=BPoly.from_derivatives([cut,s[-1]],[np.zeros((3,3)),np.eye(3)]);baseacc={};capacc={};start0=len(k)-1
    for index in range(0,len(phase),a.batch):
        th=phase[index:index+a.batch];nb=len(th);err0=0.
        def fcap(t):return cap_base(hh,mm,cr,coef,gcap,t,a.order,rz,rs)
        cc,term=fcap(th);ccp,ep0=fcap(th+dif);ccm,em0=fcap(th-dif)
        cap=[*cc,(ccp[2]-ccm[2])/(2*dif)];cv=[eval_field(crep,gcap,i,th,codd,ce,True,j) for i,j in indices]
        for ii,v in enumerate(cv):cap[ii]=cap[ii]+v
        cap[0][...,2]+=pole
        update(capacc,geometry(cap[1],cap[2],cap[3],cap[4],cap[5],cap[0],(1+w0**2,np.zeros_like(w0),gcap*gcap)),gcap,th)
        def source(rep,delta):
            arr={(i,j):eval_field(rep,s,i,th,odd,even,False,j) for i,j in indices}
            def left(i,j):return coeff_field(rep(s[:1],i),th,odd,even,False,j)[:,0]
            lift(s,width,arr,left,ck,c0,warp,th,dc if delta else None);return arr
        A0=source(org,False);Z=source(srep,True)
        # Fit coefficients and the two Hermite endpoint completions are evaluated from the frozen functions, including fixed material angle derivatives.
        def ortho(th,i,j):
            c=np.cos(th)[:,None];d=np.sin(th)[:,None];e=np.c_[c,d,0*th];az=np.c_[-d,c,0*th];z=np.tile([0.,0.,1.],(nb,1));arr=[]
            for h in range(m+1):
                zc=np.cos(2*h*th)[:,None];zs=np.sin(2*h*th)[:,None];f=2*h
                if j==0:rows=[zc*e,zc*z,zs*az]
                elif j==1:rows=[-f*zs*e+zc*az,-f*zs*z,f*zc*az-zs*e]
                else:rows=[-(f*f+1)*zc*e-2*f*zs*az,-f*f*zc*z,-(f*f+1)*zs*az-2*f*zc*e]
                arr.extend(rows if h else rows[:2])
            return np.einsum('rb,bm,tmc->trc',spline(s[inside],i)[:,3:-3],Q,np.stack(arr,1),optimize=True)
        for i,j in indices:
            capedge=np.stack([coeff_field(crep(gcap[-1:],b),th,codd,ce,True,j)[:,0]*(rs**b) for b in range(3)],axis=1)
            if not j:capedge[:,0,2]+=pole
            shellend=np.stack([coeff_field(srep(s[-1:],b),th,odd,even,False,j)[:,0] for b in range(3)],axis=1)
            Z[i,j][:,inside]+=np.einsum('rj,tjc->trc',P(s[inside],i),capedge-shellend)+ortho(th,i,j)
        X,S,A=true_band(s,th+1j*eps,org,odd,even,cut,par,term,rs,a.order)
        Xp,_,_=true_band(s,th+dif+1j*eps,org,odd,even,cut,par,ep0,rs,a.order);Xm,_,_=true_band(s,th-dif+1j*eps,org,odd,even,cut,par,em0,rs,a.order)
        adds=[X.real,S.real,X.imag/eps,A,S.imag/eps,(Xp.imag-Xm.imag)/(2*dif*eps)]
        for key,add in zip(indices,adds,strict=True):A0[key][:,inside]+=add;A0[key]+=Z[key]
        us=-.5*np.outer(np.sin(2*th),ep);ut=1-np.outer(np.cos(2*th),ee);g=(hp**2+radius**2*us**2,radius**2*us*ut,radius**2*ut**2)
        update(baseacc,geometry(A0[1,0],A0[0,1],A0[2,0],A0[1,1],A0[0,2],A0[0,0],g),s,th)
    for dic in (baseacc,capacc):
        for key in ('support','area'):dic[key][0]*=-1
    out=dict(source=sha(Path(__file__)),trial=sha(a.trial),field=sha(a.field),geometry=sha(a.geometry),tensor=sha(a.tensor),params=sha(a.params),fixed=sha(a.fixed),angle_quadrant=a.boxes,angle_offset=a.angle_shift,shoulder_radial=len(s),cap_radial=len(gcap),gauss_order=a.order,radial_sub=a.radial_sub,cap_outer_grid_start=float(cr[0]),shoulder=baseacc,cap=capacc,scope='Independent floating read of the fixed combined functions with physical reference Gram, curvature, support and radii. The baseline cap is integrated above 1e-5 with identity start, and its angle second derivative uses a centered difference of analytic first derivatives. These figures are not outward interval bounds.')
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n');print(json.dumps({k:out[k] for k in ('shoulder','cap')}))
if __name__=='__main__':main()
