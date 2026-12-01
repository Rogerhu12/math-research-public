"""Enclose the complete new four-column negative differential on selected cells."""
import argparse
from fractions import Fraction as F
import importlib.util
import hashlib
import json
from pathlib import Path

def sha(raw):return hashlib.sha256(raw).hexdigest()
def canon(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',type=Path,required=True);p.add_argument('--work',type=Path,required=True)
    p.add_argument('--blocks',nargs=2,type=int,action='append',required=True)
    args=p.parse_args();work=args.work.resolve();repo=args.repo.resolve()
    trialpath=Path(__file__).with_name('astra-fa7bea82-waist-four-natural-root-trials.py')
    spec=importlib.util.spec_from_file_location('four_natural_trial',trialpath)
    proposal=importlib.util.module_from_spec(spec);spec.loader.exec_module(proposal)
    ctxpath=Path(__file__).with_name('astra-fa7bea82-waist-four-natural-directed-context.py')
    assert sha(ctxpath.read_bytes())=='67e48508c9e6fc70c30a653077f45185936b48f66451bfb6110854d02b104b9e'
    ctxspec=importlib.util.spec_from_file_location('four_directed',ctxpath)
    ctx=importlib.util.module_from_spec(ctxspec);ctxspec.loader.exec_module(ctx)
    r210,v,b,dense,_,np,c,tc,pos,helper,base,direction,offs,rows,read,_,neg=ctx.load(repo,work)
    out=work/'four-natural'
    receipt=json.loads((out/'trial-receipt.json').read_bytes())
    assert receipt['source']==sha(trialpath.read_bytes()) and receipt['endpoint_npyschema']==[3074,385,4]
    assert sha((out/'trial.npy').read_bytes())==receipt['trial_sha256'] and receipt['regular_cells']==3072
    trial=np.load(out/'trial.npy',allow_pickle=False,mmap_mode='r')
    assert len(neg)==3073 and list(neg[0][2:])==list(helper.ROOT)
    assert sha(trial[0].tobytes())==sha(trial[1].tobytes())==receipt['initial']
    assert sha(trial[-1].tobytes())==receipt['waist']
    weights=[]
    for power in (-c.exact(2)/3,c.exact(-1)):
        vals=[c.arb_box((c.exact(1+16*int(j)**2).log()*power).exp()) for j in c.modes]
        weights.append(c.Box(np.array([float(a.lo) for a in vals]),np.array([float(a.hi) for a in vals])))
    masks={'mixed':r210.modal_masks(c)['mixed']}
    angular=b.Angular(c,tc)
    for s,t in args.blocks:
        assert 0<=s<t<=3073
        target=out/('residual-%d-%d.jsonl'%(s,t))
        with target.open('x') as log:
            for i in range(s,t):
                row,piece,lo,hi=neg[i];width=hi-lo;near=lo>=helper.NEGATIVE_CUT
                assert near or hi<=helper.NEGATIVE_CUT
                op=angular.coeffs(pos,helper,base,direction,offs,rows[row],piece,lo,hi,read)
                if i==0:states=[trial[0]]*8
                else:states=r210.closed_centers(v,b,c,tc,op,trial[i],trial[i+1],width,-1)
                nodes=[hi-width*F(k,7) for k in range(8)]
                mat=v.lagrange(nodes,(lo+hi)/2,width/2)
                pp=r210.poly(c,tc,mat,states,width/2,(lo+hi)/2,lo,None,0,4)
                dp=[f.radial_derivative(c.exact(2/width)) for f in pp]
                res=tuple(angular.add(par,der,-act) for par,der,act in zip((-1,1),dp,angular.apply(op,pp)))
                assert all(x.degree<=384 and x.error_degree<=384 for x in res)
                costs=r210.modal_costs(v,c,tc,res,masks,weights) if near else dense.observations(v,c,tc,res)
                names=['mixed'] if near else ['whole','mean','primitive']
                record={'cell':i,'r':list(map(str,(lo,hi))),'root_window':near,'left_sha':sha(trial[i+1].tobytes()),'right_sha':sha(trial[i].tobytes()),'source':{k:list(map(str,costs[k][0])) for k in names}}
                log.write(canon(record).decode());log.flush()
                if i%16==0 or i+1==t:print('received',i,flush=True)
        print('new continuous block',s,t,sha(target.read_bytes()),flush=True)

if __name__=='__main__':main()
