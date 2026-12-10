"""Continue the recovered contracted initial sphere with true rotated world fields and positive height profiles."""
from pathlib import Path
from functools import lru_cache
import json
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
from r940_correct_one_actual_initial_vertical_metric_and_every_macro_waist_phase_simultaneously_by_two_affine_loewner_windows import Whole,Profiles,report,mesh,inverse_frame,inverse_frame_from_gram,price,rotation

class Tail(Whole):
    def __init__(self,root,aux):
        super().__init__(root,aux)
        rec=report(aux,'single-physical-initial-profile-and-real-macro-time-sections.json')
        files=list(aux.rglob('selected-one-shared-initial-and-all-phase-positive-height-profiles.npz'))
        if rec['selected'] is None or len(files)!=1:raise ValueError('no accepted changed-initial height movie')
        a=np.load(files[0]);self.P=Profiles(a['time']);self.old=a['coeff'];self.start=float(a['end'])
        if abs(self.start-self.end)>1e-12 or not np.array_equal(self.P.knots,a['knots']) or abs(float(a['source_diameter_bound'])-self.D)>1e-12:raise ValueError('wrong actual terminal height state')
        amp,q=self.phase(self.start);self.R=rotation(q);self.saved=np.r_[amp,np.zeros(3),self.P.time(self.start)@self.old]
        sel=next(x for i,x in rec['records'] if i==rec['selected']);self.old_peak=sel['prefix_g']
        hits=sorted((z['hit'] for _,v in rec['records'] for z in v['rows']),reverse=True)
        self.hits=diverse(hits,22);self.stop=self.start+(1-self.sh.coord(self.start))/self.sh.I.rate
    def spin(self,c):
        return Rotation.from_rotvec(c[1:4]).as_matrix()@self.R
    def actual(self,Y,V,c,n=10):
        X=Y+c[0]*V@self.spin(c).T
        return self.P.position(X,c[4:],n)
    def material(self,t,y,u,c):
        p=self.sh.group(np.asarray(y),np.asarray(u));return self.P.position(p.left,self.old[0],14),self.actual(p.source(t),p.V,c,14)
    def marks(self,t,c):
        u=np.arange(4)*np.pi/2.;A,Y=self.material(t,np.zeros(4),u,c)
        a=np.linalg.norm(A[:,None,0]-A[None,:,0],axis=2);b=np.linalg.norm(Y[:,None,0]-Y[None,:,0],axis=2)
        return dict(axis_chords=[float(b[0,2]),float(b[1,3])],two_sign_material_lower=float(abs(a-b).max()/2),
                    image_diameter_lower=float(max(0.,(b.max()-self.D)/2)))
    def point_max(self,seed,lo,hi,c0,c1):
        best,t,y,u=seed
        for h in (1.,.36,.105):
            a=np.unique(np.clip(np.r_[y+h*.009*np.arange(-1,2),np.floor(512*y)/512,np.ceil(512*y)/512],0.,1.-4e-7))
            b=u+h*.048*np.arange(-1,2);p,q=np.meshgrid(a,b);G=self.sh.group(p.ravel(),q.ravel())
            A=self.P.position(G.left,self.old[0],14)
            for tt in np.unique(np.clip(t+np.arange(-1,2)*h*(hi-lo)/2,lo,hi)):
                f=0. if hi==lo else (tt-lo)/(hi-lo);c=(1-f)*c0+f*c1
                X=self.actual(G.source(tt),G.V,c,14)
                val=price(np.stack((A,X)),self.r)[-1][-1];i=int(val.argmax())
                if val[i]>best:best,t,y,u=float(val[i]),float(tt),float(p.ravel()[i]),float(q.ravel()[i])
        return [best,t,y,u]

def diverse(rows,n):
    keep=[]
    for row in sorted(rows,reverse=True):
        if all(abs(row[2]-x[2])>.009 or abs(np.angle(np.exp(1j*(row[3]-x[3]))))>.064 for x in keep):keep.append(row)
        if len(keep)>=n:break
    return keep

class Bank:
    def __init__(self,M,n,k,shift,seeds):
        self.M=M;self.y,self.u=mesh(M.sh.I.old,n,k,shift,seeds)
        self.parts=[M.sh.group(self.y[i:i+115],self.u[i:i+115]) for i in range(0,len(self.y),115)]
        self.V=np.concatenate([p.V for p in self.parts]);self.A=M.P.position(np.concatenate([p.left for p in self.parts]),M.old[0],14)
        self.L=inverse_frame(self.A[:,1:3]);p=self.parts[0];ep=p.seg.P.parent.source.patch.ep
        self.pole0=M.sh.W.poles(0.,ep)+p.ep@M.sh.zero;self.pload=p.ep@M.sh.final;self.cache={}
    def source(self,t):
        if t not in self.cache:
            if len(self.cache)>12:self.cache.clear()
            self.cache[t]=np.concatenate([p.source(t) for p in self.parts])
        return self.cache[t]
    def world(self,t,c,ids=None,order=10):
        Y=self.source(t);V=self.V
        if ids is not None:Y=Y[ids];V=V[ids]
        return self.M.actual(Y,V,c,order)
    def pole(self,t,c):
        A=self.pole0;B=self.parts[0].pole(t)+c[0]*self.pload@self.M.spin(c).T
        g=A@A.T;h=B@B.T;z=np.r_[0.,self.M.old[0]];s=np.r_[0.,c[4:]];e=0.
        for l in (z.min(),z.max()):
            L=inverse_frame_from_gram(g+l*np.outer(A[:,2],A[:,2]))
            for v in (s.min(),s.max()):e=max(e,float(abs(np.linalg.eigvalsh(L@(h+v*np.outer(B[:,2],B[:,2]))@L.T)-1).max()))
        return e
    def physical(self,X,L):
        T=L@X[:,1:3];G=T@T.transpose(0,2,1);n=np.cross(X[:,1],X[:,2]);n/=np.linalg.norm(n,axis=1)[:,None]
        h=np.einsum('nia,na->ni',X[:,3:],n);S=L@h[:,[0,1,1,2]].reshape(-1,2,2)@L.transpose(0,2,1)
        return G,S,n
    def evaluate(self,t,c,balls=False):
        X=self.world(t,c,order=14 if balls else 8);G,S,n=self.physical(X,self.L);M=self.M
        row,g,k=price(np.stack((self.A,X)),M.r,balls);j=int(k[-1].argmax());e=np.abs(np.linalg.eigvalsh(G)-1).max(axis=1)
        sp=np.abs(np.einsum('na,na->n',X[:,0],n));mirror=X[:,0,2]-M.r*abs(n[:,2])
        out=dict(t=float(t),q=float(M.sh.coord(t)),g=float(max(row['peak'],self.pole(t,c))),f=float(max(row['focal'])),support=float(min(row['support'])),working_radius=M.r,mirror=float(mirror.min()),hit=[float(k[-1,j]),float(t),float(self.y[j]),float(self.u[j])])
        if balls:out.update(ordinary=float(max(v[0] for v in row['held_ordinary_and_opposite'])),opposite=float(min(v[1] for v in row['held_ordinary_and_opposite'])))
        ids=np.unique(np.r_[np.argsort(e)[-18:],np.argsort(k[-1])[-40:],np.argmin(sp),np.argmin(mirror)])
        return out,ids,X
    def rows(self,t,c,margin):
        M=self.M;summary,ids,X=self.evaluate(t,c);G,S,n=self.physical(X,self.L);tree=cKDTree(X[:,0]);pairs=[]
        for sign in (-1.,1.):
            nn=tree.query(X[ids,0]+sign*M.r*n[ids],k=9)[1]
            for j,ends in zip(ids,nn):
                d=X[ends,0]-X[j,0];den=(d*d).sum(axis=1);vs=np.where(den>2e-7,sign*2*M.r*(d@n[j])/np.maximum(den,1e-25),-np.inf);m=int(vs.argmax())
                if vs[m]>.79:pairs.append((int(j),int(ends[m]),sign))
        allids=np.unique(np.r_[ids,np.array([w for p in pairs for w in p[:2]],int)]);loc={int(v):i for i,v in enumerate(allids)};ii=np.array([loc[int(k)] for k in ids])
        def values(x,vec=None):
            W=self.world(t,x,allids);G,S,n=self.physical(W,self.L[allids]);G=G[ii];S=S[ii];Y=W[:,0]
            pencils=np.concatenate((G-np.eye(2),np.eye(2)-G,-G+M.r*S,-G-M.r*S))
            if vec is None:vec=np.linalg.eigh(pencils)[1][:,:,-1]
            q=np.einsum('ni,nij,nj->n',vec,pencils,vec)
            zz=[]
            for j,k,sign in pairs:
                a,b=loc[j],loc[k];d=Y[b]-Y[a];zz.append(2*M.r*sign*(d@n[a])/(d@d)-1)
            return np.r_[q,zz],vec
        base,vec=values(c);nc=len(c);jac=[]
        for i in range(nc):
            e=np.zeros(nc);e[i]=2e-6
            jac.append((values(c+e,vec)[0]-values(c-e,vec)[0])/(2*e[i]))
        nG=2*len(ii);base[nG:]+=margin
        return np.c_[np.array(jac).T,np.r_[-np.ones(nG),np.zeros(len(base)-nG)],np.r_[np.zeros(nG),-np.ones(len(base)-nG)]],-base

def propose(banks,t,c,scale,margin):
    blocks=[b.rows(t,c,margin) for b in banks];A=np.vstack([v[0] for v in blocks]);b=np.concatenate([v[1] for v in blocks])
    lim=scale*np.r_[.15,.11,.11,.11,np.full(len(c)-4,.055)]
    bounds=list(zip(-lim,lim))
    for i in range(4,len(c)):bounds[i]=(max(-lim[i],-.43-c[i]),min(lim[i],.45-c[i]))
    res=linprog(np.r_[np.zeros(len(c)),1.,13.],A_ub=A,b_ub=b,bounds=bounds+[(0,None),(0,None)],method='highs')
    return res.x[:-2] if res.success else None

def good(row,balls=False):
    return row['f']<1 and row['mirror']>=0. and row['support']>row['working_radius'] and (not balls or (row['ordinary']<1.000003 and row['opposite']>.999997))

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Tail(root,aux);hot=M.hits;start=M.start;c=M.saved.copy()
    W=Bank(M,18,31,.307,hot[:12]);H=Bank(M,31,47,.643,hot);B=Bank(M,51,77,.481,hot)
    info,ix,xx=B.evaluate(start,c,True);audit=dict(initial_D_upper=M.D,working_radius=M.r,previous_g=M.old_peak,start=info,start_marks=M.marks(start,c),steps=[],trials=[])
    name=out/'rotated-existing-world-and-positive-profile-after-the-unique-contracted-initial-metric.json'
    name.write_text(json.dumps(audit));print('RECOVERED ACTUAL CONTRACTED INITIAL WORLD AND TERMINAL PROFILE',info,flush=True)
    if not good(info,True):return
    at=start;budget=max(M.old_peak,info['g']);gap=.012
    for it in range(13):
        goal=min(M.stop,at+gap)
        if goal-at<2e-6:break
        choices=[c]
        for margin,scale in ((.0018,.9),(.0003,.47)):
            d=propose((W,H),goal,c,scale,margin)
            if d is not None:choices.extend(c+w*d for w in (1.,.6,.3,.13))
        ranked=[]
        for p in choices:
            vv=[bank.evaluate(at+(goal-at)*f,c+f*(p-c))[0] for bank in (W,H) for f in (.4,1.)]
            score=max(v['g']+12*max(0.,v['f']-.9994)+max(0.,-v['mirror']) for v in vv)
            ranked.append((score,p))
        accepted=None;accrows=[];more=[]
        for _,p in sorted(ranked,key=lambda z:z[0])[:3]:
            rows=[];prev=c;pt=at;pk=budget;advance=at
            for f in np.linspace(0.,1.,9):
                t=at+(goal-at)*f;x=c+f*(p-c);r,ix,F=B.evaluate(t,x,True)
                h=M.point_max(r['hit'],pt,t,prev,x);r['f']=max(r['f'],h[0]);r['hit']=h
                rows.append(r);more.append(h)
                if not good(r,True) or r['g']>budget+.0035:break
                advance=t;pk=max(pk,r['g']);prev=x;pt=t
            audit['trials'].append(dict(start=at,time=goal,p=p.tolist(),rows=rows))
            if advance>at and (accepted is None or (advance,-pk)>(accepted[0],-accepted[1])):accepted=advance,pk,c+(advance-at)/(goal-at)*(p-c);accrows=rows[:int(round(8*(advance-at)/(goal-at)))+1]
            if advance==goal:break
        hot=diverse(more+hot,26)
        if accepted:
            at,budget,c=accepted;audit['steps'].append(dict(t=at,q=M.sh.coord(at),p=c.tolist(),rows=accrows,prefix_g=budget,marks=M.marks(at,c)))
            np.savez_compressed(out/'actual-extended-rotation-profile-at-the-contracted-initial-metric.npz',state=c,t=at,q=M.sh.coord(at),D=M.D,initial=M.old[0])
            gap=min(.075,gap*(1.4 if at==goal else .63))
        else:gap*=.48
        name.write_text(json.dumps(audit));print('ACTUAL FIXED-INITIAL MACRO JOINT POSE AND HEIGHT STEP',it,at,M.sh.coord(at),budget,gap,audit['trials'][-1]['rows'][-1],flush=True)
        W=Bank(M,18,31,.307,hot[:14]);H=Bank(M,31,47,.643,hot)
        if it%2==0:B=Bank(M,51,77,.481,hot)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
