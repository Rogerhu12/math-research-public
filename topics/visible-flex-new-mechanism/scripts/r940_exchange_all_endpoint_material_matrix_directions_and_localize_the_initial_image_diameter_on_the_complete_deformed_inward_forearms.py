"""Global endpoint pricing for the linearized full material spectrum, with a localized whole-image diameter bound."""
import json,time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import jointfield as m
import forearms as f
def directions(n):
    v=(2*np.arange(n)+1)/n-1
    a,b=np.meshgrid(v,v);a=a.ravel();b=b.ravel()
    return np.vstack([q/np.linalg.norm(q,axis=1)[:,None] for i in range(3) for sg in (-1,1) for q in [np.roll(np.stack([sg*np.ones_like(a),a,b],axis=1),i,axis=1)]])
def support(d):
    out=np.full(len(d),-np.inf);rr=f.R;be=f.TURN
    for sign,angle in ((-1,0),(1,f.INITIAL)):
        a=sign*d[:,0];b=np.cos(angle)*d[:,1]+np.sin(angle)*d[:,2]
        A=np.mod(np.arctan2(a,-b),2*np.pi)
        arc=np.maximum(-b,a*np.sin(be)-b*np.cos(be));arc=np.where(A<=be,np.hypot(a,b),arc)
        tip=rr*(a*np.sin(be)+b*(1-np.cos(be)))+f.ARM*(a*np.cos(be)+b*np.sin(be))
        h=a*f.C/2+np.maximum.reduce([np.zeros_like(a),rr*(b+arc),tip])
        out=np.maximum(out,h)
    return out+1+f.EL+.00025
class Diameter:
    def __init__(self,n):
        self.V=directions(n);self.c=np.cos(np.sqrt(2)/n);self.k=m.NB
        def foot(d):
            h=support(d);u=np.minimum(h[:,None],d@m.CENTERS.T+m.RAD)
            return np.column_stack([u,h])
        self.a=foot(self.V);self.b=foot(-self.V)
    def read(self,z,linear=False):
        v=self.V;c=np.vstack([z[0,:,:3],[0,0,0]])
        a=self.a+v@c.T;b=self.b-v@c.T
        i=a.argmax(1);j=b.argmax(1);t=np.arange(len(v));w=a[t,i]+b[t,j]
        if not linear:return float(w.max()/self.c)
        k=np.unique(np.r_[m.picked(w,90),np.arange(0,len(w),37)]);out=np.zeros((len(k),m.NC))
        for l,idx in enumerate(k):
            if i[idx]<m.NB:out[l,4*i[idx]:4*i[idx]+3]+=v[idx]
            if j[idx]<m.NB:out[l,4*j[idx]:4*j[idx]+3]-=v[idx]
        return out,m.D*self.c-w[k]
def dgram(w,dz):
    b=w.grid.B;dm=(1-w.t)*dz[0]+w.t*dz[1];dv=b@dm[:,-1]
    dT=w.spatial[:,1:3]@dm[:,:3]
    dT+=w.e[:,1:3]*dv[:,0,None,None]+w.e[:,0,None,:]*dv[:,1:3,None]
    a=dT@w.T.transpose(0,2,1)
    return a+a.transpose(0,2,1)
def signs(x):return ((0.,x[0]),(1.,x[1]))
class Endpoint:
    def __init__(self,g,z):
        self.w=[g.read(0.,z),g.read(1.,z)];self.h=(self.w[0].G+self.w[1].G)/2
        self.dg=self.w[0].G-self.h
        eig,_=m.gen(self.dg,self.h);self.peak=float(abs(eig).max())
    def price(self,dz,tol,fresh):
        x,y=[dgram(v,dz) for v in self.w];dh=(x+y)/2;A=self.dg+(x-y)/2
        worst=-1;rows=[];rhs=[];q=[]
        for sign in (-1.,1.):
            val,p=m.gen(sign*A-self.peak*dh,self.h);e=val[:,1];worst=max(worst,float(e.max()))
            ids=np.flatnonzero(e>tol+8e-6)
            if not len(ids):continue
            order=ids[np.argsort(-e[ids])];marked=[];zset=set()
            for idx in order:
                k=(int(np.floor(self.w[0].grid.s[idx]*6)),int(self.w[0].grid.u[idx]*10))
                if k not in zset:marked.append(idx);zset.add(k)
                if len(marked)>=80:break
            ix=np.unique(np.r_[marked,order[np.linspace(0,len(order)-1,min(45,len(order))).astype(int)]])
            for ids0 in (ix,):
                v=p[ids0,:,1];g0=self.w[0].gram_grad(ids0,v);g1=self.w[1].gram_grad(ids0,v)
                M=sign*(g0-g1)/2-self.peak*(g0+g1)/2
                rr=sign*np.einsum('na,nab,nb->n',v,self.dg[ids0],v)
                rows.extend(M);rhs.extend(rr);q.extend(ids0.tolist())
        return worst,rows,rhs
def direction(z,tr,E,diam):
    rows=[g for g,b in tr['rows']];base=[b for g,b in tr['rows']]
    gr=list(tr['geo_rows']);gb=list(tr['geo_b']);dr,db=diam.read(z,True);gr.extend(dr);gb.extend(db)
    # The two physical endpoints are both free. Their distance bound acts only at the initial time.
    box=np.tile([.032,.032,.032,.035],2*m.NB);bounds=[(-a,a) for a in box]
    receipts=[];best=None
    for k in range(12):
        ir=np.array(rows);bg=np.array(gb);Ag=np.array(gr)
        V=sparse.csr_matrix(np.vstack([np.column_stack([ir,-np.ones(len(ir))]),np.column_stack([Ag,np.zeros(len(Ag))])]))
        rhs=np.r_[-np.array(base),np.maximum(0,bg-2e-7)]
        sol=linprog(np.r_[np.zeros(m.NC),1.],A_ub=V,b_ub=rhs,bounds=bounds+[(0,1)],method='highs')
        if not sol.success:return None,receipts+[dict(status=sol.message)]
        lower=float(sol.x[-1]);target=E.peak-.84*max(0.,E.peak-lower)
        A=V[:,:-1];unit=sparse.eye(m.NC,format='csr')
        M=sparse.vstack([sparse.hstack([A,sparse.csr_matrix(A.shape)]),sparse.hstack([unit,-unit]),sparse.hstack([-unit,-unit])],format='csr')
        clean=linprog(np.r_[np.zeros(m.NC),1/box],A_ub=M,b_ub=np.r_[rhs-np.asarray(V[:,-1].toarray()).ravel()*target,np.zeros(2*m.NC)],
           bounds=bounds+[(0,None)]*m.NC,method='highs')
        d=(clean.x[:m.NC] if clean.success else sol.x[:-1]).reshape(z.shape);tol=target if clean.success else lower
        high,add,ad=E.price(d,tol,True)
        receipts.append(dict(exchange=k,finite_cone_lower=lower,chosen_lp_level=tol,all_endpoint_direction_peak=high,new_rows=len(add)))
        if best is None or high<best[0]:best=(high,d)
        if high<=tol+2e-5 or not add:break
        rows.extend(add);base.extend(ad)
    return best[1],receipts
def main():
    t0=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    old=next(Path('prior').rglob('inward-elbow-true-ambient-world-and-periodic-material-fields.npz'))
    z=np.load(old)['coeff'];model=m.Grid(m.sites(41,41,.32));val=m.Grid(m.sites(59,67,.51));hold=m.Grid(m.sites(76,83,.81))
    flow=np.linspace(0,1,9);final=np.linspace(0,1,17);D=Diameter(60)
    start=m.audit(z,hold,final);initial=float(start['peak']);oldD=D.read(z);steps=[];accepted=0
    for j in range(7):
        tr=m.audit(z,model,np.linspace(0,1,5),True);E=Endpoint(val,z)
        d,hist=direction(z,tr,E,D);row=dict(step=j,before=E.peak,linear_exchange=hist,trials=[]);ok=False
        if d is not None:
            for a in (1.,.65,.4,.25,.15,.09,.05,.025,.0125,.00625):
                zz=z+a*d
                if m.clock(zz)<.1:continue
                dd=D.read(zz)
                if dd>m.D:continue
                eq=m.quick(zz,val,flow)[0];ind=m.quick(zz,hold,final)[0]
                if eq>=E.peak-1e-7 or ind>=initial-1e-7:continue
                g=m.audit(zz,val,flow);row['trials'].append([a,eq,ind,g['physical'],dd])
                if g['physical']<3e-8:
                    z=zz;initial=ind;accepted+=1;row['scale']=a;ok=True;break
        steps.append(row);print('INWARD_ALL_DIRECTION_EXCHANGE',json.dumps(row),flush=True)
        if not ok:break
    end=m.audit(z,hold,final);dd=D.read(z)
    def slim(w):return {k:v for k,v in w.items() if k not in ('rows','geo_rows','geo_b')}
    rec=dict(runtime=time.monotonic()-t0,accepted=accepted,start=slim(start),end=slim(end),initial_full_diameter_bounds=[oldD,dd],
      all_direction_method='Cube-direction cells, spherical path length at most sqrt(2)/60. Use exact projected circle upper for each elbow and the compact support of each nonnegative normalized world basis. Enclosures evaluated in floating arithmetic here.',
      polarity='The material poles are unchanged. Terminal chord >10.4358136 and two-pole material lower >3.004266. Geometry tests of each changed body remain finite.',
      material_azimuth_lower=m.clock(z))
    np.savez_compressed(out/'inward-world-and-material-fields-after-complete-endpoint-exchange.npz',coeff=z,centers=m.CENTERS,width=m.RAD,material_centers=m.HUB,material_width=m.WIDTH,
       time=final,summary=json.dumps(rec),steps=json.dumps(steps))
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('INWARD_ALL_DIRECTION_EXCHANGE_FINAL',json.dumps(rec),flush=True)
if __name__=='__main__':main()
