"""Take finite, jointly priced shape and registration steps on the new physical outer family and remeasure its independent layout."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
import r939_enforce_both_finite_physical_curvature_pencils_and_release_two_independently_positive_thin_collar_material_shears_on_the_registered_outer_family as finite
op=finite.old

def main():
    ap=argparse.ArgumentParser()
    for key in ('config','input','out'):ap.add_argument('--'+key,type=Path,required=True)
    arg=ap.parse_args();cfg=json.loads(arg.config.read_bytes());q=cfg['finite_outer'];arg.out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='loading immutable geometry',steps=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(arg.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**a):
        path=arg.out/name;np.savez_compressed(path,**a);b=path.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    def read(slot,key):return op.prior.before.read(arg.input/slot,cfg[slot][key])
    try:
        native=read('native','samples');nets=[read('joint_return','net'+str(j)) for j in range(5)]
        amp=[read('moment_return','amp'+str(j))['amp'] for j in range(5)];o=cfg['outer_transport']
        F=op.physical.transport.Family(native,cfg['shifted']['ring'],nets,amp,cfg['moving_center_spectra'],.48,o)
        data=[];stored=[];r=q['test_radius'];ns=None
        base_control=read('physical_return','controls');L=finite.Labels();held_data=[]
        previous_C=base_control['shape'];previous_layers=base_control['labels']
        for j in range(17):
            prev=read('physical_return','world'+str(j));raw,lab,_=F.field(j/16);weight=op.blend(j)
            bb=op.physical.Bridge(raw,o);firstP=op.Modes(bb.body,F.r)
            base=op.Bridge(bb,firstP,weight@previous_C);P=finite.Space(bb.body,F.r);hard=op.hard_cloud(base.body,native,q['hard_angles'])
            ns=P.size;data.append(dict(j=j,base=base,lab=lab,P=P,hard=hard,H=prev['H'],z=prev['z'],t=prev['theta'],weights=op.blend(j)))
            if j%2==0:stored.append([read('physical_return',f'material{j}_{v}') for v in (0,1)])
            zz,uu=np.meshgrid(np.unique(np.r_[(np.arange(66)+.3801)/66,.0011,.007,.022,.069,.965,.991,.997]),
                2*np.pi*(np.arange(117)+.287)/117,indexing='ij');u=uu.ravel()
            z=o['lower_probe']+(op.physical.cut(bb.body,u,F.r).a[0]-o['lower_probe'])*zz.ravel()
            held_data.append(dict(j=j,base=base,lab=lab,P=P,hard=hard,H=base.section(z,u),z=z,t=u,weights=weight))
        C=np.zeros((5,ns));layers=[];meta=[];qcols=[]
        def materials(C,layers,ix,original=False):
            sets={}
            for j in range(0,17,2):
                f=data[j];w=f['weights'];d=stored[j//2][ix];x,u=d['x'],d['u']
                br=finite.Body(f['base'],f['P'],w@C)
                if ix==1:
                    radial=np.unique(np.r_[x[:,0],.0008,.0021,.0065,.012,.0178,.026,.972,.9825,.988,.994,.9983,.9992])
                    x,u=np.meshgrid(radial,2*np.pi*(np.arange(67)+.337)/67,indexing='ij')
                if original and ix==0:W=d['W'];ch={}
                else:W,ch=finite.actual(br,f['lab'],[w@a for a in previous_layers],[w@a for a in layers],L,x,u)
                sets[j]=(W,x,u,ch)
            return sets
        def metrics(M):
            out=[];G0=op.prior.base.earlier.gram(M[0][0]);A0=op.prior.area(M[0][0],M[0][1])
            for j,(W,x,u,ch) in M.items():
                G=op.prior.base.earlier.gram(W);a=op.prior.area(W,x);Q=op.prior.base.earlier.relative(G0,W)
                ir=np.linalg.inv(np.linalg.cholesky(G0));ev=np.linalg.eigvalsh(ir@G@ir.swapaxes(-1,-2))
                il=np.unravel_index(np.argmin(ev[...,0]),x.shape);ih=np.unravel_index(np.argmax(ev[...,1]),x.shape)
                out.append(dict(time=j/16,relative=Q,log_peak=float(max(abs(np.log(Q)))),area_ratio=a/A0,
                        low_high_sites=[[float(x[k]),float(u[k])] for k in (il,ih)],minimum_material_area=float(np.min(np.sqrt(np.linalg.det(G)))),chart=ch))
            return out
        def world(C,fields=None):
            out=[]
            for f in (data if fields is None else fields):
                z,t=f['z'],f['t'];H,X,N,K=op.stations(f['H'],z,t,f['weights']@C,f['P'])
                if np.min(H[5])<=.060 or H[0].min()<=0:raise ArithmeticError('The physical horizontal support left its strict domain')
                hits=op.contacts(X,N,f['hard'],r);pairs=[]
                for sg,i,j,e,v,n in hits:
                    k=int(np.argmax(v));src=int(i[k]);dst=int(j[k]);neu=[]
                    for pt in (src,dst):
                        loc=pt%n
                        if loc<len(X):a=X[loc].copy()
                        else:a=f['hard'][0][loc-len(X)].copy()
                        if pt>=n:a[2]*=-1
                        neu.append(a)
                    pairs.append(dict(sign=sg,depth=max(0.,float(v[k])),source=src,target=dst,
                        free_ends=[bool((pt%n)<len(X)) for pt in (src,dst)],chord=float(np.linalg.norm(neu[0]-neu[1])),
                        positions=np.array(neu).round(9).tolist()))
                allx=np.vstack((X,f['hard'][0]));ab=np.abs(K);ix=np.unravel_index(int(np.argmax(ab)),ab.shape)
                out.append(dict(time=f['j']/16,curvature=float(ab[ix]),point=[float(z[ix[0]]),float(t[ix[0]])],
                    low_radius=float(np.min(H[5])),R=float(np.max(np.linalg.norm(allx,axis=1))),weak=float(np.max(abs(allx[:,1]))),pairs=pairs))
            return out
        def scores(S,M):
            val=[max(max(0.,f['curvature']-1/r) for f in S),max(a['depth'] for f in S for a in f['pairs']),
                max(g['log_peak'] for g in M),max(abs(np.log(g['area_ratio'])) for g in M),
                max(0.,S[0]['R']-1.499,S[0]['weak']-.7398)]
            return val,float(np.dot(val,[1.,8.,1.65,4.,75.]))
        def margins(S,M):
            val,cost=scores(S,M);return dict(cost=cost,residuals=val,minimum_horizontal_radius=min(f['low_radius'] for f in S),
                                        final_principal=M[-1]['relative'])
        M=materials(C,layers,0,True);S=world(C);E=metrics(M);old=margins(S,E)
        doc.update(status='registered whole family recovered',baseline=dict(world=S,material=E,merit=old),
            source_dimensions=dict(physical_controls_per_anchor=ns,material_controls_per_anchor=L.size,anchors=5,rolling_radius=r));write()
        for step in range(q['iterations']):
            ds,dl,info=finite.solve(data,M,C,L,r,q['exchanges']);row=dict(step=step,proposal=info,direction=save(f'finite-curvature-shear-step-{step}.npz',shape=ds,labels=dl),trials=[])
            doc['steps'].append(row);write();win=None
            for alpha in q['amplitudes']:
                cc=C+alpha*ds;ll=layers+[alpha*dl]
                try:
                    mg=[L.margin(alpha*(f['weights']@dl)) for f in data]
                    if np.min(mg)<.07:raise ArithmeticError('True radial or angular shear has insufficient global derivative')
                    SS=world(cc);cut=sum(a*b for a,b in zip([max(max(0.,v['curvature']-1/r) for v in SS),
                         max(p['depth'] for v in SS for p in v['pairs']),max(0.,SS[0]['R']-1.499,SS[0]['weak']-.7398)],[1.,8.,75.]))
                    # All omitted merit terms are nonnegative, so this cannot discard an improving step.
                    if cut>=old['cost']:row['trials'].append(dict(amplitude=alpha,world_lower=cut));continue
                    MM=materials(cc,ll,0);EE=metrics(MM);Q=margins(SS,EE)
                    matrix_floor=1.e10
                    for f in data:
                        w=f['weights'];P=f['P'];H0=f['H']+P.evaluate(f['z'],f['t'],w@C)
                        d=P.evaluate(f['z'],f['t'],alpha*(w@ds))
                        matrix_floor=min(matrix_floor,*[float(finite.pencil(H0,d,sg,1/r)[0].min()) for sg in (-1,1)])
                    row['trials'].append(dict(amplitude=alpha,merit=Q,minimum_shear_floor=float(np.min(mg)),physical_matrix_floor=matrix_floor))
                    if Q['cost']<old['cost']-1e-5 and (win is None or Q['cost']<win[0]['cost']):win=(Q,cc,ll,MM,SS,EE,alpha)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:row['trials'].append(dict(amplitude=alpha,issue=repr(err)))
                write()
            if win is None:row['accepted']=0.;write();break
            old,C,layers,M,S,E,alpha=win;row.update(accepted=alpha,merit=old,world=S,material=E,
                  coefficients=save(f'accepted-finite-shear-controls-{step}.npz',shape=C,labels=np.stack(layers)));write()
        H=materials(C,layers,1,original=not bool(layers));EE=metrics(H)
        doc.update(status='auditing all accepted physical and material states',final_world=S,final_work=E,independent=EE,independent_world=world(C,held_data),
            final_merit=margins(S,EE),fields=[]);write()
        for j,f in enumerate(data):
            hp,X,N,K=op.stations(f['H'],f['z'],f['t'],f['weights']@C,f['P'])
            fld=dict(time=j/16,physical=save(f'finite-shear-physical-{j}.npz',H=hp,X=X,N=N,K=K,z=f['z'],theta=f['t']))
            if j%2==0:
                fld['material']=[]
                for v,V in enumerate((M,H)):
                    W,x,u,_=V[j]
                    top=f['base'].body;U=u[0];L=top.L;left=F.wide.raw(np.full(len(U),F.wide.ta),U+top.beta)
                    right=top.cap.upper(np.full(len(U),L),U,L);conv=np.array([1.,L,1.,L*L,L,1.])[:,None,None]
                    fld['material'].append(dict(field=save(f'finite-shear-material-{j}-{v}.npz',W=W,G=op.prior.base.earlier.gram(W),x=x,u=u),
                        hard_jets=[abs(W[:,k]-Y*conv).max(axis=(1,2)).tolist() for k,Y in ((0,left),(-1,right))]))
            doc['fields'].append(fld);write()
        g=data[0];hh,X,_,_=op.stations(g['H'],g['z'],g['t'],g['weights']@C,g['P'])
        Y=np.vstack([X,g['hard'][0]]);Y=np.vstack([Y,Y*np.array([1.,1.,-1.])]);Y=Y[ConvexHull(Y).vertices]
        doc['full_independent_merit']=margins(doc['independent_world'],EE)
        doc.update(status='complete',initial_diameter_actual_sample=float(max(np.max(cdist(Y[k:k+256],Y)) for k in range(0,len(Y),256))),
          retained_waist_arclength=float(F.wide.ta),tested_radius=r,scope='Physical supports have uniform clamped C2 windows. Whole curvature, signed normal balls, diameter, the two actual material maps and the induced tensor of the changing initial frame are checked on the stored finite stations.');write()
    except BaseException as err:doc.update(status='partial',issue=repr(err));write();raise
if __name__=='__main__':main()
