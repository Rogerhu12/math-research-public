"""Take several new finite spatial steps on the already changed late spindles and retain each true candidate."""
import json
import sys
import time
from pathlib import Path
import numpy as np
import r939_fit_the_two_late_corrected_spindle_images_with_complete_signed_area_pencils_and_finite_angular_metric_and_curvature_gates as prev
geo=prev.geo
first=prev.first


class Expanded(geo.PhysicalBasis):
    def __init__(self,grid,vertical):
        super().__init__(grid,vertical)
        n=6 if vertical else 5
        self.freq=(*self.freq,n,-n);self.n=self.radial*len(self.freq)


def mean_fine(areas):
    return float(np.mean(areas[[1,3],1]))


def build(layouts,U,e,frac,H,op):
    n=U.n;model=prev.Model(n)
    for v in np.eye(n):
        for sign in (-1,1):model.linear(op['bound'],model.row(sign*v))
    for v in U.speed_rows():model.linear(.70,model.row(-v))
    model.linear(.005,model.row(np.zeros(n),1));model.linear(.35,model.row(np.zeros(n),-1))
    base=np.array([[x[0] for x in w.areas] for w in layouts]);peak=np.abs(base).max()
    # For signed quadrature rules the lower and upper quadratic controls are different.
    for L in layouts:
        for old,g,P,M in L.areas:
            cap=min((1-frac)*peak,abs(old)+.000035)
            model.quad(cap-old,-g,P);model.quad(cap+old,g,M)
        L.metric_rows(model,.001);lim=max(1/op['r'],L.bend)+.0008
        for j in (0,1):
            ids=np.argsort(-abs(L.f['K'][:,j]))[:45]
            L.condition(model,ids,L.kr[ids,:,j].copy(),lim)
    # Bring the average of the two independently labelled fine area rules toward zero as well.
    halves=[layouts[i].areas[1] for i in (1,3)]
    val,g,P,M=[(x+y)/2 for x,y in zip(*halves)]
    cap=max(.000025,(1-frac)*abs(val));model.quad(cap-val,-g,P);model.quad(cap+val,g,M)
    baseball=prev.ball([L.f for L in layouts],H,op['r'],op['contacts'],U,e,model)
    return model,baseball


def attempt(j,it,U,e,layouts,H,grid,src,out,op,base,emit):
    old,k0,g0,s0=base
    for frac in op['fractions']:
        model,ball0=build(layouts,U,e,frac,H,op)
        limit=np.maximum(1/op['r'],k0)+.0008
        for step in range(op['rounds']):
            name=f'new-angular-area-{j}-{it}-{int(np.argmax(abs(e)))}-{frac}-{step}'
            c,status=model.solve(out,name)
            emit('model',index=j,stage=it,axis=e.tolist(),fraction=frac,iteration=step,status=status)
            if status not in ('Solved','AlmostSolved') or U.exact_speed(c,e)<=0:break
            trial=[L.trial(c) for L in layouts];count=0
            if step+1<op['rounds']:
                for lay,cap,row in zip(layouts,limit,trial):
                    vals=row[1]['K'];rays=row[2]
                    for k in (0,1):
                        ids=np.flatnonzero(abs(vals[:,k])>cap+.00004)
                        ids=ids[np.argsort(-abs(vals[ids,k]))[:20]]
                        if len(ids):
                            lay.condition(model,ids,rays[ids,:,k].copy(),cap);count+=len(ids)
            if count:continue
            for alpha in op['rates']:
                co=alpha*c;data=trial if alpha==1 else [L.trial(co) for L in layouts]
                cur=[q[1] for q in data];area=np.array([q[4] for q in data])
                gram=np.array([q[3] for q in data]);bend=np.array([abs(q['K']).max() for q in cur])
                ok=(abs(area).max()<abs(old).max()-1e-6 and abs(mean_fine(area))<max(.00003,abs(mean_fine(old))-1e-6)
                    and np.all(abs(area)<abs(old)+.00004) and np.all(gram<=g0+.0011) and np.all(bend<=limit+.0001))
                balls=spec=None
                if ok:
                    balls=prev.ball(cur,H,op['r'],1);ok=np.all(balls<=np.maximum(0,ball0+1.5e-7))
                if ok:
                    meshes=first.earlier.middle.systems([q[5] for q in data],[L.fixed for L in layouts],op['load_count'])
                    spec=np.array([m['ratios'].max() for m in meshes]);ok=np.all(spec<=s0+.00015)
                emit('trial',index=j,stage=it,axis=e.tolist(),fraction=frac,rate=alpha,areas=area.tolist(),gram=gram.tolist(),
                     bend=bend.tolist(),ordered_balls=None if balls is None else balls.tolist(),spectrum=None if spec is None else spec.tolist(),accepted=bool(ok))
                if not ok:continue
                rec=f'physical-area-iteration-{j}-{it}.npz';speed=U.exact_speed(co,e)
                np.savez_compressed(out/rec,index=j,time=op['time_values'][str(j)],grid=grid,axis=e,coeff=co,frequencies=U.freq,lower_speed=str(speed))
                result=[]
                for k,(L,row,M) in enumerate(zip(layouts,data,meshes)):
                    fn=f'physical-area-iteration-field-{j}-{it}-{k}.npz';mn=f'physical-area-iteration-mesh-{j}-{it}-{k}.npz'
                    d={v:L.d[v] for v in ('x','u','reference_G','source_x','source_u','material_J','material_H') if v in L.d}
                    d.update(W=row[0],**{v:row[1][v] for v in ('N','G','II','K')})
                    np.savez_compressed(out/fn,**d);np.savez_compressed(out/mn,**M)
                    result.append(dict(fields=str((out/fn).resolve()),mesh=str((out/mn).resolve()),initial_mesh=op['inputs'][str(j)]['layouts'][k]['initial_mesh']))
                emit('accepted',index=j,stage=it,record=rec,positive_line_speed=str(speed),
                     signed_curvature_integrals=[L.curvature_integrals(f) for L,f in zip(layouts,cur)])
                return result
            break
    return None


def main(cfg,src,out):
    start=time.perf_counter();op=cfg['single_area'];logs=[]
    def emit(kind,**kw):
        data=dict(kind=kind,seconds=time.perf_counter()-start,**kw);logs.append(data)
        (out/'summary.json').write_text(json.dumps(logs,allow_nan=False))
        print('REGISTERED_FINITE_AREA_STEPS',kind,json.dumps(data,allow_nan=False),flush=True)
    for j in op['times']:
        desc=op['inputs'][str(j)];hard=first.read(src,desc['hard']);H=(hard['X'],hard['N'])
        cover=1.49*.723/58+1.49*np.sin(.723)*np.pi/192
        high=min(1.24,np.floor(100*(min(H[0][192*29:,2])-cover-.024))/100)
        grid=np.r_[op['grid'],high]
        if high<=grid[-2] or H[0][:192*29,2].max()>=grid[0]:raise ArithmeticError('A hard collar enters the active support')
        hard_area=2*np.pi*1.49**2*(1-np.cos(.723))+(.3308101917725648+.3308113970257456)/2
        sources=desc['layouts']
        for stage in range(op['max_steps']):
            next_source=None
            for a in op['axis_order'][stage]:
                e=np.eye(3)[a];U=Expanded(grid,bool(e[2]))
                layouts=[prev.Layout(src,row,U,e,hard_area) for row in sources]
                old=np.array([[q[0] for q in L.areas] for L in layouts])
                base=old,np.array([L.bend for L in layouts]),np.array([L.metric for L in layouts]),np.array([L.top for L in layouts])
                emit('source',index=j,stage=stage,axis=a,max_area=float(abs(old).max()),fine_area=mean_fine(old),bend=base[1].tolist(),gram=base[2].tolist())
                next_source=attempt(j,stage,U,e,layouts,H,grid,src,out,op,base,emit)
                if next_source is not None:break
            if next_source is None:break
            sources=next_source
    emit('complete',accepted=[z.name for z in sorted(out.glob('physical-area-iteration-[0-9]-[0-9].npz'))])


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
