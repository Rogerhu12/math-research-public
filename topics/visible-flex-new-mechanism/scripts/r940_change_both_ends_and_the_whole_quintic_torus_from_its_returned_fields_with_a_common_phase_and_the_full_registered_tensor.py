"""Use the attained dyadic world, its true moving contact witnesses and both physical harmonic-area loads."""
from pathlib import Path
from fractions import Fraction
from math import lcm
import json, os, time
import numpy as np
from scipy.sparse import csr_matrix,vstack
import attained_two_direction_solver as core
import joint_harmonic_area_rows as wave
from stable_quintic_world_linearisations import LinearizedChords,stable_prices
from specified_returned_world_for_its_next_joint_physical_change import RUN,HASH,MEMBER,CHOICE,DATASET,DIRECTION_GRID

OUT='full_registered_tangent_and_harmonic_area_field_on_the_attained_quintic_torus.json'
PAR='retained_physical_quintic_with_its_own_initial_tensor_and_harmonic_measures.npz'
kdegree=5


def restore(p):
    b=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if (b['run'],b['sha256'])!=(RUN,HASH):raise ValueError('different native physical return')
    d=json.loads((p/DATASET).read_text());j=CHOICE
    if d['trials'][j]['endpoint']['valid'] is not True:raise ValueError('uncertified physical endpoints')
    if 'evaluated' in d and j not in d['evaluated']:raise ValueError('only partially priced source')
    with np.load(p/MEMBER,allow_pickle=False) as z:
        K=z['controls'];tk=z['times'];den=int(z['denominator'])
        if int(z['choice'])!=j or int(z['source'])!=d['source'] or str(z['ref'])!=d['reference']:raise ValueError('different selected world')
    if K.shape!=(382,*core.SH,3) or den<=0 or den&(den-1) or np.max(abs(K))>=2**53:raise ValueError('unsupported dyadic source')
    e=d['trials'][j]['endpoint'];core.DEN=core.repair.DEN=core.macros.DEN=core.parent.cert.DEN=den
    cr=json.loads((p/'joint_all_knot_physical_riesz_directions_on_the_released_quintic_torus.json').read_text())
    guards=cr['reconstructed_end_witnesses'];cap=Fraction(*e['D_rational'])
    for g in guards:
        x,y=[core.macros.rational_positions(z,g['q']) for z in (K[0],K[-1])]
        v=core.macros.rigorous(x,y,np.asarray(g['weights'],dtype=np.int64),g['sign'])
        g['absolute']=[v.numerator,v.denominator]
    if min(Fraction(*g['absolute']) for g in guards)<=3*cap/10:
        guards=core.macros.labels(K,cap)
    if min(Fraction(*g['absolute']) for g in guards)<=3*cap/10:
        raise ValueError('two required true endpoint supports could not be recovered')
    # Explicitly mask every nonzero stencil of these newly priced sets.
    qp=np.vstack([e['terminal_pair'],*[g['q'] for g in guards]])
    mask=np.ones(core.SH,bool);st=core.parent.geom.Basis(qp,*core.SH,0)
    mask.ravel()[np.unique(st.b[0].indices)]=False
    return K,tk,den,e,guards,mask,d


def extra_rows(K,tk,den,work,ties,origin,b,A,shape,foot_records,r):
    extra=[];offset=len(b);initial=None;audit=None;times=[]
    def add(j,w,M,ref,rhs):
        nonlocal offset
        idx=len(work);m=len(rhs);ix=np.arange(offset,offset+m,dtype=np.int32);offset+=m
        work.append((ix,M));extra.append((ref,rhs))
        if w<1:ties[j].append((idx,1-w))
        if w>0:ties[j+1].append((idx,w))
    for hit in foot_records:
        j,w,M,val=core.moving_witness_row(K,tk,hit,r,den)
        add(j,w,M,csr_matrix((1,core.N)),val)
    T0=A.jets(K[0].astype(float)/den)[:,1:3];cache={}
    ts=np.unique(np.r_[tk[::9],tk[-1],(np.arange(11)+.473)/11])
    for i,t in enumerate(ts):
        if t==0:continue
        T=core.repair.packet(K,t,tk,A,cache)[:,1:3];j,w=core.repair.at(t,tk)
        d,M,R,initial=wave.pair_rows(T,T0,A.x,A,shape,initial,kdegree)
        value=d['value'];times.append([float(t),d]);add(j,w,M,R,np.array([max(8e-5,.972*value)-value]))
        if audit is None and i>=len(ts)//2:
            q=A.x;a=.004*np.column_stack((np.sin(2*np.pi*q[:,0]),np.cos(2*np.pi*q[:,1]),np.sin(2*np.pi*(q[:,0]-q[:,1]))))
            b0=.003*np.column_stack((np.cos(2*np.pi*(q[:,0]+q[:,1])),np.sin(2*np.pi*q[:,1]),np.cos(2*np.pi*q[:,0])))
            # Distinct genuine physical velocities at initial and evolved times.
            def tang(v):
                u=v.reshape(*shape,3);freq=[2*np.pi*np.fft.fftfreq(n,d=1/n) for n in shape]
                F=np.fft.fft2(u,axes=(0,1))
                return np.stack([np.fft.ifft2(1j*k*F,axes=(0,1)).real for k in (freq[0][:,None,None],freq[1][None,:,None])],axis=2).reshape(-1,2,3)
            audit=wave.finite_difference(T,T0,tang(a),tang(b0),q,shape,kdegree)
    return vstack([origin,*[z[0] for z in extra]],format='csr'),np.r_[b,np.concatenate([z[1] for z in extra])],audit,times


def offsets(K,tk,den,A,sh):
    k=wave.half_lattice(kdegree);cache={};phase_prices=[]
    for t in np.unique(np.r_[tk[::13],tk[-1],(np.arange(19)+.393)/19]):
        T=core.repair.packet(K,t,tk,A,cache)[:,1:3]
        s=wave.Section(T.reshape(*sh,2,3),A.x,k)
        if not phase_prices:initial=s
        price=wave.price(s,initial,256)[0];phase_prices.append([float(t),price])
    return phase_prices


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    core.ctx.prec=180;K,tk,den,ep,guards,mask,record=restore(p)
    base=core.Initial(K[0]);sh=(25,29);sh2=(35,39)
    point=core.parent.points;basis=core.parent.geom.Basis
    def union(*x):return np.unique(np.vstack(x),axis=0)
    B=basis(union(point((47,53),.479),point((43,47),.721)),*core.SH,1)
    feet=json.loads((p/'continuous_focal_and_double_normal_check_on_the_selected_endpoint_released_world.json').read_text())
    if feet['source']!=48916112820 or not feet['all_continuous']:raise ValueError('missing complete C5 witness data')
    seen=set();carried=[]
    for z in sorted(feet['witnesses'],key=lambda x:-x['price']):
        h=(z['knot'],z['kind'],z.get('sign',0))
        if h in seen:continue
        seen.add(h);carried.append(z)
        if len(carried)>=128:break
    q=union(point((47,53),.353),point((41,47),.817),np.array([x['q'] for x in carried]),
            np.array([x['other'] for x in carried if 'other'in x]))
    C=basis(q,*core.SH,2);A=basis(point(sh,.317),*core.SH,1)
    A2=basis(point(sh2,.489),*core.SH,1);r=np.nextafter(float(Fraction(*ep['D_rational'])/10),np.inf)
    src=record['trials'][CHOICE];eps=max(.01,max(src['spectrum'][1])-.024)
    work,ties,origin,b=core.store_rows(K,tk,B,C,A,sh,r,eps,[],guards)
    origin,b,fd,initial_wave=extra_rows(K,tk,den,work,ties,origin,b,A,sh,carried,r)
    # Physical directions use a permanent integer unit, independently of the incoming world's denominator.
    core.DEN=DIRECTION_GRID
    proposals=core.coupled_dual(K,tk,work,ties,origin,b,mask,(25,27),.0012,True,affine_weight=2.,world_den=den,smooth_fine=True)
    core.DEN=den
    del work,ties,origin,b
    D=dict(source=RUN,source_zip=HASH,world_choice=CHOICE,reference=record['reference'],
           incoming_denominator=den,direction_denominator=DIRECTION_GRID,checks=[d for _,d in proposals],
           harmonic_derivative=fd,selected_modes=wave.half_lattice(kdegree).tolist(),initial_wave=initial_wave,
           reconstructed_end_witnesses=guards,trials=[],evaluated=[],finished=False)
    save=lambda:(out/OUT).write_text(json.dumps(D));save()
    for i,(z,d) in enumerate(proposals):
        np.savez_compressed(out/('coupled_harmonic_area_physical_direction_%d.npz'%i),field=z,times=tk,
                            denominator=DIRECTION_GRID,source=RUN)
    core.parent.cert.prepare()
    if den%DIRECTION_GRID:raise ValueError('incoming rational scale does not contain the permanent integer field unit')
    gains=[];tables=[]
    for z,d in proposals:
        equivalent=z.astype(np.int64)*(den//DIRECTION_GRID)
        nums,table=core.gain_windows(K,tk,equivalent,B.x,q,ep,guards)
        gains.append(sorted(nums,key=lambda i:(table[i][3]>=1,table[i][2],table[i][1])))
        tables.append(table)
    keys=[[-1,0]]
    for j in range(max(map(len,gains))):
        for i,nums in enumerate(gains):
            if j<len(nums):keys.append([i,nums[j]])
    D.update(keys=keys,preselection=tables);save()
    Bm=basis(union(B.x,point((61,63),.539),point((59,65),.713),point((53,59),.223)),*core.SH,1)
    Bg=basis(union(q,point((61,67),.593),point((59,65),.813),point((53,59),.313)),*core.SH,2)
    stable=LinearizedChords(Bg.x)
    mt=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,(np.arange(103)+.397)/103,(np.arange(97)+.853)/97])
    gt=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,(np.arange(109)+.317)/109,(np.arange(101)+.795)/101])
    D['grid']=[len(mt),len(Bm.x),len(gt),len(Bg.x)]
    best=[np.inf,np.inf];win=[None,None];dur=[];good=[]
    until=float(os.environ['BOUR_SCIENCE_START'])+317*60
    for j,(i,n) in enumerate(keys):
        if j and time.time()+1.2*max([130.,*dur[-3:]])>until:break
        start=time.time()
        if i<0:
            Y=K;nd=den;end=ep
        else:
            nd=lcm(den,256*DIRECTION_GRID)
            Y=(nd//den)*K+(n*(nd//(256*DIRECTION_GRID)))*proposals[i][0].astype(np.int64)
            if max(np.max(Y),-np.min(Y))>=2**53:raise OverflowError('integer world lost exact float conversion')
            core.parent.cert.DEN=nd
            end=core.macros.end_bounds(Y,ep,guards)
        core.repair.DEN=core.parent.cert.DEN=nd
        z=dict(key=[i,n],endpoint=end);D['trials'].append(z)
        if not end['valid']:
            D['evaluated'].append(j);save();continue
        try:
            price=stable_prices(Y,tk,base,Bm,Bg,mt,gt,end,stable,nd)
            extra,fail=core.price_carried_points(Y,tk,carried,end,nd)
        except (ValueError,np.linalg.LinAlgError,FloatingPointError) as err:
            if not j:raise
            if isinstance(err,ValueError) and 'coincident distinct sites' not in str(err):raise
            z['invalid_immersion']=str(err);D['evaluated'].append(j);save();continue
        z.update(price);z['geometry']=np.maximum(z['geometry'],extra).tolist();z['exact_overloads']=fail
        peaks=list(map(max,z['spectrum']))
        if j==0:baseline=peaks
        if not j or max(z['geometry'])<1 and not fail:
            try:
                z['harmonic_area_wave_prices']=offsets(Y,tk,nd,A2,sh2)
                z['wave_peak']=max(d['unsmoothed'] for _,d in z['harmonic_area_wave_prices'])
            except RuntimeError as err:
                if 'harmonic solve' not in str(err):raise
                z['wave_solve_error']=str(err)
            if j:
                for k in range(2):
                    if peaks[k]<min(best[k],baseline[k]-1e-9):
                        best[k]=peaks[k];win[k]=j
                        dest=PAR if k else 'retained_harmonic_wave_world_against_the_frozen_preceding_initial_metric.npz'
                        np.savez_compressed(out/dest,controls=Y,times=tk,denominator=nd,source=RUN,choice=j,ref=record['reference'])
                if 'wave_peak' in z and 'wave_peak' in D['trials'][0] and z['wave_peak']<D['trials'][0]['wave_peak'] and peaks[1]<baseline[1]-1e-9:
                    good.append((peaks[1],j))
                    if min(good)[1]==j:
                        np.savez_compressed(out/'retained_world_lowering_both_the_harmonic_wave_and_own_metric_peak.npz',
                                            controls=Y,times=tk,denominator=nd,source=RUN,choice=j,ref=record['reference'])
        D.update(selected_fixed=win[0],selected_own=win[1],selected_joint=min(good)[1] if good else None)
        D['evaluated'].append(j);dur.append(time.time()-start);save()
        print('real registered and harmonic-area world',j,peaks,z['geometry'],z.get('wave_peak'),win,flush=True)
    D['finished']=len(D['evaluated'])==len(keys);D['closed_checkpoint']=True;save()


if __name__=='__main__':main()
