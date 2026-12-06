"""Flex a complete material overlay from an already realized fixed-metric cap.

The tangent step is projected into the actual edge-length Jacobian kernel.
Every step is corrected nonlinearly back to the source lengths. The acceptance
test measures the relative Gram tensor on every original subtriangle, including
thin triangles, and recomputes the four-point spatial configuration.
"""
from pathlib import Path
import argparse,itertools,json
import numpy as np
import scipy.linalg as la
from r940_restore_every_upper_material_rim_subedge_and_fit_one_rigid_placement_to_the_full_hard_receiver import restore,evaluated

def lengths(x): return np.linalg.norm(x,axis=-1)

def width(x):
    v=[np.cross(x[j]-x[i],x[k]-x[i]) for i,j,k in itertools.combinations(range(4),3)]
    for j,k,l in ((1,2,3),(2,1,3),(3,1,2)):
        v.append(np.cross(x[j]-x[0],x[l]-x[k]))
    n=np.array(v);mag=lengths(n);n=n[mag>1e-14]/mag[mag>1e-14,None]
    return float(np.min(np.ptp(x@n.T,axis=0)))

def prices(x):
    return np.array([6.655675-lengths(x[0]-x[2]),lengths(x[1]-x[3])-4.563,width(x)-.486])

class Cap:
    def __init__(self,stem):
        field=restore(stem);L=field['period']
        letters=evaluated(field,np.arange(4)*L/4)[0]
        src=np.load(str(stem)+'-source.npz');ref=src['upper_xyz']
        ord=np.loadtxt(str(stem)+'.initial-order',dtype=int,ndmin=2)
        poly=np.empty_like(ord[:,1:]);poly[ord[:,0]]=ord[:,1:]
        lines=Path(str(stem)+'.overlay').read_text().splitlines()
        nv,nf=map(int,lines[0].split()); vv=np.loadtxt(lines[1:1+nv])
        vv=vv[np.argsort(vv[:,0])];sp=poly[vv[:,4].astype(int)];sw=vv[:,5:8]
        faces=field['upper_faces'];tags=field['upper_material_face_final_face_gram_error'][:,0].astype(int)
        used=np.unique(faces);inv=np.full(len(vv),-1,int);inv[used]=np.arange(len(used))
        self.x0=field['world_overlay_xyz'][used];self.faces=inv[faces];self.raw=used
        self.letters=np.argmin(lengths(self.x0[:,None]-letters[None,:]),axis=0)
        if np.max(lengths(self.x0[self.letters]-letters))>1e-7:raise ValueError('material vertex recovery')
        refs=[]
        for ids,tag in zip(faces,tags):
            p=poly[tag]
            w=(sw[ids,:,None]*(sp[ids,:,None]==p[None,None,:])).sum(axis=1)
            if max(abs(w.sum(axis=1)-1))>2e-6:raise ValueError('missing material weights')
            refs.append((w/w.sum(axis=1)[:,None])@ref[p])
        r=np.asarray(refs);E=r[:,1:]-r[:,:1];S=E@E.transpose(0,2,1)
        eg,U=np.linalg.eigh(S)
        if eg.min()<=0:raise ValueError('degenerate material face')
        self.wh=(U/np.sqrt(eg[:,None,:]))@U.transpose(0,2,1)
        de={}
        for face,v in zip(self.faces,r):
            for i,j in ((0,1),(1,2),(2,0)):
                k=tuple(sorted((face[i],face[j])));d=float(lengths(v[i]-v[j]))
                if k in de and abs(de[k]-d)>2e-8:raise ValueError('inconsistent material edge')
                de[k]=d
        self.edges=np.array(tuple(de));self.ll=np.asarray(tuple(de.values()));self.tags=tags
        self.minimum_edge=float(self.ll.min());self.nv=len(self.x0)
        self.r0=self.report(self.x0)
    def report(self,x):
        f=self.faces;e=x[f[:,1:]]-x[f[:,:1]]
        w=self.wh@(e@e.transpose(0,2,1))@self.wh
        er=np.max(abs(np.linalg.eigvalsh(w)-1),axis=1)
        cr=np.cross(e[:,0],e[:,1]);n=cr/np.maximum(lengths(cr)[:,None],1e-30)
        sup=np.max(n@x.T,axis=1)-np.sum(n*x[f[:,0]],axis=1)
        edge=lengths(x[self.edges[:,1]]-x[self.edges[:,0]])/self.ll-1
        q=prices(x[self.letters])
        return dict(max_gram=float(er.max()),max_edge=float(max(abs(edge))),
            max_support=float(sup.max()),min_area=float(lengths(cr).min()/2),
            dz=float(6.655675-q[0]),dx=float(q[1]+4.563),width=float(q[2]+.486),
            gates=q.tolist(),max_gate=float(q.max()),l2gate=float(lengths(np.maximum(q,0))))
    def matrix(self,x):
        i,j=self.edges.T;d=x[j]-x[i];ell=lengths(d);n=d/ell[:,None]
        # Unweighted Jacobian avoids mesh-dependent loss of kernel accuracy.
        M=np.zeros((len(ell),self.nv,3));k=np.arange(len(ell));M[k,i]=-n;M[k,j]=n
        return M.reshape(len(ell),-1),ell-self.ll
    def control(self,x):
        q=x[self.letters];v=prices(q);D=np.zeros((3,4,3));h=1.e-6
        for i in range(4):
            for j in range(3):
                e=np.zeros_like(q);e[i,j]=h
                D[:,i,j]=(prices(q+e)-prices(q-e))/(2*h)
        mat=np.zeros((3,self.nv,3));mat[:,self.letters,:]=D
        return v,mat.reshape(3,-1)
    def step(self,x):
        M,err=self.matrix(x);U,sg,Vt=la.svd(M,full_matrices=True,lapack_driver='gesdd')
        rank=int(np.sum(sg>2.e-9*sg[0]));Z=Vt[rank:].T
        vals,B=self.control(x);active=vals>-.005
        E=B[active]@Z;b=np.maximum(vals[active]+.01,0)
        coef=la.solve(E@E.T+1e-6*np.eye(len(E)),-b,assume_a='pos')
        vel=(Z@(E.T@coef)).reshape(-1,3);speed=max(lengths(vel))
        if speed>0:vel/=speed
        return vel,dict(rank=rank,kernel=Z.shape[1],control_response=(B@vel.ravel()).tolist(),
            projected_control_singular=la.svdvals(E).tolist(),infinitesimal_edge=float(max(abs(M@vel.ravel()))))
    def correct(self,trial):
        y=trial.copy();last=np.inf
        for _ in range(12):
            M,err=self.matrix(y);old=max(abs(err/self.ll))
            if old<2e-11:break
            # Weights enforce a relative constraint on tiny subedges as well.
            ds=la.lstsq(M/self.ll[:,None],-err/self.ll,cond=2e-12,lapack_driver='gelsy')[0].reshape(-1,3)
            new=None
            for a in (1.,.5,.25,.125,.0625):
                z=y+a*ds;en=lengths(z[self.edges[:,1]]-z[self.edges[:,0]])/self.ll-1
                merit=lengths(en)
                if merit<lengths(err/self.ll):new=z;break
            if new is None:break
            y=new
        return y

def solve(stem,out,limit):
    cap=Cap(stem);x=cap.x0.copy();hist=[cap.r0];info=[];last=0.;data=dict(name=stem.name,
        vertices=cap.nv,faces=len(cap.faces),minimum_edge=cap.minimum_edge)
    if cap.r0['max_gram']>5e-7:raise ValueError(('reference map',cap.r0))
    for k in range(limit):
        vel,rec=cap.step(x);taken=False
        attempts=[]
        for h in (min(.32,max(.08,2*last)),.08,.025,.008,.0025,.0008,.00025):
            y=cap.correct(x+h*vel);p=cap.report(y)
            attempts.append([h,p['max_gram'],p['l2gate'],p['max_support']])
            if p['max_gram']<8e-7 and p['l2gate']<hist[-1]['l2gate']-max(1e-7,1e-5*h):
                x=y;hist.append(p);last=h;taken=True;break
        rec.update(accepted=taken,attempts=attempts);info.append(rec)
        print('MATERIAL_STEP',stem.name,k,taken,hist[-1]['max_gram'],hist[-1]['l2gate'],hist[-1]['max_support'],flush=True)
        if not taken or hist[-1]['max_gate']<0:break
    np.savez_compressed(out/(stem.name+'-material-continued.npz'),x=x,x0=cap.x0,ids=cap.raw,
        faces=cap.faces,tags=cap.tags,whitener=cap.wh,edges=cap.edges,lengths=cap.ll,marks=cap.letters)
    data.update(history=hist,steps=info)
    (out/(stem.name+'-all-nonlinear-corrections.json')).write_text(json.dumps(data,indent=2));return data

def main(args):
    args.out.mkdir(parents=True,exist_ok=True)
    patterns=['radius134-hull-n16-*-s4-h0-source.npz','bent-auxiliary-n16-case62-source.npz',
              'bent-auxiliary-n16-case35-source.npz','radius134-hull-n32-*-s8-h0-source.npz']
    rows=[]
    for pat in patterns:
        files=list(args.inputs.rglob(pat))
        if len(files)!=1:raise ValueError(('input files',pat,files))
        stem=files[0].with_name(files[0].name[:-len('-source.npz')])
        try:res=solve(stem,args.out,22 if 'n16' in stem.name else 9)
        except Exception as e:res=dict(name=stem.name,failure=repr(e))
        rows.append(res);(args.out/'all-material-flexed-caps.json').write_text(json.dumps(rows,indent=2))
        print('WHOLE_CAP_RESULT',stem.name,res.get('history',[None])[-1],res.get('failure',''),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--inputs',type=Path,required=True);p.add_argument('--out',type=Path,required=True);main(p.parse_args())
