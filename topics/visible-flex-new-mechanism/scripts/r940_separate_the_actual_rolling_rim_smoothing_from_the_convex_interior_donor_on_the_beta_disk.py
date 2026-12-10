"""Separate the rolling rim smoothing from the interior convex support maximum on the actual Beta positive cap."""
import json,sys,hashlib
from pathlib import Path
import numpy as np
from r940_construct_and_price_complete_thermal_caps_on_the_actual_exposed_transverse_beta_rim import Cap,dot,step
from r940_correct_the_actual_transverse_beta_cap_by_harmonic_boundary_energy_shape_derivatives import ExactRim,frame,spectrum,support_dirs
def compact(a,b,A,B,n,width):
    z=b-a;t=np.clip((z+width)/(2*width),0,1);s,ds=step(t);p=np.where(z< -width,0,np.where(z>width,z,2*width*(2.5*t**4-3*t**5+t**6)))
    return a+p,(1-s[:,None])*A+s[:,None]*B+(p-s*z)[:,None]*n
class Kernel(Cap):
    def __init__(self,r,dense,cut,params):
        self.r=r;self.list=dense;self.cut=cut;self.config=params;self.coef=None;self.poly=None;self.ro=np.array([0,0,params[0]]);self.axes=np.array(params[1:4])
    def point(self,phi,lat):
        shape=phi.shape;parts=[];norms=[];r=self.r;cc=self.cut
        for j in range(0,phi.size,96):
            p=phi.ravel()[j:j+96];b=lat.ravel()[j:j+96];cb=np.cos(b);n=np.c_[np.cos(p)*cb,np.sin(p)*cb,np.sin(b)];e,v=frame(n)
            pp=(p-r.az)%(2*np.pi)+r.az;b0,bp,bpp,c0,c0p=r.at_phi(pp);q=bp/np.cos(b0);sc=np.hypot(1,q);scp=q*(bpp+bp*bp*np.tan(b0))/(np.cos(b0)*sc)
            x=(b-b0)/sc;xp=-(bp+x*scp)/sc;xb=1/sc
            gx=xp[:,None]*e/np.maximum(cb,1e-13)[:,None]+xb[:,None]*v;S,sp=step((x-cc[0])/cc[1]);sp/=cc[1]
            # The same constant-temperature convex centre support is used throughout the disk.
            # No donor enters this angular cutback. Its softness is independent of the interior crossover.
            vals=n@self.list.T;mx=vals.max(axis=1);wt=np.exp((vals-mx[:,None])/cc[2]);sumw=wt.sum(axis=1);wt/=sumw[:,None];hs=mx+cc[2]*np.log(sumw)
            xt=wt@self.list;xt+=(hs-dot(xt,n))[:,None]*n;active=S<1
            if np.any(active):
                ii=np.flatnonzero(active);s=2*np.pi*np.argmax(vals[ii],axis=1)/len(self.list);nn=n[ii]
                for it in range(5):
                    _,_,_,_,y,yp,ypp,_=r.data(s);den=np.minimum(dot(ypp,nn),-1e-12);s-=np.clip(dot(yp,nn)/den,-.012,.012)
                y=r.data(s)[4];hh=dot(y,nn);xt[ii]=S[ii,None]*xt[ii]+(1-S[ii,None])*y+((hs[ii]-hh)*sp[ii])[:,None]*gx[ii]
                hs[ii]=S[ii]*hs[ii]+(1-S[ii])*hh
            # Add ellipsoid with a compact convex max. The selected support and all its derivatives survive every strictly separated contact.
            if hasattr(self,"interior_support"):hd,D=self.interior_support(n)
            else:de=np.linalg.norm(self.axes*n,axis=1);D=self.ro+n*self.axes**2/de[:,None];hd=dot(D,n)
            hh,X=compact(hs,hd,xt,D,n,self.config[4])
            sx=np.clip((x-.2)/.25,0,1);st,_=step(sx);P=sx-2.5*sx**4+3*sx**5-sx**6
            t=np.where(x<.2,np.maximum(x,0),np.where(x>.45,.325,.2+.25*P));tp=np.where(x<0,0,np.where(x<.2,1,1-st));sig=cc[3];gr=1.5*np.sqrt(sig*t/(t+sig));pv=1.5*np.sqrt(sig)*(np.sqrt(t*(t+sig))-sig*np.arcsinh(np.sqrt(t/sig)))
            sca,ds=step((x-.12)/.27);c=(1-sca)*c0+sca*r.default_c;cx=(r.default_c-c0)*ds/.27
            fx=c*gr*tp+pv*cx;az=fx*xp+pv*(1-sca)*c0p;g=np.divide(az,cb,out=np.zeros_like(az),where=abs(cb)>1e-8)
            X=X+(r.B+c*pv)[:,None]*n+g[:,None]*e+(fx*xb)[:,None]*v;X=X if self.coef is None else X+support_dirs(n,-.029,self.poly,r)@self.coef;parts.append(X);norms.append(n)
        return np.vstack(parts).reshape((*shape,3)),np.vstack(norms).reshape((*shape,3))
def signed(world,n,step):
    a,b=frame(n);d=[]
    for v in [a,b]:
        pair=[]
        for s in [-1,1]:
            nn=n*np.cos(step)+s*v*np.sin(step);pair.append(world.point(np.arctan2(nn[:,1],nn[:,0]),np.arcsin(np.clip(nn[:,2],-1,1)))[0])
        d.append((pair[1]-pair[0])/(2*step))
    M=np.stack([a,b],axis=1)@np.stack(d,axis=2);return np.linalg.eigvalsh((M+M.swapaxes(1,2))/2)
def evaluate(world,nr,na,df):
    r=world.r;s,X,N,tri,bd=world.mesh(na,nr);X[:na]=r.data(s)[0];pp=(np.arctan2(N[:,1],N[:,0])-r.az)%(2*np.pi)+r.az;b,bp,*_=r.at_phi(pp);x=(np.arcsin(np.clip(N[:,2],-1,1))-b)/np.hypot(1,bp/np.cos(b))
    idx=np.where(x>6*df)[0];ea=signed(world,N[idx],df);zc=idx[np.argmin(ea[:,0])];rec,en,H=spectrum(X,N,tri,na);rec.update(min_radius=float(ea[:,0].min()),max_radius_shape=float(ea[:,-1].max()),min_address=[float(x[zc]),float(np.arctan2(N[zc,1],N[zc,0])),float(N[zc,2]),int(zc)],rim_before_snap=bd)
    return rec,X,tri,H,en
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True);p=Path(sys.argv[3]);f=next(p.rglob(cfg['rim']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['rimsha'];r=ExactRim(np.load(f));ss=2*np.pi*np.arange(cfg['centres'])/cfg['centres'];C=r.data(ss)[4];scores=[];rows=[]
    for cut,pars in cfg['trials']:
        w=Kernel(r,C,cut,pars);gap=(dot(r.contacts,r.data(r.U)[1])-(r.data(r.U)[1]@w.ro+np.linalg.norm(r.data(r.U)[1]*w.axes,axis=1))).min()
        if gap<=pars[4]+.0005:continue
        rec,*_=evaluate(w,*cfg['work']);rows.append(dict(cut=cut,donor=pars,margin=float(gap),**rec));print(json.dumps(rows[-1]),flush=True)
        scores.append((max(.294-rec['min_radius'],0)*100+max(rec['max_radius']-1.459,0)*100+rec['DtN_log']+max(-rec['cos_normal'],0)*10,cut,pars))
    assert scores;_,cut,pars=min(scores);w=Kernel(r,C,cut,pars)
    prev=next(p.rglob(cfg['parent']));assert hashlib.sha256(prev.read_bytes()).hexdigest()==cfg['parentsha'];pc=np.load(prev)['coefficients'];w.poly=cfg['poly'];scales=[]
    for scale in [0,.25,.5,.75,1]:
        w.coef=pc*scale;rc,*_=evaluate(w,*cfg['work']);scales.append((max(.294-rc['min_radius'],0)*100+max(rc['max_radius']-1.459,0)*100+rc['DtN_log'],scale));print(json.dumps(dict(old_shape_scale=scale,**rc)),flush=True)
    w.coef=pc*min(scales)[1]
    for n,m,ds in cfg['verify']:
        rec,X,tri,H,en=evaluate(w,n,m,ds);print(json.dumps(dict(selected=True,grid=[n,m],cut=cut,donor=pars,**rec)),flush=True)
    dest=out/'separately-smoothed-rolling-rim-and-compact-interior-donor-cap.npz';np.savez_compressed(dest,cut=cut,donor=pars,coefficients=w.coef,positions=X,triangles=tri,harmonic=H,energy=en);print(json.dumps(dict(member=hashlib.sha256(dest.read_bytes()).hexdigest())),flush=True);(out/'all-actual-separate-donors.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
