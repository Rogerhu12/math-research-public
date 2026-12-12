"""Use the two independently certified Cartesian worlds on one material torus to choose a different physical path through both."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,os,shutil,tempfile,time
import numpy as np
from flint import ctx
import physical_product_coframe_update as law
from harm_world import Periods
from paired_complete_peak_fields import PARENTS

OUT='new_full_physical_bottleneck_path_on_the_two_independently_rolling_peak_corrected_tori.json'
PAR='actual_held_reference_and_integer_quintic_controls_of_the_two_world_bottleneck_path.npz'
UNIT=8
WEIGHT=np.array([-2,0,1,2,4,6,7,8,10],dtype=np.int64)

def recover(root,ref,clock,prod):
    worlds=[];rows=[]
    for run,digest,report,member in PARENTS:
        r=json.loads((root/report).read_text());j=r['selected'];tr=dict(r['trials'][j]);tr['tube']=tr.get('tube',tr.get('cover'));tr['actual']=tr.get('actual',tr.get('independent'))
        if tr['tube'] is None or tr['actual'] is None:raise ValueError('missing actual certified world prices')
        if not r['finished'] or not tr['endpoint']['valid'] or set(tr['tube']['certified_slabs'])!=set(range(len(clock)-1)) or tr['tube']['remaining_box_counts']!=[0,0]:raise ValueError('incomplete parent world')
        with np.load(root/member,allow_pickle=False) as z:
            K=z['controls'].copy()
            if int(z['choice'])!=j or int(z['spatial_denominator'])!=law.DEN or not np.array_equal(ref,z['reference_controls']) or not np.array_equal(clock,z['clock']) or (int(z['weight_eighths']),int(z['scalar_numerator']),int(z['scalar_denominator']))!=prod:raise ValueError('physical clock or frozen tensor mismatch')
            key='net_sha256' if 'net_sha256' in z else 'world_sha256'
            if hashlib.sha256(K.tobytes(order='C')).hexdigest()!=str(z[key].item()):raise ValueError('wrong saved coordinates')
        worlds.append(K);rows.append(tr)
    if len(worlds)!=2 or worlds[0].shape!=worlds[1].shape or np.array_equal(*worlds) or rows[0]['endpoint']['D_rational']!=rows[1]['endpoint']['D_rational']:raise ValueError('two distinct equal-budget physical worlds are required')
    return worlds,rows

def eig(T):
    a=np.sum(T[...,0,:]*T[...,0,:],axis=-1);b=np.sum(T[...,0,:]*T[...,1,:],axis=-1);c=np.sum(T[...,1,:]*T[...,1,:],axis=-1)
    mid=.5*(a+c);rad=np.hypot(.5*(a-c),b);return mid-rad,mid+rad
def costs(worlds,ref,w,c,q,material_scale=None):
    B=law.Basis(q,*law.SH,1);g,_=law.metric(B.jets(ref[0]/law.DEN),B.jets(ref[1]/law.DEN),w);W=np.linalg.inv(np.linalg.cholesky(c*g));tables=[];layers=[]
    if material_scale is not None:W=W/np.asarray(material_scale)[:,None,None]
    def frame(k):
        a,b=[W@B.jets(K[k]/law.DEN)[:,1:3] for K in worlds]
        return a+WEIGHT[:,None,None,None]*(b-a)/UNIT
    old=frame(0);lo,hi=eig(old)
    for k in range(1,len(worlds[0])):
        new=frame(k);ll,uu=eig(new);m=len(WEIGHT);table=np.empty((m,m),dtype=float)
        for i,T in enumerate(old):
            _,sq=eig(new-T);dif=ll-lo[i];t=np.divide(sq-dif,2*sq,out=np.zeros_like(sq),where=sq>0);t=np.clip(t,0,1)
            low=lo[i]+t*dif-t*(1-t)*sq
            table[i]=np.maximum(1.-low.min(axis=1),np.maximum(hi[i].max(),uu.max(axis=1))-1.)
        tables.append(table);layers.append(np.maximum(1.-lo.min(axis=1),hi.max(axis=1)-1));old=new;lo,hi=ll,uu
    return np.asarray(tables),np.vstack([layers,np.maximum(1.-lo.min(axis=1),hi.max(axis=1)-1)])
def paths(tables,layers):
    n,m,_=tables.shape;all_paths={};weights=WEIGHT/UNIT
    for jump in (2,4,12):
        mask=abs(WEIGHT[:,None]-WEIGHT[None,:])<=jump
        for first in np.flatnonzero((WEIGHT==0)|(WEIGHT==UNIT)):
            level=np.full(m,np.inf);level[first]=0.
            for mat in tables:level=np.min(np.where(mask,np.maximum(level[:,None],mat),np.inf),axis=0)
            for last in np.flatnonzero((WEIGHT==0)|(WEIGHT==UNIT)):
                for margin in (1.e-9,.0007,.002):
                    lim=level[last]+margin;parents=[];loss=np.full(m,np.inf);loss[first]=0.
                    for k,mat in enumerate(tables):
                        trans=.06*abs(weights[:,None]-weights[None,:])+.012*((WEIGHT!=0)&(WEIGHT!=UNIT))[None,:]+layers[k+1][None,:]+mat
                        total=np.where(mask&(mat<=lim),loss[:,None]+trans,np.inf)
                        parent=np.argmin(total,axis=0);loss=total[parent,np.arange(m)];parents.append(parent)
                    if not np.isfinite(loss[last]):continue
                    ds=[int(last)]
                    for row in reversed(parents):ds.append(int(row[ds[-1]]))
                    idx=np.array(ds[::-1]);controls=WEIGHT[idx]
                    if np.all(controls==controls[0]):continue
                    key=controls.astype('i1').tobytes()
                    peak=float(tables[np.arange(n),idx[:-1],idx[1:]].max())
                    all_paths[key]=(peak,float(loss[last]),controls)
    return sorted(all_paths.values(),key=lambda a:a[:2])
def geometry(cover,Y,ep,inherited,first,stop,result,save,tag):
    n=len(Y)-1;need=set(range(n))-set(inherited);order=[j for j in dict.fromkeys([*first,*range(n)]) if j in need]
    if need!=set(order) or len(order)!=len(need):raise ValueError('incomplete physical slab partition')
    root=Path.cwd();dest=root/'world';oldout=cover.OUT;fresh={}
    with tempfile.TemporaryDirectory(prefix='joined-real-candidates-',dir=root) as tmp:
        tmp=Path(tmp);work=tmp/'world';work.mkdir()
        for s in ('spline','intrinsic_path_rectangles','spatial_double_pairs','complete_static_harmonic_torus_reach','certify_dynamic_full_step'):(tmp/(s+'.py')).symlink_to(root/(s+'.py'))
        (tmp/'core.hpp').symlink_to((root/'core.hpp').resolve(strict=True))
        def checkpoint():
            os.chdir(root)
            try:
                result['new']=fresh;result['certified_slabs']=sorted(set(inherited)|set(fresh.get('certified_slabs',[])))
                result['remaining_box_counts']=fresh.get('remaining_box_counts',[0,0]);save()
            finally:os.chdir(tmp)
        try:
            os.chdir(tmp);cover.OUT=work
            if order:cover.prove(Y,ep,order,stop,fresh,checkpoint)
            checkpoint()
        finally:
            os.chdir(root);cover.OUT=oldout
            for f in ('continuous-new-full-step-slab-counts.txt','remaining-full-step-focal.txt','remaining-full-step-doubly-normal.txt'):
                if (work/f).exists():shutil.copyfile(work/f,dest/(tag+'-'+f))
    return set(fresh.get('certified_slabs',[]))==need and result['remaining_box_counts']==[0,0] and set(result['certified_slabs'])==set(range(n))
def periods(Y,ref,w,c,td):
    sh=(43,47);B=law.Basis(law.grid(sh,.421),*law.SH,1);g,_=law.metric(B.jets(ref[0]/td),B.jets(ref[1]/td),w);T=np.zeros((len(g),2,3));T[:,:,:2]=np.linalg.cholesky(c*g)
    h=Periods(T.reshape(*sh,2,3)).H
    inv=np.linalg.inv(np.linalg.cholesky(h/np.sqrt(np.linalg.det(h))));out=[]
    for k in sorted(set(range(0,len(Y),11))|{0,393,len(Y)-1}):
        T=B.jets(Y[k]/law.DEN)[:,1:3].reshape(*sh,2,3);H=Periods(T).H
        e=np.linalg.eigvalsh(inv@(H/np.sqrt(np.linalg.det(H)))@inv.T);out.append([k,float(np.log(e[-1]))])
    return out

def main():
    ctx.prec=190;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    raw=json.loads((p/law.parent.OUT).read_text());d=json.loads((p/law.OUT).read_text());prod=tuple(d[s] for s in ('weight_eighths','scalar_numerator','scalar_denominator'));w=prod[0]/8;c=prod[1]/prod[2]
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]].copy();clock=z['clock'].copy()
    worlds,parents=recover(p,ref,clock,prod);A,B=worlds;den=law.DEN
    fine=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)]);hot=[]
    for rec in [r['actual'] for r in parents]+[d['independent_parent']]:
        for k,blend,j in rec['arg']:
            for x in (-.003,-.0015,0.,.0015,.003):
                for y in (-.003,-.0015,0.,.0015,.003):hot.append((fine[j]+np.array([x,y]))%1.)
    training=np.unique(np.vstack([law.grid((23,29),.287),law.grid((19,23),.677),hot]),axis=0)
    table,layers=costs(worlds,ref,w,c,training);bank=paths(table,layers);tsel=[];groups={}
    for item in bank:
        v=item[2];key=(int(v[0]),int(v[-1]))
        if groups.get(key,0)>=2:continue
        groups[key]=groups.get(key,0)+1;tsel.append(item)
    base=min(r['actual']['peak'] for r in parents);receipt=dict(finished=False,parent_runs=[r[0] for r in PARENTS],parent_hashes=[r[1] for r in PARENTS],original_denominator=den,weights=WEIGHT.tolist(),sites=len(training),distinct_paths=len(bank),previous_independent=[r['actual'] for r in parents],trials=[],selected=None)
    def save():(o/OUT).write_text(json.dumps(receipt))
    save();print('actual crossover paths and samplewise continuous bottlenecks',len(bank),[(float(t[0]),int(t[2][0]),int(t[2][-1])) for t in tsel],flush=True)
    basis=law.Basis(fine,*law.SH,1);g,_=law.metric(basis.jets(ref[0]/den),basis.jets(ref[1]/den),w);W=np.linalg.inv(np.linalg.cholesky(c*g))
    rq=F(*parents[0]['endpoint']['D_rational']);cover=law.parent.cover;cert=law.parent.certified;law.DEN=den*UNIT;cert.DEN=law.DEN;cover.DEN=law.DEN
    stop=int(os.environ['BOUR_SCIENCE_START'])+308*60;accepted=[]
    def coordinates(v):return A.astype(np.int64)*UNIT+v[:,None,None,None]*(B.astype(np.int64)-A)
    for val,_,v in tsel:
        if time.time()>stop-26*60:break
        Y=coordinates(v);idx=len(receipt['trials']);rec=dict(weights=v.tolist(),coarse=val);receipt['trials'].append(rec)
        if not np.array_equal(Y[0],(A[0] if v[0]==0 else B[0]).astype(np.int64)*UNIT) or int(np.abs(Y).max())>=2**53:raise ValueError('initial identity or control exactness lost')
        ep=law.endpoints(Y,raw,rq);rec['endpoint']=ep;save()
        if not ep['valid']:continue
        act=law.prices(Y,basis,W);rec['actual']=act;save();print('mixed physical path independent prices',idx,act,ep['signed'],flush=True)
        if act['peak']>=base-1.e-8:continue
        accepted.append((act['peak'],idx))
    for _,idx in sorted(accepted):
        rec=receipt['trials'][idx];v=np.array(rec['weights'],dtype=np.int64);Y=coordinates(v);ep=rec['endpoint'];inherit={}
        for k in range(len(v)-1):
            for j,T in enumerate((A,B)):
                if np.array_equal(Y[k:k+2],T[k:k+2].astype(np.int64)*UNIT):inherit[k]=j;break
        geo=dict(inherited_from_physical_control_identity=inherit);rec['tube']=geo;save()
        hot=sorted(set(min(len(v)-2,max(0,int(x[0]))) for x in rec['actual']['arg'])|set(np.flatnonzero(v[1:]!=v[:-1])))
        if not geometry(cover,Y,ep,inherit,hot,stop,geo,save,'bottleneck-'+str(idx)):continue
        rec['marked_period_samples']=periods(Y,ref,w,c,den);digest=hashlib.sha256(Y.tobytes(order='C')).hexdigest()
        np.savez_compressed(o/PAR,controls=Y,clock=clock,spatial_denominator=den*UNIT,clock_denominator=law.parent.TD,reference_controls=ref,reference_spatial_denominator=den,weight_eighths=prod[0],scalar_numerator=prod[1],scalar_denominator=prod[2],choice=idx,world_sha256=digest,path=v,path_denominator=UNIT)
        receipt['selected']=idx;print('true hybrid rolling movie, fresh and identical inherited contact intervals',idx,len(geo['new'].get('certified_slabs',[])),len(inherit),ep,rec['actual'],flush=True);break
    receipt['finished']=True;save()
if __name__=='__main__':main()
