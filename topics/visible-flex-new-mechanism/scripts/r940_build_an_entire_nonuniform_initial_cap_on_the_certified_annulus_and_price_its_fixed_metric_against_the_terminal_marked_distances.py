"""Complete upper cap and its true lower mirror, with actual reference graph, fillet and full enclosed disk."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree,Delaunay,ConvexHull,distance
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.optimize import minimize
import r940_recover_the_whole_shortened_common_metric_cylinder_and_both_smooth_boundary_circles_at_arbitrary_fixed_material_coordinates as g
p=g.parent
H0=1.15
R=.0005+1
EDGE=.004
def coord(v):return np.asarray(v)[:,[0,2]]
def smooth(t):
    t=np.clip(t,0,1)
    return t**3*(10+t*(-15+6*t))
def ring_ell(n):
    b=g.Body(1.);v=np.r_[np.linspace(0,g.PERIOD,n,endpoint=False),0,.9,g.LH-.9,g.LC,g.LC+g.L,g.LH,
                         p.END-p.E,g.LH-p.END+p.E,g.LH+np.asarray(b.end_r),g.PERIOD-np.asarray(b.end_r)]
    a=np.sort(v[(v>=0)&(v<g.PERIOD-1e-9)]);return a[np.r_[True,np.diff(a)>1e-7]]
def profile(t):
    def J(x):return x**4*(2.5-3*x+x*x)
    def W(x):return np.where(x<EDGE,EDGE*J(np.minimum(x/EDGE,1.)),
        np.where(x<1-EDGE,x-EDGE/2,1-EDGE-EDGE*J(np.minimum((1-x)/EDGE,1.))))/(1-EDGE)
    length=R*np.pi/2/(1-EDGE);t=np.asarray(t);a=np.zeros_like(t);b=a.copy()
    for lo,hi in [(0,EDGE),(EDGE,1-EDGE),(1-EDGE,1)]:
        h=np.clip(t-lo,0,hi-lo);v=lo+h[:,None]*(1+p.GL)/2
        an=np.pi/2*W(v);a+=h*length*(np.sin(an)@p.GW)/2;b+=h*length*(np.cos(an)@p.GW)/2
    alpha=np.pi/2*W(t);kk=np.where(t<EDGE,smooth(t/EDGE),np.where(t<1-EDGE,1,smooth((1-t)/EDGE)))/R
    return a,b,alpha,kk
def ear_wall(body,l,y):
    center=body.eval(l,np.zeros_like(l))[0]
    y=np.asarray(y);soft=l>g.LH
    x=body.eval(l,y)[0]
    by,f,q=p.new_transverse(y,body.lam)
    phi=2*np.arcsin(body.h);v=np.array([body.h/body.lam-p.P*np.cos(phi),0,body.c/body.lam+p.P*np.sin(phi)])
    if np.any(soft):
        st=l[soft]-g.LH
        coeff=(1-smooth(st/1.5))[:,None]*(v*g.M)+(1-smooth((2*g.H-st)/1.5))[:,None]*v
        x[soft]=center[soft]+by[soft,None]*np.array([0.,1.,0.])+f[soft,None]*coeff
    # The known annulus is unchanged up through the complete original upper rim.
    # Fade to a pure vertical wall before its true fillet; at both ends all spatial two-jets agree.
    c=(1-smooth((y-1.)/.14))[:,None]
    z=center+y[:,None]*np.array([0.,1.,0.])
    return z+c*(x-z)
def inside(P,poly):
    x=P[:,0,None];y=P[:,1,None];a=poly;b=np.roll(poly,-1,axis=0)
    dy=b[:,1]-a[:,1];safe=np.where(abs(dy)>1e-14,dy,1.)
    return np.sum(((a[:,1]>y)!=(b[:,1]>y))&(x < a[:,0]+(y-a[:,1])*(b[:,0]-a[:,0])/safe),axis=1)%2==1
def diskm(l,scale):
    body=g.Body(1.)
    for repair in range(7):
        aa,bb,_,_=profile(np.array([1.]))
        W=body.eval(l,np.zeros_like(l));N=np.cross(W[1],W[2]);poly=coord(W[0]+aa[0]*N)
        gx=np.arange(poly[:,0].min()+scale/2,poly[:,0].max(),scale)
        gz=np.arange(poly[:,1].min()+scale/2,poly[:,1].max(),scale)
        grid=np.stack(np.meshgrid(gx,gz),axis=-1).reshape(-1,2)
        grid=grid[inside(grid,poly)&(cKDTree(poly).query(grid)[0]>.35*scale)]
        P=np.vstack((poly,grid));tri=Delaunay(P).simplices
        tri=tri[inside(P[tri].mean(axis=1),poly)];eds=np.vstack([tri[:,[0,1]],tri[:,[1,2]],tri[:,[2,0]]])
        u,c=np.unique(np.sort(eds,axis=1),axis=0,return_counts=True);actual={tuple(t) for t in u[c==1]}
        expected={tuple(sorted((i,(i+1)%len(l)))) for i in range(len(l))}
        used=np.unique(tri)
        if actual==expected and c.max()<=2 and len(used)-len(u)+len(tri)==1:
            assert np.array_equal(used[:len(l)],np.arange(len(l)))
            back=np.full(len(P),-1);back[used]=np.arange(len(used))
            return l,P[used],back[tri]
        missing=expected-actual
        extra=[(l[i]+(.5*((l[(i+1)%len(l)]-l[i])%g.PERIOD)))%g.PERIOD for i in range(len(l))
               if tuple(sorted((i,(i+1)%len(l)))) in missing]
        if not extra:break
        l=np.unique(np.r_[l,extra])
    raise ValueError(('bounded planar disk triangulation has unfilled boundary edges',len(missing),repair))
# Positive and negative graph modes with an exact planar definition everywhere, including the whole top disk.
PARAMS=[(0,1.65,1.6,1.6),(0,-.1,2.1,1.4),(0,3.5,1.6,1.55),
        (2.1,1.65,1.05,1.4),(2.8,.35,1.4,1.55),(2.2,3.25,1.45,1.4),(0,1.8,3.8,3.0)]
def modes(X):
    fs=[];dx=[];dz=[];xx=[];xz=[];zz=[]
    for center,z0,sx,sz in PARAMS:
        f=np.zeros(len(X));a=f.copy();b=f.copy();c=f.copy();d=f.copy();e=f.copy()
        for s in ([0] if center==0 else [-center,center]):
            x=(X[:,0]-s)/sx;z=(X[:,1]-z0)/sz;bump=np.exp(-.5*(x*x+z*z))
            f+=bump;a-=x*bump/sx;b-=z*bump/sz
            c+=(x*x-1)*bump/sx**2;d+=x*z*bump/(sx*sz);e+=(z*z-1)*bump/sz**2
        for col,v in zip((fs,dx,dz,xx,xz,zz),(f,a,b,c,d,e)):col.append(v)
    return [np.column_stack(v) for v in (fs,dx,dz,xx,xz,zz)]
def strips(n0,n1,count,rev=False):
    a=np.arange(count);b=(a+1)%count
    t=np.vstack((np.stack((n0+a,n0+b,n1+a),axis=1),np.stack((n0+b,n1+b,n1+a),axis=1)))
    return t[:,::-1] if rev else t
def reference_path(count):
    body=g.Body(1.)
    l0=p.END-p.E
    w0=float(g.rim_width(np.array([l0]))[0][0])
    y=np.unique(np.r_[np.linspace(0,H0,count),w0,.5,1.,1.14,H0])
    ll=np.full(len(y),l0)
    stem=ear_wall(body,ll,y)
    gate=smooth((y-w0)/(H0-w0))
    ell=np.array([l0]);W=body.eval(ell,0*ell);normal=np.cross(W[1],W[2])[0];C=W[0,0]
    t=np.unique(np.r_[np.linspace(0,1,count),EDGE,1-EDGE]);a,b,_,_=profile(t)
    fillet=C[None,:]+a[:,None]*normal[None,:]+(H0+b[:,None])*np.array([0.,1.,0.])
    foot=fillet[-1]
    chord=np.column_stack((np.linspace(foot[0],-foot[0],count),np.full(count,foot[1]),np.full(count,foot[2])))
    # Reflection is in the x=0 plane. All chosen graph modes have that symmetry.
    path=np.vstack((stem,fillet[1:],chord[1:]))
    window=np.r_[gate,np.ones(len(fillet)-1+len(chord)-1)]
    return path,modes(coord(path))[0]*window[:,None],len(stem)+len(fillet)-2
def material_length(path,c):
    X,B,cut=path;Y=X.copy();Y[:,1]+=B@c
    seg=np.linalg.norm(np.diff(Y,axis=0),axis=1)
    return 2*float(seg[:cut].sum())+float(seg[cut:].sum())
class Mesh:
    def __init__(self,n,scale):
        self.path=reference_path(257 if n<100 else 1025)
        self.l,self.top,self.toptri=diskm(ring_ell(n),scale);l=self.l;k=len(l);w=g.rim_width(l)[0];body=g.Body(1.)
        W=body.eval(l,0*l);C=W[0];t=coord(W[1]);N=coord(np.cross(W[1],W[2]));kap=np.sum(coord(W[3])*N,axis=1)
        points=[];weights=[];tri=[];self.fillet=[];self.wall=[];self.core=[]
        def attach(x,gate):
            if points:tri.extend(strips((len(points)-1)*k,len(points)*k,k))
            points.append(x);weights.append(gate)
        for v in np.linspace(0,1,8):
            self.core.extend(range(len(points)*k,(len(points)+1)*k));attach(body.eval(l,v*w)[0],0*l)
        for v in np.linspace(0,1,13)[1:]:
            y=w+v*(H0-w);X=ear_wall(body,l,y)
            attach(X,smooth(v)+0*l)
        self.wall_stop=len(points)*k
        for u in np.linspace(0,1,19)[1:]:
            a,b,al,kk=profile(np.array([u]));A=a[0];B=b[0];ang=al[0];idx=len(points)*k+np.arange(k)
            xz=coord(C)+A*N;x=np.column_stack((xz[:,0],0*l+H0+B,xz[:,1]))
            attach(x,np.ones_like(l));self.fillet.append((idx,t,np.sin(ang)*N, -np.sin(ang)+0*l,
                                kap*np.cos(ang)/(1-A*kap),kk[0]+0*l,np.cos(ang)*N,np.cos(ang)+0*l))
        topindex=(len(points)-1)*k
        top_y=points[-1][0,1]
        self.top_ids=np.arange(topindex,topindex+len(self.top))
        points.append(np.column_stack((self.top[k:,0],np.full(len(self.top)-k,top_y),self.top[k:,1])))
        weights.append(np.ones(len(self.top)-k));tri.extend(topindex+self.toptri)
        self.P=np.vstack(points);self.gate=np.concatenate(weights);self.tri=np.asarray(tri,int);self.n=len(self.P)
        self.basis=modes(coord(self.P));self.vert=self.basis[0]*self.gate[:,None]
        e0,e1,e2=(self.tri[:,i] for i in range(3));edges=np.vstack((np.c_[e0,e1],np.c_[e1,e2],np.c_[e2,e0]))
        self.edges=np.unique(np.sort(edges,axis=1),axis=0)
        self.mark=[int(np.argmin(abs(l-(p.END-p.E)))),int(np.argmin(abs(l-(g.LH-p.END+p.E))))]
        self.near=[]
        for i,(j,k1) in enumerate(self.edges):
            if j==self.mark[0] and k1==self.mark[1]:raise ValueError('bad mark edge')
        self.sample=np.unique(np.r_[np.arange(0,len(self.P),6),self.mark]);self.diff=1
        full=self.P[self.sample];others=full*np.array([1.,-1.,1.])
        D=distance.cdist(full,others);self.far=np.argwhere(D>8.4)
        self.clock_width=H0-w
        self.stem_heights=np.arange(8*k,20*k).reshape(12,k)
        self.chart=np.r_[np.repeat(0,8*k),np.repeat(1,12*k),np.repeat(2,18*k),np.repeat(3,len(self.top)-k)]
        self.chart_l=np.r_[np.tile(l,38),np.full(len(self.top)-k,np.nan)]
        self.chart_v=np.r_[np.repeat(np.linspace(0,1,8),k),np.repeat(np.linspace(0,1,13)[1:],k),
                np.repeat(np.linspace(0,1,19)[1:],k),np.full(len(self.top)-k,np.nan)]
    def physical(self,c):
        V=self.P.copy();V[:,1]+=self.vert@c;return V
    def read(self,c,complete=False):
        V=self.physical(c);i,j=self.edges.T
        ds=np.linalg.norm(V[i]-V[j],axis=1);adj=coo_matrix((np.r_[ds,ds],(np.r_[i,j],np.r_[j,i])),shape=(self.n,self.n)).tocsr()
        dist,pred=dijkstra(adj,indices=self.mark[0],return_predecessors=True)
        path=[self.mark[1]]
        while path[-1]!=self.mark[0]:path.append(int(pred[path[-1]]))
        T=V[self.sample];ia,ib=self.far.T;diff=T[ia]-T[ib]*np.array([1,-1,1])
        dlo=max(float(np.max(np.linalg.norm(diff,axis=1))),2*float(np.abs(V[:,1]).max()))
        wall=np.vstack((V[7*len(self.l):8*len(self.l),1],V[self.stem_heights,1]))
        wall_speed=float((np.diff(wall,axis=0)/(self.clock_width[None,:]/12)).min())
        if complete:
            allv=np.vstack((V,V*np.array([1,-1,1])));dlo=parent_diam(allv)
        # All regular graph and fillet shape operators for this candidate physical height shear.
        grad=np.stack([self.basis[1]@c,self.basis[2]@c],axis=1)
        h11=self.basis[3]@c;h12=self.basis[4]@c;h22=self.basis[5]@c
        K=0.;worst=None
        def compare(ids,T1,T2,ny,b11,b22,N0,yt):
            Ti=[T1,T2];g1=np.sum(grad[ids]*T1,axis=1);g2=yt+np.sum(grad[ids]*T2,axis=1)
            G=np.zeros((len(ids),2,2));G[:,0,0]=np.sum(T1*T1,axis=1)+g1*g1;G[:,1,1]=np.sum(T2*T2,axis=1)+g2*g2
            G[:,1,0]=G[:,0,1]=np.sum(T1*T2,axis=1)+g1*g2
            norm=np.sqrt(np.sum((N0-ny[:,None]*grad[ids])**2,axis=1)+ny*ny);II=np.zeros_like(G)
            for a in (0,1):
                for b in (0,1):
                    x,z=Ti[a].T;u,v=Ti[b].T
                    II[:,a,b]=((b11 if a==b==0 else b22 if a==b==1 else 0)+ny*(h11[ids]*x*u+h12[ids]*(x*v+z*u)+h22[ids]*z*v))/norm
            inv=np.linalg.solve(G,II);tr=np.trace(inv,axis1=1,axis2=2);det=np.linalg.det(inv)
            kk=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*det)))/2
            m=int(kk.argmax())
            return float(kk[m]),int(ids[m])
        for f in self.fillet:
            k,ix=compare(*f)
            if k>K:K=k;worst=ix
        ids=self.top_ids;ones=np.ones(len(ids));zeros=0*ones;T1=np.column_stack((ones,zeros));T2=np.column_stack((zeros,ones))
        k,ix=compare(ids,T1,T2,-ones,zeros,zeros,np.column_stack((zeros,zeros)),zeros)
        if k>K:K=k;worst=ix
        return dict(marked_explicit_path=material_length(self.path,c),intrinsic_trial=float(dist[self.mark[1]]),diameter_sample=dlo,focal_sample=K,least_wall_vertical_secant=wall_speed,
                    height_range=[float(V[:,1].min()),float(V[:,1].max())],worst_focal_node=worst,path=path[::-1])
def parent_diam(V):
    H=V[ConvexHull(V).vertices];return float(distance.pdist(H).max())
def main(out):
    t=time.perf_counter();out.mkdir(exist_ok=True);cfg=json.loads(Path(sys.argv[1]).read_text())
    coarse=Mesh(95,.34);terminal=g.parent.marks(.02)[1];ledger=[]
    def cost(c):
        r=coarse.read(c);a=min(r['intrinsic_trial'],r['marked_explicit_path'])/terminal-1;d=r['diameter_sample'];k=r['focal_sample']
        # Only actual path / focal / diameter values control the coarse search; no inference that a finite path passes sufficiency.
        loss=max(0.,-a)+1.5*max(0.,d/10-1)+.8*max(0.,k*d/10-1)+.1*max(0.,-r['height_range'][0])+.4*max(0.,.1-r['least_wall_vertical_secant'])
        ledger.append((float(loss),np.asarray(c).copy(),r));return loss
    starts=[np.zeros(7),np.array([1.3,0,.2,1.2,0,0,.4]),np.array([2.5,0,.4,-.4,.5,-.4,.9]),
            np.array([-.7,1,.3,2.0,0,0,.6])]
    for seed in starts:
        cost(seed)
        minimize(cost,seed,method='Powell',bounds=[(-1.6,3.6)]*7,options=dict(maxiter=6,maxfev=220,xtol=.07,ftol=.0005))
    ledger.sort(key=lambda q:q[0]);fine=Mesh(181,.21)
    selected=[];seen=[]
    for _,c,r in ledger:
        if any(np.linalg.norm(c-d)<.18 for d in seen):continue
        seen.append(c);selected.append((c,r))
        if len(selected)==5:break
    outrows=[]
    for j,(c,r) in enumerate(selected):
        v=fine.read(c,True);V=fine.physical(c);outrows.append(dict(coeff=c.tolist(),coarse={k:u for k,u in r.items() if k!='path'},
                            fine={k:u for k,u in v.items() if k!='path'}))
        np.savez_compressed(out/f'whole-nonuniform-reference-cap-{j}.npz',l=fine.l,upper=V,tri=fine.tri,
               mark=fine.mark,path=v['path'],top_ids=fine.top_ids,shared_symmetric_height=c,top_points=fine.top,chart=fine.chart,chart_l=fine.chart_l,chart_v=fine.chart_v)
    report=dict(target_terminal_chord=terminal,coarse_nodes=coarse.n,fine_nodes=fine.n,objective_reads=len(ledger),
                trials=outrows,seconds=time.perf_counter()-t,complete_topology='upper disk with retained half annulus, lower is true mirror',
                moving_metric_solves=0)
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print('NONUNIFORM_REAL_CAP',json.dumps(report),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))
