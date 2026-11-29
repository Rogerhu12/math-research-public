"""Restore the full R912 vector, find real meridional corrections and solve the same three-component target on the complete shell."""
import argparse,io,json,zipfile
from pathlib import Path
from time import monotonic_ns
import numpy as np
from r885_complete_named_scientific_operands import Book,Pause,raw,sha,aid,put,unpack
from r912_receive_the_complete_original_connector_and_all_paid_fields import donors
from r912_two_whole_caps_and_one_free_connector_at_fixed_material import World,labels
from r912_actual_displaced_and_folded_one_connector import state,meshes,accept
from r912_entire_spatial_and_registration_directional_operator import operator
from r912_projected_two_wings_and_whole_shell_observation_adapter import Projected


class Retained(Book):
    def __init__(self,root,ident,seconds,receipt,archive):
        super().__init__(root,ident,seconds);self.receipt=receipt;self.archive=archive;self.inherited=0
        self.original={r[0] for r in map(json.loads,(root/'originals'/'r912-cost.jsonl').read_bytes().splitlines())}
    def unit(self,kind,key,call):
        orig=self.receipt['pins']['identity'];token=sha(raw([orig,kind,key]))
        if token not in self.original:return super().unit(kind,key,call)
        t=monotonic_ns()
        try:
            with np.load(io.BytesIO(self.archive.read(self.receipt['prefix']+'units/'+token+'.npz')),allow_pickle=False) as z:
                m=json.loads(z['meta'].tobytes())
                if (m['id']!=token or m['identity']!=orig or m['kind']!=kind or raw(m['key'])!=raw(key)):
                    raise ValueError('retained operand binding mismatch')
                self.inherited+=1
                if 'failure' in m:raise ValueError(m['failure'])
                return unpack(m['value'],z)
        finally:self.io+=monotonic_ns()-t


def solve(book,root,old,rec,ps,opt):
    cp=root/'checkpoint.json'
    st=json.loads(cp.read_bytes()) if cp.exists() else dict(level=0,it=0,labels=ps['labels'],q=ps['q'],
        settings=None,accepted=[],screens=[],trials=[],field_checks=[],stages=[],next=['actual parent endpoint'],
        parent=rec['pins'],fixed_target=ps['fixed_target'],original_operator=ps.get('operator'),
        original_score=ps.get('score'),original_pending=rec['original_exact_next'])
    def save():put(cp,st)
    save();base=World(book,rec['base_world_identity'],old,rec['original_config']['bend'])
    for n in range(st['level'],len(opt['levels'])):
        names=list(map(tuple,st['labels']))
        # Keep all actually paid spatial and material amplitudes, even when a
        # completed parent had reached a larger angular/radial space than this stage.
        existing=set(names)
        names.extend(k for k in labels(*opt['levels'][n],parent=old is not None) if k not in existing)
        lookup=dict(zip(map(tuple,st['labels']),st['q'],strict=True))
        q=np.array([lookup.get(k,0.) for k in names]);par=names,q
        st.update(level=n,labels=list(map(list,names)),q=q.tolist());save()
        if st['settings'] is None:
            options=[]
            for left,right,extent in opt['ramps']:
                setting=[left,right,extent,*opt['registration'][n],'best_attainable'];P=Projected(base,setting)
                st['next']=['two real whole-shell screens on one shared registration',n,setting];save()
                try:
                    cards=[state(P,par,opt,n,f)[-1] for f in (False,True)]
                    audit=P.audit(par);val=max(a['complete_nonlinear_merit'] for a in cards)
                    record=dict(settings=setting,q=aid(q),score=cards,whole_meridional_read=audit)
                    options.append((val,setting))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    record=dict(settings=setting,q=aid(q),checked_error=str(exc))
                st['screens'].append(record);save()
            if not options:
                st['stages'].append(dict(level=n,all_registered_whole_fields_failed=True))
                st.update(level=n+1,it=0);save();continue
            st['settings']=min(options,key=lambda item:item[0])[1];save()
        P=Projected(base,st['settings'])
        for it in range(st['it'],opt['iterations'][n]):
            par=names,q
            pair=[state(P,par,opt,n,f) for f in (False,True)];before=[v[-1] for v in pair]
            st.update(it=it,current_score=before,meridional_read=P.audit(par),next=['complete projected all-spatial and material operators',n,it]);save()
            x,p,rows,geo,card=pair[0];op,ck=operator(P,par,x,p,rows,geo,opt,n)
            st['field_checks'].append(dict(level=n,it=it,settings=st['settings'],q=aid(q),J_shape=list(op['J'].shape),
                       spectrum=op['s'].tolist(),checks=ck,labels=st['labels']))
            save()
            def valid(rec):
                for kind,(rel,am) in rec.items():
                    # The material targets and hard seams are allowed to have zero true variation.
                    val=am if kind in ('seams','fixed_target_debit') else min(rel,am) if kind=='paths' else rel
                    if not np.isfinite(rel+am) or val>opt['tolerance']:return False
                return True
            if not all(valid(item) for item in ck):
                st['stages'].append(dict(level=n,it=it,full_signed_verification_failed=ck));save();break
            good=False
            for damp in opt['dampings']:
                def step():
                    s=op['s'];d=-op['Vh'].T@(op['b']*s/(s*s+(damp*max(s[0],1e-12))**2))
                    return d*min(1.,opt['trust'][n]/max(1e-16,np.linalg.norm(d)))
                d=book.unit('R912_meridional_real_full_spatial_and_chart_regularized_step',
                      [P.tag(par),n,it,damp],step)
                for scale in opt['rates']:
                    trial=q+scale*d
                    try:
                        after=[state(P,(names,trial),opt,n,f)[-1] for f in (False,True)]
                        good=accept(before,after,opt)
                        data=dict(score=after,meridian=P.audit((names,trial)))
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                        good=False;data=dict(error=str(exc))
                    st['trials'].append(dict(phase=[n,it,damp,scale],q=trial.tolist(),accepted=good,**data));save()
                    if good:
                        q=trial;st.update(q=q.tolist(),current_score=after,it=it+1)
                        st['accepted'].append([n,it,aid(q)]);save();break
                if good:break
            if not good:break
        par=names,q;st['current_score']=[state(P,par,opt,n,f)[-1] for f in (False,True)]
        st['meshes']=meshes(P,par,opt,root)
        st['stages'].append(dict(level=n,q=aid(q),score=st['current_score'],meridian=P.audit(par)))
        st.update(level=n+1,it=0,settings=None);save()
    st['next']=None;save();return st


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--request-path',type=Path,required=True)
    ap.add_argument('--config',type=Path,required=True)
    a=ap.parse_args();req=json.loads(a.request_path.read_bytes());opt=json.loads(a.config.read_bytes())
    if sha(a.config.read_bytes())!=req['source_sha256'][str(a.config)]:raise ValueError('different registered source')
    root=Path('r912-meridional-state');orig=root/'originals';old,rec,ps=donors(orig)
    pins=req['scope']['r912_complete']
    if pins!=rec['pins']:raise ValueError('different original whole R912 source')
    ident=sha(raw([req['source_sha256'],opt,pins]));who=root/'identity.json'
    if who.exists() and json.loads(who.read_bytes())['identity']!=ident:raise ValueError('different checkpoint identity')
    put(who,dict(identity=ident,source_sha256=req['source_sha256'],parent=pins))
    with zipfile.ZipFile(orig/'r912.zip') as z:
        book=Retained(root,ident,opt['seconds'],rec,z);tic=monotonic_ns();error=None
        try:st=solve(book,root,old,rec,ps,opt)
        except Pause:st=json.loads((root/'checkpoint.json').read_bytes())
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
            error=type(exc).__name__+': '+str(exc);st=json.loads((root/'checkpoint.json').read_bytes())
        out=dict(identity=ident,current=st,parent=pins,checked_error=error,exact_next_operand=book.next,
            new_units=book.new,reused=book.old,authentic_parent_hits=book.inherited,exclusive_scientific_ns=book.ns,
            archive_io_ns=book.io,wall_ns=monotonic_ns()-tic,continuous_qualification=False)
    put(root/'final.json',out);short=dict(out);short['current']={k:v for k,v in st.items() if k not in
         ('labels','screens','trials','field_checks','meshes','original_operator')}
    print('R912_MERIDIAN_FINAL '+raw(short).decode(),flush=True)
    if error:raise RuntimeError(error)

if __name__=='__main__':main()
