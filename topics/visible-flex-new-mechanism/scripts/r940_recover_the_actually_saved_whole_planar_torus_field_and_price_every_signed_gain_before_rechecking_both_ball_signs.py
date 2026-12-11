"""Move the physical torus with a compact planar shear potential on both transverse coordinates."""
from pathlib import Path
import json
import numpy as np
from flint import arb
from scipy.optimize import linprog

import actual_transverse_world_shear as one
import true_two_component_transverse_shear as old
import planar_shear_full_gram as op
import signed_planar_gain_windows as win
from signed_directed_quaternion_support import quadratic as signed_quadratic
from returned_fractional_shear_torus_before_the_planar_potential import ID,ZIP,OUT as PRIOR_OUT

OLD='global_planar_shear_potentials_on_the_two_input_coordinates_of_the_actual_volume_preserving_torus.json'
OUT='the_whole_signed_gain_window_of_the_returned_planar_shear_on_the_actual_torus.json'
PAR='the_selected_signed_full_planar_shear_in_the_original_registered_coordinates.npz'
RAW='every_full_planar_potential_proposal_at_the_actual_torus_time_nodes.npz'
GAIN=2**21
DEN=2**26


def reopen(d,run=ID,archive=ZIP):
    prev=d.read(PRIOR_OUT);bind=d.read('bound_complete_physical_parent.json')
    if bind['run']!=run or bind['sha256']!=archive or not prev['finished']:raise ArithmeticError('wrong returned fractional shear world')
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
    def motion(C,fr,den):
        D=rawcap+(arb(int(max(0,C[0].max())))-int(min(0,C[0].min())))/den
        A=[np.array([win.directed_point(x,C[k],den,old.FRAMES[fr]) for x in d.marks[k]],object) for k in (0,-1)]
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
        v=win.directed_point(d.ends[1],C[-1],den,old.FRAMES[fr])-win.directed_point(d.ends[0],C[-1],den,old.FRAMES[fr])
        img=(arb(d.ep['physical_s0'][0])*(d.sl*(v@v).sqrt()-D)/2).lower()
        return dict(valid=bool(min(signs)>arb(3)/10 and img>0),signed=list(map(str,signs)),image=str(img),diameter_upper=str((d.s0*D).upper()))
    data=[]
    for t,(T,X,H),(F,s) in zip(d.ht,d.hdata,d.ge):
        X,T=inherited(t,X,T)
        data.append((float(t),X,T,d.parent.aff.Periods(T),F if oldframe is None else old.jets(oldframe,F,ico(t,oldC,d.knots)/one.DEN),s))
    memo=d.read(OLD)
    if memo['finished'] or memo['held']!=d.view['reference_sha'] or memo['parent_selection']!=prev['selected']:
        raise ArithmeticError('incorrect partially completed planar field')
    with np.load(d.previous/RAW) as z:
        frames=z['frames'].astype(int);fields=z['fields'].copy();clock=z['clock'].copy()
        if (int(z['denominator'])!=DEN or z['target'].item()!=memo['held'] or z['source'].item()!=memo['source']
            or not np.array_equal(clock,np.asarray([row[0] for row in data])) or len(frames)!=len(memo['node_comparisons'])):
            raise ArithmeticError('different saved planar coefficient field')
    return prev,ico,inherited,fulljets,motion,data,memo,frames,fields,clock


def solve(d):
    prev,ico,inherited,fulljets,motion,data,memo,frames,fields,clock=reopen(d)
    n,m=len(d.times),len(d.q)
    S=dict(finished=False,selected=None,source=prev['source'],held=memo['held'],parent_selection=prev['selected'],
        saved_frame_count=len(frames),sample=[n,m,len(d.geoT)],baseline=memo['baseline'],frames=[],trials=[])
    def save():d.fit.report(d.output,OUT,S)
    save();best=max(memo['baseline']);candidates=[]
    for frame,co in zip(frames,fields):
        frame=int(frame);axis=old.FRAMES[frame][0]/old.FRAMES[frame][1]
        rec=dict(frame=frame,exchange=[],chosen=[]);S['frames'].append(rec)
        P=np.memmap('actual-signed-planar-gram.bin',mode='w+',shape=(n,m,6),dtype='f8')
        for j,t in enumerate(d.times):
            X,T=d.pos[j],d.tang[j];c=ico(t,co,clock)/DEN
            DT=win.perturb_tangent(X,T,axis,c);P[j]=win.gram_polynomials(T,DT)
            if j in (0,n//2,n-1):
                take=np.arange(min(29,m))
                probe=(np.cos(.77*np.arange(op.DIM))+.3*np.sin(1.92*np.arange(op.DIM)))/80
                direct=op.tangents(X[take],T[take],axis,probe)
                delta=win.perturb_tangent(X[take],T[take],axis,probe)
                if np.max(abs(direct-T[take]-delta))>2e-12:raise ArithmeticError('gathered planar derivative')
                U=op.tangents(X[take],T[take],axis,-.37*c)
                e=np.linalg.eigvalsh(U@U.swapaxes(-1,-2))
                if np.max(abs(win.spectrum(P[j,take],-.37)-np.stack([1-e[:,0],e[:,1]-1],axis=-1)))>5e-8:
                    raise ArithmeticError('actual quadratic Gram window')
                sample=d.ge[j%len(d.ge)][0][:37]
                if np.max(abs(win.jets(sample,axis,probe)-op.jets(sample,axis,probe)))>1e-11:
                    raise ArithmeticError('gathered planar two-jet')
        flat=P.reshape(-1,6);seen={};active=set()
        def full(k):
            k=int(k)
            if k in seen:return seen[k]
            sides=np.full(2,-np.inf);hot=np.zeros(2,int)
            for start in range(0,len(flat),90000):
                z=win.spectrum(flat[start:start+90000],k/GAIN);ii=np.argmax(z,axis=0)
                val=z[ii,[0,1]];change=val>sides
                hot[change]=start+ii[change];sides=np.maximum(sides,val)
            seen[k]=(sides.tolist(),hot.tolist());active.update(map(int,hot))
            return seen[k]
        for h in (0,-1,1,-.5,.5):full(round(h*GAIN))
        for step in range(45):
            pts=sorted(active);A=np.asarray(flat[pts]);lo=0.;hi=max(full(0)[0])+1e-9
            for _ in range(36):
                mid=(lo+hi)/2
                if win.feasible(A,mid):hi=mid
                else:lo=mid
            intervals=win.feasible(A,hi+2e-10)
            if not intervals:raise ArithmeticError('floating feasibility split')
            kk=sorted(set(max(-GAIN,min(GAIN,round(GAIN*(x+y)/2))) for x,y in intervals))
            for k in kk:full(k)
            k=min(seen,key=lambda i:max(seen[i][0]));ub=max(seen[k][0])
            rec['exchange'].append([len(pts),lo,k,ub,kk]);save()
            if ub-lo<5e-8 or len(active)==len(pts):break
        k=min(seen,key=lambda i:max(seen[i][0]))
        for j in (1,2,4,8,16,32):
            for sign in (1,-1):full(round(sign*k/j))
        for j in (1,2,4,8,16,32,64):
            for sign in (1,-1):full(sign*(GAIN//j))
        for tick in sorted(seen,key=lambda i:max(seen[i][0])):
            scores,hot=seen[tick];rec['chosen'].append([tick,scores,hot])
            if max(scores)<best-1e-8:candidates.append((max(scores),frame,tick,scores,co.copy()))
        save();del P,flat
    for worst,frame,tick,scores,co in sorted(candidates,key=lambda x:x[0]):
        if worst>=best-1e-8:continue
        C=co*int(tick);den=DEN*GAIN;axis=old.FRAMES[frame][0]/old.FRAMES[frame][1]
        proof=motion(C,frame,den);row=dict(frame=frame,gain_numerator=tick,held=scores,macro=proof);S['trials'].append(row);save()
        if not proof['valid']:continue
        r=np.nextafter(float(arb(proof['diameter_upper']).upper())/10,np.inf)
        gc=np.zeros(3);gt=0
        for t in d.geoT:
            F,scale=fulljets(t,d.gb)
            Y=win.jets(F,axis,ico(t,C,clock)/den);gc=np.maximum(gc,d.area.contact_price(scale*Y,r));gt+=1
            if max(gc)>=1:break
        row.update(geometry=gc.tolist(),geometry_times=gt);save()
        if gt!=len(d.geoT) or max(gc)>=1:continue
        h=np.array([d.parent.parent.coordinates(d.parent.aff.Periods(T+win.perturb_tangent(X,T,axis,C[i]/den)).H)
                    for i,(_,X,T,_,_,_) in enumerate(data)])
        best=worst;row['actual_period_ranges']=np.ptp(h,axis=0).tolist();S['selected']=len(S['trials'])-1
        np.savez_compressed(d.output/PAR,clock=clock,frame=frame,controls=C,denominator=den,
                            source=prev['source'],target=d.view['reference_sha'],parent_selection=prev['selected'])
        save();break
    S['finished']=True;save()
    print('actual whole signed planar window',S['sample'],S['baseline'],[(z['frame'],z['exchange'][-1]) for z in S['frames']],
          S['trials'][S['selected']] if S['selected'] is not None else None,flush=True)

if __name__=='__main__':
    one.ID,one.ZIP=ID,ZIP
    one.main(joint=solve)
