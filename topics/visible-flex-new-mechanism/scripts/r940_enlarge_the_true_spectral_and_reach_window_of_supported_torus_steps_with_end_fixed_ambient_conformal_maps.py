"""Compose a true supported physical spline step with intermediate ambient conformal maps.

Both endpoint maps are exactly the identity. All physical areas are normalized
by the integral on their own changed world; the two marked Dirichlet periods
are unchanged by the ambient conformal factor at every material point.
"""
from supported_world_step import *
from off_grid_period_repair import curvature

def coordinates(b,x):
    d2=np.sum(x*x,axis=1);u=1.-2*x@b+(b@b)*d2
    return u,-2*x+2*d2[:,None]*b
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

BDEN=2**37

def time_row(nodes,t):
    k=int(np.clip(np.searchsorted(nodes,t,side='right')-1,0,len(nodes)-2))
    h=float((t-nodes[k])/(nodes[k+1]-nodes[k]))
    return k,np.array([1-h,h])

def material_bank(read):
    f,base,parent,prior,k,label=receiver(read)
    u=read('entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')
    records=json.loads((Path('previous')/'actual_masked_full_coframe_and_two_period_response_with_spatially_fixed_tight_spline_patches.json').read_text())
    rows=records['trials'];selected=int(u['selected'])
    times=u['held'];ii=np.asarray([np.argmin(times),np.argmax(times)])
    if not np.array_equal(times[ii],[0,1]):raise ArithmeticError('two physical endpoints required')
    eligible=[j for j,x in enumerate(rows) if j and min(x['signed'])>.302 and arb(x['image_motion_lower'])>0
              and np.max(u['prices'][j][ii,2:])<1 and max(x['geometry'])<1.018]
    preferred=(min(eligible,key=lambda j:rows[j]['class_pair_log_span']+.5*rows[j]['metric']+
                   3*max(0.,max(rows[j]['geometry'])-1.004)) if eligible else selected)
    choice=list(dict.fromkeys([preferred,selected]))
    return f,base,parent,u,records,choice

class Station:
    def __init__(self,P,t,q,H,raw,BA,r,f,c,ix,u,astar,fun):
        self.t=t;self.r=r
        A=BA.jets(P)
        am=np.linalg.norm(np.cross(A[:,1],A[:,2]),axis=1)
        self.Xi=A[:,0];self.mu=am/am.sum();self.s=np.sqrt(astar/am.mean())
        y,J=mapped(q,t,f,c,ix,u)
        Z=Basis(y,*SH,1).jets(P)
        self.X=Z[:,0];Y=np.linalg.solve(np.linalg.cholesky(H),self.s*(J@Z[:,1:3]))
        self.lam=np.linalg.eigvalsh(Y@Y.swapaxes(1,2))
        W=self.s*Basis(raw,*SH,2).jets(P)
        G=W[:,1:3]@W[:,1:3].swapaxes(1,2)
        st=Stage(W,None,raw,raw,G,np.zeros((*TARGET,3)),r,fun)
        self.x=W[:,0]/self.s;self.n=st.N
        self.k=np.column_stack((st.k,st.edge))
        if t==0.:self.audit(W/self.s,st)
        self.rn=np.einsum('ij,ij->i',self.n,self.x)
        if abs(self.r*np.max(abs(self.k))-max(st.price[2:]))>2.e-8:
            raise ArithmeticError('wrong signed curvature or chord convention')

    def audit(self,Z,st):
        ids=np.unique(np.linspace(0,len(Z)-1,27).astype(int));v=Z[ids]
        b=np.array([.008731,-.012413,.00937]);bb=b@b
        x=v[:,0];d=np.sum(x*x,axis=1);u,_=coordinates(b,x)
        Y=np.empty_like(v);Y[:,0]=(x-d[:,None]*b)/u[:,None]
        di=2*np.einsum('ni,nji->nj',x,v[:,1:3]);du=-2*(v[:,1:3]@b)+bb*di
        Y[:,1:3]=(v[:,1:3]-di[:,:,None]*b-du[:,:,None]*Y[:,0,None,:])/u[:,None,None]
        for h,(a,j) in enumerate(((0,0),(0,1),(1,1)),3):
            dh=2*np.sum(v[:,1+a]*v[:,1+j]+x*v[:,h],axis=1)
            uh=-2*v[:,h]@b+bb*dh
            Y[:,h]=(v[:,h]-dh[:,None]*b-uh[:,None]*Y[:,0]-du[:,a,None]*Y[:,1+j]-du[:,j,None]*Y[:,1+a])/u[:,None]
        kk,_,_,nn=curvature(self.s*Y)
        shift=2*(bb*self.rn[ids]-self.n[ids]@b)/self.s
        err=np.max(abs(kk-u[:,None]*st.k[ids]-shift[:,None]))
        for side in (0,1):
            y=Z[st.ids[ids,side],0];v2,_=coordinates(b,y)
            yy=(y-np.sum(y*y,axis=1)[:,None]*b)/v2[:,None]
            dq=self.s*(yy-Y[:,0]);sq=np.sum(dq*dq,axis=1);valid=sq>1.e-8
            value=2*np.sum(dq[valid]*nn[valid],axis=1)/sq[valid]
            if np.any(valid):err=max(err,np.max(abs(value-u[valid]*st.edge[ids[valid],side]-shift[valid])))
        if err>2.e-6:raise ArithmeticError('direct transformed six-jet/chord signs '+str(err))
        print('independent actual transformed principal curvatures and both ordered chords',err,flush=True)

    def state(self,b,deriv=False):
        ui,ai=coordinates(b,self.Xi);rho=self.mu/ui**2
        scale=1/np.sqrt(rho.sum());dscale=(rho/rho.sum())@(ai/ui[:,None])
        uq,aq=coordinates(b,self.X)
        lam=self.lam*(scale/uq[:,None])**2
        u,a=coordinates(b,self.x);bn=b@b
        off=2*(bn*self.rn-self.n@b)/self.s
        kap=self.r*(u[:,None]*self.k+off[:,None])/scale
        result=np.array([lam[:,0].min(),lam[:,1].max(),np.max(abs(kap[:,:2])),np.max(abs(kap[:,2:])),scale])
        if not deriv:return result
        ev=(lam-1.).ravel()
        ia=np.unique(np.r_[np.argsort(ev)[:10],np.argsort(-ev)[:10]])
        ii,jj=np.unravel_index(ia,lam.shape);sg=np.sign(ev[ia])
        dl=sg[:,None]*2*lam[ii,jj,None]*(dscale-aq[ii]/uq[ii,None])
        gv=kap.ravel()
        jp=np.unique(np.r_[np.argsort(gv)[:18],np.argsort(-gv)[:18]])
        im,jm=np.unravel_index(jp,kap.shape);sign=np.sign(gv[jp])
        db=2*(2*self.rn[im,None]*b-self.n[im])/self.s
        dg=sign[:,None]*(self.r*(self.k[im,jm,None]*a[im]+db)/scale-kap[im,jm,None]*dscale)
        return result,np.abs(ev[ia]),dl,np.abs(gv[jp]),dg

def exact_pole_margin(K,coef):
    # All tensor quintic position bases and both time interpolation laws are convex.
    # The rational 1-|b|_1 max|P|_1 bound is valid throughout the entire family.
    pmax=int(np.abs(K).sum(axis=-1).max())
    bmax=int(np.abs(coef).sum(axis=1).max())
    den=BDEN*int(DEN);num=int(den)-pmax*bmax
    if num<=0:raise ArithmeticError('ambient pole not excluded on the complete raw control hull')
    return [num,int(den)]

def model(data,nodes,B,trust,margin):
    size=len(nodes);m=len(data);ne=3*size;es=ne+2
    entries=[];rows=[];cols=[];rhs=[]
    def add(i,k,w,d,ep,r):
        first=len(rhs);nr=len(r)
        a=np.arange(first,first+nr)
        for ix in range(2):
            for j in range(3):
                rows.extend(a);cols.extend(np.full(nr,3*(k+ix)+j));entries.extend(w[ix]*d[:,j])
        for col,value in ep:
            rows.extend(a);cols.extend(np.full(nr,col));entries.extend(np.full(nr,value))
        rhs.extend(r)
    for i,st in enumerate(data):
        k,w=time_row(nodes,st.t);b=w@B[k:k+2]
        p,e,d,g,h=st.state(b,True)
        add(i,k,w,d,[(ne,-1.)],-e)
        add(i,k,w,d,[(es+i,-1.)],-e)
        add(i,k,w,h,[(ne+1,-1.)],margin-g)
    A=coo_matrix((entries,(rows,cols)),shape=(len(rhs),es+m)).tocsr()
    # At both ends no ambient coordinate changes, including the exact material witnesses.
    bounds=[(0,0)]*3+[(-trust,trust)]*(3*size-6)+[(0,0)]*3+[(0,None)]*(2+m)
    sol=linprog(np.r_[np.zeros(ne),1.,16.,np.full(m,.30/m)],A_ub=A,b_ub=rhs,bounds=bounds,method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    return sol.x[:ne].reshape(-1,3)

def price(data,nodes,B):
    hist=[]
    for st in data:
        k,w=time_row(nodes,st.t);hist.append(st.state(w@B[k:k+2]))
    hist=np.asarray(hist)
    e=np.maximum(1-hist[:,0],hist[:,1]-1);g=hist[:,2:4].max()
    summary=dict(metric=float(e.max()),mean_peak=float(e.mean()),geometry=hist[:,2:4].max(0).tolist(),
                 spectrum=[float(hist[:,0].min()),float(hist[:,1].max())],
                 scale_range=[float(hist[:,-1].min()),float(hist[:,-1].max())])
    return summary,hist

def merit(v):
    return v['metric']+.30*v['mean_peak']+16*max(0.,max(v['geometry'])-.9985)

def main():
    ctx.prec=173;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:np.load(p/n)
    f,base,parent,u,records,choice=material_bank(read)
    h=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    g=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    ts=f['time'];ix=int(h['shear_parent']);tau=float(g['section'])
    BA=Basis(points((79,87),.452),*SH,1);astar=area_and_gradient(base[0]/DEN,BA)
    QH=points((47,53),.219);H=reference(base,f,tau,c['time'],c['chart'][ix]/int(c['chart_denominator']),QH,
                                         g['layers']/int(g['denominator']),astar,BA)[0]
    chart=dict(layers=u['clock_layers'],nodes=u['clock_nodes'],denominator=int(u['denominator']))
    raw=np.vstack((points((45,51),.72),u['protected_focal_sites'],u['objective_peak_coordinates'].reshape(-1,2)))
    _,ixraw=np.unique(np.rint((raw%1)*1.e7).astype(int),axis=0,return_index=True);raw=raw[np.sort(ixraw)]
    fun=compiled();allrows=[];packs={};best=None
    for j in choice:
        gain=u['gains'][j];step=int(u['tested_steps'][j])
        K=parent+(gain[:,None,None,None]*u['unit_control_update']+128)//256
        rec=records['trials'][j];dn,dd=rec['raw_D']
        r=dn/(10*dd)*np.sqrt(astar/area_and_gradient(K[0]/DEN,BA))
        old=np.asarray(u['prices'][j]);hot=np.argsort(-np.maximum(1-old[:,0],old[:,1]-1.))[:9]
        tight=np.argsort(-old[:,2:4].max(1))[:8]
        nodes=np.unique(np.r_[np.linspace(0,1,26),ts[:4],tau,ts[138:143],u['held'][np.r_[hot,tight]]])
        check=np.unique(np.r_[nodes,u['held'][::3],(np.arange(66)+.591)/66,1.])
        data=[Station(mix(ts,t,K)/DEN,t,QH,H,raw,BA,r,f,c,ix,chart,astar,fun) for t in check]
        work=[s for i,s in enumerate(data) if s.t in nodes or i%4==1]
        B=np.zeros((len(nodes),3));baseline,hist=price(data,nodes,B);cur=baseline;logs=[];trust=.030
        for it in range(7):
            db=model(work,nodes,B,trust,min(.9985,max(baseline['geometry'])-.00008))
            chosen=None
            for a in (1.,.5,.25,.125):
                net=np.rint(BDEN*(B+a*db)).astype(np.int64)
                if np.any(net[[0,-1]]):raise ArithmeticError('ambient change touched endpoints')
                if int(np.abs(K).sum(axis=-1).max())*int(np.abs(net).sum(axis=1).max())>=BDEN*int(DEN):continue
                pole=exact_pole_margin(K,net);v,hh=price(data,nodes,net/BDEN)
                if merit(v)<merit(cur)-3.e-6 and (chosen is None or merit(v)<chosen[0]):
                    chosen=(merit(v),net,v,hh,a,pole)
            if chosen is None:
                trust*=.42
                if trust<.0015:break
                continue
            _,coef,cur,hist,alpha,pole=chosen;B=coef/BDEN
            logs.append(dict(iteration=it,step=alpha,**cur))
            print('physical conformal interior response on the selected supported world',j,it,alpha,cur,flush=True)
        net=np.rint(B*BDEN).astype(np.int64);pole=exact_pole_margin(K,net)
        out=dict(index=j,physical_step=step,original=rec,baseline=baseline,corrected=cur,
                 accepted=logs,pole_margin=pole,marked_class_pair_log_span=rec['class_pair_log_span'])
        gi=max(cur['geometry']);mer=merit(cur)+.8*rec['class_pair_log_span']
        if gi<1. and min(rec['signed'])>.3 and arb(rec['image_motion_lower'])>0:
            if best is None or mer<best[0]:best=(mer,len(allrows))
        packs['nodes_'+str(j)]=nodes;packs['maps_'+str(j)]=net;packs['prices_'+str(j)]=hist;packs['test_'+str(j)]=check
        allrows.append(out)
        print('selected spline and its exact normalized Mobius family',j,step,baseline,cur,pole,flush=True)
    selected=None if best is None else allrows[best[1]]['index']
    np.savez_compressed(o/'exact_end_fixed_special_conformal_maps_on_the_new_supported_full_spline_torus.npz',
                        **packs,selected=-1 if selected is None else selected,b_denominator=BDEN)
    report(o,'complete_physical_spectral_and_signed_normal_reach_prices_for_an_interior_ambient_conformal_correction.json',
           dict(harmonic_class='same marked matrix as its named supported raw world at every time',
                endpoints='identity at t=0 and 1',choice=choice,selected=selected,all=allrows))
if __name__=='__main__':main()
