"""Solve the changing extremal tangent and time constraints on two actual surface grids."""
from r940_combine_full_physical_position_fields_across_time_against_one_metric_on_the_macro_motion import *


def time_weights():
    weights=np.zeros((286,len(CLOCKS)))
    for j in range(143):
        for k,v in clock_terms(j):weights[2*j:2*j+2,k]=v
    return weights


class ContactData:
    def __init__(self,base,moves,fields,H,points):
        self.points=np.array(points)
        a,q=self.points.T
        ee,ff,gg=H[:3];e,f,g=ee[a,q],ff[a,q],gg[a,q]
        bb=f/e;root=np.sqrt(e);w=np.sqrt(g-f*bb)
        self.n=len(a)
        self.count=sum(len(x) for x in fields)
        self.columns=np.zeros((self.n,2,2,3,self.count))
        self.middle=self.columns.copy()
        self.tangents=np.zeros((self.n,286,2,3))
        offs=np.cumsum([0]+[len(F) for F in fields])
        for side in (0,1):
            pos=q if side==0 else ee.shape[1]-1-q
            other=ee.shape[1]-1-pos;sign=1-2*side
            for c,F in enumerate(fields):
                ix=slice(offs[c],offs[c+1]);cc=(1,0,2)[c]
                for flip,jj,P in ((0,c,pos),(1,cc,other)):
                    v=F[:,1,a,P].T;u=F[:,2,a,P].T*(1-2*flip)*sign
                    first=v/root[:,None];second=(u-v*bb[:,None])/w[:,None]
                    self.middle[:,side,0,jj,ix]+=.5*first
                    self.middle[:,side,1,jj,ix]+=.5*second
                    if not flip:
                        self.columns[:,side,0,jj,ix]=first;self.columns[:,side,1,jj,ix]=second
            for j in range(143):
                Y=base[j]
                v=Y[1][:,a,pos].T.copy();u=Y[2][:,a,pos].T.copy()
                for k,vv in clock_terms(j):
                    v+=vv*moves[k][1][:,a,pos].T;u+=vv*moves[k][2][:,a,pos].T
                self.tangents[:,2*j+side,0]=v/root[:,None]
                self.tangents[:,2*j+side,1]=(sign*u-v*bb[:,None])/w[:,None]
        P=self.tangents[:,:,0];Q=self.tangents[:,:,1]
        self.gram=np.stack(((P*P).sum(axis=2)-1.,(P*Q).sum(axis=2),(Q*Q).sum(axis=2)-1.),axis=2)*1.e6

    def linear_residual(self,c,h):
        weights=time_weights()
        physical=weights@c;last=weights[:,-1]
        R=self.gram.copy()
        for side in (0,1):
            A=self.columns[:,side]
            E=self.middle[:,side]-A
            V=np.einsum('prjk,tk->ptrj',A,physical[side::2],optimize=True)
            V+=np.einsum('prjk,k->prj',E,c[-1])[:,None]*last[side::2,None,None]
            P=self.tangents[:,side::2,0];Q=self.tangents[:,side::2,1]
            U,W=V[:,:,0],V[:,:,1]
            R[:,side::2,0]+=2*(P*U).sum(axis=2);R[:,side::2,2]+=2*(Q*W).sum(axis=2)
            R[:,side::2,1]+=(P*W+Q*U).sum(axis=2)
        R[:,:,0]-=(h[:,0]+h[:,1])[:,None];R[:,:,1]-=h[:,2,None]
        R[:,:,2]-=(h[:,0]-h[:,1])[:,None]
        return R

    def new_cuts(self,c,h,cutoff,first):
        R=self.linear_residual(c,h)
        d=(R[:,:,0]-R[:,:,2])/2;t=(R[:,:,0]+R[:,:,2])/2
        v=np.hypot(d,R[:,:,1]);theta=np.arctan2(R[:,:,1],d)/2
        out=[];worst=0.
        for sign in (1,-1):
            cost=sign*t+v;worst=max(worst,float(cost.max()))
            for start,end in ((0,44),(44,100),(100,158),(158,212),(212,264),(264,286)):
                best=start+cost[:,start:end].argmax(axis=1)
                for i,j in enumerate(best):
                    if first or cost[i,j]>cutoff:
                        ang=theta[i,j]+(np.pi/2 if sign==-1 else 0.)
                        out.append((i,int(j),sign,float(ang)))
        return out,worst

    def add(self,solver,offset,contact):
        i,j,sign,ang=contact;side=j%2
        c,s=np.cos(ang),np.sin(ang)
        n=self.tangents[i,j,0]*c+self.tangents[i,j,1]*s
        g=self.gram[i,j]
        krow=len(solver.rhs)
        for k,weight in clock_terms(j//2):
            V=self.middle[i,side] if k==len(CLOCKS)-1 else self.columns[i,side]
            deriv=2*sign*weight*(n@(V[0]*c+V[1]*s))
            solver.row.extend([krow]*self.count);solver.col.extend(k*self.count+np.arange(self.count));solver.val.extend(deriv)
        solver.row.extend([krow]*4)
        solver.col.extend([solver.bound+3*(offset+i)+a for a in range(3)]+[solver.nvars-1])
        solver.val.extend((-sign,-sign*np.cos(2*ang),-sign*np.sin(2*ang),-1.))
        solver.rhs.append(-sign*(g[0]*c*c+2*g[1]*s*c+g[2]*s*s))


class Master:
    def __init__(self,cnt,n):
        self.bound=cnt*len(CLOCKS);self.nvars=self.bound+3*n+1
        self.row=[];self.col=[];self.val=[];self.rhs=[]
    def price(self,trust):
        A=coo_matrix((self.val,(self.row,self.col)),shape=(len(self.rhs),self.nvars)).tocsr()
        obj=np.zeros(self.nvars);obj[-1]=1.
        result=linprog(obj,A_ub=A,b_ub=self.rhs,bounds=[(-trust,trust)]*self.bound+
            [(-35.,35.)]*(self.nvars-self.bound-1)+[(0.,None)],method='highs')
        if not result.success:raise RuntimeError(result.message)
        return result.x


def focal_constraints(master,base,moves,fields,D):
    radius=.298672
    offs=np.cumsum([0]+[len(g) for g in fields])
    for j in range(143):
        Y=current(base,moves,j);e,f,g=gram(Y)
        p=f/e;z=g-f*p;u,v=Y[1:3]
        N=np.cross(u,v,axis=0);N/=np.sqrt(dot(N,N))
        kx,kb,kz=[dot(N,W) for W in Y[3:]]
        ix=kx/e;iy=(kb-p*kx)/np.sqrt(e*z);iz=(kz-2*p*kb+p*p*kx)/z
        mid=(ix+iz)/2
        signed=mid+np.where(mid>=0,1.,-1.)*np.hypot((ix-iz)/2,iy)
        omega=.5*np.arctan2(2*iy,ix-iz)+np.where(mid<0,np.pi/2,0.)
        focus=radius*np.abs(signed)
        ids=np.argpartition(-focus.ravel(),16)[:16]
        for a,side in zip(*np.unravel_index(ids,focus.shape)):
            k=signed[a,side]
            aa=np.cos(omega[a,side])/np.sqrt(e[a,side])-p[a,side]*np.sin(omega[a,side])/np.sqrt(z[a,side])
            bb=np.sin(omega[a,side])/np.sqrt(z[a,side])
            U=u[:,a,side];V=v[:,a,side];T=U*aa+V*bb
            Q=Y[3,:,a,side]*aa**2+2*Y[4,:,a,side]*aa*bb+Y[5,:,a,side]*bb**2
            det=e[a,side]*z[a,side]
            gu=(g[a,side]*(U@Q)-f[a,side]*(V@Q))/det
            gv=((V@Q)-p[a,side]*(U@Q))/z[a,side]
            def deriv(comp,K,pos,reflect):
                c=(1,0,2)[comp] if reflect else comp
                s=-1 if reflect else 1
                h=K[:,1,a,pos];v1=s*K[:,2,a,pos]
                d2=aa**2*K[:,3,a,pos]+2*s*aa*bb*K[:,4,a,pos]+bb**2*K[:,5,a,pos]-gu*h-gv*v1
                return np.sign(k)*radius*(N[c,a,side]*d2-2*k*T[c]*(aa*h+bb*v1))
            ri=len(master.rhs)
            for kt,wt in clock_terms(j):
                for comp,K in enumerate(fields):
                    der=deriv(comp,K,side,False)
                    if kt==len(CLOCKS)-1:der=.5*(der+deriv(comp,K,e.shape[1]-1-side,True))
                    master.row.extend([ri]*len(K))
                    master.col.extend(kt*offs[-1]+np.arange(offs[comp],offs[comp+1]));master.val.extend(wt*der)
            master.rhs.append((.99994-focus[a,side])*1.e6)


def direction(problems,counts,trust,focus_data):
    n=sum(b.n for b in problems)
    cm=np.zeros((len(CLOCKS),counts));h=np.zeros((n,3))
    lp=Master(counts,n)
    for base,moves,fields,D in focus_data:
        focal_constraints(lp,base,moves,fields,D)
    cutoff=0.;seen=set()
    for iteration in range(9):
        at=0;new=0;worst=-np.inf
        for block in problems:
            cuts,w=block.new_cuts(cm,h[at:at+block.n],cutoff+.035,iteration==0)
            worst=max(worst,w)
            for i,j,s,a in cuts:
                key=(at+i,j,s,round(a%np.pi,7))
                if key in seen:continue
                seen.add(key);block.add(lp,at,(i,j,s,a));new+=1
            at+=block.n
        print('SEPARATE_BOTH_GRIDS',iteration,new,worst,cutoff,flush=True)
        if not new:break
        sol=lp.price(trust);cm=sol[:lp.bound].reshape(len(CLOCKS),counts)
        h=sol[lp.bound:-1].reshape(n,3);cutoff=sol[-1]
    return cm


def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in fine],angular=40);m=int(sys.argv[6])
    sets=[];T=None
    for angular,radial in ((112,3),(196,5)):
        D,base=recover_positions(setup,old,plan,x,angular,radial,'comparison-'+str(angular)+'.npy')
        fields,T=make_fields(base,T)
        counts=sum(len(M) for M in fields)
        zero=np.zeros((len(CLOCKS),counts))
        moves=corrections(fields,zero)
        H,S,_=full_test(base,moves,D,'BASE_'+str(angular))
        points=worst_points(base,moves,H,65)
        sets.append([D,base,fields,moves,H,S,points])
    co=np.zeros_like(zero)
    for outer in range(2):
        blocks=[ContactData(base,moves,fields,H,points) for D,base,fields,moves,H,S,points in sets]
        focus_data=[(rec[1],rec[3],rec[2],rec[0]) for rec in sets]
        change=direction(blocks,counts,.85,focus_data)
        del blocks,focus_data
        base_cost=max(rec[5]['peak'] for rec in sets)
        best=None
        for scale in (.15,.45,.8,1.):
            costs=[];trial=[]
            for D,base,fields,moves,H,S,points in sets:
                cm=corrections(fields,co+scale*change)
                h,s,_=full_test(base,cm,D,'TRUE_GRID_'+str(outer)+'_'+str(scale))
                costs.append(s['peak']+3e5*max(0.,s['worst_focal']-.99996))
                trial.append((h,s))
            sc=max(costs)
            if sc<base_cost and (best is None or best[0]>sc):best=(sc,scale,trial)
        if best is None:break
        sc,scale,trial=best
        co+=scale*change
        for rec,(h,s) in zip(sets,trial):
            rec[3]=corrections(rec[2],co);rec[4]=h;rec[5]=s
            more=worst_points(rec[1],rec[3],h,65)
            rec[6]=list(dict.fromkeys(rec[6]+more))
    summary=[rec[5] for rec in sets];del sets
    D,base=recover_positions(setup,old,plan,x,154,4,'third-grid.npy')
    fields,_=make_fields(base,T)
    original=corrections(fields,zero);changed=corrections(fields,co)
    H0,before,_=full_test(base,original,D,'THIRD_GRID_ORIGINAL')
    H,after,_=full_test(base,changed,D,'THIRD_GRID_CHANGED')
    print('CALIBRATED_FIELDS',co.tolist(),flush=True)
    np.savez_compressed('cap-controls-'+str(m)+'.npz',co=co,clocks=CLOCKS,**{'T'+str(i):v for i,v in enumerate(T)})
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(dict(training=summary,before=before,after=after),default=int))
if __name__=='__main__':main()
