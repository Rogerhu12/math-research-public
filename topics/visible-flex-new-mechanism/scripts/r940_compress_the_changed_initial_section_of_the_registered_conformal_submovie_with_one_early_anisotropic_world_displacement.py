"""Shorten the genuinely wider initial section of the selected time restriction with one coherent physical early deformation."""
from affine_conformal_rows import *
from next_anisotropic_torus import controls,net
from truthful_submovie import distance,pair_proof
from interval_material_anchors import exact_parameter
from endpoint_conformal_proof import moments,gauss10
from forward_bounds import I

def fade(t,a,end):
    z=np.clip((np.asarray(t)-a)/(end-a),0,1)
    return (1-z)**2*(1+2*z)

def init_data(K,ts,maps,proof,window):
    p=Path('previous');read=lambda n:np.load(p/n)
    f,source,_,_,_,_=receiver(read)
    u=read('feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')
    a=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    gs=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    BA=Basis(points((79,87),.452),*SH,1);astar=area_and_gradient(source[0]/DEN,BA);ix=int(a['shear_parent'])
    chart=dict(layers=u['clock_layers'],nodes=u['clock_nodes'],denominator=int(u['denominator']))
    q=points((49,55),.619);H=reference(source,f,float(gs['section']),c['time'],c['chart'][ix]/int(c['chart_denominator']),q,
                gs['layers']/int(gs['denominator']),astar,BA)[0]
    raw=np.vstack([points((51,57),.771),u['protected_focal_sites'],u['objective_peak_coordinates'].reshape(-1,2)])
    _,jj=np.unique(np.rint((raw%1)*1.e7).astype(np.int64),axis=0,return_index=True)
    hgrid=(25,29)
    g=dict(f=f,c=c,ix=ix,chart=chart,q=q,Hinv=np.linalg.inv(np.linalg.cholesky(H)),maps=maps,
           BA=BA,BG=Basis(raw[np.sort(jj)],*SH,2),BH=Basis(points(hgrid),*SH,1),hgrid=hgrid,fun=compiled(),astar=astar,
           D=float(arb(window['physical_initial_upper']).upper()),source=source)
    return g

def marker_bank(K,t,g):
    q=points((25,29));y,_=mapped(q,t,g['f'],g['c'],g['ix'],g['chart'])
    return Basis(y,*SH,0).jets(K/DEN)[:,0]

def field_marks(st,X,c):
    A=matrix(c);T=st.wa[:,1:3]@A.T;w0,_=coordinates(st.b,st.wa[:,0]@A.T)
    s=np.sqrt(st.g['astar']/np.mean(np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)/w0**2))
    x=X@A.T;w,_=coordinates(st.b,x)
    return s*(x-(x*x).sum(1)[:,None]*st.b)/w[:,None]

class Prefix:
    def __init__(self,K,ts,g,sel,wt,tail_ratio,end):
        self.a,self.b=sel;self.ts=ts;self.g=g;self.end=end;self.wt=wt
        ids=np.flatnonzero((ts>=ts[self.a])&(ts<=end))
        if len(ids)>28:ids=ids[np.unique(np.rint(np.linspace(0,len(ids)-1,28)).astype(int))]
        self.st=[Sheet(K[j]/DEN,ts[j],g) for j in ids]
        self.f=fade(ts[ids],ts[self.a],end)
        self.raw0=marker_bank(K[self.a],ts[self.a],g)
        term=Sheet(K[self.b]/DEN,ts[self.b],g)
        self.final=field_marks(term,marker_bank(K[self.b],ts[self.b],g),np.zeros(5))
        self.dbase=self.st[0].shape(np.zeros(5),False)[2].max()
        self.tail_ratio=tail_ratio
    def state(self,z,fresh=False,h_only=True):
        mm=[];gg=[];trace=[]
        for i,(st,w) in enumerate(zip(self.st,self.f)):
            v=st.shape(w*z,with_h=i==0,find=fresh)
            mm.append(v[0].ravel());gg.append(v[1].ravel())
            if i==0:diam=v[2].max()/self.dbase;eng=v[3]
        X=field_marks(self.st[0],self.raw0,z);D=self.g['D']*diam
        m=np.array([distance(X,self.final,wt,sg)/D for wt,sg in zip(self.wt,(1,-1))])
        return np.concatenate(mm),np.r_[np.concatenate(gg),self.tail_ratio]*diam,np.r_[D,-eng,-m]
    @staticmethod
    def merit(v):
        e,g,k=v;D,h,ns,nt=k
        return (D+.75*max(.341,e.max())+.19*h
                +30*max(0.,g.max()-.997)+25*max(0.,.303+max(ns,nt)))
    def solve(self):
        z=np.zeros(5);hist=[]
        for it in range(6):
            base=self.state(z,True);old=self.merit(base)
            ids=[np.argsort(-base[0])[:42],np.argsort(-base[1])[:64],np.arange(4)]
            v=np.concatenate([x[i] for x,i in zip(base,ids)])
            def active(h):
                return np.concatenate([x[i] for x,i in zip(self.state(z+h),ids)])
            de=2.e-6;D=np.column_stack([(active(de*a)-active(-de*a))/(2*de) for a in np.eye(5)])
            A=[];rhs=[]
            for j in range(42):A.append(np.r_[D[j],-1.,0.,0.]);rhs.append(-v[j])
            for j in range(42,106):A.append(np.r_[D[j],0.,-1.,0.]);rhs.append(.997-v[j])
            for j in (108,109):A.append(np.r_[D[j],0.,0.,-1.]);rhs.append(-.303-v[j])
            objective=np.r_[D[106]+.19*D[107],.75,30.,25.]
            delta=linprog(objective,A_ub=A,b_ub=rhs,
                    bounds=[(-.025,.025)]*5+[(.341,None),(0,None),(0,None)],method='highs')
            if not delta.success:raise ArithmeticError(delta.message)
            found=None
            for gain in (1.,.5,.25,.125,.0625):
                cand=np.rint(Q*(z+gain*delta.x[:5]))/Q
                st=self.state(cand,False);score=self.merit(st)
                if score<old-1.e-6 and (found is None or score<found[0]):found=score,cand
            if found is None:break
            z=found[1];vv=self.state(z,True)
            hist.append([it,*z,*vv[-1],vv[0].max(),vv[1].max(),self.merit(vv)])
            print('real early support update',hist[-1],flush=True)
        return z,hist
