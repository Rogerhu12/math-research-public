"""Jointly choose a macro mark and a distinct low latitude on the actual paired Hu caps."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy.interpolate import PchipInterpolator

import r940_turn_the_actual_elliptic_hu_displacement_peak_toward_the_normal_allowed_by_the_common_metric_and_both_rims as world


def solve(context):
    c=context
    tube=c['tube']
    H=c['H']
    floor=c['floor']
    old=world.old
    report=dict(candidates=[],physical_trials=[],attained=[],independent=[])
    output=c['out']/'distinct-material-macro-and-low-collar-on-the-centrally-opposite-hu-caps.json'
    def save():
        tmp=output.with_suffix('.partial')
        tmp.write_text(json.dumps(report,separators=(',',':')))
        tmp.replace(output)
    radii=c['rs']
    targets=[]
    counts=dict(total=0,macro=0,center_and_paths=0,paired_normals=0)
    dirs=c['dirs']
    phase=np.arange(40)*2*np.pi/40
    for r in radii:
        for j in range(16):
            x,n,K,tr=c['foot'](c['first'][r][-1],j)
            n*=c['flag']
            tr*=c['flag']
            yp,np0,*_=c['foot'](c['last'][r][-1],j)
            np0*=c['flag']
            gap,site=c['ct'].query(x)
            upper=c['path'][site]+.00069+2*.27*np.arcsin(min(.999999,(gap+.000003)/.54))
            best={}
            for length in (.83,.9,.98,1.08,1.2,1.34,1.49):
                yall=x+length*dirs
                counts['total']+=len(dirs)
                ok=(c['worst_rigid'](x,yall,c['goal'])>0)&(yall[:,2]>floor)&(yall[:,2]<1.4)
                ok&=(np.linalg.norm(yall[:,:2],axis=1)<1.06)&(np.linalg.norm(yall,axis=1)>tube+.002)
                counts['macro']+=int(ok.sum())
                for address in np.flatnonzero(ok):
                    y=yall[address];e=dirs[address]
                    path_over=float(np.max(np.linalg.norm(c['anchors']-y,axis=1)-upper))
                    if path_over>=0:continue
                    counts['center_and_paths']+=1
                    a,b=world.basis(e);m=-(n@e)
                    exact=m*e+np.sqrt(max(0.,1.-m*m))*(np.cos(phase)[:,None]*a+np.sin(phase)[:,None]*b)
                    # The bit distinguishes a possible elliptic peak from a generally different macro witness.
                    for peak,nn in [(False,np.vstack((np0,dirs[::8],world.unit(y)))),(True,exact)]:
                        if peak and (K<=1e-6 or (n@e)*tr<=0):continue
                        ds=np.vstack((y-c['fixed'],2*y))
                        foot=np.max(2*tube*abs(nn@ds.T)-(ds*ds).sum(1),axis=1)
                        center=np.linalg.norm(y+tube*nn,axis=1)-2*tube
                        roll=np.zeros(len(nn)) if y[2]>H else y[2]-floor-tube*(1-nn[:,2])
                        good=(center>=.00025)&(foot<0)&(roll>=0)
                        if not np.any(good):continue
                        counts['paired_normals']+=1
                        costs=.16*(1-nn@np0)+.10*np.maximum(0.,.03-center)+.005*length
                        k=int(np.argmin(np.where(good,costs,np.inf)))
                        macro=old.macro_test(x,y)
                        score=float(costs[k]+.18*max(0.,.835-macro)+.009*np.linalg.norm(y-yp))
                        if peak in best and score>=best[peak][0]:continue
                        best[peak]=(score,dict(r=float(r),j=j,initial=x.tolist(),old_end=yp.tolist(),old_normal=np0.tolist(),
                            target=y.tolist(),target_normal=nn[k].tolist(),translation=(y-yp).tolist(),macro=macro,
                            target_radius=float(np.linalg.norm(y)),center_clearance=float(center[k]),
                            path_excess=path_over,foot_excess=float(foot[k]),oriented_trial_peak=peak))
            targets.extend(best.values())
    report['enumeration']=counts
    chosen=[]
    for peak in (False,True):
        for score,q in sorted(targets,key=lambda v:v[0]):
            if q['oriented_trial_peak']!=peak:continue
            if any(v['r']==q['r'] and (v['j']-q['j'])%16 in (0,1,15) for v in chosen):continue
            chosen.append(q)
            if sum(v['oriented_trial_peak']==peak for v in chosen)>=3:break
    report['candidates']=chosen;save()
    print('SEPARATE MACRO MATERIAL POINT, ROLLING CENTER AND TRUE HARD PORTS',counts,chosen,flush=True)
    if not chosen:return
    rr=np.unique(np.r_[radii,np.linspace(.0015,1.059,36),c['rad'].breaks,.02,.43,.67,.85,1.02,1.045])
    first=c['build'](c['model'],c['metric'],0.,rr,32)
    end=c['build'](c['model'],c['metric'],1.,rr,32)
    speeds=np.array([np.linalg.norm(first[float(r)][0][1],axis=1).mean() for r in rr])
    tt=np.r_[0.,rr,1.06];ss=np.r_[speeds[0],speeds,speeds[-1]]
    unique,ids=np.unique(tt,return_index=True)
    primitive=PchipInterpolator(unique,ss[ids]).antiderivative()
    length=float(primitive(1.06)-primitive(0.))
    report['frozen_physical_depth_clock']=dict(r=unique.tolist(),speed=ss[ids].tolist(),length=length)
    def arc(r):return float((primitive(r)-primitive(0.))/length)
    def field(ctrl):
        r0=ctrl['candidate']['r'];rs=ctrl['low_ring']
        lo=arc(min(r0+.015,(r0+rs)/2));hi=arc(1.053);mid=arc(rs)
        amp=np.asarray(ctrl['low_translation']);bow=np.asarray(ctrl['bridge'])
        caches={}
        def blend(dep):
            if dep in caches:return caches[dep]
            s=arc(dep);sd=float(primitive(dep,1)/length);sdd=float(primitive(dep,2)/length)
            def chain(v):return np.array([v[0],v[1]*sd,v[2]*sd**2+v[1]*sdd])
            w=chain(old.cutoff(s,lo,hi))
            bump=1.-old.cutoff(s,lo,mid)[0] if s<mid else old.cutoff(s,mid,hi)[0]
            raw=-old.cutoff(s,lo,mid) if s<mid else old.cutoff(s,mid,hi)
            h=chain(np.r_[bump,raw[1:]])
            v=np.array([w[0]*(1.-w[0]),(1.-2*w[0])*w[1],(1.-2*w[0])*w[2]-2*w[1]**2])
            caches[dep]=(w,h,v)
            return w,h,v
        def transform(dep,z,sc,pivot,delta,rot):
            w,h,v=blend(dep)
            jets=world.apply(z,sc*w,pivot,np.zeros(3),rot)
            tran=sc*(w[:,None]*delta+h[:,None]*amp+v[:,None]*bow)
            jets[[0,1,3]]+=tran[:,None,:]
            return jets
        return transform
    def evaluate(data,base,t,ctrl,nu):
        return c['price'](data,base,t,ctrl,nu,field(ctrl))
    def penalty(v):
        return max(v['gram'],v['focus']-1,v['opposite']-1,v['same_cap']-1,v['fixed_rims']-1,
                   5*max(0.,tube-v['minimum_world_radius'])/tube,
                   5*max(0.,2*tube-v['minimum_outward_center_radius'])/tube,
                   3*max(0.,v['minz']-.269)/tube)
    work=[]
    for q in chosen:
        rr0=q['r'];p=end[rr0][-1][0,q['j']*2];delta=np.asarray(q['translation'])
        for twist in (-.25,0.,.25):
            rot=world.orient(np.asarray(q['old_normal']),np.asarray(q['target_normal']),twist)
            ctrl=dict(candidate=q,left=rr0+.01,right=1.053,axis_angle=rot.tolist(),twist=twist,bridge=[0.,0.,0.],
                      low_translation=[0.,0.,0.],low_ring=1.02)
            shape=field(ctrl);opts=[]
            for depth in rr:
                if depth<=rr0+.085 or depth>1.025:continue
                y=shape(float(depth),end[float(depth)][0],1.,p,delta,rot)[0]
                i=int(np.argmin(y[:,2]));z=y[i];h=float(np.clip(.252-z[2],-.38,0.))
                loss=abs(h)+2*max(0.,.38-np.linalg.norm(z[:2]))+.035*(depth-.72)**2
                opts.append((loss,float(depth),h))
            if not opts:continue
            _,ctrl['low_ring'],dh=min(opts)
            ctrl['low_translation']=[0.,0.,dh]
            v=evaluate(end,first,1.,ctrl,32);score=penalty(v)
            work.append((score,ctrl));report['physical_trials'].append(dict(control=ctrl,value=v));save()
    if not work:return
    score,ctrl=min(work,key=lambda w:w[0])
    def copy(u):return json.loads(json.dumps(u))
    for k,step in enumerate((.16,.08,.04,.02)):
        variants=[copy(ctrl)]
        for key in ('bridge','low_translation'):
            for i in range(3):
                for sg in (-1.,1.):
                    w=copy(ctrl);w[key][i]+=sg*step;variants.append(w)
        results=[]
        for w in variants:
            v=evaluate(end,first,1.,w,32);results.append((penalty(v),w,v))
        cand=min(results,key=lambda row:row[0]);score,ctrl,v=cand
        report['attained'].append(dict(step=k,control=ctrl,value=v,merit=score));save()
        print('TWO MATERIAL ROLES, REPAIRED WHOLE POSE',k,score,v['gram'],v['focus'],v['opposite'],flush=True)
    rr2=np.unique(np.r_[rr,np.linspace(.001,1.059,83),ctrl['low_ring'],ctrl['candidate']['r'],np.array(c['Plate'].SPANS).ravel()])
    W,A=c['get'](151);base=c['build'](W,A,0.,rr2,64)
    for t in (0.,.1,.21,.34,.47,.6,.71,.82,.93,1.):
        rows=c['build'](W,A,t,rr2,64);v=evaluate(rows,base,t,ctrl,64)
        report['independent'].append(dict(t=t,**v));save()
    audit=report['independent']
    print('INDEPENDENT TWO-SITE MOVING HU SPHERE',ctrl,
          {k:max(v[k] for v in audit) for k in ('gram','focus','opposite','same_cap','fixed_rims','maximum_radial_change')},
          {k:min(v[k] for v in audit) for k in ('minimum_world_radius','minimum_outward_center_radius','closest_antipodal')},
          audit[-1],flush=True)


if __name__=='__main__':world.main(sys.argv[1:],experiment=solve)
