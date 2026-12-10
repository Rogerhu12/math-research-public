"""Exchange the actual offending held pairs on completed prefix six into the full material and world operator."""
from pathlib import Path
import json
import inspect
from shutil import copyfile
import numpy as np
import joint_period_physical_torus_step as joint
import projected_harmonic_tensor_control_space as reduced

RUN=48501944010
ZIP='65b184c25014aaca51017214bd9070b442c73f35b6272963ed4529e72a7c1e0a'
TARGET='2353fd2469e0447f7a060568b11c1a94804e910af6f20f5b3f63ea7bb431edfd'
TAG='accepted_full_period_step_'
EXCHANGE={}
INDEX={}


def unpack(P,t,a,q,A,L,ts):
    F=joint.frame(P,ts,t,a,q,A)[0]
    T=L@F
    V=np.linalg.eigvalsh(T@T.swapaxes(-1,-2))
    return np.column_stack((1-V[:,0],V[:,1]-1))


def collect(p,K,ts,g,layers,q,A,L,proj,ref):
    # The rejected direction exists in the source archive, independent of its accepted prefix files.
    b=json.loads((p/'bound_complete_physical_parent.json').read_text())
    row=json.loads((p/'sixth_prefix_unsuccessful_direction_receipt.json').read_text())
    z=np.load(p/'sixth_prefix_unsuccessful_direction.npz')
    if (b['run']!=RUN or b['sha256']!=ZIP or len(row['accepted_history'])!=6 or
            row['chosen'] is not None or joint.digest(K)!=row['previous_world_sha'] or
            str(z['previous_sha'])!=joint.digest(K) or str(z['target_sha'])!=ref.sha or ref.sha!=TARGET):
        raise ArithmeticError('wrong bound six-step physical return or its saved attempted direction')
    probe=row['trials'][-1];h=probe['gain']
    if h!=3/256 or 'held' not in probe or not probe['held']['peak']>row['base']['peak']:
        raise ArithmeticError('the excluded third-direction held peak was not reproduced in the input')
    nodes=z['nodes'];dx=z['direction']
    C=joint.ticks(ts,nodes,dx[:,:joint.ND],h)
    M=joint.material_ticks(ts,nodes,dx[:,joint.ND:],h)
    nextK=proj.world(K,C);nextlayers=layers+[M]
    if not np.array_equal(q,z['held_material']):raise ArithmeticError('changed held material bank')
    times=z['held_time'];cached=np.zeros((len(times),2,2));rows=[]
    for it,t in enumerate(times):
        e=unpack(K,t,joint.context_at(g,ts,t,layers),q,A,L,ts)
        ee=unpack(nextK,t,joint.context_at(g,ts,t,nextlayers),q,A,L,ts)
        slope=(ee-e)/h;cached[it]=[e.max(0),ee.max(0)]
        for sign in range(2):
            # Hedge a close side: record both the initial peak and steps that actually climb into it.
            for merit in (e[:,sign],ee[:,sign],e[:,sign]+.04*np.clip(slope[:,sign],0,.6)):
                for j in np.argpartition(merit,-3)[-3:]:
                    rows.append((float(merit[j]),it,int(j),sign,float(e[j,sign]),float(ee[j,sign])))
    if (np.max(abs(cached[:,0].max(0)-row['base']['sides']))>2e-10 or
            np.max(abs(cached[:,1].max(0)-probe['held']['sides']))>2e-10):
        raise ArithmeticError(('source held prices changed',cached.max(0).tolist(),row['base'],probe))
    ids=set()
    for sign in range(2):
        pool=[v for v in rows if v[3]==sign]
        for which in (4,5,0):
            chosen=[]
            for v in sorted(pool,key=lambda x:x[which],reverse=True):
                _,it,j,_,_,_=v
                if any(abs(times[it]-times[i])<.018 and np.linalg.norm((q[j]-q[k]+.5)%1-.5)<.045
                       for i,k in chosen):
                    continue
                chosen.append((it,j));ids.add((it,j,sign))
                if len(chosen)==10:break
    global EXCHANGE
    EXCHANGE={}
    for it,j,sign in sorted(ids):
        EXCHANGE.setdefault(float(times[it]),set()).add((int(j),int(sign)))
    material=np.array(sorted({j for _,j,_ in ids}))
    hot=np.array(sorted(EXCHANGE))
    # Both neighboring base spline knots remain controls at their own physical times.
    k=np.searchsorted(ts,hot,side='right')-1
    support=ts[np.unique(np.clip(np.r_[k,k+1],0,len(ts)-1))]
    best=np.unravel_index(np.argmax(cached[:,1]),cached[:,1].shape)
    chosen_rows=sorted(set((it,j,sg,e,ee) for _,it,j,sg,e,ee in rows if (it,j,sg) in ids))
    payload=dict(run=RUN,source_world=joint.digest(K),rejected_world=joint.digest(nextK),gain=h,
                 true_peak_time=float(times[best[0]]),peak_side=int(best[1]),peak=float(cached[:,1].max()),
                 counts=[len(ids),len(hot),len(material)],rows=[[float(times[i]),*q[j].tolist(),s,a,b]
                 for i,j,s,a,b in chosen_rows])
    joint.report(Path('world'),'exchanged_actual_held_sites_and_times_of_the_rejected_sixth_prefix_direction.json',payload)
    print('true held rejection peak and exchanged pairs',payload['true_peak_time'],int(best[1]),payload['peak'],payload['counts'],flush=True)
    return hot,support,q[material]


def train_indices(qheld,work):
    where={tuple(x):i for i,x in enumerate(np.rint(work*2**31).astype(np.int64))}
    key=np.rint(qheld*2**31).astype(np.int64)
    INDEX.clear()
    for t,rows in EXCHANGE.items():
        INDEX[t]=sorted(2*where[tuple(key[j])]+k for j,k in rows)


class ExchangedValues(joint.Values):
    def spectral(self,indices=None):
        if indices is not None or float(self.t) not in INDEX:
            return super().spectral(indices)
        a,J,i=super().spectral();extra=np.setdiff1d(np.array(INDEX[float(self.t)]),i)
        if not len(extra):return a,J,i
        b,K,j=super().spectral(extra)
        return np.r_[a,b],np.vstack([J,K]),np.r_[i,j]


def replace_one(s,a,b):
    if s.count(a)!=1:raise ArithmeticError('unrecognized source splice: '+a[:48])
    return s.replace(a,b)


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    # Keep the original source as the shared operator and replace only its constraint-site assembly.
    s=inspect.getsource(joint.main)
    s=replace_one(s,'    pre=np.unique(','''    clock_cut,controls_cut,space_cut=collect(p,K,ts,g,layers,qheld,A,Lwide,proj,ref)
    pre=np.unique(''')
    s=replace_one(s,'(np.arange(43)+.43)/43])','(np.arange(43)+.43)/43,clock_cut])')
    s=replace_one(s,'qheld[np.argsort(-hotq)[:96]])))','qheld[np.argsort(-hotq)[:96]],space_cut)))\n    train_indices(qheld,q)')
    s=replace_one(s,'ts[peak_indices])))','ts[peak_indices],controls_cut)))')
    s=replace_one(s,'pre[np.asarray(additional,dtype=int)]])','pre[np.asarray(additional,dtype=int)],clock_cut])')
    # Give the constrained solve the physical loads at the actual worst and newly rising true sides.
    r=inspect.getsource(reduced.correction)
    r=replace_one(r,'n=len(nodes);rh=8','n=len(nodes);rh=10')
    ins='''        tvalue=float(stations[t].t)
        if tvalue in INDEX:
            # spectrum_rows constructs its two index lists in this same order, independently of the full Gram Jacobian.
            ev_ids=ACTIVE_IDS[tvalue]
            position={int(v):i for i,v in enumerate(ev_ids)}
            active=[position[x] for x in INDEX[tvalue]]
            for side in (0,1):
                use=[i for i in active if int(ev_ids[i])%2==side]
                if not use:continue
                j=max(use,key=lambda i:e[i])
                row=de[j];z=row/max(1e-12,np.linalg.norm(row))
                for k,w in sup.items():D[k,:,8+side]-=w*z
'''
    r=replace_one(r,'        for k,w in sup.items():',ins+'        for k,w in sup.items():')
    installed={**reduced.__dict__,'INDEX':INDEX,'ACTIVE_IDS':{}}
    exec(compile(r,'contact-exchanged-reduced-program','exec'),installed)
    active=installed['ACTIVE_IDS']
    class Recorded(ExchangedValues):
        def spectral(self,indices=None):
            a,j,ids=super().spectral(indices)
            if indices is None and float(self.t) in INDEX:active[float(self.t)]=ids.copy()
            return a,j,ids
    env={**joint.__dict__,'collect':collect,'train_indices':train_indices,'Values':Recorded,'correction':installed['correction']}
    exec(compile(s,'true-sixth-prefix-exchanged-sites','exec'),env)
    history=[TAG+f'{i:04d}' for i in range(1,7)]
    env['main'](history,continue_frozen=True)
    rec=o/'the_full_tensor_harmonic_and_physical_contact_joint_step_on_the_actual_released_endpoint_torus.json'
    raw=o/'complete_period_informed_gram_newton_world_material_and_reduced_cone_directions.npz'
    v=json.loads(rec.read_text())
    if v['accepted_history']!=history or v['target_sha']!=TARGET:raise ArithmeticError('wrong retained six-step parent')
    if v['chosen'] is not None:
        copyfile(rec,o/(TAG+'0007_receipt.json'));copyfile(raw,o/(TAG+'0007_directions.npz'))
    print('actual witness-exchanged sixth-prefix successor',v['chosen'],v['base'],v['trials'],flush=True)


if __name__=='__main__':main()
