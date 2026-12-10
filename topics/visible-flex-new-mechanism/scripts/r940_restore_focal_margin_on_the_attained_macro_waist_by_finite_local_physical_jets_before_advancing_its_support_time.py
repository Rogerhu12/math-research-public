"""Recover physical focal margin at the attained waist before advancing its true macro coordinate."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.spatial import cKDTree
from r940_transport_the_entire_attained_cap_by_its_actual_waist_frame_and_return_its_signed_support_bias_to_the_final_macro_curve import Model as Frame,Group as Rays
from r940_correct_a_whole_active_curvature_latitude_and_its_material_metric_on_the_saved_second_biased_macro_cap_segment import Model as Prior,mesh,price,scan,report,inverse_frame,R
from r940_advance_the_attained_nonuniform_macro_waist_with_its_true_support_bias_and_local_world_hessians import NewGuard
from r940_choose_the_real_world_height_direction_by_its_exact_gram_floor_and_guard_the_finite_surface_with_its_affine_raw_normals import Cones,contacts
from r940_release_the_two_horizontal_tangent_directions_of_the_attained_macro_cap_by_complete_height_dependent_plane_maps import geometry
from r940_move_both_entire_caps_on_the_macro_preserving_convex_space_waist_using_actual_principal_curvature_rows import HALF

class Model:
    def __init__(self,root,aux):
        F=Frame.__new__(Frame);self.F=F;P=Prior(root,aux);F.prior=P;F.S=P.S
        s=report(aux,'attained-macro-with-band-dilations-and-physical-first-second-jets.json')
        v=report(aux,'attained-real-cap-on-the-contracted-support-waist-with-actual-frame-transport.json')
        P.definitions=s['sites'];P.height_center=s['center_height'];P.times=s['times'];P.controls=[np.array(a) for a in s['controls']]
        F.anchor=v['parent_time'];F.anchor_control=np.array(v['actual_parent_coeff']);F.macro=v['parent_macro'];F.offset=np.array(v['initial_bias'])
        F.speed=np.array(v['support_velocity']);F.win=P.S.window[0];F.upper=.981;F.jerr=0.;self.o=v['outer'];self.mix=v['mix']
        self.end=v['physical_at'];self.q=v['macro'];self.c=np.array(v['coeff'][-1]);self.global_peak=v['peak'];self.S=P.S;self.r=R
        self.hot=[row['extremum'] for attempt in v['trials'] for row in attempt.get('fine',[])+attempt.get('coarse',[])]
        self.hot=sorted([x for x in self.hot if abs(x[1]-self.end)<.004],reverse=True)
        self.peak=float(v['steps'][-1]['fine'][-1]['f']) if v['steps'] else None
    def group(self,y,u):
        g=Rays(self.F,y,u);return g.left,g.corrected(self.end,self.o,self.mix,self.c)
    def poles(self):
        G=Rays(self.F,np.array([.5]),np.array([0.]));P=self.F.prior
        p0=P.I.W.I.Z.frame(0.,*P.I.W.I.P.c.params,G.ep);T0=inverse_frame(p0)
        ax=np.array([[1,1,1],[1,1,-1],[1,-1,0],[0,0,1],[1,1,0],[1,-1,0]])
        b=T0@(G.pole*(1+self.c@ax));return float(abs(np.linalg.eigvalsh(b@b.T)-1).max())

class Bumps:
    def __init__(self,features,e):
        self.features=features;self.e=np.asarray(e);self.shape=(1,len(features),5);self.n=len(features)*5
    def time(self,t):return np.array([1.])
    def pieces(self,X):
        fields=[];q=X[:,0];T=X[:,1:3];H=X[:,3:]
        for h in self.features:
            c=np.array(h['center']);r=h['width'];L=np.array(h['frame']);delta=(q-c)/r;v=delta@L.T
            z=np.maximum(0.,1.-(delta*delta).sum(axis=1));m=z**4
            dm=(-8*z**3/r)[:,None]*delta
            ddm=(48*z*z/r**2)[:,None,None]*delta[:,:,None]*delta[:,None,:]-(8*z**3/r**2)[:,None,None]*np.eye(3)
            w=np.stack((v[:,0],v[:,1],.5*v[:,0]**2,v[:,0]*v[:,1],.5*v[:,1]**2),axis=1)
            k=np.zeros((len(q),5,3));k[:,0]=L[0];k[:,1]=L[1];k[:,2]=v[:,0,None]*L[0]
            k[:,3]=v[:,1,None]*L[0]+v[:,0,None]*L[1];k[:,4]=v[:,1,None]*L[1]
            a=np.zeros((5,3,3));a[2]=np.outer(L[0],L[0]);a[3]=np.outer(L[0],L[1])+np.outer(L[1],L[0]);a[4]=np.outer(L[1],L[1])
            scale=np.array([r,r,4*r*r,4*r*r,4*r*r]);val=m[:,None]*w*scale
            g=(dm[:,None,:]*w[:,:,None]+m[:,None,None]*k/r)*scale[None,:,None]
            HH=(ddm[:,None,:,:]*w[:,:,None,None]+(dm[:,None,:,None]*k[:,:,None,:]+k[:,:,:,None]*dm[:,None,None,:])/r+m[:,None,None,None]*a[None]/r**2)*scale[None,:,None,None]
            grad=np.einsum('nka,nia->nik',g,T);second=np.einsum('nka,nsa->nsk',g,H)
            for s,(i,j) in enumerate(((0,0),(0,1),(1,1))):second[:,s]+=np.einsum('na,nkab,nb->nk',T[:,i],HH,T[:,j])
            fields.append(np.concatenate((val[:,None],grad,second),axis=1))
        return np.stack(fields,axis=2)
    def at(self,X,t,C):return X+np.einsum('ntij,ij,a->nta',self.pieces(X),C[0],self.e)
    def line_bound(self,C):
        # Unit disk bounds for cubic/quartic bump gradient and directional polynomial part.
        # |grad (1-|x|^2)^4| <= 8*(6/7)^3/sqrt(7) < 2, measured in scaled Euclidean coordinates.
        from fractions import Fraction
        R=Fraction.from_float;weights=[];centers=[];radii=[]
        for c,h in zip(C[0],self.features):
            l1,l2,q11,q12,q22=map(lambda x:R(float(x)),c);r=R(h['width'])
            frame=[[R(x) for x in a] for a in h['frame']];G=[[sum(x*y for x,y in zip(a,b)) for a in frame] for b in frame]
            op=max(1,max(sum(abs(v) for v in row) for row in G))
            weights.append(3*op*(abs(l1)+abs(l2))+8*r*op**2*max(abs(q11)+abs(q12),abs(q12)+abs(q22)))
            centers.append([R(x) for x in h['center']]);radii.append(r)
        worst=max(sum(w for b,rb,w in zip(centers,radii,weights) if sum((x-y)**2 for x,y in zip(a,b))<=(ra+rb)**2) for a,ra in zip(centers,radii))
        en=max(1,sum(R(float(x))**2 for x in self.e))
        return float(np.nextafter(float(1-en*worst),-np.inf))

class Table:
    def __init__(self,M,n,m,shift,hot):
        self.M=M;self.ts=[1.];self.y,self.u=mesh(M.F.prior.I.old,n,m,shift,hot)
        v=[M.group(self.y[i:i+114],self.u[i:i+114]) for i in range(0,len(self.y),114)]
        self.left=np.concatenate([x for x,y in v]);self.base=[np.concatenate([y for x,y in v])];self.L=inverse_frame(self.left[:,1:3])
        self.pole=M.poles();X=self.base[0];N=np.cross(X[:,1],X[:,2]);self.orientation=[1. if np.median((N*X[:,0]).sum(axis=1))>0 else -1.]
    def rows(self,P,C):
        X=P.at(self.base[0],1.,C) if P is not None else self.base[0]
        g,f,s=geometry(X,self.L,self.M.r,self.orientation[0])[:3];return g,f,s,X
    def extrema(self,P,C,count):
        g,f,s,_=self.rows(P,C);return set(np.argsort(g)[-count:])|set(np.argsort(f)[-count:])|{int(s.argmin())}

def generate(B):
    g,f,s,X=B.rows(None,None);ix=np.argsort(f)[::-1];sites=[]
    for j in ix:
        if abs(X[j,0,2])-HALF<.007:continue
        radius=min(.090,.63*(abs(X[j,0,2])-HALF),.66*(.81-abs(X[j,0,2])))
        if radius<.008:continue
        if any(np.linalg.norm(X[j,0]-q[0])<.67*max(radius,q[1]) for q in sites):continue
        sites.append((X[j,0].copy(),radius,j))
        if len(sites)>=12 or (len(sites)>=5 and f[j]<.964):break
    if not sites:raise ValueError('no actual soft curvature station')
    a=np.array([np.cross(X[j,1],X[j,2]) for _,_,j in sites]);a/=np.linalg.norm(a,axis=1)[:,None]
    z=(np.arange(193)+.5)/193;u=np.arange(193)*np.pi*(3-np.sqrt(5));axes=np.vstack((a,np.eye(3),np.stack((np.sqrt(1-z*z)*np.cos(u),np.sqrt(1-z*z)*np.sin(u),z),axis=1)))
    i=int(np.argmax(np.min(abs(a@axes.T),axis=0)));e=axes[i]
    feats=[]
    for n,(c,r,j) in zip(a,sites):
        t=X[j,1]/np.linalg.norm(X[j,1]);y=np.cross(n,t)
        feats.append(dict(center=c.tolist(),width=float(r),frame=[t.tolist(),y.tolist()],site=[float(B.y[j]),float(B.u[j])],old_f=float(f[j])))
    return Bumps(feats,e)

class Guard(NewGuard):
    def __init__(self,M,P,C):
        self.S=M.S;self.reg=self;self.M=M;self.P=P;self.C=C
    def evaluate(self,t,y,u):
        a,b=self.M.group(y,u);return a if t<0 else self.P.at(b,1.,t*self.C)

def maxf(M,P,C,s,seed):
    val,y,u=0.,float(seed[0]),float(seed[1])
    for j in range(5):
        d=.49**j;yy=np.unique(np.clip(np.r_[y+.01*d*np.arange(-1,2),np.floor(y*512)/512,np.ceil(y*512)/512],0.,1-4e-7))
        uu=u+.064*d*np.arange(-1,2);v,w=np.meshgrid(yy,uu,indexing='ij');v=v.ravel();w=w.ravel();A,B=M.group(v,w)
        z=price(np.stack((A,P.at(B,1.,s*C))),R)[-1][-1];i=z.argmax()
        if z[i]>val:val,y,u=float(z[i]),float(v[i]),float(w[i])
    return [val,y,u]

def audit(M,P,C,B,seeds):
    g=Guard(M,P,C);init=None;rs=[];base=None
    for s in ([0.] if not np.any(C) else np.linspace(0.,1.,13)):
        e,f,sup,Y=B.rows(P,s*C)
        row,_,k=price(np.stack((B.left,Y)),R,True);best=int(f.argmax())
        tests=[[B.y[best],B.u[best]]]+[z[2:4] for z in seeds[:3]]+[v['site'] for v in P.features[:4]]
        loc=max((maxf(M,P,C,s,x) for x in tests),key=lambda q:q[0])
        focus=max(max(row['focal']),loc[0]);o=max(x[0] for x in row['held_ordinary_and_opposite']);opp=min(x[1] for x in row['held_ordinary_and_opposite'])
        if o>=1.000003:
            if init is None:init=scan(g,-1.,B.left,B.y,B.u,g.seam(-1.),True)
            a=scan(g,float(s),Y,B.y,B.u,g.seam(s),True);o=max(init['stable'],a['stable'])*R/(M.S.world.D/10)
        N=np.cross(Y[:,1],Y[:,2]);mir=float(min(Y[:,0,2]-R*abs(N[:,2])/np.linalg.norm(N,axis=1)))
        e0=max(row['peak'],B.pole);support=float(min(row['support']))
        rs.append(dict(s=float(s),g=float(e0),focus=float(focus),ordinary=float(o),opposite=float(opp),support=support,mirror=mir,hit=loc))
        if base is None:base=rs[-1]
        if focus>=1 or o>=1.000003 or opp<.999997 or support<=R or mir<0:break
    return rs

def main(root,aux,out):
    from copy import copy
    from types import SimpleNamespace
    out.mkdir(exist_ok=True);M=Model(root,aux);hot=[]
    for q in M.hot:
        if all(abs(q[2]-v[2])>.003 or abs(np.angle(np.exp(1j*(q[3]-v[3]))))>.04 for v in hot):hot.append(q)
        if len(hot)>=20:break
    W=Table(M,39,57,.418,hot[:14]);H=Table(M,49,73,.729,hot);P=generate(H);C=np.zeros(P.shape)
    above=max(h['center'][2]+h['width'] for h in P.features)
    if min(min(B.base[0][B.y==B.y.max(),0,2]) for B in (W,H))<=above+.025:raise ValueError('pole section requires its physical displacement')
    baseline=H.rows(P,C);oldg=max(M.global_peak,baseline[0].max(),H.pole);f0=baseline[1].max()
    targets=[.986,.993,.997,.99915]
    ac=[B.extrema(P,C,42) for B in (W,H)];series=[C.copy()];trace=[];trust=.035
    print('REAL RIM AT FIXED MACRO BEFORE NEW CONTACT DIRECTION',M.q,M.end,f0,oldg,M.F.jerr,P.e,P.features,flush=True)
    for it in range(11):
        candidates=[]
        for target in targets:
            cone=Cones(P,C,trust)
            for B,sites in zip((W,H),ac):
                ids=np.array(sorted(sites),int);X=P.at(B.base[0],1.,C)
                pairs=contacts(B,0,ids,X,R);view=copy(B);view.M=SimpleNamespace(r=R/target)
                responsive=np.linalg.norm(P.pieces(B.base[0][ids]).reshape(len(ids),-1),axis=1)>1e-10
                if np.any(responsive):cone.add(view,0,ids[responsive],pairs)
            d=cone.solve()
            if d is None:continue
            for h in (1.,.5,.25,.125):
                cc=C+h*d
                # Direct bound for all line parameters; coarse enough to stop inadmissible ambient changes.
                if P.line_bound(cc)<.07:continue
                vals=[]
                for B,ss in zip((W,H),ac):
                    e,f,sp,_=B.rows(P,cc);ss.update(np.argsort(f)[-7:].tolist()+np.argsort(e)[-5:].tolist())
                    vals.append([max(e.max(),B.pole),f.max(),sp.min()])
                gm,fc,sp=max(v[0] for v in vals),max(v[1] for v in vals),min(v[2] for v in vals)
                if gm>oldg+.0002 or sp<=R:continue
                candidates.append([fc+1.5*max(0.,gm-oldg),gm,fc,target,h,cc])
        if not candidates:
            trust*=.55
            if trust<.001:break
            continue
        z=min(candidates,key=lambda a:a[0]);prior=max(B.rows(P,C)[1].max() for B in (W,H))
        if z[2]>=prior-2e-7:
            trust*=.58
            if trust<.001:break
            continue
        C=z[-1];series.append(C.copy());trust=min(.054,trust*1.20);trace.append(z[:-1])
        np.savez_compressed(out/('actual-stationary-waist-relief-%02d.npz'%(len(series)-1)),coeff=C,e=P.e)
        print('FINITE TWO-SIDED RAW-NORMAL PHYSICAL RELIEF',it,z[:-1],P.line_bound(C),flush=True)
    F=Table(M,61,91,.558,hot);ids=sorted(range(1,len(series)),key=lambda j:F.rows(P,series[j])[1].max());records=[];chosen=None
    for i in [0]+ids[:3]:
        v=audit(M,P,series[i],F,hot);records.append([i,v]);end=v[-1];b=records[0][1][0]
        print('INDEPENDENT FIXED-WAIST WORLD RELIEF MOTION',i,len(v),v[0],end,P.line_bound(series[i]),flush=True)
        if i and len(v)==13 and end['focus']<min(1.,b['focus']-1e-6) and max(z['g'] for z in v)<oldg+.00025 and min(z['mirror'] for z in v)>=0 and end['ordinary']<1.000003 and end['opposite']>.999997 and end['support']>R:
            if chosen is None or end['focus']<chosen[1]:
                chosen=[i,end['focus']];np.savez_compressed(out/'chosen-stationary-macro-world.npz',coeff=series[i],e=P.e)
    (out/'real-current-macro-waist-physical-relief-and-all-intermediate-worlds.json').write_text(json.dumps(dict(
        attained=M.end,macro=M.q,features=P.features,axis=P.e.tolist(),accepted=chosen,work=trace,records=records,grid=len(F.y),saved_parent_jet_error=M.F.jerr)))
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
