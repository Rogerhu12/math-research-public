"""Change the returned full-box world using two coupled, marked harmonic character spectra and the same fixed tensor."""
import inspect,json
from pathlib import Path
import numpy as np
import seventh_physical_marked_area_mode as seven
import full_marked_character_box_direction as oldbox
from full_marked_character_box_direction import exchange,fit
from true_marked_complex_character_gram import spectrum,validate
from affine_conformal_rows import Periods
from selected_full_box_parent import PARENT,ZIP

FINAL='a_true_full_world_step_against_the_spectrum_of_the_harmonic_character_gram_and_the_fixed_metric.json'
AUDITS=[]


def metric_values(ref,shape):
    H=ref.at(fit.points(shape));T=np.pad(np.linalg.cholesky(H),((0,0),(0,0),(0,1)))
    P=Periods(T.reshape(*shape,2,3));X=np.zeros((len(T),3));b=np.zeros(3)
    return np.r_[spectrum(P,X,b),seven.mode(P,X,b)]


class Values(seven.WithMode):
    def periods(self,vs):
        old,J=super().periods(vs);X=self.g['BH'].jets(self.raw)[:,0]
        a,loads=spectrum(self.ph,X,self.b,True)
        rows=[self.bh.global_row([x,d[:,0],d[:,1]]) for x,d in loads]
        if len(AUDITS)<3 and (self.t==0 or self.t==1 or (.3<self.t<.72 and len(AUDITS)==1)):
            rng=np.random.default_rng(9414);coef=.1*rng.normal(size=(self.bh.B[0].shape[1],3))
            dx=self.bh.B[0]@coef;dt=np.stack([self.bh.B[j]@coef for j in (1,2)],axis=1).reshape(*self.hT.shape)
            AUDITS.append([float(self.t),*validate(self.ph,X,self.b,dx,dt)])
        return np.r_[old[:-1],a,old[-1]],np.vstack((J[:-1],rows,J[-1:]))


def world_values(K,ts,g,times,ref,shape):
    B=fit.Basis(fit.points(shape),*fit.SH,1);maps=g['maps'];out=[]
    for t in times:
        W=B.jets(fit.mix(ts,t,K)/fit.DEN);j=np.clip(np.searchsorted(maps['knots'],t,side='right')-1,0,len(maps['knots'])-2)
        u=np.clip((t-maps['knots'][j])/(maps['knots'][j+1]-maps['knots'][j]),0.,1.)
        b=((1-u)*maps['centers'][j]+u*maps['centers'][j+1])/int(maps['denominator'])
        P=Periods(W[:,1:3].reshape(*shape,2,3));out.append(np.r_[spectrum(P,W[:,0],b),seven.mode(P,W[:,0],b)])
    A=np.stack(out);goal=metric_values(ref,shape);difference=abs(A-goal)
    return dict(target=float(goal[-1]),initial=float(A[0,-1]),terminal=float(A[-1,-1]),range=float(np.ptp(A[:,-1])),
                maximum_error=float(difference[:,-1].max()),peak_time=float(times[np.argmax(difference[:,-1])]),
                gram_target=goal[:2].tolist(),gram_ends=A[[0,-1],:2].tolist(),gram_range=np.ptp(A[:,:2],axis=0).tolist(),
                gram_maximum_error=difference[:,:2].max(0).tolist(),gram_peak_times=times[difference[:,:2].argmax(0)].tolist())


def prepare_restore():
    code=inspect.getsource(oldbox.restore)
    code=exchange.replace_one(code,"'last_marked_character_receipt.json'","'returned_full_box_receipt.json'")
    code=exchange.replace_one(code,"'last_marked_character_directions.npz'","'returned_full_box_directions.npz'")
    code=exchange.replace_one(code,"period['parent']!=seven.RUN","period.get('direction_input_parent',period['parent'])!=old_parent")
    env={**oldbox.__dict__,'PARENT':PARENT,'ZIP':ZIP,'old_parent':oldbox.PARENT,'KEY':oldbox.FINAL}
    exec(compile(code,'restore-actual-full-box-with-certified-tables','exec'),env)
    return env['restore']


def restore_directions(p,nodes,K,ref):
    with np.load(p/'returned_full_box_directions.npz') as bank:
        if str(bank['previous_sha'])!=fit.digest(K) or str(bank['target_sha'])!=ref.sha:
            raise ArithmeticError('saved predecessor directions apply to a different world')
        old=bank['nodes'];D=bank['full_integrated_directions'][:2]
        if len(D)!=2:raise ArithmeticError('two previously completed physical LSMR directions required')
        i=np.clip(np.searchsorted(old,nodes,side='right')-1,0,len(old)-2)
        a=np.clip((nodes-old[i])/(old[i+1]-old[i]),0.,1.)
        interpolated=(1-a[None,:,None])*D[:,i]+a[None,:,None]*D[:,i+1]
    return list(interpolated),[dict(reused_previous_complete_LSMR=True,old=len(old),new=len(nodes))]


def assemble(p,step_count,reuse):
    from full_interpolated_box_minimax import full_direction
    from projected_harmonic_tensor_control_space import correction
    replace=exchange.replace_one
    r=inspect.getsource(correction)
    r=replace(r,'n=len(nodes);rh=8','n=len(nodes);rh=12')
    r=replace(r,'D[:,:,0]=directions[0];D[:,:,1]=directions[1]',
                'D[:,:,0]=directions[0];D[:,:,1]=directions[1];D[:,:,9]=directions[2]')
    r=replace(r,'rank=min(2,int','rank=min(5,int')
    r=replace(r,'        for k,w in sup.items():',
                '        for k,w in sup.items():\n            for j,i in ((8,-1),(10,-3),(11,-2)):\n                D[k,:,j]-=w*np.sign(h[i]-vref[i])*dh[i]/max(1e-15,np.linalg.norm(dh[i]))')
    rr=correction.__globals__.copy();exec(compile(r,'true-two-period-and-three-character-subspace','exec'),rr)
    s=inspect.getsource(fit.main)
    prepare=prepare_restore()
    s=replace(s,'    pre=np.unique(','    hot,hotnodes,hotspace=prepare(p,K,ts,qheld,ref)\n    pre=np.unique(')
    s=replace(s,'(np.arange(43)+.43)/43])','(np.arange(43)+.43)/43,hot])')
    s=replace(s,'qheld[np.argsort(-hotq)[:96]])))','qheld[np.argsort(-hotq)[:96]],hotspace)))\n    exchange.train_indices(qheld,q)')
    s=replace(s,'ts[peak_indices])))','ts[peak_indices],hotnodes)))')
    s=replace(s,'pre[np.asarray(additional,dtype=int)]])','pre[np.asarray(additional,dtype=int)],hot])')
    point="    vref=np.log(np.einsum('ij,jk,ik->i',vs,Hsmall,vs))"
    s=replace(s,point,"    dirs=CACHE['directions'];vs=np.vstack((vs,dirs/np.linalg.norm(dirs,axis=1)[:,None]))\n"+point+"\n    vref=np.r_[vref,metric_values(ref,g['hgrid'])]")
    s=replace(s," or hh[0]>=hb[0] or hh[1]>=hb[1]","")
    point='    trials=[];sel=None;ep=None'
    s=replace(s,point,"    wave_clock=np.unique(np.r_[gt[::3],ts[CACHE['ids']],0.,1.]);wave_base=world_values(K,ts,g,wave_clock,ref,(39,45))\n"+point)
    point="        old=stats(Y,ts,g,nextls,test,qheld,A,original_L)[0] if ref is not original else val"
    s=replace(s,point,"        v=world_values(Y,ts,g,wave_clock,ref,(39,45));u['harmonic_area_mode']=v\n"+
              point)
    s=replace(s,"if old['peak']>old_metric['peak']+1e-7 or hh[-1]>hb[-1]+1e-7:continue",
                "pass  # All harmonic and character diagnostics remain attached to the same physical trial.")
    if reuse:
        start=s.index('    for power,hweight,gweight in ((.5,1.45,.55),(3.,2.65,.95)):')
        stop=s.index('    dx,qp,qp_raw=correction',start)
        s=s[:start]+'    dirs,ls=restore_directions(p,nodes,K,ref)\n'+s[stop:]
    point='    dx,qp,qp_raw=correction'
    s=replace(s,point,"    allvars,cert=full_direction(rows,motion,nodes,vref,.0075);dirs.append(allvars);STATE['box']=cert\n"+point)
    old_loop="    for gain in ((.375,.1875,.09375,.046875,.0234375,.01171875) if continue_frozen else (1.,.5,.25,.125,.0625,.03125)):"
    new_loop="""    best_peak=before['peak']
    candidates=(('reduced',dx),('full_box',allvars),('half_mix',.5*(dx+allvars)))
    for gain,family,dx in ((a,k,v) for a in (.375,.1875,.09375,.046875,.0234375,.01171875) for k,v in candidates):"""
    s=replace(s,'raw=dict(**qp_raw,nodes=nodes,direction=dx,','raw=dict(**qp_raw,nodes=nodes,direction=dx,reduced_direction=dx.copy(),')
    s=replace(s,old_loop,new_loop)
    s=replace(s,"if not qp['feasible'] or abs(dx).max()<1e-9:break",
                "if not np.all(np.isfinite(dx)) or abs(dx).max()<1e-9:continue")
    start=s.index('        quick=stats(Y,ts,g,nextls,pre,')
    stop=s.index('        val=stats(Y,ts,g,nextls,test,',start)
    s=s[:start]+"""        quick=stats(Y,ts,g,nextls,pre,qheld,A,Lwide)[0]
        u=dict(gain=gain,direction_family=family,forecast=quick,margins=margins);trials.append(u)
        if quick['peak']>before['peak']+1e-5:continue
        hh=hscore(Y);u['period']=hh
"""+s[stop:]
    key="if k<1 and min(ss)>.3 and arb(end['image_motion'])>0:"
    s=replace(s,key,key[:-1]+" and val['peak']<best_peak:")
    s=replace(s,"world_sha=digest(Y));break",
                "world_sha=digest(Y),direction=dx.copy(),winning_direction_family=family);best_peak=val['peak']")
    s=replace(s,'info=dict(accepted_history=list(history),',"info=dict(mode_baseline=wave_base,mode_audit=CACHE['audit'],character_spectral_audits=AUDITS,full_physical_box=STATE['box'],accepted_history=list(history),")
    env={**fit.__dict__,**globals(),'prepare':prepare,'Values':Values,'CACHE':seven.CACHE,'full_direction':full_direction,
         'STATE':oldbox.STATE,'correction':rr['correction']}
    exec(compile(s,'complete-harmonic-character-gram-physical-movie','exec'),env)
    env['main']([seven.TAG+str(j).zfill(4) for j in range(1,step_count+1)],continue_frozen=True)


def main():
    from shutil import copyfile
    from directed_energy_pairs import integrate,distance
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    prev=json.loads((p/'returned_full_box_receipt.json').read_text())
    steps=8+int(prev['chosen'] is not None)
    assemble(p,steps,prev['chosen'] is None)
    rec=json.loads((o/seven.RECEIPT).read_text());chosen=rec['chosen'];cache=seven.CACHE
    result=dict(parent=PARENT,source=cache['source'],target=cache['target'],marked_knots=cache['ids'],
                initial_trial_integrals=cache['matrix_intervals'],initial_pair_ratios=cache['initial_pairs'],
                base_area_mode=rec['mode_baseline'],selected=chosen,character_spectral_audits=AUDITS,
                full_space_minimax=oldbox.STATE['box'])
    if rec['previous_world_sha']!=cache['source'] or rec['target_sha']!=cache['target']:raise ArithmeticError('changed source in the full spectral solver')
    if chosen is not None:
        with np.load(o/seven.RAW) as z:
            Y=fit.Projector().world(cache['K'],z['selected_ticks'])
            if fit.digest(Y)!=str(z['world_sha']):raise ArithmeticError('wrong selected physical tensor')
        mat,cnt=integrate([Y[k] for k in cache['ids']],o)
        result.update(final_world=fit.digest(Y),final_trial_integrals=[list(map(str,m)) for m in mat],
                      final_pair_ratios=[list(map(str,distance(m,mat[0]))) for m in mat[1:]],
                      final_counts=cnt,actual_trial=rec['trials'][chosen])
        for name,suff in ((seven.RECEIPT,'_receipt.json'),(seven.RAW,'_directions.npz')):
            copyfile(o/name,o/(seven.TAG+str(steps+1).zfill(4)+suff))
    fit.report(o,FINAL,result)
    print('full registered metric and coupled harmonic measure spectra',result,flush=True)


if __name__=='__main__':main()
