"""Reuse both stored Bunch--Kaufman halves for arbitrary physical P6 loads."""
import argparse, ctypes, json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.linalg import solve
from scipy.linalg import cython_lapack
from material_terminal_envelope_inertia import Arrow
from material_two_turn_meridian_center import N, NODE_SHA, inputs
from material_terminal_phase_row import digest

from material_terminal_wave_energy import meridian_forms
from r508_material_scalar import Ball

class Loads:
    """Raw cosine weak moments with independent normal/transpose port rows."""
    def __init__(self,root,nodes):
        self.k=3
        self.kind=['normal','normal','transpose']
        self.names=['unit south cut mean','unit north cut mean','unit scaled amplitude observation']
        self.data=None
        self.cut=np.zeros((2,N,3));self.cut[0,0,0]=1.;self.cut[1,0,1]=1.
        self.ports=np.zeros((2,3));self.ports[0,2]=1.
        self.scale=np.ones(3)
        if root:
            manifest_path=root/'manifest.json'
            if not manifest_path.exists():manifest_path=root/'summary.json'
            manifest=json.loads(manifest_path.read_text())
            def array(file):
                path=root/file
                if digest(path)!=manifest['files'][file]:raise ValueError(('changed physical RHS',file))
                return np.load(path,mmap_mode='r',allow_pickle=False)
            data=array('body.npy');cut=array('cut.npy');ports=array('ports.npy');clock=array('nodes.npy')
            n=ports.shape[-1]
            if data.shape!=(4119,7,N,n) or cut.shape!=(2,N,n) or ports.shape!=(2,n) or not np.array_equal(nodes,clock):raise ValueError('different signed loads or mesh')
            self.data=data;self.k+=n
            self.kind+=manifest.get('orientation',manifest.get('direction',['normal']*n))
            self.names+=manifest.get('names',[f'physical load {i}' for i in range(n)])
            denom=float(manifest.get('scale',1.))
            frac,exp=np.frexp(denom)
            if frac!=.5:raise ValueError('a binary power is required for the RHS divisor')
            scale=np.array(manifest.get('powerOfTwo',[1-int(exp)]*n))
            if scale.shape!=(n,) or not np.array_equal(np.rint(scale),scale) or np.max(abs(scale))>400:raise ValueError('invalid binary exponent')
            q=np.ldexp(np.ones(n),scale.astype(int))
            self.scale=np.r_[self.scale,q]
            self.cut=np.concatenate((self.cut,cut*q),axis=2)
            self.ports=np.column_stack((self.ports,ports*q))
        if len(self.kind)!=self.k or len(self.names)!=self.k or set(self.kind)-{'normal','transpose'}:raise ValueError('invalid border orientation')
        self.normal=np.array([s=='normal' for s in self.kind])
        self.cols=self.k
        self.body=self
    def __getitem__(self,key):
        i,j=key if isinstance(key,tuple) else (key,slice(None))
        z=np.zeros((7,N,self.k))
        if self.data is not None:z[:,:,3:]=self.data[i]*self.scale[3:]
        if not np.isfinite(z).all():raise ValueError('nonfinite source')
        return z[j]

def sytrs():
    """Use SciPy's LP64 Cython capsule; retain the original signed IPIV."""
    C=ctypes
    cap=cython_lapack.__pyx_capi__['dsytrs'];api=C.pythonapi
    api.PyCapsule_GetName.argtypes=[C.py_object];api.PyCapsule_GetName.restype=C.c_char_p
    api.PyCapsule_GetPointer.argtypes=[C.py_object,C.c_char_p];api.PyCapsule_GetPointer.restype=C.c_void_p
    addr=api.PyCapsule_GetPointer(cap,api.PyCapsule_GetName(cap))
    call=C.CFUNCTYPE(None,*([C.c_void_p]*9))(addr)
    def apply(L,piv,B):
        n=L.shape[0]
        if L.shape!=(n,n) or piv.shape!=(n,):raise ValueError('invalid pivot dimensions')
        A=np.require(L,dtype='<f8',requirements=['F','A'])
        ip=np.require(piv,dtype='<i4',requirements=['C','A'])
        res=np.array(B,dtype='<f8',order='F',copy=True)
        k=res.shape[1];uplo=C.c_char(b'L');nn=C.c_int(n);nk=C.c_int(k);info=C.c_int(-7)
        call(C.byref(uplo),C.byref(nn),C.byref(nk),A.ctypes.data,C.byref(nn),ip.ctypes.data,res.ctypes.data,C.byref(nn),C.byref(info))
        if info.value or not np.all(np.isfinite(res)):raise ArithmeticError(('DSYTRS',info.value))
        return res
    from scipy.linalg.lapack import dsysv
    a=np.array([[0.,1.,2.],[1.,0.,-.5],[2.,-.5,4.]])
    h=np.array([[1.,2.],[-.5,3.],[2.,1.]])
    f,p,ref,info=dsysv(a,h,lower=1,lwork=192)
    if info or np.max(abs(apply(f,p,h)-ref))>1e-12:raise ArithmeticError('incompatible DSYTRS interface')
    return apply

class Half:
    def __init__(self,root,side,mesh,bank):
        self.side=side;self.south=side=='south';self.root=root
        self.m=json.loads((root/'manifest.json').read_text())
        self.meet=self.m['meet']
        if (self.m['side'],self.m['mesh'],self.m['n'])!=(side,NODE_SHA,N) or mesh[self.meet]!=bank.head['grid'][bank.head['anchor']]:raise ValueError('different signed pivot chain')
        self.order=list(range(self.meet) if self.south else range(len(mesh)-2,self.meet-1,-1))
        self.tri=np.tril_indices(N);self.baseA=np.zeros((N,N),order='F')
        self.active=-1;self.apply=sytrs()
        seen=0
        for chunk in self.m['chunks']:
            count=chunk['count']
            if self.order[seen]!=chunk['first'] or self.order[seen+count-1]!=chunk['last'] or count!=min(256,len(self.order)-seen):raise ValueError('uncovered pivot chain')
            for filename,sha in chunk['sha256'].items():
                path=root/filename
                if digest(path)!=sha:raise ValueError('different original node factor')
            seen+=count
        if seen!=len(self.order):raise ValueError('incomplete original node factors')
    def solve(self,step,B):
        first=(step//256)*256
        if self.active!=first:
            self.lower=np.load(self.root/f'lower-{first:04}.npy',mmap_mode='r');self.piv=np.load(self.root/f'ipiv-{first:04}.npy',mmap_mode='r')
            self.active=first
        self.baseA[self.tri]=self.lower[step-first]
        return self.apply(self.baseA,self.piv[step-first],B)

def prepare(a):
    nodes,B=inputs(a.input);L=Loads(a.loads,nodes)
    form=Arrow(N-1,6,0,lambda *_:np.zeros(4),complete=(nodes,np.zeros((4119,3)),None))
    # Arrow divides by this single scalar. Per-source binary scalings are
    # already present in the supplied data and are undone on final output.
    form.physical_source=SimpleNamespace(body=L,cols=L.k,scale=1.)
    H=Half(a.bk,a.side,nodes,B)
    return nodes,B,L,form,H

def forward(a):
    nodes,B,L,form,H=prepare(a)
    a.out.mkdir(parents=True,exist_ok=True)
    face=np.zeros((N,L.k+4));face[0,2]=1 if H.south else -1
    face[:,4:]=L.cut[int(not H.south)]
    small=np.zeros((4,L.k))
    back=np.lib.format.open_memmap(a.out/'low-rank-back.npy','w+','<f8',(len(H.order),N,L.k+4))
    for step,i in enumerate(H.order):
        _,lr,_,fl,fr,inner=form.element(B,nodes[i],nodes[i+1])
        if not H.south:lr=lr.T;fl,fr=fr,fl
        face[:,:2]+=fl[:,:2];face[:,4:]+=fl[:,2:]
        small[:2]+=inner[:2,2:]
        z=H.solve(step,face);back[step]=z
        small-=face[:,:4].T@z[:,4:]
        face=-lr.T@z;face[:,:2]+=fr[:,:2];face[:,4:]+=fr[:,2:]
        if step%400==0:print('forward',a.side,i,flush=True)
    back.flush();del back
    np.savez(a.out/'face.npz',side=a.side,meet=H.meet,face=face,cross=small,names=L.names,kind=L.kind,scale=L.scale,ports=L.ports,mesh=NODE_SHA)
    print('reused',len(H.order),'original node factors',a.side,'loads',L.names,flush=True)

def join(a):
    s,n=np.load(a.south),np.load(a.north)
    if str(s['side'])!='south' or str(n['side'])!='north' or any(not np.array_equal(s[k],n[k]) for k in ('meet','names','kind','scale','ports','mesh')):raise ValueError('unmatched new load halves')
    old=json.loads(a.meeting.with_name('summary.json').read_text())
    if old['mesh']!=NODE_SHA or old['files']['meet.npz']!=digest(a.meeting):raise ValueError('wrong original meeting matrix')
    A=np.load(a.meeting)['matrix'];face=s['face']+n['face'];cross=s['cross']+n['cross']
    j=np.arange(N);face[:,3]+=(1-.43**2)*j*.43**np.maximum(0,j-1)
    if max(np.max(abs(face[:,:2]-A[:N,N:])),np.max(abs(face[:,2:4]-A[N:,:N].T)))>3e-7*(1+np.max(abs(A))):raise ArithmeticError('inconsistent two-sided meeting ports')
    rhs=np.row_stack((face[:,4:],s['ports'].copy()));normal=s['kind']=='normal';x=np.empty_like(rhs)
    for mask,op,rows in ((normal,A,cross[2:]),(~normal,A.T,cross[:2])):
        if np.any(mask):
            rhs[N:,mask]+=rows[:,mask];x[:,mask]=solve(op,rhs[:,mask])
    a.out.mkdir(parents=True,exist_ok=True)
    np.savez(a.out/'solution.npz',meet=s['meet'],x=x,names=s['names'],kind=s['kind'],scale=s['scale'],mesh=NODE_SHA)
    print('meeting',s['names'],x[N:]/s['scale'],flush=True)

def bubble_reduction(B,e,l,r,body,params):
    """Keep the element maps until the two physical traces are known."""
    from scipy.linalg import cho_factor,cho_solve
    bank=B;n=N;p=7;h=r-l
    bank.prepare(l,r,e.p,e.nodes)
    blocks=[[0. for _ in range(p)] for _ in range(p)]
    rhs=np.array(body,copy=True)
    for t,w,d,v in zip(e.nodes,e.weights,e.der,e.val):
        D,S,X,fl,val=e.forms(bank,l+h*t)
        for a in range(p):
            rhs[a]-=w*(d[a]*fl+h*v[a]*val)@params
            for b in range(a,p):
                blocks[a][b]-=w*(d[a]*d[b]*D/h+d[a]*v[b]*S+v[a]*d[b]*S.T+h*v[a]*v[b]*X)
    steps={}
    for k in range(p-1,1,-1):
        pivot=cho_factor(blocks[k][k],lower=True,check_finite=False)
        t=cho_solve(pivot,np.column_stack([blocks[j][k].T for j in range(k)]+[rhs[k]]),
                    check_finite=False)
        steps[k]=t
        for a in range(k):
            rhs[a]-=blocks[a][k]@t[:,k*n:]
            for b in range(a,k):
                blocks[a][b]-=blocks[a][k]@t[:,b*n:(b+1)*n]
    return blocks[0][1],steps

def backward(a):
    from material_terminal_reference_action import action
    nodes,B,L,e,H=prepare(a)
    center=np.load(a.solution);rec=np.load(a.forward/'face.npz')
    if any(not np.array_equal(center[k],rec[k]) for k in ('names','kind','scale','mesh','meet')) or list(center['kind'])!=L.kind:raise ValueError('wrong meeting solution')
    back=np.load(a.forward/'low-rank-back.npy',mmap_mode='r')
    if back.shape!=(len(H.order),N,4+L.k):raise ValueError('incomplete forward sweep')
    first,end=min(H.order),max(H.order)+1;count=end-first
    a.out.mkdir(exist_ok=True,parents=True)
    edge=np.lib.format.open_memmap(a.out/'values.npy','w+','<f8',(count+1,N,L.k))
    interior=np.lib.format.open_memmap(a.out/'interiors.npy','w+','<f8',(count,5,N,L.k))
    x=center['x'];params=x[N:]*L.normal;beta=x[N:]*(~L.normal)
    p=params/L.scale;b=beta/L.scale
    xnext=x[:N].copy();edge[H.meet-first]=xnext/L.scale
    ends=np.zeros((count+1,N,L.k));absolute=np.zeros_like(ends)
    energy=np.empty((count,3,L.k));bubble=np.empty((count,L.k));port=np.zeros((count,2,L.k))
    j=np.arange(N);amp=(1-.43**2)*j*.43**np.maximum(0,j-1)
    for step in range(count-1,-1,-1):
        i=H.order[step];k=i-first;l,r=nodes[i:i+2];body=L[i]/L.scale
        lr,maps=bubble_reduction(B,e,l,r,body,p)
        y=back[step]
        xold=y[:,4:]-y[:,:2]@params-y[:,2:4]@beta-H.solve(step,(lr if H.south else lr.T)@xnext)
        edge[k if H.south else k+1]=xold/L.scale
        z=list(edge[k:k+2])
        for a0 in range(2,7):
            y=maps[a0];z.append(y[:,a0*N:]-y[:,:a0*N]@np.concatenate(z,axis=0))
        interior[k]=np.stack(z[2:])
        er,bubble[k]=action(B,e,l,r,z,p,body)
        ends[k:k+2]+=er;absolute[k:k+2]+=abs(er)
        energy[k]=meridian_forms(z,Ball(r)-l)
        # Uncondensed physical scalar rows on the transpose columns.
        # Their integrands can have a nonzero sign even at zero scalar RHS.
        test=np.asarray(z,dtype=np.longdouble)[:,:,~L.normal]
        row=np.zeros((2,test.shape[2]),dtype=np.longdouble)
        for t,w,d,v in zip(e.nodes,e.weights,e.der,e.val):
            _,_,_,fl,val=e.forms(B,l+(r-l)*t)
            dt=np.einsum('s,sjk->jk',d.astype(np.longdouble),test)
            vv=np.einsum('s,sjk->jk',v.astype(np.longdouble),test)
            row+=np.longdouble(w)*(fl.astype(np.longdouble).T@dt+(np.longdouble(r)-l)*(val.astype(np.longdouble).T@vv))
        port[k][:,~L.normal]=row
        xnext=xold
        if step%400==0:print('backward',a.side,i,flush=True)
    site=0 if H.south else -1;side=0 if H.south else 1
    cap=( (.225620999,.143429934)[side]*3*j*e.weight)[:,None]*edge[site]
    ends[site]+=cap-L.cut[side]/L.scale
    absolute[site]+=abs(cap)+abs(L.cut[side]/L.scale)
    ends[site,0]+=(1 if H.south else -1)*b[0];absolute[site,0]+=abs(b[0])
    if H.south:
        adj=amp[:,None]*b[1];ends[-1]+=adj;absolute[-1]+=abs(adj)
    edge.flush();interior.flush()
    if not all(np.isfinite(v).all() for v in (edge,interior,ends,energy,port,bubble)):raise ArithmeticError('nonfinite P6 response')
    np.savez(a.out/'weak-actions.npz',endpoints=ends,endpointSum=absolute,energy=energy,bubble=bubble,physicalBorder=port,ports=L.ports/L.scale)
    np.save(a.out/'parameters.npy',x[N:]/L.scale,allow_pickle=False)
    np.save(a.out/'nodes.npy',nodes[first:end+1],allow_pickle=False)
    info=dict(first=first,end=end,side=a.side,names=L.names,kind=L.kind,originalMesh=NODE_SHA,files={k:digest(a.out/k) for k in ('values.npy','interiors.npy','weak-actions.npz','parameters.npy','nodes.npy')},
              localEnergySquaredUpper=['radial','angular','value'],sumEnergySquared=(energy.sum(axis=0)*(1+1e-10)+1e-140).tolist(),
              scope='dyadic reference candidate; numerical residual before application of true coefficients, boundaries and radial complement')
    (a.out/'part.json').write_text(json.dumps(info)+'\n')
    print('BK_RECOVERED',json.dumps(info),flush=True)

def merge(a):
    entries=[]
    for f in (a.south,a.north):
        info=json.loads((f/'part.json').read_text())
        for k in ('values.npy','parameters.npy','nodes.npy','weak-actions.npz'):
            if digest(f/k)!=info['files'][k]:raise ValueError(('changed recovered trace',k))
        entries.append((info,np.load(f/'values.npy'),np.load(f/'parameters.npy'),np.load(f/'nodes.npy'),np.load(f/'weak-actions.npz')))
    (S,s,ps,ns,ws),(T,t,pt,nt,wt)=entries
    if S['first']!=0 or S['end']!=T['first'] or T['end']!=4119 or S['names']!=T['names'] or S['kind']!=T['kind'] or ns[-1]!=nt[0] or not np.array_equal(s[-1],t[0]) or not np.array_equal(ps,pt):raise ValueError('two trace solutions differ')
    values=np.concatenate((s[:-1],t));nodes=np.r_[ns[:-1],nt];norm=np.array(S['kind'])=='normal'
    if not np.array_equal(ws['ports'],wt['ports']):raise ValueError('different source ports')
    residual=-ws['ports'].copy()
    j=np.arange(N);g=(1-.43**2)*j*.43**np.maximum(0,j-1)
    residual[0,norm]+=values[0,0,norm]-values[-1,0,norm]
    residual[1,norm]+=g@values[S['end']][:,norm]
    for w in (ws,wt):residual+=w['physicalBorder'].sum(axis=0)
    a.out.mkdir(exist_ok=True,parents=True)
    for name,arr in (('values.npy',values),('nodes.npy',nodes),('parameters.npy',ps),('border-residual.npy',residual)):
        np.save(a.out/name,arr,allow_pickle=False)
    if digest(a.out/'nodes.npy')!=NODE_SHA:raise ValueError('changed full material clock')
    info=dict(mesh=NODE_SHA,names=S['names'],kind=S['kind'],meet=S['end'],parameters=ps.tolist(),borderResidual=residual.tolist(),
              fieldH1SquaredUpper=(np.array(S['sumEnergySquared'])+np.array(T['sumEnergySquared'])).sum(axis=0).tolist(),
              parts=[S,T],files={k:digest(a.out/k) for k in ('values.npy','nodes.npy','parameters.npy','border-residual.npy')})
    (a.out/'summary.json').write_text(json.dumps(info)+'\n')
    print('BK_REFERENCE_RESPONSES',json.dumps({k:info[k] for k in ('names','parameters','borderResidual','fieldH1SquaredUpper')}),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();commands=p.add_subparsers(dest='command',required=True)
    for mode in ('forward','backward'):
        v=commands.add_parser(mode)
        for item in ('input','bk','loads','out')+(('solution','forward') if mode=='backward' else ()):
            v.add_argument('--'+item,type=Path,required=item!='loads')
        v.add_argument('--side',choices=['south','north'],required=True)
    for mode in ('join','merge'):
        v=commands.add_parser(mode)
        for item in ('south','north','out')+(('meeting',) if mode=='join' else ()):
            v.add_argument('--'+item,type=Path,required=True)
    args=p.parse_args()
    dict(forward=forward,backward=backward,join=join,merge=merge)[args.command](args)
