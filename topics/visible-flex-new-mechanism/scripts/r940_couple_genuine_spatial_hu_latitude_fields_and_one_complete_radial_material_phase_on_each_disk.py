"""Jointly release a full-radius arclength phase and the attained physical cap fields."""
from pathlib import Path
import sys,json,importlib.util
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack,eye

def module(p,n):
    sp=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m

def frame_basis(F,r):
    a=[v[0] for v in F.profile_kernel(16,np.array([r]),.044,1.055)]
    h=F.switch(np.array([r]),.043,1.054)
    return tuple(np.r_[q,x[0]] for q,x in zip(a,h))

def make_price(Med,Fbase,W,rad):
    class Twisted(Med.Price):
        def __init__(self):
            super().__init__(W,rad,.2774474);self.b=None;self.orig={}
        def pieces(self,r,phi):
            if r not in self.orig:
                w,s,sr,*_=W.ring_base(r);n=len(s);u=np.arange(n)*2*np.pi/n;ell=s.mean()
                arc=ell*u+Med.spec(s,-1)-Med.spec(s,-1)[0];ar=sr.mean()*u+Med.spec(sr,-1)-Med.spec(sr,-1)[0]
                clock=(s,ell,sr.mean()*arc/ell-ar);S,Wo=Med.quantities(w,clock)
                self.orig[r]=(clock,arc/ell,S,Wo,Med.spec(S,1),Med.spec(Wo,1),frame_basis(Fbase,r))
            clock,v,S,Wo,Sd,Wd,basis=self.orig[r];s,ell,_=clock;B,B1,_=basis
            angle=Med.inverse_circle(s,v-phi-B@self.b)
            data=Med.at_angle(np.column_stack((S,Wo,Sd,Wd,s)),angle);S0,W0=data[:,0],data[:,1]
            sphi=-ell*data[:,2]/data[:,4];wphi=-ell*data[:,3]/data[:,4]
            return clock,S0,W0-ell*(B1@self.b),sphi,wphi,basis
        def data(self,r,phi):
            return self.pieces(r,phi)[:3]
        def rows(self,r,p,c,b):
            self.b=b;vals,er,fr=self.ring(r,p,c,True);z=W.ring(r,c,False)
            clock,S0,W0,ds,dw,(B,B1,_)=self.pieces(r,p);s,ell,_=clock;S,ww=Med.quantities(z,clock)
            d=ww-W0;cr=np.sqrt(S0);a=(S+d*d)/S0;v=d/cr
            jac_d=ell*B1[None]-dw[:,None]*B
            da=2*(d/S0)[:,None]*jac_d-(a*ds/S0)[:,None]*B
            dv=jac_d/cr[:,None]-.5*(v*ds/S0)[:,None]*B
            G=np.ones((len(s),2,2));G[:,0,0]=a;G[:,0,1]=G[:,1,0]=v;val,V=np.linalg.eigh(G)
            ej=[]
            for j,sign in ((0,-1.),(1,1.)):
                score=sign*(val[:,j]-1);sel=np.argsort(-score)[:5];v1,v2=V[sel,:,j].T
                ej.extend(sign*(v1[:,None]**2*da[sel]+2*(v1*v2)[:,None]*dv[sel]))
            return [(val,np.r_[g,q]) for (val,g),q in zip(er,ej)],[(v,np.r_[g,np.zeros(len(b))]) for v,g in fr]
        def true(self,c,b,p,rs):
            self.b=b;return self.several(c,p,rs)
        def marks_full(self,coef,bc,phase,marks,der):
            u=np.arange(13)*2*np.pi/13;rr=(.025,.10,.21,.34,.46,.54,.67,.77,.88,.97,1.04)
            def one(c,b,p,sign,do):
                rot=np.array([[np.cos(p),np.sin(p),0.],[-np.sin(p),np.cos(p),0.],[0.,0.,-1.]])
                vv=[];bb=[]
                for r in rr:
                    s=W.ring_base(r)[1];B=frame_basis(Fbase,r)[0];a=Med.inverse_circle(s,u+p+B@b)
                    z=W.ring(r,c,do);f,G=z if do else (z,None);pos=Med.at_angle(f[0],a)@rot.T;pos[:,2]+=.315
                    vv.append(sign*pos)
                    if do:
                        f1=Med.at_angle(f[2],a);sa=Med.at_angle(s,a);du=(s.mean()/sa)[:,None]*B
                        full=np.concatenate((Med.at_angle(G[0],a),f1[:,:,None]*du[:,None,:]),axis=-1)
                        bb.append(sign*np.einsum('ij,njk->nik',rot,full))
                return np.vstack(vv),np.vstack(bb) if do else None
            fixed=np.c_[1.06*np.cos(u),1.06*np.sin(u),np.full(len(u),.315)];fixed=np.vstack((fixed,-fixed))
            base=[one(np.zeros(W.num),np.zeros(len(bc[0])),0.,sign,False)[0] for sign in (1.,-1.)]
            now=[one(c,b,p,sign,der) for c,b,p,sign in zip(coef,bc,phase,(1.,-1.))]
            X=np.vstack((*base,fixed));Y=np.vstack((now[0][0],now[1][0],fixed));xx=marks.optimize_signed_marks(X,Y,steps=12)
            vals={j:q['rms_lower'] for j,q in xx.items()}
            if not der:return vals
            sg=min(vals,key=vals.get);w=xx[sg]['weights'];x=X-w@X;y=Y-w@Y;U,_,V=np.linalg.svd((w[:,None]*x).T@y)
            R=(U*np.array([1.,1.,sg*np.linalg.det(U@V)]))@V;res=y-x@R;n=len(base[0]);gg=[]
            for i,(_,K) in enumerate(now):
                ids=slice(i*n,(i+1)*n);gg.append(np.einsum('n,ni,nic->c',w[ids],res[ids],K)/max(vals[sg],1e-12))
            return vals,np.concatenate(gg)
    return Twisted()

def main(args):
    fs,ps,cs,bs,ds,ms,chsrc,medsrc,init,actual,radial,out=map(Path,args)
    F,P,C,B,D,M,Ch,Med=[module(p,n) for p,n in zip((fs,ps,cs,bs,ds,ms,chsrc,medsrc),'FPCBDMAZ')]
    rad=D.reference(F,P,C,B,radial);initial_file=next(init.rglob('attained-chiral-hu-caps-and-the-full-registered-mean-metric.json'))
    cc=json.loads(initial_file.read_text());initc=np.load(initial_file.parent/('complete-chiral-hu-cap-and-metric-%02d.npz'%len(cc['records'])))['coefficient']
    parent=next(actual.rglob('the-attained-two-sided-fixed-speed-hu-movie-and-its-turning-coefficients.json'))
    p=json.loads(parent.read_text());n0=len(p['records']);arr=np.load(parent.parent/('complete-time-turning-of-the-initial-hu-sphere-%02d.npz'%n0))
    times=arr['times'];co=arr['coefficient'].copy();phase=np.asarray(p['phases']);nb=len(frame_basis(F,.5)[0]);bt=np.zeros((len(times),2,nb))
    def mk(n):
        W=Med.Circles(Ch.instrument(F),F,rad,initc,n);W.tags=[(k,t,p,j) for k in range(1,8) for t in range(3) for p in range(2) for j in range(7)]
        W.angular=len(W.tags);W.num=W.angular+21;return W,make_price(Med,F,W,rad)
    W,A=mk(83);U,AU=mk(149);n=W.num;m=n+nb;samples=[];out.mkdir(parents=True,exist_ok=True)
    work=np.unique(np.r_[.005,.05,.123,.442,.751,.963,rad.breaks,np.linspace(.045,1.055,37)])
    fine=np.unique(np.r_[.0014,.033,.061,.1229,.291,.442,.615,.7508,.9633,1.059,rad.breaks,np.linspace(.044,1.055,69)])
    # Check a true target angle and radius-dependent angular velocity simultaneously.
    r=.442;j=len(times)-1;test=np.linspace(-.025,.017,nb);d=np.cos(.593*np.arange(nb));d/=np.linalg.norm(d);eps=9.e-7
    er,_=A.rows(r,phase[1],co[j,1],test);k=int(np.argmax([p for p,g in er]));s,g=er[k]
    def peak_at(b):
        A.b=b;return A.ring(r,phase[1],co[j,1])[0]
    fd=(peak_at(test+eps*d)-peak_at(test-eps*d))/(2*eps);err=abs(fd-g[-nb:]@d)/(1+abs(fd))
    if err>4.e-7:raise ArithmeticError(('twist and shear derivatives',err,s))
    print('RADIAL PHASE AND ITS DERIVATIVE LOAD',n0,nb,err,flush=True)
    def save():
        np.savez_compressed(out/('whole-hu-world-and-integrated-material-phase-%02d.npz'%len(samples)),co=co,beta=bt,times=times)
        (out/'joint-physical-latitude-and-material-twist-of-the-hu-sphere.json').write_text(json.dumps(
          dict(parent_count=n0,records=samples,phase=phase.tolist(),twist_check=err),separators=(',',':')))
    save()
    for epoch in range(6):
        for j in range(len(times)-1,0,-1):
            ph=times[j]*phase;ini=[AU.true(c,b,p,fine) for c,b,p in zip(co[j],bt[j],ph)];before=max(y[0][0] for y in ini)
            marks=AU.marks_full(co[j],bt[j],ph,M,False) if j==len(times)-1 else {};rr=np.unique(np.r_[work,*[y[1] for y in ini]])
            rows=[];rhs=[];oldf=max(y[0][1] for y in ini)
            def load_rows(group,side,is_e):
                for val,g in group:
                    v=np.zeros(2*m+2);v[side*m:(side+1)*m]=g;v[-2 if is_e else -1]=-1.
                    rows.append(v);rhs.append(-val if is_e else .9967-val)
            for side in range(2):
                for r in rr:
                    er,fr=A.rows(float(r),ph[side],co[j,side],bt[j,side])
                    load_rows(er,side,True);load_rows(fr,side,False)
                tr=float(ini[side][1][1])
                for r in np.unique(np.clip(tr+np.array([-.0013,-.00035,0.,.00035,.0013]),.001,1.059)):
                    er,fr=AU.rows(float(r),ph[side],co[j,side],bt[j,side])
                    load_rows(fr,side,False)
            gp=np.zeros(2*m)
            if marks:
                ww,gp=A.marks_full(co[j],bt[j],ph,M,True);rows.append(np.r_[-gp,0,0]);rhs.append(.00010*min(ww.values()))
            Mat=hstack((csr_matrix(rows),csr_matrix((len(rows),2*m))));I=eye(2*m);z=csr_matrix((2*m,2))
            Mat=vstack((Mat,hstack((I,z,-I)),hstack((-I,z,-I)))).tocsr()
            bs=([(-.019,.019)]*(n-21)+[(-.015,.015)]*21+[(-.07,.07)]*nb)*2
            lp=linprog(np.r_[-(.8 if marks else 0)*gp,1.,2.8,np.full(2*m,.004)],A_ub=Mat,b_ub=np.r_[rhs,np.zeros(4*m)],
               bounds=bs+[(0,None),(0,max(.0034,oldf-.9967+.00001))]+[(0,None)]*(2*m),method='highs')
            if not lp.success:continue
            inc=lp.x[:2*m].reshape(2,m)
            for pw in range(9):
                g=2.**-pw;nc=co[j]+g*inc[:,:n];bb=bt[j]+g*inc[:,n:]
                amp=np.linalg.norm(np.max(abs(nc[:,:-21].reshape(2,7,3,2,7)),axis=-1).sum((1,3)),axis=1)
                if max(amp)>.65:continue
                v=[AU.true(c,b,p,fine)[0] for c,b,p in zip(nc,bb,ph)]
                nf=max(q[1] for q in v);nm=max(q[0] for q in v)
                if nf>max(1.,oldf)+2e-6:continue
                if oldf>1.00003 and nf>oldf-min(.000015*max(g,.1),.25*(oldf-1.)):continue
                if nm+2.8*max(0,nf-.9967)>before+2.8*max(0,oldf-.9967)-1.e-6 or nm>before+.00035:continue
                if min(q[2] for q in v)<.04 or min(q[3] for q in v)<.278 or max(q[4] for q in v)>1.06000003:continue
                mark=AU.marks_full(nc,bb,ph,M,False) if marks else {}
                if marks and min(mark.values())<min(marks.values())-.000013:continue
                co[j]=nc;bt[j]=bb;samples.append(dict(t=float(times[j]),gain=g,old=before,actual=[x.tolist() for x in v],
                    phase_coefficients=float(abs(bb).max()),marks=mark))
                save();print('NEW PHYSICAL AND MATERIAL KNOT',len(samples),times[j],before,max(q[0] for q in v),max(q[1] for q in v),
                    max(abs(bb.ravel())),mark,flush=True);break
    seen=np.unique(np.r_[times,(times[:-1]+times[1:])/2,.016,.177,.319,.449,.779,.901,.984]);rep=[]
    for t in seen:
        j=min(len(times)-2,np.searchsorted(times,t,side='right')-1);a=(t-times[j])/(times[j+1]-times[j]);c=(1-a)*co[j]+a*co[j+1];b=(1-a)*bt[j]+a*bt[j+1]
        rep.append([float(t),*[AU.true(x,y,t*p,fine)[0].tolist() for x,y,p in zip(c,b,phase)]])
    (out/'independent-material-and-physical-temporal-interpolants.json').write_text(json.dumps(rep))
    print('TWO CAPS AGAINST TRUE INITIAL METRIC OVER FRESH TIMES',np.max(np.array([[q[0],q[1]] for p in rep for q in p[1:]]),axis=0).tolist(),flush=True)
if __name__=='__main__':main(sys.argv[1:])
