"""Select actual global-metric improvements across the entire restored physical time interval."""
import json
import sys
from pathlib import Path
import numpy as np
from r940_extend_the_selected_cap_movie_beyond_015_while_leaving_every_previous_time_unchanged_in_the_same_initial_metric import Forward
from r940_move_the_terminal_cap_and_every_interior_phase_toward_one_initial_metric_with_the_true_waist_and_an_explicit_time_remainder import FinalPair, Chart, TAU, metrics, allowed, direction
from r940_continue_the_sixth_short_cap_movie_with_integrable_world_fields_guided_by_the_two_endpoint_orthonormal_tangent_frames import Family, Lattice, cardinal

class CompleteMovie:
    increments=Family.increments
    varying=Family.varying
    scan=Family.scan
    exchange=Family.exchange

    def __init__(self,root,world,chart,registered,ys,us,times,m):
        self.previous=Forward(root,world,chart,registered,ys,us,[0.,1.],4)
        f=self.previous
        for name in ('y','u','w','r','shape','left','poleL'):
            setattr(self,name,getattr(f,name))
        meta,=root.rglob('actual-extended-short-waist-interval.json')
        meta=json.loads(meta.read_text())
        self.end=.15
        self.forward_coefficients=None
        if meta['new_held_geometry_pass']:
            path,=root.rglob('selected-forward-short-waist-interval.npz')
            data=np.load(path)
            if not np.array_equal(data['centers'],f.P.centers):raise ValueError('forward spatial basis changed')
            self.end=float(meta['new_time'])
            self.forward_coefficients=data['coeff']
            f.select(float(data['dt']),float(data['blend']))
            self.forward_field=f.increments(self.forward_coefficients)
        self.join=.15/self.end
        self.s=np.unique(np.r_[times,self.join])
        self.P=Lattice(self,world.d,m)
        x,dx,_=cardinal(-self.P.centers[:,0])
        y,dy,_=cardinal(-self.P.centers[:,1])
        self.pole_basis=m*np.stack((dx*y,x*dy))
        self.base=[self.at(t) for t in self.s]
        self.right=self.base[-1]

    def cone_phases(self,E,F):
        indices=set(np.argsort(E.max(axis=1))[-9:])|set(np.argsort(F.max(axis=1))[-5:])
        indices.update(np.linspace(0,len(self.s)-1,min(8,len(self.s))).astype(int))
        indices.add(int(np.argmin(abs(self.s-self.join))))
        return indices

    def temporal_weights(self,t):return t,4*t*(1-t)
    def peak_weight(self,t):return 1.
    def guide_fraction(self,t):return t
    def target_stretch(self,t,S):return np.eye(2)
    def at(self,t,ids=None):
        f=self.previous
        if t<=self.join:
            u=t/self.join
            shift=f.original_fields if ids is None else [q[ids] for q in f.original_fields]
            return f.original.at(u,ids)+f.original.varying(shift,u)
        u=(t-self.join)/(1-self.join)
        shift=self.forward_field if ids is None else [q[ids] for q in self.forward_field]
        return f.at(u,ids)+f.varying(shift,u)
    def pole(self,C,t):
        f=self.previous
        if t<=self.join:
            base=f.original.pole(f.original_coefficients,t/self.join)
        else:
            base=f.pole(self.forward_coefficients,(t-self.join)/(1-self.join))
        return base+self.varying([self.pole_basis@q for q in C],t)

def checkpoints(root):
    names=['actual-two-time-cap-fields.json','actual-moving-terminal-full-short-movie.json','actual-extended-short-waist-interval.json']
    results=[]
    for name in names:
        path,=root.rglob(name)
        results.append(json.loads(path.read_text()))
    old,moved,future=results
    end=future['new_time'] if future['new_held_geometry_pass'] else .15
    join=.15/end
    phases=[q['s']*join for q in old['final']+moved['final']]
    if end>.15:phases.extend(join+(1-join)*q['s'] for q in future['final'])
    # Use spatially dispersed and globally largest retained stations without building their Cartesian product in time.
    largest=[]
    for entry in results:
        largest.extend(q['where'] for q in sorted(entry['final'],key=lambda r:-r['peak'])[:7] if q['where'][0]<1)
        if entry['final'][-1]['where'][0]<1:largest.append(entry['final'][-1]['where'])
    return end,join,np.unique(phases),np.unique(largest,axis=0)

def save(path,C,M,D0,t,where):
    np.savez_compressed(path,coeff=C,centers=M.P.centers,m=M.P.m,D0=D0,tstop=M.end,record_time=t,record_material=where)

def main(root,out):
    out.mkdir(exist_ok=True)
    field,=root.rglob('actual-distributed-global-two-cap-fields.npz')
    world=FinalPair(root,field)
    path,=root.rglob('actual-regular-complete-material-disk-on-the-selected-cap-worlds.npz')
    registered=np.load(path)['chart']
    end,join,all_phases,sites=checkpoints(root)
    us=TAU*(np.arange(89)+.417)/89
    ys=np.unique(np.r_[0.,(np.arange(73)+.713)/73,np.arange(12,512,6)/512,1-4e-7,sites[:,0]])
    us=np.unique(np.r_[us,sites[:,1]])
    work_times=np.unique(np.r_[np.linspace(0,1,11),join,all_phases[::3],all_phases[-1]])
    M=CompleteMovie(root,world,Chart(),registered,ys,us,work_times,5)
    C=np.zeros((2,len(M.P.centers),3))
    rows,E,F=M.scan(C,True)
    print('TRUE EXTENDED PARENT',end,metrics(rows),'VARIABLES',C.size,flush=True)
    history=[]
    snapshots=[]
    extra_times=[]
    trust=.0012
    best_rejected=np.inf
    for iteration in range(12):
        if iteration in (0,6):
            q=M.exchange(C)
            extra_times.extend(q)
            if q:rows,E,F=M.scan(C,True)
        peak,tip,before=metrics(rows)
        d=direction(M,C,E,F,trust)
        accepted=False
        if d is not None:
            for trial in range(9):
                v=C+2.**-trial*d
                rr,ee,ff=M.scan(v,False)
                high=max(rr,key=lambda z:z['peak'])
                if high['peak']>=peak-1e-7:continue
                if max(max(z['focal']) for z in rr)>max(.994,before[0])+1.e-8:
                    if high['peak']<best_rejected:
                        best_rejected=high['peak']
                        save(out/'lowest-metric-candidate-requiring-focal-repair.npz',v,M,world.D,high['s']*end,high['where'])
                    continue
                rr,ee,ff=M.scan(v,True)
                pk,e,g=metrics(rr)
                if not allowed(g,before):
                    if pk<best_rejected:
                        best_rejected=pk
                        save(out/'lowest-metric-candidate-requiring-ball-repair.npz',v,M,world.D,high['s']*end,high['where'])
                    continue
                C,rows,E,F=v,rr,ee,ff
                snapshots.append(C.copy())
                save(out/('accepted-all-time-world-%02d.npz'%len(snapshots)),C,M,world.D,high['s']*end,high['where'])
                history.append((iteration,trial,pk,e,g,high['s']*end,high['where']))
                print('GLOBAL INDUCED METRIC MOVE',history[-1],flush=True)
                accepted=True
                break
        trust=np.clip(trust*(1.15 if accepted else .48),.000025,.002)
    yy=np.unique(np.r_[0.,(np.arange(123)+.713)/123,np.arange(512)[::4]/512,1-1.8e-7,sites[:,0]])
    uu=np.unique(np.r_[TAU*(np.arange(131)+.719)/131,sites[:,1]])
    final_times=np.unique(np.r_[np.linspace(0,1,19),all_phases,M.s])
    fine=CompleteMovie(root,world,Chart(),registered,yy,uu,final_times,5)
    parent,_,_=fine.scan(np.zeros_like(C),True)
    pk,_,before=metrics(parent)
    best=None
    final=parent
    checks=[]
    for j,v in enumerate(snapshots):
        rr,_,_=fine.scan(v,True)
        p,e,g=metrics(rr)
        high=max(rr,key=lambda z:z['peak'])
        checks.append((j,p,e,g,high['s']*end,high['where'],rr[-1]['where']))
        if p<pk and allowed(g,before,.996):
            best=j
            pk=p
            final=rr
            save(out/'selected-whole-time-joint-cap-position.npz',v,fine,world.D,high['s']*end,high['where'])
    result=dict(tstop=end,global_parent=metrics(parent),best=best,work=history,held=checks,time_extrema=extra_times,final=final)
    (out/'actual-complete-selected-global-cap-movie.json').write_text(json.dumps(result))
    print('INDEPENDENT GLOBAL CAP MOVIE',json.dumps(result),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
