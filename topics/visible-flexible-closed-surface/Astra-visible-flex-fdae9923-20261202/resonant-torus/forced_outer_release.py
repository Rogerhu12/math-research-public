"""Localized rollback of fourth-update outer shoulder, plus its target third jet."""
import argparse
from pathlib import Path
import sys
import json
import numpy as np
from forced_outer_jet import OuterJet

def weight(y,start,end):
    t=np.clip((y-start)/(end-start),0.,1.);w=end-start
    return [(1-t)**3*(1+3*t+6*t**2),-30*t**2*(1-t)**2/w,-60*t*(1-t)*(1-2*t)/w**2]

def run(source,optimizer,archive,ny,nu,models,extra=None):
    sys.path.insert(0,str(source));sys.path.insert(0,str(optimizer))
    from window_fixed_fit import WindowField, FixedReference, angular
    from reference_audit import dot,radial_metric
    field=WindowField(source);ref=FixedReference(field,768);raw=np.load(archive)
    jet=OuterJet(field,raw);print('seam',json.dumps(jet.stats),flush=True)
    u=2*np.pi*(np.arange(nu)+.287)/(3*nu);d=jet.delta(u,True);njet=jet.delta(u,choice="normal");dn=jet.delta(u,choice="normal_patch")
    desc,ang=angular(u,int(raw['desc'][:,0].max()//3));assert np.array_equal(desc,raw['desc'])
    y=np.unique(np.r_[0.,(np.arange(ny)+.417)/ny,.4,.5,1.,([] if extra is None else extra)]);out={s:[] for s in models}
    for yy in np.array_split(y,max(1,len(y)//8)):
        base,e,g,uu,t=ref.evaluate(yy,u)
        K0=radial_metric(field.jets(yy,ref.u),True)[0][5][:,0]
        hj=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        C={(i,j):np.einsum('yk,ukc->yuc',jet.sp(yy,nu=i),ang[j],optimize=True) for i,j in hj}
        N,Nu,Nuu=njet
        nn=lambda arr,n:np.einsum('yuj,uj->yu',arr,n)[:,:,None]
        P=nn(C[0,0],N);Py=nn(C[1,0],N);Pu=nn(C[0,1],N)+nn(C[0,0],Nu)
        Pyy=nn(C[2,0],N);Pyu=nn(C[1,1],N)+nn(C[1,0],Nu)
        Puu=nn(C[0,2],N)+2*nn(C[0,1],Nu)+nn(C[0,0],Nuu)
        PJet={(0,0):P*N,(1,0):Py*N,(0,1):Pu*N+P*Nu,(2,0):Pyy*N,
              (1,1):Pyu*N+Py*Nu,(0,2):Puu*N+2*Pu*Nu+P*Nuu}
        for key in models:
            if key=='original':q=[np.zeros(len(yy))]*3;f=q
            elif key=='fourth':q=[np.ones(len(yy)),np.zeros(len(yy)),np.zeros(len(yy))];f=[q[1]]*3
            else:
                spec=key.split('#')[0].split('!')[0].removeprefix('n:').split('@')
                a,b,w=map(float,spec[0].split('/'));q=weight(yy,a,b);f=jet.physical_scale(yy,w)
                if len(spec)>1:
                    left,flat0,flat1,right=map(float,spec[1].split('/'))
                    aa=weight(yy,left,flat0);bb=weight(yy,flat1,right)
                    aa=[1-aa[0],-aa[1],-aa[2]]
                    mask=[aa[0]*bb[0],aa[1]*bb[0]+aa[0]*bb[1],aa[2]*bb[0]+2*aa[1]*bb[1]+aa[0]*bb[2]]
                    q=[v-m for v,m in zip(q,mask)]
            projected=key.startswith('n:')
            delta=PJet if projected else C;dval=dn if projected else d
            J=[]
            for k,(i,j) in enumerate(hj):
                v=base[k]+q[0][:,None,None]*delta[i,j]+f[i][:,None,None]*dval[j]
                if projected:v+=C[i,j]-delta[i,j]
                if i>0:v+=i*q[1][:,None,None]*delta[i-1,j]
                if i==2:v+=q[2][:,None,None]*delta[0,0]
                if '#' in key:
                    yc,hw,cur=map(float,key.split('#')[1].split('/'))
                    qt=np.clip((yy-yc)/hw,-1,1);one=1-qt*qt
                    z=[cur*hw**2*one**3/6,-cur*hw*qt*one**2,-cur*one*(1-5*qt*qt)]
                    comp=1 if j==1 else 0
                    v[:,:,comp]+=(-1 if j==2 else 1)*z[i][:,None]
                if '!' in key:
                    from repair_radial_acceleration import acceleration_shape
                    z=acceleration_shape(yy,*map(float,key.split('!')[1].split('/')))
                    comp=1 if j==1 else 0
                    v[:,:,comp]+=(-1 if j==2 else 1)*z[i][:,None]
                J.append(v)
            x,v,w,a,b,c=J;P=(v-w*t[:,:,None])/np.sqrt(e)[:,:,None];Q=w/(uu*np.sqrt(g))[:,:,None]
            re=dot(P,P)-1;rf=dot(P,Q);rg=dot(Q,Q)-1
            er=abs(re+rg)/2+np.hypot((re-rg)/2,rf)
            cr=np.cross(v,w);ar=dot(cr,cr);no=cr/np.sqrt(ar)[:,:,None]
            A=dot(no,a);B=dot(no,b);C2=dot(no,c);K=(A*C2-B*B)/ar;II=(A-2*t*B+t*t*C2)/e
            out[key]+=[(yy[i],K0[i],float(er[i].max()),float(K[i].min()),float(K[i].max()),float(II[i].min()),float(II[i].max())) for i in range(len(yy))]
    for key,records in out.items():
        a=np.array(records);pos=a[:,1]>1e-8;bad=pos&(a[:,5]<-1e-8)&(a[:,6]>1e-8);wrong=pos&(a[:,3]<-1e-8)
        tail=(a[:,0]>.96)&(a[:,0]<1)
        mg=np.maximum(abs(a[:,1]-a[:,3]),abs(a[:,1]-a[:,4]))
        print(key,json.dumps(dict(peak=float(a[:,2].max()),where=float(a[a[:,2].argmax(),0]),
             tail_gram=float(a[tail,2].max()),tail_abs_gauss=float(mg[tail].max()),maximum_abs_gauss=float(mg.max()),
             positive_rings=int(pos.sum()),actual_negative=int(wrong.sum()),negative_y=list(a[wrong,0]),mixed_rings=int(bad.sum()),mixed_tail=int((bad&tail).sum()),
             last_bad=float(a[bad,0].max()) if bad.any() else None,
             bad_spans=[[float(a[ss[0],0]),float(a[ss[-1],0]),int(len(ss))] for ss in np.split(np.where(bad)[0],np.where(np.diff(np.where(bad)[0])>1)[0]+1) if len(ss)])),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('source','optimizer','archive'):p.add_argument(k,type=Path)
    p.add_argument('--ny',default=201,type=int);p.add_argument('--nu',default=96,type=int)
    p.add_argument('--models',default='original,fourth,.89/.966/.025,.90/.966/.025,.91/.966/.025,.92/.966/.025,.93/.966/.025,.91/.970/.025,.925/.970/.025,.93/.975/.02,.94/.975/.02')
    p.add_argument('--correct-integrals',action='store_true');p.add_argument('--critical-latitudes',type=Path)
    a=p.parse_args()
    if a.correct_integrals:
        from meridian_piecewise_evaluator import activate
        activate()
    extra=None
    if a.critical_latitudes:
        roots=json.loads(a.critical_latitudes.read_text())
        extra=np.unique(np.concatenate([v+np.array([-1e-5,-1e-7,0,1e-7,1e-5]) for v in roots]))
    run(a.source.resolve(),a.optimizer.resolve(),a.archive,a.ny,a.nu,a.models.split(','),extra)
