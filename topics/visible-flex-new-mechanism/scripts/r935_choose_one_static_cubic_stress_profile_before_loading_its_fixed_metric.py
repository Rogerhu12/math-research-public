"""A static search for the original second-frequency root and its genuine cubic coefficient."""
import numpy as np
from r935_select_a_new_bernstein_meridian_by_its_twofold_ground_mode_and_cubic_stress import ground,particular,us


def measure(c,d,n,q,fit_n,fit_quad,check):
    mod=ground(c,d,n,q)
    if mod is None:
        return dict(parameters=[c,d],bracket=False)
    w=particular(mod,fit_n,fit_quad,check)
    eig=w['mode4_eigenvalues'];mneg=sum(x<0 for x in eig)
    gap=min(abs(x) for x in eig)
    return dict(parameters=[c,d],bracket=True,model=mod,particular=w,negative_observed_fourth=mneg,
                absolute_observed_fourth_gap=gap)


def design(old,cfg,pay,study,checkpoint):
    baseline={**old,'control_fractions':[1/3,2/3],'U_bernstein':[old['b'],(2*old['b']+1)/3,(old['b']+2)/3,1.],
             'U_power':[old['b'],0.,1-old['b']]}
    # Original calibration comes directly from the official parent. Only its previously unmeasured separated cubic is evaluated.
    history=study['descriptor_search'];tests=study['observed_opposite_cubic_edges']
    study['original_stored_quartic_and_new_cubic']=[baseline,None];checkpoint()
    old_cubic=pay('new regular fourth-mode meridian solve on the restored original material',
                  lambda:particular(baseline,*cfg['fine'][2:]))
    study['original_stored_quartic_and_new_cubic'][1]=old_cubic;checkpoint()
    memo={};eligible=[]
    def read(x,y,r):
        k=(float(x),float(y),tuple(r))
        if k not in memo:
            try:
                v=pay('new static positive meridian, ground root, nonresonant particular and both cubic tests',
                      lambda:measure(float(x),float(y),*r))
            except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                v=dict(parameters=[float(x),float(y)],bracket=False,error=repr(ex))
            memo[k]=v
            v['resolution']=list(r)
            history.append(v);checkpoint()
            if v.get('bracket') and v['absolute_observed_fourth_gap']>cfg['gap_cutoff']:eligible.append(v)
        return memo[k]
    coarse=cfg['coarse'];lattice={}
    for i,x in enumerate(cfg['axis_one']):
        for j,y in enumerate(cfg['axis_two']):
            if x==1/3 and y==2/3:continue
            lattice[i,j]=read(x,y,coarse)
    def comparable(r,v):
        return (r.get('bracket') and v.get('bracket') and r['negative_observed_fourth']==v['negative_observed_fourth']
                and min(r['absolute_observed_fourth_gap'],v['absolute_observed_fourth_gap'])>cfg['gap_cutoff'])
    def val(r):return r['particular']['cubic']
    # Continuity of every true spectral branch is not inferred from finitely many signed samples.
    crosses=[]
    for (i,j),L in lattice.items():
        for ij in ((i+1,j),(i,j+1)):
            if ij in lattice:
                R=lattice[ij]
                if comparable(L,R) and val(L)*val(R)<=0:crosses.append((L,R))
    for L,R in crosses[:cfg['edge_budget']]:
        t=[L['parameters'],R['parameters']]
        for _ in range(cfg['edge_steps']):
            p=(np.asarray(L['parameters'])+np.asarray(R['parameters']))*.5;v=read(*p,coarse)
            if not comparable(L,v) or not comparable(v,R):
                t.append('observed fourth-mode spectral change');break
            if val(L)*val(v)<=0:R=v
            else:L=v
        tests.append([t,L['parameters'],R['parameters']]);checkpoint()
    def objective(r):
        w=r['particular']
        return abs(w['cubic'])+cfg['residual_weight']*w['normalized_zz_second_residual']+cfg['gap_penalty']/r['absolute_observed_fourth_gap']
    if not eligible:raise ValueError('none of the new designs resolved a sign bracket and fourth-mode gap')
    candidates=sorted(eligible,key=objective)
    fine=[]
    for cand in candidates[:cfg['finalists']]:
        c,d=cand['parameters'];h=read(c,d,cfg['fine'])
        if comparable(cand,h):fine.append(h)
    if not fine:raise ValueError('no new finite design remained regular at the refined resolution')
    winner=min(fine,key=objective);c,d=winner['parameters']
    final=read(c,d,cfg['last'])
    if not comparable(winner,final):raise ValueError('chosen new design lost its observed fourth-mode spectral gap')
    study['selected']=final;checkpoint()
    return final,study
