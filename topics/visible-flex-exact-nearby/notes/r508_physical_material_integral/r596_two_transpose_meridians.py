"""Select two transpose solutions for the specified physical P6 source tests.

The samples are a numerical design. All files left by this module are signed
candidates for an independent weak residual test.
"""
from pathlib import Path
import hashlib, importlib.util, json, sys
import numpy as np
from scipy.linalg import lu_factor, lu_solve
from material_terminal_moments import Bank
from material_terminal_signed_subspace import TestColumns

notes=Path(__file__).resolve().parents[1]
root=Path(sys.argv[1]).resolve()
area=root/'head'
head=json.loads((area/'directional-head.json').read_text())
grid=np.array(head['grid']);n=len(grid);e=47
if head['state']!='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203' or n!=19602:raise ValueError('reference')
chosen=[1,3]
src=Path(__file__).resolve().parents[1]/'2026-12-07-e68bc6c3-R580-material47-block-design.py'
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
q,weights=np.polynomial.legendre.leggauss(7)
def tests():
    p=next((root/'signed').rglob('nodes.npy'));nodes=np.load(p)
    dirs=[z.parent for z in root.rglob('interiors.npy')]
    raw=TestColumns(np.column_stack((nodes[:-1],nodes[1:])),p.parent,dirs,np.zeros((len(nodes)-1,3)),1.)
    B=Bank(list((root/'bank').rglob('rows.bin')),area/'ritz-clock.json',area/'directional-head.json')
    j=np.arange(47,355);i=np.arange(47);ij=i[:,None]+j[None,:];ji=j[None,:]-i[:,None]
    ends=np.unique(np.r_[grid,nodes,B.starts,B.rows[-1][0][1]])
    out=np.zeros((n,e,2));last=-1
    for k,(lo,hi) in enumerate(zip(ends[:-1],ends[1:])):
        ex=np.searchsorted(grid,lo,'right')-1
        wx=np.searchsorted(nodes,lo,'right')-1
        bx=np.searchsorted(B.starts,lo,'right')-1
        a,b=B.rows[bx][0][:2]
        if hi>min(b,grid[ex+1],nodes[wx+1]):raise ValueError('joint clock')
        if wx!=last:
            ix=np.searchsorted(raw.end,wx,'right');start=0 if ix==0 else raw.end[ix-1]
            cf=np.concatenate((raw.val[wx:wx+2],raw.groups[ix][wx-start]))[:,47:,:][:,:,chosen]
            last=wx
        h=(hi-lo)/2;t=lo+(1+q)*h;s=(2*t-a-b)/(b-a)
        l,r=nodes[wx:wx+2];u=(2*t-l-r)/(r-l)
        p=np.polynomial.legendre.legvander(u,6)
        L=np.column_stack(((1-u)/2,(1+u)/2,*[(p[:,z]-p[:,z-2])/(2*z-1) for z in range(2,7)]))
        J=(2/(r-l))*np.column_stack((np.full_like(u,-.5),np.full_like(u,.5),*[p[:,z-1] for z in range(2,7)]))
        v=np.einsum('pt,tjd->pjd',L,cf);dt=np.einsum('pt,tjd->pjd',J,cf);th=-v*(3*j[None,:,None])
        c=B.data(bx);cs=np.einsum('pt,taf->paf',np.column_stack((1+0*s,s,s*s,s**3)),c[:,:4])
        fr=(cs[:,0,ij]+cs[:,0,ji])@dt+(cs[:,1,ij]+cs[:,1,ji])@th
        fv=(cs[:,3,ij]+cs[:,3,ji])@v-((cs[:,1,ij]-cs[:,1,ji])@dt-(cs[:,2,ij]-cs[:,2,ji])@th)*(3*i[None,:,None])
        fr*=.5;fv*=.5
        length=grid[ex+1]-grid[ex];xx=(t-grid[ex])/length
        zflux=np.einsum('p,pid->id',weights,fr)*h/length
        out[ex]+=zflux-np.einsum('p,pid->id',weights*(1-xx),fv)*h
        out[ex+1]-=zflux+np.einsum('p,pid->id',weights*xx,fv)*h
    if not np.isfinite(out).all():raise ValueError('uncertified design')
    # The physical high-test traces have H^(1/2) norm <2.2e-36.
    return out

f=tests()
# Nominal R497 parameter reactions of Qq_1,Qq_3, retaining both borders.
targets=np.array([[5.487023028233088e-15,2.8824305320724457e-12],
                  [8.490362883701761e-15,-3.9674389431099487e-13]])
text=src.read_text()
if hashlib.sha1(b'blob '+str(len(text.encode())).encode()+b'\0'+text.encode()).hexdigest()!='f507a536a3c68a4dd0721f2ba91134c22a54d39c':raise ValueError('assembly')
text=text[:text.index('for first,last in (')]+text[text.index("ports=inputs.read("):text.index('def sweep(')]
oldargv=sys.argv[:];sys.argv=[str(src),str(area),'transpose']
ctx=dict(__file__=str(src),__name__='assembly')
exec(compile(text,str(src),'exec'),ctx);sys.argv=oldargv
elements=ctx['elements'];caps=ctx['port_block'];scale=ctx['port_eta']
gg=np.zeros(e);k=np.arange(1,e)
gg[1:]=(1-.43**2)*k*.43**(k-1)
rhs=np.zeros((n,e,4));rhs[:,:,:2]=f
rhs[0,0,2]=1.;rhs[-1,0,2]=-1.;rhs[head['anchor'],:,3]=gg
def sweep(a,b,carry,back):
    D,R=carry;ll,rl,rr,pl,pr=elements(a,b);saved=[]
    for k,i in enumerate(range(a,b)):
        mat=D+ll[k].T;br=R+rhs[i]
        y=lu_solve(lu_factor(mat,check_finite=False),np.column_stack((br,rl[k].T)),check_finite=False)
        c,s=y[:,:4],y[:,4:]
        if back:saved.append((c,s))
        D=rr[k].T-rl[k]@s;R=-rl[k]@c
    return (D,R),saved,pl,pr
block=32;starts=[];carry=(caps[0].T,np.zeros((e,4)))
for a in range(0,n-1,block):
    b=min(a+block,n-1);starts.append((a,b,carry))
    carry,_,_,_=sweep(a,b,carry,False)
D,R=carry
Y=np.empty((n,e,4))
Y[-1]=np.linalg.solve(D+caps[1].T,R+rhs[-1])
BY=np.zeros((2,4))
for a,b,carry in reversed(starts):
    _,tape,pl,pr=sweep(a,b,carry,True)
    for k in range(b-1,a-1,-1):
        c,s=tape[k-a];Y[k]=c-s@Y[k+1]
    BY+=np.einsum('kib,kic->bc',pl,Y[a:b])+np.einsum('kib,kic->bc',pr,Y[a+1:b+1])
BY[0]+=scale[0]@Y[0]+scale[1]@Y[-1]
borders=np.linalg.solve(BY[:,2:],BY[:,:2]-targets)
w=Y[:,:,:2]-Y[:,:,2:]@borders
dy=np.diff(w,axis=0);h=np.diff(grid)[:,None,None]
vm=.5*(w[1:]+w[:-1]);nu=np.r_[1.,np.full(46,.5)][None,:,None]
ener=np.sum(nu*(dy*dy/h+h*(1+9*np.arange(e)[None,:,None]**2)*(vm*vm+dy*dy/12)),axis=(0,1))
result=dict(cells=n-1,testIndices=chosen,H1design=np.sqrt(ener).tolist(),gauge=borders.tolist(),
            endpoint=borders.shape,sourceMax=np.max(abs(f),axis=(0,1)).tolist())
np.save(root/'left-physical-meridians.npy',w);np.save(root/'left-physical-borders.npy',borders)
print('R596_TWO_LEFT_DESIGNS',json.dumps(result,separators=(',',':')),flush=True)
