"""Move an actual physical metric against two admissible boundary-energy comparisons."""
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import eigh
import r939_differentiate_both_annular_dirichlet_energy_bounds_on_a_genuinely_rotated_spindle_and_localize_their_physical_stress as energy
import r939_fit_shape_changes_and_a_nonzero_rotation_of_the_true_upper_cap_on_four_registered_spheres_with_a_fixed_initial_metric as previous

phys=previous.phys

def eig(G,S):
    C=np.linalg.inv(np.linalg.cholesky(G));value,V=np.linalg.eigh(C@S@C.transpose(0,2,1))
    return value,C.transpose(0,2,1)@V

def joint(cache,c,initial,original,near,height,hard,op,gradient_test=False):
    U0,L0=initial;phase=cache.phase;tab=height.table(original['X'][:,2]);tb=height.table(near['X'][:,2])
    init=cache.solve(c);ratio,tests=energy.spectrum(init,U0,L0,cache,c,4)
    V=phys.move(original,tab,c,phase);Y=phys.move(near,tb,c,phase)
    initial_gram=previous.reads(original,V)['gram'];k=max(np.max(abs(V['K'])),np.max(abs(Y['K'])))
    testsum=[(a['branch'],a['value']) for a in tests]
    fd=None
    if gradient_test:
        combined=max(tests,key=lambda q:q['value']);g=combined['grad'];d=g/max(1.e-12,np.linalg.norm(g));v=combined['v']
        def Ray(R):
            if combined['branch']=='moving_dual':return v@R['L']@v/(v@U0@v)
            return v@L0@v/(v@R['U']@v)
        h=1.8e-6;num=(Ray(cache.solve(c+h*d))-Ray(cache.solve(c-h*d)))/(2*h);an=np.sum(g*d)
        fd=dict(analytic=an,finite=num,relative=abs(num-an)/max(1.e-10,abs(an),abs(num)),h=h)
        if abs(num-an)>2e-6 and fd['relative']>8e-5:raise RuntimeError(f'Physical boundary stress discrepancy: {fd}')
    loc=np.unique(np.r_[np.argsort(-np.max(abs(V['K']),axis=1))[:60],
                          np.argsort(-previous.norm(original['reference_I'],V)[0])[:130],
                          np.argsort(-np.linalg.norm(V['X'],axis=1))[:30],np.arange(0,len(V['X']),31)])
    high=np.unique(np.r_[np.argsort(-np.max(abs(Y['K']),axis=1))[:170],np.arange(0,len(Y['X']),max(1,len(Y['X'])//130))])
    oa=previous.subset(original,loc);na=previous.subset(near,high)
    aa=(tab[0][:,loc],tab[1][:,loc]);ba=(tb[0][:,high],tb[1][:,high])
    I=V['I'][loc];mu,P=eig(oa['reference_I'],I)
    def form(G):return -np.einsum('nijk,nk->nij',G['acc'],G['N'])
    vi=previous.subset(V,loc);yi=previous.subset(Y,high)
    kap,Q=eig(I,form(vi));kb,Qb=eig(yi['I'],form(yi))
    parts=[[],[],[],[]];e=2e-6
    for i in range(c.size):
        d=np.zeros_like(c);d.flat[i]=e
        sa=[phys.move(oa,aa,c+sg*d,phase) for sg in (1,-1)]
        sb=[phys.move(na,ba,c+sg*d,phase) for sg in (1,-1)]
        dG=(sa[0]['I']-sa[1]['I'])/(2*e)
        parts[0].append(np.einsum('nir,nij,njr->nr',P,dG,P))
        def bending(pair,lam,q):
            ds=(form(pair[0])-form(pair[1]))/(2*e);dI=(pair[0]['I']-pair[1]['I'])/(2*e)
            return np.einsum('nir,nij,njr->nr',q,ds,q)-lam*np.einsum('nir,nij,njr->nr',q,dI,q)
        parts[1].append(bending(sa,kap,Q));parts[2].append(bending(sb,kb,Qb))
        parts[3].append(np.einsum('ni,ni->n',vi['X'],(sa[0]['X']-sa[1]['X'])/(2*e))/np.linalg.norm(vi['X'],axis=1))
    A=[];b=[]
    def add(D,ub,tail):
        M=D.reshape(-1,c.size);A.append(np.c_[M,np.zeros(len(M))+tail]);b.append(np.asarray(ub).ravel())
    for t in tests:add(t['grad'].reshape(1,-1),[-t['value']],-1.)
    dG,dK,dKb,dR=[np.stack(v,axis=-1) for v in parts]
    for sg in (1.,-1.):
        add(sg*dG,np.maximum(initial_gram,.17)+op['metric_margin']-sg*(mu-1.),0.)
        add(sg*dK,np.maximum(op['curvature_target'],abs(kap))+op['curvature_margin']-sg*kap,0.)
        add(sg*dKb,np.maximum(op['curvature_target'],abs(kb))+op['curvature_margin']-sg*kb,0.)
    rad=np.linalg.norm(vi['X'],axis=1)
    add(dR,np.maximum(rad,op['radius'])+.00035-rad,0.)
    bound=np.broadcast_to(np.array(op['physical_bounds']),c.shape).ravel()
    trust=np.broadcast_to(np.array(op['trust']),c.shape).ravel();old=c.ravel()
    limits=np.c_[np.maximum(-trust,-bound-old),np.minimum(trust,bound-old)].tolist()
    lp=linprog(np.r_[np.zeros(c.size),1.],A_ub=np.vstack(A),b_ub=np.concatenate(b),bounds=limits+[(0,None)],method='highs')
    if not lp.success:return c,dict(message=lp.message,baseline=ratio,rate=0.,fd=fd)
    startcloud=phys.cloud(V['X'],V['N'],phys.hard_transform(*hard,height,c,phase),op['r'])
    maxball=max(d['depth'] for d in startcloud['ordered']);best=(ratio,0.);attempts=[]
    for scale in op['rates']:
        x=c+scale*lp.x[:-1].reshape(c.shape);strict=height.certificate(x)
        if min(strict)<.12:attempts.append(dict(scale=scale,positive=False));continue
        g=phys.move(original,tab,x,phase);n=phys.move(near,tb,x,phase);kow=max(np.max(abs(g['K'])),np.max(abs(n['K'])))
        gram=previous.reads(original,g)['gram'];cl=phys.cloud(g['X'],g['N'],phys.hard_transform(*hard,height,x,phase),op['r'])
        ok=bool(gram<=initial_gram+op['metric_margin'] and kow<=max(k,op['curvature_target'])+.0018 and
                cl['D']<=max(startcloud['D'],2*op['radius'])+.0008 and max(d['depth'] for d in cl['ordered'])<=max(maxball,.0002)+.00035)
        entry=dict(scale=scale,positive=True,geometry=ok,gram=gram,curvature=kow,cloud=cl)
        if ok:
            newratio,_=energy.spectrum(cache.solve(x),U0,L0);entry['ratio']=newratio
            if newratio<best[0]:best=(newratio,scale)
        attempts.append(entry)
    return c+best[1]*lp.x[:-1].reshape(c.shape),dict(baseline=ratio,initial_brackets=testsum,initial_gram=initial_gram,
           initial_curvature=k,epigraph=lp.fun,fd=fd,rate=best[1],ratio=best[0],attempts=attempts)
