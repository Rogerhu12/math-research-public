"""Balance interior and exterior tube radii on one actual prescribed-area movie.

For a true parallel torus, raw area is affine in the signed offset and the
principal curvatures and both period-one tangents are computed on the surface.
The initial offset is free and all displacement thresholds use its own diameter.
Finite contact upper bounds guide selection; they are not certificates of reach.
"""
from pathlib import Path
from fractions import Fraction
import json,time
import numpy as np
from scipy.spatial import cKDTree
from flint import ctx
import r940_restore_the_reach_of_the_new_area_normalized_world_torus_by_compact_physical_value_and_curvature_fields_at_its_actual_contacts as restore
base=restore.base
MAX_OFFSET=.22

class ActualWorld:
    def __init__(self):
        self.world=base.h.first.driver.World()
        self.repair=np.load(next(Path('genuine-repair').rglob('actual-focal-repair-field-on-the-whole-registered-torus.npz')))
        self.parent=np.load(next(Path('new-physical').rglob('local-equal-area-world-torus-with-two-period-and-unfiltered-harmonic-moment-controls.npz')))
        self.new=np.load(next(Path('new-repair').rglob('actual-prescribed-area-physical-contact-repair.npz')))
        source=json.loads(next(Path('genuine-repair').rglob('actual-focal-repair-and-both-time-endpoint-witnesses.json')).read_text())
        self.marks=[]
        for j in (0,1):
            film=self.world.m.film;atlas=base.h.first.driver.film.atlas
            pair=[base.h.registered.ep.chart(film.charts[0],v,atlas.UNIT) for v in [(Fraction(3,8),Fraction(1,4)),(Fraction(7,8),Fraction(1,4))]]
            uv=atlas.inverse(film.chart(float(j)),np.asarray(pair,float)+film.shifts[32*j])[0]
            self.marks.append(np.vstack((uv,source['independent']['sampled_diameter_labels'][-1])))
    def embedding_bound(self):
        # All saved coefficients/widths have exact dyadic interpretations.
        F=Fraction.from_float
        a=abs
        w0=F(float(restore.VALUE_WIDTH));w2=F(float(restore.CURVATURE_WIDTH));wl=F(float(base.SCALE))
        D1=Fraction(196938701,625000000)
        H1=max(sum(F(a(float(z))) for z in c[5:])/wl**2 for c in self.parent['coef'])
        R0=Fraction(6579433777,10**10)
        R1=(1-D1)**2/(H1+(1+D1)/R0)
        ds=[];hs=[]
        for co,nor in zip(self.new['coef'],self.new['normals']):
            # Unit-normalizing the saved direction defines the exact normal
            # quadratic and the exact compact map. This check encloses the
            # floating evaluation of that normalization used by the solver.
            for n in nor:
                n2=sum(F(float(v))**2 for v in n)
                if abs(n2-1)>Fraction(1,2**40):raise ArithmeticError('stored normal')
            av=sum(F(a(float(z))) for z in co[::2])
            aq=sum(F(a(float(z))) for z in co[1::2])
            ds.append(Fraction(2081,1000)*av/w0+Fraction(387,1000)*w2*aq)
            hs.append(10*av/w0**2+Fraction(4431,1000)*aq)
        D2=max(ds);H2=max(hs)
        if D2>=1:raise ArithmeticError('ambient embedding proof')
        R2=(1-D2)**2/(H2+(1+D2)/R1)
        return dict(delta2_upper=str(D2),h2_upper=str(H2),raw_rho_lower=str(R2),
                    first_rho_lower=str(R1),raw_rho_float=float(R2))

    def six(self,t,p):
        F=restore.raw_field(self.world,self.repair,self.parent,t,p);z=F.copy()
        u=float(16*t);lo=min(15,int(np.floor(u)));d=u-lo
        for j,w in ((lo,1-d),(lo+1,d)):
            if w and np.any(self.new['coef'][j]):
                n=self.new['normals'][j];n=n/np.linalg.norm(n,axis=1)[:,None]
                e=restore.physical_columns(F,self.new['centers'][j],n)
                z+=w*np.einsum('pijk,k->pij',e,self.new['coef'][j])
        return z

def fundamental(W,sign=None):
    X=W[:,0];T=W[:,1:3];G=T@T.swapaxes(1,2)
    cross=np.cross(T[:,0],T[:,1]);J=np.linalg.norm(cross,axis=1)
    volume=np.einsum('pi,pi->p',X,cross).mean()/3
    if sign is None:sign=np.sign(volume)
    n=sign*cross/J[:,None];II=np.einsum('pij,pj->pi',W[:,3:],n)[:,[0,1,1,2]].reshape(G.shape)
    L=np.linalg.inv(np.linalg.cholesky(G));k=np.linalg.eigvalsh(L@II@L.swapaxes(1,2))
    nt=-(II@np.linalg.solve(G,T))
    return dict(X=X,T=T,N=n,Nt=nt,J=J,k=k,area=J.mean(),slope=-np.mean(J*k.sum(1)),
                GB=float(np.mean(J*k[:,0]*k[:,1])),volume=abs(volume),sign=sign)

def signed_radii(X,N,uv,k):
    infl=float(1/max(1e-15,-k[:,0].min()));outfl=float(1/max(1e-15,k[:,1].max()))
    ri,ro=infl,outfl
    pairs=cKDTree(X).query_pairs(2.7,output_type='ndarray')
    for j in range(0,len(pairs),32768):
        a,b=pairs[j:j+32768].T
        keep=np.linalg.norm((uv[a]-uv[b]+.5)%1-.5,axis=1)>.095
        a=a[keep];b=b[keep]
        if not len(a):continue
        d=X[b]-X[a];l=np.einsum('pi,pi->p',d,d)
        x=2*np.einsum('pi,pi->p',d,N[a]);y=-2*np.einsum('pi,pi->p',d,N[b])
        ri=min(ri,float(np.min(l/np.maximum(1e-18,np.maximum(-x,-y)))))
        ro=min(ro,float(np.min(l/np.maximum(1e-18,np.maximum(x,y)))))
    return ri,ro

def candidate(row):
    r,s,A,C=row['inward'],row['outward'],row['area'],row['slope']
    opts=np.unique(np.clip([-.22,.22,(s-r)/2,0.],-MAX_OFFSET,MAX_OFFSET))
    f=[min(r+d,s-d)/np.sqrt(A+C*d) for d in opts]
    return float(opts[np.argmax(f)])

def marks_state(F,d,target_area):
    return np.sqrt(target_area)*(F['X']+d*F['N'])

def initial_choice(rows,ends):
    f=rows[0];l=rows[-1];rad=base.R
    # D0 upper bound uses the sharply registered original initial body.
    D=9.4835
    lo=max(-MAX_OFFSET,(D-10*f['inward'])/8)
    hi=min(MAX_OFFSET,(10*f['outward']-D)/12)
    choices=np.r_[0.,np.linspace(min(lo,hi),max(lo,hi),101),lo,hi]
    dc=np.array([candidate(r) for r in rows]);best=None
    for d0 in choices:
        ds=dc.copy();ds[0]=d0
        A=f['area']+d0*f['slope'];Dnew=D+2*d0
        for d1 in np.r_[dc[-1],np.linspace(-MAX_OFFSET,MAX_OFFSET,61)]:
            ds[-1]=d1
            scales=np.sqrt(A/np.array([r['area']+d*r['slope'] for r,d in zip(rows,ds)]))
            rs=[s*min(r['inward']+d,r['outward']-d) for r,d,s in zip(rows,ds,scales)]
            p=marks_state(ends[0],d0,1)
            q=marks_state(ends[1],d1,scales[-1]**2)
            marked=(np.linalg.norm(q[1]-q[0])-np.linalg.norm(p[1]-p[0]))/2
            image=(np.linalg.norm(q[3]-q[2])-Dnew)/2
            score=min(min(rs)-Dnew/10,(marked-.3*Dnew)/3,image)
            if best is None or score>best[0]:
                best=(float(score),ds.copy(),float(A),float(Dnew),float(marked),float(image))
    return best

def tests(m,p,times,offsets=None,area0=None,initD=None):
    # The tangent and normal-curvature formulas are evaluated directly on the
    # true offset, without importing contact values from the parent.
    out=[];ends=[];samples=np.arange(len(p))[::2];L=base.primitives(p,36,19);target=None
    for t in times:
        W=m.six(t,p);F=fundamental(W);end=t in (0,1)
        if end:ends.append(fundamental(m.six(t,m.marks[int(t)]),F['sign']))
        d=0. if offsets is None else float(np.interp(float(t),np.linspace(0,1,len(offsets)),offsets))
        sf=1. if area0 is None else np.sqrt(area0/(F['area']+d*F['slope']))
        X=sf*(F['X']+d*F['N']);T=sf*(F['T']+d*F['Nt'])
        curv=F['k']/(1-d*F['k'])/sf
        if np.min(1-d*F['k'])<=0:raise ArithmeticError('focal crossing in the proposed offset')
        ri,ro=signed_radii(X[samples],F['N'][samples],p[samples],curv[samples])
        ri=min(ri,1/max(1e-16,-curv[:,0].min()));ro=min(ro,1/max(1e-16,curv[:,1].max()))
        row=dict(t=float(t),area=float(F['area']),slope=float(F['slope']),GB=F['GB'],orientation=float(F['sign']),
                 inward=float(ri),outward=float(ro),offset=d,scale=float(sf))
        if area0 is not None:
            W2=np.zeros_like(W);W2[:,0]=X;W2[:,1:3]=T
            v,_,_,_,goal,det=base.price(p,L,W2,W2[:,:,:,None]*0,np.zeros(1),target)
            if target is None:target=goal;v0=v.copy();ref=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
            val=np.linalg.eigvalsh((ref@T)@(ref@T).swapaxes(1,2))
            row.update(period=float(np.linalg.norm(v[:2]-v0[:2])),density=float(np.linalg.norm(v[2:]-v0[2:])),
                       material=float(abs(val-1).max()),relative_radius=min(ri,ro)/initD,
                       area_eval=float(np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1).mean()))
        out.append(row)
        print('TRUE SIGNED TUBE',row,flush=True)
    return out,ends

def main():
    tic=time.monotonic();ctx.prec=120;m=ActualWorld();embedding=m.embedding_bound()
    print('RATIONAL AMBIENT EMBEDDING AND UNIFORM TUBE',embedding,flush=True)
    p=base.h.grid(147,73,(.379,.713));times=[Fraction(i,48) for i in range(49)]
    fit,ends=tests(m,p,times);score,ds,A,D,mark,image=initial_choice(fit,ends)
    ph=base.h.grid(183,89,(.663,.239));tt=[Fraction(i,96) for i in range(97)]
    # The exact common area is the initial offset torus area. Re-evaluate that
    # number on the independent cubature, with the same fixed initial offset.
    initial=fundamental(m.six(Fraction(0),ph))
    Ah=initial['area']+ds[0]*initial['slope']
    rows,ends=tests(m,ph,tt,ds,Ah,D)
    first=ends[0]['X']+ds[0]*ends[0]['N']
    final=rows[-1]['scale']*(ends[1]['X']+ds[-1]*ends[1]['N'])
    marked=(np.linalg.norm(final[1]-final[0])-np.linalg.norm(first[1]-first[0]))/2
    image=(np.linalg.norm(final[3]-final[2])-D)/2
    out=dict(raw_geometry=embedding,fit_margin=score,initial_offset=float(ds[0]),terminal_offset=float(ds[-1]),diameter_upper_using_parallel_identity=D,
             held_minimum=min(rows,key=lambda r:r['relative_radius']),max_period=max(r['period'] for r in rows),
             max_characters=max(r['density'] for r in rows),max_raw_gram=max(r['material'] for r in rows),
             marked=float(marked),image=float(image),requested_macro=.3*D,area=float(Ah),min_offset=float(ds.min()),max_offset=float(ds.max()),
             max_gap_in_area_quadrature=max(abs(r['area_eval']-Ah) for r in rows),seconds=time.monotonic()-tic)
    np.savez_compressed('actual-signed-normal-offsets-and-all-real-parent-shapes.npz',time=np.linspace(0,1,49),offset=ds,
                         centers=m.new['centers'],normals=m.new['normals'],coef=m.new['coef'],local=m.parent['coef'])
    Path('signed-parallel-actual-torus-area-focal-hodge-and-mark-witnesses.json').write_text(json.dumps(dict(summary=out,fit=fit,held=rows)))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
