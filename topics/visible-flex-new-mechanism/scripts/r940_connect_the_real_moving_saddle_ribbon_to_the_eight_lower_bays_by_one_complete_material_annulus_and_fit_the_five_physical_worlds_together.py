"""An actual C2 annulus from the moving hard saddle to the eight moving material bays."""
import json
import math
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import eye,vstack,csr_matrix
from scipy.spatial.distance import pdist
from scipy.sparse.linalg import lsmr
from scipy.spatial import cKDTree,ConvexHull
import ribbon
import tongues
from ribbon import Face


UP=ribbon.L
MID=2.50
END=UP+MID
R=ribbon.RR
PH=ribbon.PHASES
CTRLX=np.array([0.,.05,.14,.26,.36,UP,UP+.22,UP+.55,UP+.98,UP+1.38,UP+1.8,UP+2.14,UP+2.36,END])
knots=np.r_[[0.]*5,CTRLX,[END]*5]
rad=BSpline(knots,np.eye(len(knots)-6)[:,3:-3],5)
MOD=np.array([1,2,3,4,6,8])

def basis(z,u):
    z,u=np.broadcast_arrays(z,u);x=z.ravel();v=u.ravel()[:,None]*MOD
    ang=[np.c_[np.ones(len(x)),np.cos(v),np.sin(v)],np.c_[np.zeros(len(x)),-np.sin(v)*MOD,np.cos(v)*MOD],
         np.c_[np.zeros(len(x)),-np.cos(v)*MOD**2,-np.sin(v)*MOD**2]]
    return np.stack([(rad(x,nu=i)[:,:,None]*ang[j][:,None,:]).reshape(len(x),-1)
                     for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]])

def clamp(t):
    w=np.clip(t,0.,1.)
    return w**3*(10+w*(-15+6*w)),30*w*w*(1-w)**2,60*w*(1-w)*(1-2*w)

def jet_mix(a,b,w,v,h):
    d=b-a;y=a+w[:,None,None]*d
    y[:,1]+=v[:,None]*d[:,0];y[:,3]+=h[:,None]*d[:,0]+2*v[:,None]*d[:,1]
    y[:,4]+=v[:,None]*d[:,2]
    return y

def ben(t,n,der=0):
    if der:
        v=ben(t,n-1,der-1);z=np.zeros((len(t),1))
        return n*(np.c_[z,v]-np.c_[v,z])
    return np.stack([math.comb(n,i)*t**i*(1-t)**(n-i) for i in range(n+1)],axis=1)

class Source:
    def __init__(self,face,c,lo,cfg):
        self.face=face;self.c=c;self.lo=lo;self.cfg=cfg
    def patch(self,upper,s,u,k):
        if not upper:return self.lo.field(k/4,s,u)[0]
        return ribbon.jets(s,u,PH[k],self.face)+np.einsum('ink,kj->nij',ribbon.basis(s,u),self.c[k])
    def end(self,upper,u,k):
        d=.0005 if upper else .00019
        x=UP if upper else 0.;sg=-1 if upper else 1
        arr=np.stack([self.patch(upper,np.full(len(u),x+i*sg*d),u,k)[:,[0,2,5]] for i in range(4)])
        val=arr[0];du=sg*(-3*arr[0]+4*arr[1]-arr[2])/(2*d)
        dd=(2*arr[0]-5*arr[1]+4*arr[2]-arr[3])/d**2
        return val,du,dd
    def middle(self,xs,us,k):
        a,ad,add=self.end(True,us,k);b,bd,bdd=self.end(False,us,k)
        ang=np.array([np.cos(us),np.sin(us),0*us]).T
        ag=np.stack([ang,np.cross([0,0,1],ang),-ang],axis=1)
        # Four interior Bernstein control rings allow a finite full turn before the bays.
        def ring(radius,height):
            v=radius*ag;v[:,0,2]=height
            return v
        up=MID;low=MID;n=9
        controls=np.stack([a,a+up*ad/n,a+2*up*ad/n+up**2*add/(n*(n-1)),
                           .60*a+.40*ring(1.20,1.22),.27*a+.73*ring(.75,1.02),
                           ring(.51,.83),ring(.34,.34),
                           b-2*low*bd/n+low**2*bdd/(n*(n-1)),b-low*bd/n,b])
        x,u=np.meshgrid(xs,us,indexing='ij')
        t=(xs-UP)/MID;ev=[np.einsum('zi,iujd->zujd',ben(t,9,i),controls)/MID**i for i in range(3)]
        Y=np.stack([ev[0][:,:,0],ev[1][:,:,0],ev[0][:,:,1],ev[2][:,:,0],ev[1][:,:,1],ev[0][:,:,2]],axis=2)
        for upper,width,end,sg in [(True,.027,UP,1),(False,.0052,END,-1)]:
            ix=np.flatnonzero((xs-end)*sg<=width+2e-14)
            if not len(ix):continue
            s=x[ix].ravel();bear=u[ix].ravel();dist=(s-end)*sg
            ext=0.
            for j,c in [(1,6),(2,-8),(3,3)]:
                f=self.patch(upper,UP-j*dist if upper else j*dist,bear,k).copy()
                f[:,[1,4]]*=-j;f[:,3]*=j*j;ext=ext+c*f
            w,v,h=clamp(dist/width)
            Y[ix]=jet_mix(ext,Y[ix].reshape(-1,6,3),w,sg*v/width,h/width**2).reshape(len(ix),len(us),6,3)
        return Y
    def eval(self,z,u,k):
        x,y=np.meshgrid(z,u,indexing='ij');a=z<=UP
        out=np.empty(x.shape+(6,3))
        if a.any():out[a]=self.patch(True,x[a].ravel(),y[a].ravel(),k).reshape(np.count_nonzero(a),len(u),6,3)
        if (~a).any():out[~a]=self.middle(z[~a],u,k)
        return out.reshape(-1,6,3)

def mesh(n,m,extra,shift):
    b=np.unique(np.r_[CTRLX,UP+.027,END-.0052,.288,.001,.01])
    g=np.polynomial.legendre.leggauss(n)[0]
    z=np.unique(np.r_[0,UP,END,(b[:-1,None]+np.diff(b)[:,None]*(1+g)/2).ravel()])
    dirs=np.arange(8)*np.pi/4
    u=np.unique(np.mod(np.r_[2*np.pi*(np.arange(m)+shift)/m,
        (dirs[:,None]+np.linspace(-.04,.04,extra)[None,:]).ravel()],2*np.pi))
    return z,u

class Whole(ribbon.All):
    def __init__(self,source,z,u):
        self.z=z;self.ang=u;self.x,self.b=np.meshgrid(z,u,indexing='ij');self.shape=self.x.shape;self.B=basis(self.x,self.b)
        self.y=np.array([source.eval(z,u,k) for k in range(5)])
        self.hard=[];cfg=source.cfg;self.tabs=ribbon.jj.meridians(cfg,75);self.cfg=cfg
        f=source.face;pr,br=np.meshgrid(np.linspace(.01,f.q+.70*f.w,24),u,indexing='ij')
        sg=np.arange(6)[:,None]/5*(cfg['hole']-source.lo.edge(u)[0])[None,:]
        for i,t in enumerate(PH):
            d=ribbon.spin(f.jets(pr,br+t),t).reshape(-1,6,3);d[:,0,2]+=ribbon.HEIGHT-f.H
            n=np.cross(d[:,1],d[:,2]);n/=np.linalg.norm(n,axis=1)[:,None];l,m,*_=source.lo.field(i/4,sg,u[None,:])
            self.hard.append((np.r_[d[:,0],l[...,0,:].reshape(-1,3)],np.r_[n,m.reshape(-1,3)]))
    def linear(self,c):
        A,b,unused=super().linear(c)
        Y,G,_,obs=self.read(c,True)
        rows=[];targets=[]
        for t,y in enumerate(Y):
            live=len(y);g,n,*_=G[t];hp,hn=self.hard[t]
            pos=np.r_[y[:,0],hp];norm=np.r_[n,hn];tree=cKDTree(pos)
            for sign in (-1,1):
                dist,jj=tree.query(pos+sign*R*norm)
                hits=np.flatnonzero((dist<.998*R)&(dist>1.e-12)&((np.arange(len(pos))<live)|(jj<live)))
                for i in hits[np.argsort(dist[hits])[:20]]:
                    j=jj[i]
                    w=(pos[j]-pos[i]-sign*R*norm[i])/dist[i]
                    grad=np.zeros_like(c[t])
                    if i<live:
                        tangent=y[i,1:3];ab=np.linalg.solve(g[i],tangent@w)
                        grad+=self.B[0,i,:,None]*w/R
                        grad-=sign*(ab[0]*self.B[1,i]+ab[1]*self.B[2,i])[:,None]*n[i]
                    if j<live:grad-=self.B[0,j,:,None]*w/R
                    row=np.zeros_like(c);row[t]=.25*grad;rows.append(row.ravel())
                    targets.append(-.25*(.998-dist[i]/R))
        if rows:A=vstack((A,csr_matrix(np.stack(rows))));b=np.r_[b,targets]
        return A,b,obs
    def audit(self,Y):
        result=[]
        for i,y in enumerate(Y):
            g,n,area,k,v=ribbon.forms(y);pos=y[:,0];H,N=self.hard[i]
            tree=cKDTree(np.r_[pos,H]);allp=np.r_[pos,H];alln=np.r_[n,N]
            balls=[float(1-tree.query(allp+j*R*alln)[0].min()/R) for j in [-1,1]]
            contacts=[]
            for sign in (-1,1):
                d,jt=tree.query(allp+sign*R*alln);ii=int(d.argmin());jj=int(jt[ii])
                contacts.append(dict(source=ii,destination=jj,sign=sign,distance=float(d[ii]),
                    source_xyz=allp[ii].tolist(),destination_xyz=allp[jj].tolist(),live=len(pos)))
            bottom_z=self.tabs[0][-1,2]
            bottom=np.c_[1.035*np.cos(self.ang),1.035*np.sin(self.ang),np.full(len(self.ang),bottom_z)]
            actual=np.r_[allp,bottom];hull=ConvexHull(actual).vertices;diam=float(pdist(actual[hull]).max())
            worst=np.unravel_index(np.argmax(abs(k)),k.shape)[0];iz,j=divmod(worst,len(self.ang))
            # A band-to-static envelope uses all the actual meridian samples; its small
            # or negative values are conservative and separate from the exact-point ball tests.
            signs=[(1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,-1,2),(-1,1,2)]
            lower=[float(np.min(ribbon.jj.near_static(pos+a*R*n,self.tabs[b]))-h*R) for a,b,h in signs]
            cpos=pos-R*n
            dcap=float(ribbon.jj.far_static(cpos,self.cfg).max())
            result.append(dict(curvature=float(abs(k).max()),location=[float(self.z[iz]),float(self.ang[j])],
                hard_and_self_penetrations=balls,attaining_pairs=contacts,sampled_actual_diameter_lower=diam,lower_meridian_envelope=lower,initial_static_diameter_envelope=dcap))
        return result

def main(faces,upper,out):
    out.mkdir(parents=True,exist_ok=True)
    f=Face(next(faces.rglob('c2-saddle-64-0.006.npz')))
    c=np.load(next(upper.rglob('jointly-changed-upper-ribbon-independent.npz')))['coeff']
    cfg=json.loads(Path('core.json').read_text());lo=tongues.Tongues(json.loads(Path('bays.json').read_text()))
    source=Source(f,c,lo,cfg)
    layouts=[Whole(source,*grid) for grid in [mesh(1,27,3,.141),mesh(2,43,5,.618),mesh(3,71,7,.297)]]
    coeff=np.zeros((5,layouts[0].B.shape[-1],3));hist=[]
    def save(tag):
        report={}
        for name,m in zip(['work','held','independent'],layouts):
            Y,_,_,stats=m.read(coeff);audit=m.audit(Y);report[name]=dict(metric=stats,audit=audit)
            np.savez_compressed(out/(tag+'-'+name+'.npz'),z=m.z,u=m.ang,jets=Y,coeff=coeff,phases=PH)
            (out/(tag+'-intermediate.json')).write_text(json.dumps(report,allow_nan=False))
            print(tag,name,json.dumps([[d['metric'],a['curvature'],d['min_jac'],a['hard_and_self_penetrations'],a['location']] for d,a in zip(stats,audit)]),flush=True)
        return report
    seam=[]
    for k in range(5):
        u=np.arange(137)*2*np.pi/137
        for side,z,d,idx in [(True,UP,UP,0),(False,END,0.,0)]:
            native=source.patch(side,np.full(len(u),d),u,k)
            got=source.middle(np.array([z]),u,k)[0]
            error=float(np.max(abs(native-got)/(1+abs(native))))
            if error>3e-9:raise ArithmeticError(('physical seam jets',k,z,error))
            seam.append(error)
    orig=save('first-complete-upper-and-middle')
    work,held,fine=layouts
    def objective(obs,k0):
        return max(v['metric'] for v in obs)/k0[0]+.6*max(v['curvature'] for v in obs)/k0[1]+.03*max(v['max_move'] for v in obs)+.15*max(v.get('max_signed_ball_penetration',0.) for v in obs)
    init=[orig['work']['metric'],orig['held']['metric']]
    k0=[max(v['metric'] for z in init for v in z),max(v['curvature'] for z in init for v in z)]
    for it in range(4):
        A,b,old=work.linear(coeff)
        dc=lsmr(vstack((A,2.*eye(A.shape[1]))),np.r_[b,np.zeros(A.shape[1])],atol=1.e-6,btol=1.e-6,maxiter=240)[0].reshape(coeff.shape)
        dc*=min(1.,.04/max(abs(dc).max(),1e-14))
        start=max(objective(old,k0),objective(held.read(coeff,True)[-1],k0));best=None
        for a in [1.,.5,.25,.125,.0625]:
            try:
                s=max(objective(m.read(coeff+a*dc,True)[-1],k0) for m in [work,held])
            except np.linalg.LinAlgError:continue
            if s<start-2.e-7 and (best is None or s<best[0]):best=s,a
        if best is None:hist.append(dict(rejected=True));break
        score,a=best;coeff+=a*dc;hist.append(dict(scale=a,score=score))
        np.savez_compressed(out/'new-whole-physical-coefficients.npz',coeff=coeff)
        print('WHOLE_MOVING_UPPER_AND_MIDDLE_STEP',hist[-1],flush=True)
    final=save('actual-complete-upper-and-middle')
    (out/'five-closed-registrations.json').write_text(json.dumps(dict(initial=orig,final=final,seams=seam,history=hist,
        scope='Physical maps of the complete material sphere at five sampled times. Embedding, reaches, metric agreement, exact material amplitude and diameter require all the stated full-domain checks.'),allow_nan=False))

if __name__=='__main__':main(*[Path(q) for q in sys.argv[1:]])
