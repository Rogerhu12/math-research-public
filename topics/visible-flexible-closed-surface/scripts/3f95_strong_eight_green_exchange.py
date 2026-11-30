"""Two-sided spectral row and Green-column exchange on one fixed eight-packet physical space."""
import argparse,inspect,importlib.util
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,vstack
from scipy.optimize import linprog
HERE=Path(__file__).resolve().parent
def load(n):
    p=importlib.util.spec_from_file_location(n,HERE/(n+'.py'));m=importlib.util.module_from_spec(p);p.loader.exec_module(m);return m
E=load('3f95_strong_eight_elastic_green');O=E.K

def proposals(root,b,gs,c,project,seed_n=12,rounds=12):
    info=[O.covariant_info(g,c) for g in gs];reg=E.Elastic(b,project)
    G=[];r=[];keys=set();dirs=[];dirkeys=set();curv=[];rK=[]
    def append(gi,loc,sg,frame,add_dir):
        g,V,U,h,ee,ff,gg=info[gi];t,i,j=loc;v,w=frame
        val=sg*(v*v*h[t,i,j,0]+np.sqrt(2)*v*w*h[t,i,j,1]+w*w*h[t,i,j,2])
        tag=(gi,t,i,j,sg,round(float(v),5),round(float(w),5))
        # Keep all observed signed linear supports. Add a new full-space Green
        # column once per finer physical neighborhood and approximate direction.
        ct=(int(g.x[i]/.011),int(g.y[j]/.00115),int(g.t[t]/.16),sg,round(float(v)*4),round(float(w)*4))
        add_dir=add_dir and ct not in dirkeys and len(dirs)<110
        if tag in keys and not add_dir:return
        a=v/np.sqrt(ee[i,j])-w*ff[i,j]/ee[i,j]/np.sqrt(gg[i,j]-ff[i,j]**2/ee[i,j]);bb=w/np.sqrt(gg[i,j]-ff[i,j]**2/ee[i,j])
        vec=2*sg*(a*V[loc]+bb*U[loc]);row=O.terms(g,loc,[(1,0,a*vec),(0,1,bb*vec)])
        if tag not in keys:G.append(csr_matrix(row.reshape(1,-1)));r.append(val*1e6);keys.add(tag)
        if add_dir:
            dirkeys.add(ct);d=reg.make(row,-1e-6)
            if d is not None:dirs.append(d.ravel())
    for gi,z in enumerate(info):
        for _,l,sg in O.points(z,seed_n):
            v,w=O.ray(z,l,sg)[-2:];append(gi,l,sg,(v,w),gi==0)
        k=root.CurvatureRows(gs[gi],c,9.06,9.25)
        seen=set()
        for j in np.argsort(-k.value):
            loc=np.unravel_index(k.indices[j],z[3].shape[:3]);t,i,l=loc
            key=(int(gs[gi].x[i]/.02),int(gs[gi].y[l]/.0014),int(gs[gi].t[t]/.17))
            if key in seen:continue
            seen.add(key)
            row=O.terms(gs[gi],loc,[(1,0,k.ax[j]),(0,1,k.ay[j]),(2,0,k.hxx[j]),(1,1,np.sqrt(2)*k.hxy[j]),(0,2,k.hyy[j])])
            curv.append(csr_matrix(row.reshape(1,-1)));rK.append(k.value[j])
            if len(seen)>=20:break
    if not dirs:return [],[]
    CK=vstack(curv) if curv else None;ans=[];reports=[]
    for it in range(rounds):
        TD=np.array(dirs);A=(vstack(G)@TD.T)*1e6
        BK=CK@TD.T if CK is not None else np.empty((0,len(TD)))
        nd=len(TD);AH=np.c_[A,-A,-np.ones(len(G))];AK=np.c_[BK,-BK,np.zeros(len(rK))]
        AA=np.r_[AH,AK,np.r_[np.ones(2*nd),0.][None]]
        out=linprog(np.r_[np.zeros(2*nd),1.],A_ub=AA,b_ub=np.r_[-np.asarray(r),9.355-np.asarray(rK),21.],
                    bounds=[(0,3.5)]*(2*nd)+[(0,None)],method='highs')
        if not out.success:break
        dx=((out.x[:nd]-out.x[nd:2*nd])@TD).reshape(c.shape)
        trial=[];maxi=0.
        for gi,g in enumerate(gs):
            st=O.covariant_info(g,c+dx);sites=O.points(st,13)
            mx=max(v for v,_,s in sites);maxi=max(mx,maxi)
            trial.extend((val,gi,loc,s,O.ray(st,loc,s)[-2:]) for val,loc,s in sites if val>=.88*mx)
        ans.append(dx);nr,nb=len(G),len(dirs)
        for j,(v,gi,l,sg,frame) in enumerate(sorted(trial,reverse=True,key=lambda h:h[0])):
            append(gi,l,sg,frame,j<10)
        reports.append([it+1,len(G),len(dirs),float(out.fun),float(maxi*1e6)])
        if (nr,nb)==(len(G),len(dirs)) or maxi*1e6<out.fun*1.003:break
    return ans,reports
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path);p.add_argument('--background',nargs='*',type=Path,default=[])
    p.add_argument('--x',type=int,default=14);p.add_argument('--y',type=int,default=18);p.add_argument('--modes',type=int,default=5)
    p.add_argument('--steps',type=int,default=8);p.add_argument('--sites',type=int,default=15);p.add_argument('--rounds',type=int,default=12)
    E.K.proposals=proposals;E.main(p.parse_args())
