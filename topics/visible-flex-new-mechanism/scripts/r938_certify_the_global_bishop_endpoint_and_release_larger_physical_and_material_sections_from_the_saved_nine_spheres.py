"""Recover the first Bishop endpoint catalog, certify the selected endpoint, and use new section directions."""
import json
from pathlib import Path
import sys
import numpy as np
from flint import arb, arb_mat, ctx
import r938_distribute_the_true_bishop_bend_through_both_arms_and_move_nonround_sections_on_the_entire_sphere_movie as b


def endpoint_certificate(n):
    ctx.prec=105
    x=lambda n: arb(str(n))
    a=x('1.005');R=x('2.04');theta=x('2.14');e=x('.0002');w=x('4.67')
    L=R*theta/(1-e);mid=a+1+x('.012')-R*theta.sin()-x('.30')*theta.cos()
    cut=mid+L+x('.30');h=cut/n;pi=arb.pi()
    def step(v):
        if v<0:return arb(0)
        if v>1:return arb(1)
        assert v>=0 and v<=1
        return v**3*(10-15*v+6*v*v)
    ks=[];gs=[]
    for i in range(n):
        s=h*(2*i+1)/2; z=(s-mid)/L
        k=step(z/e)*step((1-z)/e)/R
        chi=1-step((s-x('.78')*w)/(x('.22')*w))
        ks.append(k);gs.append(chi*(1-a*k))
    half=h*sum(gs);m=x('.78')*w*(1-a/R)
    assert half>m
    # g=(1-ak)*chi has TV<=1+2a/R<2 on each half. This gives the
    # same midpoint error bound for a full integral and a prefix through a cell midpoint.
    phase_error=pi*2*h/m
    turn_error=h*2/R+(theta+h*2/R)*(phase_error+pi*h/(4*m))
    tiperr=(cut+a+x('.0041'))*turn_error+cut*h/(2*R)+x('.0041')
    tips=[];eye=arb_mat([[1,0,0],[0,1,0],[0,0,1]])
    for side in [-1,1]:
        F=arb_mat([[0,1,0],[0,0,1],[1,0,0]]);C=arb_mat([[0],[0],[0]])
        mass=arb(0)
        for i in range(n):
            ratio=(mass+gs[i]*h/2)/half
            ph=pi/2*(1+side*ratio)
            c,d=ph.cos(),ph.sin();u=side*h*ks[i]
            M=arb_mat([[0,-c,-d],[c,0,0],[d,0,0]])
            C+=side*h*arb_mat([[F[j,0]] for j in range(3)])
            F=F*(eye+u.sin()*M+(1-u.cos())*(M*M))
            mass+=h*gs[i]
        tips.append(C+side*a*arb_mat([[F[j,0]] for j in range(3)]))
    chord=sum((tips[1][j,0]-tips[0][j,0])**2 for j in range(3)).sqrt()
    q=chord-2*tiperr
    assert q>x('8.15') and (q-x('2.951'))/2>x('2.59') and (q-x('8.06'))/2>x('.045')
    out=dict(n=n,half_mass=str(half),rotation_error=str(turn_error),single_tip_error=str(tiperr),
        discrete_chord=str(chord),true_terminal_chord_lower=str(q),initial_polar_chord_upper=2.951,initial_diameter_upper=8.06,
        material_lower=str((q-x('2.951'))/2),hausdorff_lower=str((q-x('8.06'))/2))
    print('BISHOP_CERT',json.dumps(out),flush=True);return out


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2])
    old=json.loads(Path('previous/summary.json').read_text())
    selected=min(old['screen'],key=lambda z:z['score'])
    assert selected['width']==4.67 and selected['angle']==1
    p=b.Phase(4.67,np.pi);times=np.linspace(0.,1.,9)
    # These extend outside the three old windows and include the second angular frequencies.
    keys=[(kind,c,2.45,m,t) for t in [0,1] for kind in ['w','z','a','s']
           for c in [-2.35,0,2.35] for m in ([0,1,-1,2,-2] if kind in ['w','z'] else [0,1,-1])]
    whole=b.Trial(p,times,keys);train=b.Trial(p,times[::2],keys);ctrl=np.zeros(len(keys))
    d0=old['initial_diameter'];result=dict(previous_selected=selected,prior_working=old['baseline'],
        certificate=endpoint_certificate(cfg['rigorous_steps']),new_steps=[],keys=keys,times=times.tolist())
    def enc(v):
        if isinstance(v,np.generic):return v.item()
        raise TypeError(str(type(v)))
    def save():
        (out/'summary.json').write_text(json.dumps(result,indent=2,default=enc)+'\n')
    save()
    work=b.measure(whole,ctrl,cfg['guard'],.183,p,d0)
    for it in range(cfg['stages']):
        s,u=b.layout(*cfg['training'],.237+.131*it,p)
        step,old_err,lp=b.action(train,ctrl,s,u);best=work['error'];use=None;rows=[]
        for amp in [.92,.41,.16,.055,.017]:
            cc=ctrl+amp*step;z=b.measure(whole,cc,cfg['guard'],.183,p,d0)
            feasible=(z['chart_derivative_bound']<.82 and max(z['normal_balls'])<2e-7 and
                      .1*z['diameter_upper']*z['curvature']<.995 and selected['macro']>.3*z['diameter_upper'])
            rows.append([amp,z['error'],z['curvature'],z['normal_balls'],z['diameter_upper'],bool(feasible)])
            if feasible and z['error']<best-1e-8:best=z['error'];use=cc,z
        if use is not None:ctrl,work=use
        rec=dict(stage=it,old_error=old_err,lp=lp,all_amplitudes=rows,accepted=use is not None,
                 accepted_error=work['error'],step=step.tolist(),controls=ctrl.tolist())
        result['new_steps'].append(rec);save()
        print('BISHOP_SECTION_STEP',json.dumps({k:v for k,v in rec.items() if k not in ['controls','step']},default=enc),flush=True)
    result['held']=[b.measure(whole,ctrl,lay,sh,p,d0) for lay,sh in zip(cfg['held'],[.193,.471])]
    result['controls']=ctrl.tolist(); result['poles']=[q.poles()[0].tolist() for q in whole.units]
    print('BISHOP_SECTION_HELD',json.dumps([{k:v for k,v in z.items() if k!='frames'} for z in result['held']],default=enc),flush=True);save()
    np.savez_compressed(out/'recover.npz',controls=ctrl,keys=np.array(keys),times=times,width=p.w,angle=p.angle,poles=np.array(result['poles']))

if __name__=='__main__':main()
