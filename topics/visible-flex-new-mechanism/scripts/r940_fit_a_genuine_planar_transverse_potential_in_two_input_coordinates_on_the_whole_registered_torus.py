"""Move the physical torus with a compact planar shear potential on both transverse coordinates."""
from pathlib import Path
import inspect
import numpy as np
from flint import arb
from scipy.optimize import linprog

import actual_transverse_world_shear as one
import true_two_component_transverse_shear as old
import planar_shear_full_gram as op
from signed_directed_quaternion_support import quadratic as signed_quadratic
from returned_fractional_shear_torus_before_the_planar_potential import ID,ZIP,OUT as PRIOR_OUT

OUT='global_planar_shear_potentials_on_the_two_input_coordinates_of_the_actual_volume_preserving_torus.json'
PAR='retained_two_input_planar_world_shear_and_material_and_physical_clocks.npz'
DEN=2**26


def solve(d):
    prev=d.read(PRIOR_OUT);bind=d.read('bound_complete_physical_parent.json')
    if bind['run']!=ID or bind['sha256']!=ZIP or not prev['finished']:raise ArithmeticError('wrong returned fractional shear world')
    oldframe=None
    if prev['selected'] is not None:
        with np.load(d.previous/one.PAR) as z:
            oldframe=int(z['frame']);oldC=z['coefficients'].copy()
            if (z['target'].item()!=d.view['reference_sha'] or int(z['denominator'])!=one.DEN or
                not np.array_equal(z['knots'],d.knots) or oldframe!=prev['trials'][prev['selected']]['frame']):
                raise ArithmeticError('different fractional shear controls')
    def ico(t,C,kn):
        return sum(w*C[j] for j,w in d.parent.interpolate(float(t),kn))
    def inherited(t,X,T):
        if oldframe is None:return X,T
        ax=old.FRAMES[oldframe][0][0]/old.FRAMES[oldframe][1];c=ico(t,oldC,d.knots)/one.DEN
        return X+old.values(oldframe,X,c,0),T+(T@ax)[...,None]*old.values(oldframe,X,c,1)[...,None,:]
    def fulljets(t,B):
        F,s=d.field(t,B)
        return (F if oldframe is None else old.jets(oldframe,F,ico(t,oldC,d.knots)/one.DEN)),s
    if oldframe is not None:
        for j,t in enumerate(d.times):
            d.pos[j],d.tang[j]=inherited(t,d.pos[j],d.tang[j])
        for k in (0,-1):
            d.marks[k]=np.array([old.directed_xyz(a,oldC[k],one.DEN,oldframe) for a in d.marks[k]],object)
        d.ends=np.array([old.directed_xyz(a,oldC[-1],one.DEN,oldframe) for a in d.ends],object)
    rawcap=d.Draw
    if oldframe is not None:
        rawcap+=sum(((arb(int(a))**2+arb(int(b))**2).sqrt() for a,b in oldC[0].T),arb(0))/(6*one.DEN)
    def motion(C,fr):
        D=rawcap+(arb(int(max(0,C[0].max())))-int(min(0,C[0].min())))/DEN
        A=[np.array([op.directed_point(x,C[k],DEN,old.FRAMES[fr]) for x in d.marks[k]],object) for k in (0,-1)]
        signs=[]
        for row,sig in zip(d.ep['signed'],(1,-1)):
            ids=[d.labels.index(j) for j in row['labels']]
            a,b,t=signed_quadratic(A[0][ids].tolist(),A[1][ids].tolist(),dict(sign=sig,labels=list(range(len(ids))),weights=row['weights']))
            if not b>0:return dict(valid=False)
            # Complete the square on the positive interval of allowed relative scales.
            if t/b<d.sl:v=a+b*d.sl**2-2*t*d.sl
            elif t/b>d.su:v=a+b*d.su**2-2*t*d.su
            else:v=a-t*t/b
            signs.append((v.sqrt()/D).lower() if v>0 else arb(0))
        v=op.directed_point(d.ends[1],C[-1],DEN,old.FRAMES[fr])-op.directed_point(d.ends[0],C[-1],DEN,old.FRAMES[fr])
        img=(arb(d.ep['physical_s0'][0])*(d.sl*(v@v).sqrt()-D)/2).lower()
        return dict(valid=bool(min(signs)>arb(3)/10 and img>0),signed=list(map(str,signs)),image=str(img),diameter_upper=str((d.s0*D).upper()))
    data=[]
    for t,(T,X,H),(F,s) in zip(d.ht,d.hdata,d.ge):
        X,T=inherited(t,X,T)
        data.append((float(t),X,T,d.parent.aff.Periods(T),F if oldframe is None else old.jets(oldframe,F,ico(t,oldC,d.knots)/one.DEN),s))
    hvals=np.array([d.parent.parent.coordinates(z[3].H) for z in data])
    center=(np.max(hvals,axis=0)+np.min(hvals,axis=0))/2
    h00=np.exp(center[0]);h01=center[1]
    htarget=np.array([[h00,h01],[h01,(1+h01*h01)/h00]])
    if not np.allclose(d.parent.parent.coordinates(htarget),center,rtol=0,atol=3.e-12):raise ArithmeticError("period coordinate convention")
    jj=np.unique(np.r_[np.arange(len(d.times))[::11],[np.argmin(abs(d.times-t)) for t in d.ht]])
    ii=np.arange(len(d.q))[::7]
    allj=np.arange(len(d.times));alli=np.arange(len(d.q))
    peak=np.zeros(2);hot=[]
    for j,T in enumerate(d.tang):
        ev=np.linalg.eigvalsh(T@T.swapaxes(-1,-2));ix=[int(np.argmin(ev[:,0])),int(np.argmax(ev[:,1]))]
        e=[1-ev[ix[0],0],ev[ix[1],1]-1];hot.append(ix);peak=np.maximum(peak,e)
    ii=np.unique(np.r_[ii,np.asarray(hot)[jj].ravel()])
    def floor(fr,jall,iall):
        axis=old.FRAMES[fr][0][0]/old.FRAMES[fr][1];result=0.;spot=None
        for j in jall:
            e=op.invariant_floor(d.tang[j,iall],axis);k=int(np.argmax(e))
            if e[k]>result:result=float(e[k]);spot=[float(d.times[j]),*d.q[iall[k]]]
        return [result,fr,spot]
    axes=sorted(floor(k,jj,ii) for k in range(len(old.FRAMES)))
    shortlist=sorted(floor(z[1],allj,alli) for z in axes[:5])
    S=dict(finished=False,selected=None,source=prev['source'],held=d.view['reference_sha'],
        parent_selection=prev['selected'],baseline=peak.tolist(),baseline_ranges=np.ptp(hvals,axis=0).tolist(),
        reference_period_center=center.tolist(),rough_axes=axes,full_axes=shortlist,trials=[])
    def save():d.fit.report(d.output,OUT,S)
    save();best=float(max(peak))
    allframes=[];allcontrols=[]
    def save_controls():
        np.savez_compressed(d.output/'every_full_planar_potential_proposal_at_the_actual_torus_time_nodes.npz',
            frames=np.array(allframes),fields=np.stack(allcontrols),clock=clock,denominator=DEN,
            source=prev['source'],target=d.view['reference_sha'])
    zero=np.zeros((len(data),op.DIM),np.int64);baseproof=motion(zero,0)
    if not baseproof['valid']:raise ArithmeticError('lost inherited endpoint witnesses')
    r=float(arb(baseproof['diameter_upper']).upper())/10;clock=np.array([v[0] for v in data])
    geom=[op.exposed_geometry(z[-2]) for z in data]
    def actual_sides(T):
        v=np.linalg.eigvalsh(T@T.swapaxes(-1,-2))
        return np.array([1-v[:,0].min(),v[:,1].max()-1])
    for flo,frame,_ in shortlist[:3]:
        if flo>=best-1.e-9:continue
        num,dd=old.FRAMES[frame];axis=num/dd
        co=np.zeros((len(data),op.DIM),np.int64);local=[]
        for n,(t,X,HT,P,F,s) in enumerate(data):
            j=int(np.argmin(abs(d.times-t)))
            if abs(d.times[j]-t)>5.e-13:raise ArithmeticError('missing actual period station from inherited world clock')
            widx=np.unique(np.r_[ii,np.asarray(hot[j])]);W=d.pos[j,widx];T=d.tang[j,widx]
            G=T@T.swapaxes(-1,-2);u,Q=np.linalg.eigh(G);hscore=np.maximum(1-u[:,0],u[:,1]-1)
            floor_here=float(op.invariant_floor(T,axis[0]).max())
            goal=max(floor_here+.00015,float(hscore.max())-.026,.006)
            ph=op.period_rows(HT,X,axis,P);dH=d.parent.parent.coordinates(P.H)-center
            step=2**-16;probe=np.cos(np.arange(op.DIM)*.721)/op.DIM
            if n in (0,len(data)//2,len(data)-1):
                Hfd=[d.parent.parent.coordinates(d.parent.aff.Periods(op.tangents(X,HT,axis,sg*step*probe)).H) for sg in (-1,1)]
                er=float(max(abs((Hfd[1]-Hfd[0])/(2*step)-ph@probe)))
                if er>1.e-7:raise ArithmeticError(('planar scalar H derivative on the true torus',er))
            a,b=geom[n]
            if n in (0,len(data)-1):S.setdefault('true_affine_normals',[]).append([frame,n,op.verify_normals(F[::max(1,len(F)//40)],axis)])
            normal=np.cross(F[:,1],F[:,2]);normal/=np.linalg.norm(normal,axis=1)[:,None]
            pk=[];bp=[]
            def add(z,val,c0,kind):
                line=np.r_[z,np.zeros(2)]
                if kind is not None:line[op.DIM+kind]=-1.
                pk.append(line);bp.append(float(z@c0-val))
            origin=np.zeros(op.DIM)
            for foot,v,other in [(p,w,None) for p,w in a]+[(p,None,q) for p,q in b]:
                den,base,dc,du,dv=op.numerator_rows(F[:,0],F[:,1:3],F[:,3:6],axis,normal,foot,v,other)
                k=(r/s)*(2 if other is not None else 1)/den
                for h,z in old.root_lines():
                    for sig in (-1,1):add(sig*k*dc-h*du-z*dv,1+sig*k*base-h-z,origin,None)
            period_cone=op.ConvexPeriods(HT,X,axis,htarget,origin,d.parent.aff.Periods)
            gap=period_cone.support_error(origin,htarget)
            if gap>3.e-7:raise ArithmeticError(("primal or dual support at its true origin",gap))
            S.setdefault("period_support_gap",[]).append([frame,n,gap])
            c=np.zeros(op.DIM);selected=c.copy();bestloc=float(hscore.max()+.12*np.max(abs(dH)))
            active=np.argsort(hscore)[-38:]
            for it in range(3):
                for grad,val,kind in period_cone.rows(c):add(grad,val,c,kind)
                for i in active:
                    for grad,val in op.spectral_rows(W[i],T[i],axis,c,goal):add(grad,val,c,0)
                lim=.004 if n==0 else .032
                sol=linprog(np.r_[np.zeros(op.DIM),1.,.12],A_ub=pk,b_ub=bp,bounds=[(-lim,lim)]*op.DIM+[(-.20,.8),(0.,.7)],method='highs')
                if not sol.success:break
                c=sol.x[:op.DIM];trial=op.tangents(W,T,axis,c);v=np.linalg.eigvalsh(trial@trial.swapaxes(-1,-2))
                excess=np.maximum(1-v[:,0],v[:,1]-1);active=np.argsort(excess)[-38:]
                for g in (1.,.5,.25,.125):
                    cc=np.rint(g*DEN*c)/DEN
                    e=max(actual_sides(op.tangents(W,T,axis,cc)))
                    hc=d.parent.parent.coordinates(d.parent.aff.Periods(op.tangents(X,HT,axis,cc)).H)
                    if e+.12*np.max(abs(hc-center))<bestloc-2.e-8:
                        chk=d.area.contact_price(s*op.jets(F,axis,cc),r)
                        if max(chk)<1:bestloc=float(e+.12*np.max(abs(hc-center)));selected=cc.copy()
            co[n]=np.rint(DEN*selected).astype(np.int64)
            local.append([t,float(hscore.max()),goal,bestloc,int(np.count_nonzero(co[n]))])
        allframes.append(frame);allcontrols.append(co.copy());save_controls()
        S.setdefault('node_comparisons',[]).append([frame,local]);save()
        for ndiv in (1,2,4,8,16):
            C=np.rint(co/ndiv).astype(np.int64);mark=motion(C,frame)
            pp=np.zeros(2);ft=0;row=dict(frame=frame,divisor=ndiv,marks=mark)
            S['trials'].append(row)
            if not mark['valid']:continue
            for j,t in enumerate(d.times):
                g=ico(t,C,clock)/DEN
                pp=np.maximum(pp,actual_sides(op.tangents(d.pos[j],d.tang[j],axis,g)));ft+=1
                if max(pp)>=best-1.e-9:break
            row.update(held=pp.tolist(),times=ft);save()
            if ft!=len(d.times) or max(pp)>=best-1.e-9:continue
            rad=float(arb(mark['diameter_upper']).upper())/10;gc=np.zeros(3);gt=0
            for t in d.geoT:
                F,s=fulljets(t,d.gb);F=op.jets(F,axis,ico(t,C,clock)/DEN)
                gc=np.maximum(gc,d.area.contact_price(s*F,rad));gt+=1
                if max(gc)>=1:break
            row.update(geometry=gc.tolist(),geometry_times=gt);save()
            if gt!=len(d.geoT) or max(gc)>=1:continue
            hs=[d.parent.parent.coordinates(d.parent.aff.Periods(op.tangents(X,T,axis,C[n]/DEN)).H)
                for n,(t,X,T,P,F,s) in enumerate(data)]
            row['actual_period_ranges']=np.ptp(hs,axis=0).tolist()
            best=float(max(pp));S['selected']=len(S['trials'])-1
            np.savez_compressed(d.output/PAR,frame=frame,clock=clock,controls=C,denominator=DEN,
                parent_selection=prev['selected'] if prev['selected'] is not None else -1,source=prev['source'],target=d.view['reference_sha'])
            save()
    S['finished']=True;save()
    print('actual planar volume-preserving potential on the inherited torus',S['baseline'],S['selected'],
        S['trials'][S['selected']] if S['selected'] is not None else None,flush=True)


if __name__=='__main__':
    one.ID,one.ZIP=ID,ZIP
    one.main(joint=solve)
