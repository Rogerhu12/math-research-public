"""Select contracted spatial centers which change the two mirror arc lengths independently on one complete support."""
import numpy as np
import r938_choose_a_round_upper_polar_donor_for_the_real_wide_shoulder_by_both_support_orders_and_registered_meridian_lengths as port
import r938_build_the_full_wide_rolling_world_from_a_true_round_cap_with_a_positive_meridian_radius_taper as source
mix=source.mix
S=mix.S

def clip(vertices,normal,bound):
    if len(vertices)==0:return vertices
    z=vertices@normal-bound;keep=z<=0
    if np.all(keep):return vertices
    if not np.any(keep):return vertices[:0]
    w=np.roll(vertices,-1,axis=0);zz=np.roll(z,-1);events=keep!=np.roll(keep,-1)
    pairs=np.empty((len(z),2,2));pairs[:,0]=vertices;pairs[:,1]=vertices
    pairs[events,1]+=((z[events]/(z[events]-zz[events]))[:,None])*(w[events]-vertices[events])
    return pairs[np.stack((keep,events),axis=1)]

def base_plane(sv,v,ax,t):
    tp=port.Taper(v['S'],v['H'],v['cut'],sv.r,sv.o['polar_taper']);cr,cz=tp.value(t)
    left=np.interp(t,sv.phi,sv.cache[ax]);hi=cr*np.sin(t)+cz*np.cos(t)
    return left+port.softplus(hi-left,sv.width)

def bank(sv,v,ax,o):
    r=sv.r;cap=v['S']-r;center=v['H']-v['S'];al=v['cut']+o['polar_taper']/3
    cw=o['mirror_outer_width'];iw=o['mirror_bank_width'];slack=o['mirror_hard_room']
    circ=np.arange(128)*np.pi/64
    p=(o['origin_budget']-r-.012)*np.column_stack((np.cos(circ),np.sin(circ)))
    p=clip(p,np.array([-1,0]),0.);Ct=sv.C;N=sv.N
    for nh,h in zip(np.column_stack((abs(N[:,ax]),N[:,2])),np.sum(N*Ct,axis=1)-slack):
        p=clip(p,nh,h)
    ts=np.linspace(0,al,67)
    # Derivative of the normal projection is at most the origin radius of
    # the candidate plus the absolute pole offset, uniformly also between these nodes.
    margin=(o['origin_budget']+abs(center))*(ts[1]-ts[0])/2
    for si,co in zip(np.sin(ts),np.cos(ts)):
        p=clip(p,np.array([si,co]),cap+center*co-slack-margin)
    opp=np.linspace(v['cut'],sv.boundary[1-ax],197)
    base=base_plane(sv,v,1-ax,opp)
    for ct,h in zip(np.cos(opp),base):
        p=clip(p,np.array([0.,ct]),h-slack)
    if len(p)==0:return None
    t=np.linspace(v['cut'],sv.boundary[ax],521);N2=np.column_stack((np.sin(t),np.cos(t)))
    h=base_plane(sv,v,ax,t);allp=N2@p.T
    # Greedy uniform support approximation uses only the vertices of the feasible polygon.
    target=allp.max(1);now=h.copy();ids=[]
    for _ in range(o['mirror_centers']):
        i=int(np.argmax(target-now));j=int(np.argmax(allp[i]))
        if j in ids or target[i]-now[i]<=.0001:break
        ids.append(j);now=np.maximum(now,allp[:,j])
    if not ids:return dict(centers=[],gain=0.,uniform_envelope_gap=float(max(target-h)))
    p=p[ids];cols=np.zeros((len(p),3));cols[:,ax]=p[:,0];cols[:,2]=p[:,1]
    pos=N2@p.T;neg=N2@(p*np.array([-1.,1.])).T;values=pos+port.softplus(neg-pos,iw)
    while values.shape[1]>1:
        if values.shape[1]%2:values=np.column_stack((values,values[:,-1]-4*iw))
        x=values[:,::2];y=values[:,1::2];values=x+port.softplus(y-x,iw)
    shape=h+port.softplus(values[:,0]-h,cw)
    gain=float(np.trapezoid(shape-h,t))
    return dict(centers=cols.tolist(),gain=gain,uniform_envelope_gap=float(np.max(target-now)),polygon_right_radius=float(max(np.linalg.norm(p,axis=1))))

def select(sv,table,o):
    rows=[]
    for i,v in enumerate(table):
        H,Sr,cut,rim,L0,L1,Lreq,_,room=v
        par=dict(H=float(H),S=float(Sr),cut=float(cut))
        B=[bank(sv,par,a,o) for a in (0,1)]
        if not all(B):continue
        baseline=np.array([L0,L1]);gain=np.array([q['gain'] for q in B]);top=baseline+gain
        goal=max(Lreq,max(baseline))+o['mirror_length_reserve']
        # One interpolation weight per mirror preserves the complete convexity of the central support.
        frac=np.clip((goal-baseline)/np.maximum(gain,1e-14),0.,1.)
        reach=baseline+gain*frac
        score=max(goal-min(top),0.)+abs(reach[0]-reach[1])+.002*max(frac)
        rows.append(dict(paid_survivor=i,parameters=par,base_lengths=baseline.tolist(),required_lower=float(Lreq),
                         reachable_maximum_estimates=top.tolist(),desired=float(goal),weights=frac.tolist(),estimates=reach.tolist(),
                         banks=B,score=float(score),initial_support_margin=float(room)))
    rows.sort(key=lambda v:v['score'])
    return rows

def merge_bank(points,N,width):
    if len(points)==0:return None
    p=np.asarray(points);a=[]
    for y in p:
        pp=[S.Jet.scalar(np.full_like(N[0].val(),v)) for v in y]
        mm=[S.Jet.scalar(np.full_like(N[0].val(),v)) for v in y*np.array([-1.,-1.,1.])]
        a.append(mix.mix(pp,mm,N,width)[0])
    while len(a)>1:
        # Propagate an unpaired branch unchanged.
        b=[mix.mix(a[j],a[j+1],N,width)[0] for j in range(0,len(a)-1,2)]
        if len(a)%2:b.append(a[-1])
        a=b
    return a[0]

class Joined(source.RoundWorld):
    def __init__(self,base,row,weights,o):
        self.base=base;self.rims=base.rims;self.r=base.r;self.row=row
        self.weights=weights;self.cross=o['mirror_outer_width'];self.inw=o['mirror_bank_width'];self.info={};self.stats={}
    def normal(self,x,a):return self.base.normal(x,a)
    def block(self,x,a):
        _,_,f=self.base.block(x,a);N,_=self.normal(x,a)
        initial=[p-self.r*n for p,n in zip(source.jets.vector_jet(f),N)]
        center=initial
        for w,b in zip(self.weights,self.row['banks']):
            if w==0 or not b['centers']:continue
            bank=merge_bank(b['centers'],N,self.inw);merged,_=mix.mix(center,bank,N,self.cross)
            center=[c+w*(v-c) for c,v in zip(center,merged)]
        full=source.jets.arr([p+self.r*n for p,n in zip(center,N)])
        norm,lo,hi=source.original.figure.combine(full)
        Q=np.zeros((len(x),2,2))
        for i,k in enumerate((lo,hi)):
            ok=abs(k)>1e-14;Q[:,i,i]=np.where(ok,1/np.where(ok,k,1)-self.r,np.nan)
        return Q,full[0]-self.r*norm,full
