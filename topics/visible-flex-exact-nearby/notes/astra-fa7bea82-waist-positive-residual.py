"""Directed physical PDE on the surviving prefixes of the 128 R235 taper columns."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path


def load(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def check(ok,label):
    if not ok:
        raise ValueError(label)


# Original cut parameters from the authenticated R235 26420-byte whole audit.
CUTS=(4639,4448,4384,4288,4192,4096,3968,3808,3488,2944,2848,2784,2752,2720,2688,2656,2624,2592,2592,2560,2560,2528,2528,2496,2432,2368,2336,2240,2176,2112,2016,1856,1696,1664,1600,1568,1568,1536,1536,1504,1504,1472,1472,1472,1440,1440,1440,1408,1408,1408,1408,1376,1376,1376,1376,1376,1376,1376,1344,1344,1344,1344,1344,1344,1312,1312,1312,1312,1312,1312,1312,1312,1312,1312,1312,1312,1280,1280,1280,1280,1280,1280,1280,1280,1280,1280,1280,1280,1280,1248,1248,1248,1248,1248,1248,1248,1248,1248,1216,1216,1216,1216,1216,1216,1216,1216,1216,1216,1216,1216,1184,1184,1184,1184,1184,1184,1184,1184,1184,1184,1184,1184,1184,1184,1184,1184,1152,1152)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',type=Path,required=True);p.add_argument('--work',type=Path,required=True)
    p.add_argument('--start',type=int,required=True);p.add_argument('--stop',type=int,required=True)
    p.add_argument('--columns',type=int,nargs=2,required=True)
    a=p.parse_args();repo=a.repo.resolve();work=a.work.resolve();start,stop=a.start,a.stop;j0,j1=a.columns
    path=Path(__file__).with_name('astra-fa7bea82-waist-negative-residual.py')
    check(hashlib.sha256(path.read_bytes()).hexdigest()=='05de73dfd9108c3c7d1fc5b408201ad80986c02dc2fa5ecfe3e104ba1b125a6a','pinned original scientific context')
    neg=load(path,'negative_input_context')
    check(len(CUTS)==128 and sum(k-32 for k in CUTS)==216319 and tuple(sorted(CUTS,reverse=True))==CUTS,'original positive cuts')
    check(hashlib.sha256((json.dumps(CUTS,separators=(',',':'))+'\n').encode()).hexdigest()=='2295e081b38f8dd55ab5eabb85bbc5d9d2023e0399b20b64935068eb02507e29','R235 cut receipt')
    check(0<=j0<j1<=128 and 32<=start<stop<=CUTS[j1-1],'all requested positive column cells truly new')
    r210,v,b,dense,q,np,c,tc,pos,helper,base,direction,offs,rows,read,plan,unused=neg.context(repo,work)
    posplan=[t for t in plan if t[2]>=helper.ROOT[1]]
    check(len(posplan)==4655 and posplan[-1][3]==F(25,8),'whole positive plan')
    r200=repo/'topics/visible-flex-exact-nearby/scripts/fourfold_codazzi_complete_cayley192_trial.py'
    check(hashlib.sha256(r200.read_bytes()).hexdigest()=='5374c0afe3c64853eec0d8b76db54b46ef390f81908a15eba4886ba1d8095c74','R200 original dense interpolant machinery')
    graph=load(r200,'mixed_chart')
    bank=work/'anchors';sect='positive_state_192';cuts=graph.cuts(4655,'positive');selected=set(cuts)
    check(start in selected and stop in selected,'exact R200 seams')
    index=json.loads((bank/'index.json').read_bytes())
    def fetch(role,k,shape):
        raw=(bank/role/(str(k)+'.bin')).read_bytes()
        expected=index[role][str(k)]
        check(hashlib.sha256(raw).hexdigest()==expected and len(raw)==8*int(np.prod(shape)),'complete selected original array')
        return np.frombuffer(raw,dtype='<f8').reshape(shape)
    orig=[i for i in cuts if start<=i<=stop]
    q.N=192
    class Nominal192(q.Nominal):
        grid=1024
    nom=None
    if any(r-l>1 for l,r in zip(orig,orig[1:])):
        nom=Nominal192(np,rows,base,offs,helper,read)
    from scipy.linalg import solve,expm
    def states(left,right):
        y=fetch(sect,left,(385,128))[:,j0:j1].copy();yield y
        if right-left>1:
            chart=fetch('positive_chart_192',right,(193,192));charts={right:chart}; links={}
            for i in reversed(range(left,right)):
                chart,step=graph.reverse_one(q,np,expm,solve,nom,posplan[i],chart)
                charts[i],links[i]=chart,step
            # A separate allowed dense proposal inside the two exact archived sections.
            # These internal dyadics are always re-certified by the continuous differential.
            s=(y[193:]-y[:192])/np.sqrt(2)
            for i in range(left,right-1):
                s=links[i]@s
                yield q.chart_state(np,charts[i+1],s)
        yield fetch(sect,right,(385,128))[:,j0:j1].copy()
    math_data=b.Angular(c,tc)
    weights=[]
    for power in (-c.exact(2)/3,c.exact(-1)):
        box=[c.arb_box((c.exact(1+16*int(j)**2).log()*power).exp()) for j in c.modes]
        weights.append(c.Box(np.array([float(v.lo) for v in box]),np.array([float(v.hi) for v in box])))
    masks={k:v for k,v in r210.modal_masks(c).items() if k in ('low64','high65','mean','tent','whole')}
    out=work/'residual';out.mkdir(exist_ok=True)
    file=out/('positive-%d-%d-%d-%d.jsonl'%(start,stop,j0,j1));sums={k:[F(0)]*(j1-j0) for k in ('dual_square','direct','ordinary_square')}
    with file.open('x') as log:
        for left,right in zip(orig,orig[1:]):
            field=iter(states(left,right));y=next(field)
            for i,end in zip(range(left,right),field,strict=True):
                row,piece,lo,hi=posplan[i];width=hi-lo;mid=(lo+hi)/2
                op=math_data.coeffs(pos,helper,base,direction,offs,rows[row],piece,lo,hi,read)
                vert=r210.closed_centers(v,b,c,tc,op,y,end,width,1)
                mat=v.lagrange([lo+width*F(k,7) for k in range(8)],mid,width/2)
                band={k:[] for k in masks}
                for k in range(0,j1-j0,8):
                    rightc=min(k+8,j1-j0);pol=r210.poly(c,tc,mat,vert,width/2,mid,hi,None,k,rightc)
                    deriv=[p.radial_derivative(c.exact(2/width)) for p in pol]
                    g=tuple(math_data.add(par,dd,-ap) for par,dd,ap in zip((-1,1),deriv,math_data.apply(op,pol)))
                    check(all(x.degree<=384 and x.error_degree<=384 for x in g),'full ordered positive physical source support')
                    costs=r210.modal_costs(v,c,tc,g,masks,weights)
                    for name in band:band[name].extend(costs[name][0])
                check(hi<=helper.POSITIVE_CUT or lo>=helper.POSITIVE_CUT,'true positive collar split')
                collar=hi<=helper.POSITIVE_CUT
                for k in range(j1-j0):
                    l,h,m=(band[name][k] for name in ('low64','high65','mean'))
                    d=F(81,64)/F('.83')*(l*l+h*h)+F('.500576')**2*m*m/27 if collar else (F('2.88918')*h)**2+(F('4.62436')*l+F('.84164')*m)**2
                    sums['dual_square'][k]+=width*d;sums['direct'][k]+=width*band['tent'][k];sums['ordinary_square'][k]+=width*band['whole'][k]**2
                record={'cell':i,'columns':[j0,j1],'r':[str(lo),str(hi)],'collar':collar,'source':{k:list(map(str,vv)) for k,vv in band.items()},
                        'left_sha':hashlib.sha256(y.astype('<f8').tobytes()).hexdigest(),'right_sha':hashlib.sha256(end.astype('<f8').tobytes()).hexdigest()}
                log.write(v.canon(record).decode());log.flush();y=end
                print('Received positive cell',i,'columns',j0,j1,flush=True)
    receipt={'range':[start,stop],'columns':[j0,j1],'whole_partial_log_sha256':hashlib.sha256(file.read_bytes()).hexdigest(),'individual':{k:list(map(str,x))for k,x in sums.items()}}
    raw=v.canon(receipt);file.with_suffix('.receipt.json').write_bytes(raw);print('Scientific terminal',len(raw),hashlib.sha256(raw).hexdigest(),flush=True)


if __name__=='__main__':
    main()
