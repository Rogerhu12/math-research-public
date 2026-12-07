"""All coupled material central endpoint trials of the R547 polar basis."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from material_mobius_wave_design import PolynomialWave

def saved_endpoint(packet,order,clock_index):
    raw=packet['raw'][list(packet['orders']).index(order)]
    if raw.shape!=(4,2,269) or clock_index not in (0,1):
        raise ValueError('unexpected interleaved endpoint values and derivatives')
    return raw[2*clock_index]

def repair_saved(block,old,out):
    with np.load(block) as z:
        payload={k:z[k] for k in z.files}
    side=int(payload['side'])
    for role in ('own','opposite'):
        with np.load(old/f'{role}-{side}.npz') as x:
            # The packed records always put the turn-side clock first.
            turn=(4.671418214845624,6.230920331077978)[side if role=='own' else 1-side]
            at=int(np.argmin(abs(x['times']-turn)))
            if abs(x['times'][at]-turn)>1e-10:
                raise ValueError('mismatched material endpoint')
            for j in (10,13):
                payload[role][:,list(payload['orders']).index(j)]=saved_endpoint(x,j,at)
    np.savez(out,**payload)

def evolve(data,old,out,side,cut=268):
    cap=data/'cols.npz';z=np.load(cap)
    expected=['fc9ddf424ac3595ae5c288961a04537752f5db7fdaf7b96d0d54acb736e71010','4b4547da8772837d676b114546c3fb1c408cbdcb020e851c0ba4967e0f182a7b'][side]
    with cap.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=expected:raise ValueError('wrong physical polar basis')
    P=PolynomialWave(data,data/'metric6.json',1536,0.);orders=list(map(int,z['orders']))
    if orders!=list(range(8,25)):raise ValueError('expected complete 17 columns')
    fresh=[j for j in orders if j not in (10,13)];idx=[orders.index(j) for j in fresh]
    co=np.cos(np.arange(145)[:,None]*P.y)
    state=np.stack([z['boundary'][:,idx].T@co[:65],(2*side-1)*z['flux'][0,0][:,idx].T@co])
    def projection(v):
        s=np.fft.rfft(v,axis=-1);s[...,cut+1:]=0
        return np.fft.irfft(s,n=P.N,axis=-1)
    def rhs(v,K):
        h,p=v;M,negC,kTC,ta,tb,pot,*_=K
        dh=P.angle(h);flux=kTC*dh-M*p
        return projection(np.stack([M*dh+negC*p,-P.angle(flux)+ta*flux+tb*p+pot*h]))
    def cf(v):
        s=np.fft.rfft(v,axis=-1)[...,:cut+1].real/P.N;s[...,1:]*=2;return s
    state=projection(state);start=cf(state)
    grid=P.clock if side==0 else P.clock[::-1];K,_=P.coefficients(grid[0])
    slope=rhs(state,K);steps=0;tails=np.zeros(len(fresh))
    for g,(a,b) in enumerate(zip(grid[:-1],grid[1:])):
        speed=max(1.,np.max(P.jac*(abs(K[0])+np.sqrt(np.maximum(0.,K[1]*(-K[2]))))))
        count=max(1,int(np.ceil(abs(b-a)*cut*speed/.66)));dt=(b-a)/count
        for it in range(count):
            t=a+it*dt;M=P.coefficients(t+dt/2)[0];K=P.coefficients(t+dt)[0]
            k1=slope;k2=rhs(state+dt*k1/2,M);k3=rhs(state+dt*k2/2,M);k4=rhs(state+dt*k3,K)
            state=projection(state+dt*((k1+2*k2+2*k3+k4)/6));slope=rhs(state,K);steps+=1
        if g%50==0:
            c=cf(state);tails=np.maximum(tails,np.max(abs(c[...,-6:]),axis=(0,2)))
    end=cf(state);roots=[]
    for name,calc in [('own',start),('opposite',end)]:
        x=np.load(old/(name+'-'+str(side)+'.npz'));target=P.ends[side if name=='own' else 1-side]
        at=int(np.argmin(np.abs(x['times']-target)))
        if abs(x['times'][at]-target)>1e-10:raise ValueError('mismatched material endpoint')
        f=np.zeros((2,len(orders),cut+1))
        # The earlier two certified trial endpoint cubics can be read at the design root.
        for k,j in enumerate(orders):
            if j in fresh:f[:,k]=calc[:,fresh.index(j)]
            else:f[:,k]=saved_endpoint(x,j,at)
        roots.append(f)
    weights=[]
    for t in P.ends:
        K=P.coefficients(t)[0];W,_,w=K[-3:];weights.append(3/(P.jac*w*w*W**1.5))
    np.savez(out,own=roots[0],opposite=roots[1],orders=orders,weights=weights,cap=cut,
             tail=fresh and tails,steps=steps,side=side)
    print('NEW ENDPOINTS',json.dumps(dict(side=side,fresh=fresh,steps=steps,cut=cut,tail=tails.tolist())),flush=True)

def combine(south,north):
    A,B=np.load(south),np.load(north)
    if not np.array_equal(A['orders'],B['orders']) or A['cap']!=B['cap']:raise ValueError('incompatible traces')
    n=int(A['cap']);N=A['weights'].shape[1];cos=np.cos(np.arange(n+1)[:,None]*(2*np.pi*np.arange(N)/N))
    def w(l,r,weight):
        h,p=l@cos;b,z=r@cos
        return ((p*weight)@b.T-(h*weight)@z.T)/N
    ms=w(A['own'],B['opposite'],A['weights'][0]);mn=w(A['opposite'],B['own'],A['weights'][1])
    mat=(ms+mn)/2;u,sv,vt=np.linalg.svd(mat,full_matrices=False)
    return dict(numericalOnly=True,orders=A['orders'].tolist(),cut=n,steps=[int(A['steps']),int(B['steps'])],
        endpointDifferenceMax=float(np.max(abs(ms-mn))),endpointDifferenceNorm=float(np.linalg.norm(ms-mn,2)),
        singularValues=sv.tolist(),weakestNorth=vt[-1].tolist(),weakestSouth=u[:,-1].tolist(),
        differenceRowMax=np.max(abs(ms-mn),axis=1).tolist(),differenceColumnMax=np.max(abs(ms-mn),axis=0).tolist(),matrix=mat.tolist())
if __name__=='__main__':
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='mode',required=True)
    q=sub.add_parser('side');q.add_argument('data',type=Path);q.add_argument('old',type=Path);q.add_argument('out',type=Path);q.add_argument('--side',type=int,required=True)
    q=sub.add_parser('repair');q.add_argument('block',type=Path);q.add_argument('old',type=Path);q.add_argument('out',type=Path)
    q=sub.add_parser('combine');q.add_argument('south',type=Path);q.add_argument('north',type=Path);q.add_argument('out',type=Path)
    a=p.parse_args()
    if a.mode=='side':evolve(a.data,a.old,a.out,a.side)
    elif a.mode=='repair':repair_saved(a.block,a.old,a.out)
    else:
        ans=combine(a.south,a.north);a.out.write_text(json.dumps(ans)+'\n');print('SPECTRUM',json.dumps(ans),flush=True)
