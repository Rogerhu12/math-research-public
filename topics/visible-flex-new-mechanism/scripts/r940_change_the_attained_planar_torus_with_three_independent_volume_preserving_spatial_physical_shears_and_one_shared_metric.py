"""Move the attained frame-16 physical torus through a time-coupled field of three noncommuting exact world shears."""
import json
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import saved_signed_planar_gain_response as physical
import three_full_ambient_shear_jets as three
from attained_planar_field_before_three_physical_shears import ID,ZIP,GAIN_REPORT

one,win=physical.one,physical.win
OUT='three_nested_planar_world_shears_on_the_attained_frame_sixteen_torus.json'
PAR='retained_three_planar_world_fields_on_the_physical_frame_sixteen_torus.npz'
DEN=2**26


def program(table,knots,interp,trust,init,weights):
    laws=len(weights);nw=3*three.op.DIM;offset=len(knots)*nw;r=[];c=[];v=[];rhs=[]
    def add(t,line,b,slot,center=None):
        nz=np.flatnonzero(line)
        for j,w in interp(t,knots):
            r.extend([len(rhs)]*len(nz));c.extend(j*nw+nz);v.extend(w*line[nz])
        if slot is not None:r.append(len(rhs));c.append(offset+slot);v.append(-1.)
        if center is not None:r.append(len(rhs));c.append(offset+1+laws+center[0]);v.append(-center[1])
        rhs.append(-float(b))
    for t,gram,law,geom in table:
        for A,b,slot in gram+geom:
            for row,y in zip(A,b):add(t,row,y,slot)
        if law is not None:
            h,J=law
            for k in range(laws):
                for s in (-1.,1.):add(t,s*J[k],s*h[k],1+k,(k,s))
    n=offset+1+2*laws;support=[(-init,init)]*nw+[(-trust,trust)]*(offset-nw)
    opt=linprog(np.r_[np.zeros(offset),1.,weights,np.zeros(laws)],
        A_ub=coo_matrix((v,(r,c)),shape=(len(rhs),n)).tocsr(),b_ub=rhs,
        bounds=support+[(0,None)]*(1+laws)+[(None,None)]*laws,method='highs')
    info=dict(status=int(opt.status),rows=len(rhs),weights=weights,initial_radius=init,radius=trust,message=opt.message)
    if not opt.success:return None,info
    info.update(peak=opt.x[offset],intrinsic_ranges=(2*opt.x[offset+1:offset+1+laws]).tolist())
    return np.rint(opt.x[:offset].reshape(len(knots),3,three.op.DIM)*DEN).astype(np.int64),info


def solve(d,continuation=None):
    area_enabled=getattr(three,'INCLUDE_PHYSICAL_AREA',False)
    def laws_at(X,T,axes,derivative,s):
        if area_enabled:return three.actual_laws(X,T,axes,derivative,physical_scale=s)
        return three.actual_laws(X,T,axes,derivative)
    source,archive=(ID,ZIP) if continuation is None else (continuation.ID,continuation.ZIP)
    prev,ico,inherited,oldjets,prior_motion,data,memo,frames,fields,rawclock=physical.reopen(d,source,archive)
    const=d.read(physical.OUT);stopped=d.read(GAIN_REPORT)
    if not const['finished'] or not stopped['finished'] or stopped['selected'] is not None or const['selected'] is None:raise ArithmeticError('the actual latest field changed')
    row=const['trials'][const['selected']];frame=row['frame'];ct=int(row['gain_numerator'])
    with np.load(d.previous/physical.PAR) as z:
        base=z['controls'].copy();clock=z['clock'].copy();den=int(z['denominator'])
        if int(z['frame'])!=frame or den!=physical.DEN*physical.GAIN or not np.array_equal(rawclock,clock) or str(z['target'].item())!=memo['held']:raise ArithmeticError('retained frame')
        if not np.array_equal(base,fields[np.flatnonzero(frames==frame)[0]]*ct):raise ArithmeticError('different physical coefficient gain')
    fr=physical.old.FRAMES[frame];axis=fr[0]/fr[1];frs=three.frames(fr);axes=[A/n for A,n in frs]
    def fixed(t,X,T):
        c=ico(t,base,clock)/den;g=win.local_values(X,axis,c,1)
        return X+g[...,0,None]*axis[0],T+(((T@axis[1:].T)@g[...,1:3,None])*axis[0])
    def afterjet(t,F):return win.jets(F,axis,ico(t,base,clock)/den)
    stage=None
    if continuation is not None:
        stage=continuation.Returned(d,ico,ct,frame,frs,ID)
        old_fixed=fixed;old_after=afterjet
        def fixed(t,X,T):return stage.tangents(t,*old_fixed(t,X,T))
        def afterjet(t,F):return stage.jets(t,old_after(t,F))
    def jet(t,B):
        F,s=oldjets(t,B);return afterjet(t,F),s
    for j,t in enumerate(d.times):d.pos[j],d.tang[j]=fixed(t,d.pos[j],d.tang[j])
    marks=[[win.directed_point(q,base[k],den,fr) for q in d.marks[k]] for k in (0,-1)]
    ends=[win.directed_point(q,base[-1],den,fr) for q in d.ends]
    earlier=prior_motion(base,frame,den);cap=(arb(earlier['diameter_upper'])/arb(d.ep['physical_s0'][0])).upper()
    if stage is not None:
        cap,marks,ends=stage.endpoints(cap,marks,ends)
        frs=continuation.select_frames(d.pos,d.tang);axes=[a/k for a,k in frs]
    extra_knots=[] if stage is None else np.r_[stage.knots,d.model.ts[[4,41,109,153,192,237,311,326]]]
    kn=np.unique(np.r_[d.knots,extra_knots,d.model.ts[[3,80,125,164,210,279,300,322,329,331]]]);zero=np.zeros((len(kn),3,three.op.DIM),np.int64)
    ep=lambda c:three.directed_endpoint(d,cap,marks,ends,frs,c,DEN)
    inc=ep(zero)
    if not inc['valid']:raise ArithmeticError('combined old true macros')
    radius=lambda v:np.nextafter(float((arb(v['D'])/10).upper()),np.inf)
    r=radius(inc);data2={}
    for t,X,T,P,F,s in data:
        X,T=fixed(t,X,T);F=afterjet(t,F)
        data2[float(t)]=(X,T,F,s)
    q=d.q;tt=d.times;spec=[]
    for j,t in enumerate(tt):
        e=np.linalg.eigvalsh(d.tang[j]@d.tang[j].swapaxes(1,2));spec.append([1-e[:,0].min(),e[:,1].max()-1])
    spec=np.array(spec);baseline=spec.max(0)
    if stage is None:
        if np.max(abs(baseline-row['held']))>3e-7:raise ArithmeticError(('different physical frame-16 tensor',baseline,row['held']))
    elif np.any(baseline>stage.sides+3e-7):raise ArithmeticError(('different three-shear field',baseline,stage.sides))
    # Every coarse time segment contributes its actual extremal low and high clock time.
    jj=set(np.arange(len(tt))[::11].tolist())
    for a,b in zip(kn,kn[1:]):
        ii=np.flatnonzero((tt>=a)&(tt<=b))
        if len(ii):jj.update(ii[np.argmax(spec[ii],axis=0)].tolist())
    jj.update(int(np.argmin(abs(tt-t))) for t in data2)
    S=dict(finished=False,selected=None,parent=source,parent_model=None if stage is None else stage.chosen,
        axes=[[a.tolist(),int(b)] for a,b in frs],frame=int(frame),gain=ct,reference=d.view['reference_sha'],baseline=baseline.tolist(),
        knots=kn.tolist(),endpoint=inc,checks=[],programs=[],trials=[]);save=lambda:d.fit.report(d.output,OUT,S)
    table=[];save()
    for j in sorted(jj):
        t=float(tt[j]);X=d.pos[j];T=d.tang[j];grams,_=three.dual_rows(X,T,axes,15);hh=None;geom=[]
        if t in data2:
            hx,ht,F,s=data2[t];h,J=laws_at(hx,ht,axes,True,s);hh=(h,J);geom=three.geometry(F,s,r,axes)
            if t in (min(data2),max(data2),sorted(data2)[len(data2)//2]):
                probe=.0017*np.cos(np.arange(3*three.op.DIM)*.781).reshape(3,-1);dh=2**-15
                a=[]
                for sg in (-1,1):
                    v,z=three.move(hx,ht,axes,sg*dh*probe)
                    a.append(laws_at(v,z,axes,False,s))
                test=(a[1]-a[0])/(2*dh);diff=np.max(abs(test-J@probe.ravel()))
                if diff>5e-7:raise ArithmeticError(('period or unmarked affinity derivative',t,diff))
                S['checks'].append([t,float(diff)]);save()
        table.append((t,grams,hh,geom))
    proposals=[]
    for trust,init,w in ((.003,.00015,[.09,.09,.6,.13]),(.007,.0004,[.2,.12,1.,.27]),(.012,.0008,[.25,.2,1.8,.5])):
        if not area_enabled:w=w[:3]
        field,rec=program(table,kn,d.parent.interpolate,trust,init,w);S['programs'].append(rec)
        if field is not None:proposals.append((len(S['programs'])-1,field))
        if proposals:np.savez_compressed(d.output/'computed_three_axis_spatial_world_fields.npz',programs=[j for j,_ in proposals],fields=np.stack([x for _,x in proposals]),knots=kn,denominator=DEN)
        save()
    if continuation is not None and hasattr(continuation,'extend_proposals'):
        continuation.extend_proposals(d,tt,kn,axes,jj,ico,baseline,proposals,S,DEN)
        save()
    cand=[zero];bounds=[inc];keys=[None]
    for j,f in proposals:
        for factor in (1,2,4,8,16):
            a=np.rint(f/factor).astype(np.int64)
            if any(np.array_equal(a,x) for x in cand):continue
            m=ep(a);S['trials'].append(dict(program=j,divisor=factor,endpoint=m))
            if m['valid']:cand.append(a);bounds.append(m);keys.append(len(S['trials'])-1)
    cf=[z/DEN for z in cand];rr=[radius(m) for m in bounds];scores=np.zeros((len(cf),2))
    extra=np.unique(np.r_[(np.arange(143)+.237)/143,(tt[3::13]+tt[2::13][:len(tt[3::13])])/2])
    WW=np.linalg.inv(np.linalg.cholesky(d.view['held_reference_tensor']));live=set(range(len(cf)));best=max(baseline)
    def price(j,t,X,T,prune):
        for k in list(live):
            if k==0:V=T
            else:_,V=three.move(X,T,axes,ico(t,cf[k],kn))
            lam=np.linalg.eigvalsh(V@V.swapaxes(1,2));score=np.array([1-lam[:,0].min(),lam[:,1].max()-1])
            scores[k]=np.maximum(scores[k],score)
            if k and prune and max(scores[k])>=best-1e-9:live.remove(k)
    for j,t in enumerate(extra):
        env=d.model.state(t)[0];q0,J,_=d.model.material(q,t,env)
        F,s=d.field(t,one.reg.Basis(q0,*one.reg.SH,2));X,T=inherited(t,F[:,0],WW@(s*(J@F[:,1:3])));X,T=fixed(t,X,T)
        price(j,t,X,T,False)
    best=max(best,max(scores[0]));idx=np.argpartition(spec.max(1),-min(30,len(tt)))[-min(30,len(tt)):]
    for j in np.r_[idx,np.setdiff1d(np.arange(len(tt)),idx)]:
        price(j,tt[j],d.pos[j],d.tang[j],True)
    if stage is not None and np.max(abs(scores[0]-stage.sides))>5e-7:raise ArithmeticError(('independent all-time saved coefficient check',scores[0],stage.sides))
    S.update(independent_baseline=scores[0].tolist(),grid=[len(tt),len(extra),len(q)])
    for k in range(1,len(cf)):S['trials'][keys[k]].update(sides=scores[k].tolist(),all_spectral_sites=k in live)
    save()
    gt=np.unique(np.r_[d.geoT,(np.arange(151)+.375)/151]);gc=np.zeros((len(cf),3))
    contact_price=getattr(three,'finite_contact_price',d.area.contact_price)
    for j,t in enumerate(gt):
        F,s=jet(t,d.gb)
        for k in list(live):
            Y=F if k==0 else three.jets(F,axes,ico(t,cf[k],kn))
            gc[k]=np.maximum(gc[k],contact_price(s*Y,rr[k]))
            if k and max(gc[k])>=1:live.remove(k)
    S['independent_geometry']=[len(gt),len(d.gb.x),gc[0].tolist()];save()
    for k in range(1,len(cf)):S['trials'][keys[k]].update(geometry=gc[k].tolist(),all_geometry=k in live)
    for k in sorted(live,key=lambda i:max(scores[i]),reverse=True):
        hh=[]
        for t,(X,T,F,s) in data2.items():
            x,U=three.move(X,T,axes,ico(t,cf[k],kn));hh.append(laws_at(x,U,axes,False,s))
        R=np.ptp(hh,axis=0).tolist()
        if not k:S['baseline_intrinsic_ranges']=R;continue
        S['trials'][keys[k]]['intrinsic_ranges']=R
        if max(scores[k])<best-1e-9:
            S['selected']=keys[k];best=max(scores[k])
            np.savez_compressed(d.output/PAR,weights=cand[k],knots=kn,denominator=DEN,axes=np.array([f[0] for f in frs]),
                axis_denominators=[f[1] for f in frs],parent_gain=ct,parent_frame=frame,world=source,target=d.view['reference_sha'])
        save()
    S['finished']=True;save()
    print('three composed physical shears on the attained registered torus',S['grid'],S['independent_baseline'],S['independent_geometry'],S['selected'],
          None if S['selected'] is None else S['trials'][S['selected']],'baseline laws',S.get('baseline_intrinsic_ranges'),flush=True)


if __name__=='__main__':
    one.ID,one.ZIP=ID,ZIP
    one.main(joint=solve,only_inputs=True)
