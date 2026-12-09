"""Search the continuous material parameters around independent one- and two-foot contacts, and compare them with a directed initial chord after the same world change."""
from pathlib import Path
from fractions import Fraction
import json
import numpy as np
from flint import ctx
from geometry import Basis
from physical_ridge_work import Surface,Ridge,unique_periodic
from wide_physical_endpoints import time_pair
from canonical_joint_normal import material,report
from coordinate_accepted_torus import contact
from directed_nonuniform_world_motion import shift
from certify_full_marked_world_positions import Endpoint,apply,J


def focal(W,r):
    T=W[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    Q=np.linalg.inv(np.linalg.cholesky(T@T.transpose(0,2,1)))
    ii=np.einsum('pijd,pd->pij',W[:,[3,4,4,5]].reshape(-1,2,2,3),N)
    return np.max(abs(np.linalg.eigvalsh(Q@ii@Q.transpose(0,2,1))),axis=1)*r


def balls(W,r,n):
    a,b=np.split(W,2);T=a[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    d=b[:,0]-a[:,0];den=np.sum(d*d,axis=1)
    val=2*r*np.asarray(n)*np.sum(d*N,axis=1)/np.maximum(1e-22,den)
    return np.where(den>1e-9,val,-1.)


def dispersed(x,v,n,spacing):
    out=[]
    for i in np.argsort(-v):
        if not out or min(np.linalg.norm((x[out]-x[i]+.5)%1.-.5,axis=1))>spacing:out.append(int(i))
        if len(out)>=n:break
    return np.array(out)


class Exam:
    def __init__(self,p):
        self.w=Surface(p)
        g=np.load(p/'coupled-nonuniform-world-strains-on-both-registered-torus-endpoints.npz')
        self.tk=g['times'];self.c=g['control'][0]-g['control'][1]
        self.ridge=Ridge(g['normals'],g['levels'],g['widths'])
        p0=p/'two-new-initial-diameter-bounds-from-true-physical-anchor-matching-and-real-world-chords.json'
        d=json.loads(p0.read_text())
        while 'new_initial_diameters' not in d:d=next(v for v in d.values() if isinstance(v,dict) and 'new_initial_diameters' in v)
        row=[v for v in d['new_initial_diameters'] if v['family'].startswith('wider-convex')][0]
        self.r=float(np.nextafter(float(Fraction(row['exact_upper'])/10),np.inf));q=np.array(row['raw_material_pair']).reshape(2,2)
        source=np.load(p/row['family']);e=Endpoint(p,0);anchors=[e.anchor(z) for z in source['anchor_labels']]
        X=[apply(source['coefficients'][0],e.anchor(z),[J(x) for x in z],anchors,source['spatial_shape']) for z in q]
        Y=[shift(x,g['normals'],g['levels'],g['widths'],self.c[0]) for x in X];ch=sum((a-b)**2 for a,b in zip(*Y)).sqrt()
        self.low=float(np.nextafter(float(ch.lower())/10,-np.inf));self.true_chord=str(ch)
        old=np.load(p/'wide-two-ended-physical-and-registered-torus-after-held-contact-and-metric-exchange.npz')['actual']
        self.ts=np.unique(np.r_[0,1,(np.arange(89)+.2534)/89,self.tk,old[np.argsort(old[:,1])[-26:],0],old[np.argsort(old[:,2])[-19:],0]])
        z=material((85,101),.147)
        self.z=unique_periodic(np.vstack((z,old[:,4:6],old[:,6:8],old[:,8:10])))
        self.bank=(self.w.chart(self.z),[v.toarray() for v in Basis(self.z,*self.w.shape,2).b])
    def val(self,t,z,cached=False):
        j,h=time_pair(t,self.tk)
        return self.ridge.transformed(self.w.physical(t,z,self.bank if cached else None),(1-h)*self.c[j]+h*self.c[j+1])
    def improve(self,t,z,q,s,steps):
        directions=np.vstack((np.zeros(2),np.eye(2),-np.eye(2),[[1,1],[-1,1],[1,-1],[-1,-1]]))
        directions4=np.vstack((np.zeros(4),np.eye(4),-np.eye(4),
            np.c_[np.eye(2),np.eye(2)],-np.c_[np.eye(2),np.eye(2)],
            np.c_[np.eye(2),-np.eye(2)],-np.c_[np.eye(2),-np.eye(2)]))
        for h in steps:
            zt=((z[:,None]+h*directions[None])%1).reshape(-1,2)
            qt=((q[:,None]+h*directions4[None])%1).reshape(-1,4)
            flat=np.vstack((zt,qt[:,:2],qt[:,2:]));W=self.val(t,flat)
            cf=focal(W[:len(zt)],self.r).reshape(len(z),-1)
            cb=balls(W[len(zt):],self.r,np.repeat(s,len(directions4))).reshape(len(q),-1)
            iz=np.argmax(cf,axis=1);iq=np.argmax(cb,axis=1)
            z=zt.reshape(len(z),-1,2)[np.arange(len(z)),iz]
            q=qt.reshape(len(q),-1,4)[np.arange(len(q)),iq]
        i=np.unravel_index(np.argmax(cf),cf.shape)[0];j=np.unravel_index(np.argmax(cb),cb.shape)[0]
        return [t,float(cf.max()),*z[i],float(cb.max()),*q[j],int(s[j])]
    def pack(self,t):
        W=self.val(t,self.z,True);f,p,v=contact(W,self.r)
        ids=dispersed(self.z,f,12,.013)
        fs=np.hstack((self.z[p[:,0]],self.z[p[:,1]]))
        ii=dispersed(fs,v,12,.010)
        return self.improve(t,self.z[ids],fs[ii],p[ii,2],[.002,.001,.00045,.0002,.00009])
    def run(self,out):
        bank=np.array([self.pack(t) for t in self.ts])
        rows=list(bank)
        for col in [1,4]:
            ids=[]
            for j in np.argsort(-bank[:,col]):
                if all(abs(bank[i,0]-bank[j,0])>.012 for i in ids):ids.append(int(j))
                if len(ids)==5:break
            for idx in ids:
                r=bank[idx]
                for ht in (.003,.001,.0003,.00008):
                    q=[]
                    for t in np.unique(np.clip(r[0]+np.array([-ht,0,ht]),0,1)):
                        q.append(self.improve(t,r[None,2:4],r[None,5:9],r[None,9],[.00012,.00005,.00002]))
                    rr=np.asarray(q);r=rr[np.argmax(rr[:,col])];rows.extend(q)
        rows=np.asarray(rows);fi=rows[np.argmax(rows[:,1])];bi=rows[np.argmax(rows[:,4])]
        np.savez_compressed(out/'between-grid-focal-and-ordered-ball-foot-search-on-the-five-step-physical-world.npz',rows=rows,initial_times=self.ts,grid=self.z)
        res=dict(initial_true_chord=self.true_chord,upper_radius=self.r,lower_radius_from_directed_chord=self.low,
            initial_times=len(self.ts),source_material_points=len(self.z),all_time_candidates=len(rows),
            refined_focal=fi.tolist(),refined_ball=bi.tolist(),
            new_max_focal_at_necessary_radius=fi[1]*self.low/self.r,new_max_ball_at_necessary_radius=bi[4]*self.low/self.r)
        report(out,'five-step-competing-positive-and-negative-contacts-and-their-initial-diameter-window.json',res)
        print('independent refined true physical contacts of the five-step torus',res,flush=True)


def main():
    ctx.prec=192;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);Exam(p).run(out)


if __name__=='__main__':main()
