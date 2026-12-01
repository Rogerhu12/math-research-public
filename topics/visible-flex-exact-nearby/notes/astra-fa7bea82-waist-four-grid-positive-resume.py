"""A new signed four-input positive trial between two exact R200 sections."""
import argparse
import ctypes
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def canon(value):
    return (json.dumps(value,sort_keys=True,separators=(',',':'))+'\n').encode()


def load(path,expected,name):
    assert sha(path.read_bytes())==expected
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    p=argparse.ArgumentParser()
    for name in ('repo','work'):
        p.add_argument('--'+name,required=True,type=Path)
    p.add_argument('--start',required=True,type=int)
    p.add_argument('--stop',required=True,type=int)
    p.add_argument('--resume',required=True,type=int)
    p.add_argument('--proposal-dir',required=True,type=Path)
    a=p.parse_args();notes=Path(__file__).parent
    repo=a.repo.resolve();work=a.work.resolve()
    ctx=load(notes/'astra-fa7bea82-waist-four-grid-context.py','cdfc9ac8b8df68bb0aa68252651013ec3d10dc0f6b32820d387410795c737cce','mixed_positive_context')
    ar=load(repo/'topics/visible-flex-exact-nearby/scripts/fourfold_codazzi_waist_receipt_arithmetic.py','fa0a487e31480b4687c19a3d4af965d05e2a7c43dc0bfc8818f1e62a08ddf3a8','mixed_rat')
    r210,v,b,_,_,np,c,tc,pos,helper,base,direction,offs,rows,read,_,plan=ctx.load(repo,work)
    assert len(plan)==4655 and all(l[3]==r[2] for l,r in zip(plan,plan[1:]))
    seed=(notes/'astra-fa7bea82-waist-four-grid-directions.json').read_bytes()
    assert sha(seed)=='adc3f8ed995eac3a2da7ffc73dc2befc68867e15567086723b878ac5d286b357'
    d=json.loads(seed);Q=ar.Rat(np.array(d['Q'],dtype=object),d['denominator'])
    ind=(work/'anchors/index.json').read_bytes()
    assert sha(ind)=='428acc5dc34e27467f6ddce8d943d0de766538e61924a3e8096aa1f2dc89980f'
    anchors=json.loads(ind)['positive_state_192']
    start,stop=a.start,a.stop
    assert 32<=start<stop<=1152 and stop-start<=64 and str(start) in anchors and str(stop) in anchors
    def endpoint(i):
        z=(work/'anchors/positive_state_192'/(str(i)+'.bin')).read_bytes()
        assert len(z)==394240 and sha(z)==anchors[str(i)]
        x=ar.Rat.from_array(np.frombuffer(z,'<f8').reshape(385,128))@Q
        y=x.numeric();delta=x-ar.Rat.from_array(y)
        err=[v.rootup(sum(F(t,delta.d)**2 for t in col)) for col in delta.a.T]
        return y,err
    y0,e0=endpoint(start);y1,e1=endpoint(stop)
    begin=plan[start][2];end=plan[stop-1][3];span=end-begin
    assert begin>=helper.POSITIVE_CUT and span>0
    assert start<=a.resume<stop
    # Exact endpoint defects are corrected by one global affine lift on this macrocell.
    lift=[(u+w)/span+(172*768+1100)*max(u,w) for u,w in zip(e0,e1)]
    angular=b.Angular(c,tc);proxy=SimpleNamespace(GRID=tc.GRID,HEAD=192)
    def operator(i):
        row,piece,lo,hi=plan[i]
        return angular.coeffs(pos,helper,base,direction,offs,rows[row],piece,lo,hi,read)
    folder=work/'four-grid';folder.mkdir(exist_ok=True)
    a.proposal_dir.mkdir(exist_ok=True,parents=True)
    saved=a.proposal_dir/('proposal-%d-%d.npy'%(start,stop))
    if saved.is_file():
        polynodes=np.load(saved,allow_pickle=False,mmap_mode='r')
        assert polynodes.shape==(stop-start,8,385,4) and np.isfinite(polynodes).all()
    else:
        y=y0.copy();trials=[]
        for i in range(start,stop):
            op=operator(i);width=plan[i][3]-plan[i][2];h=float(width)/7
            verts=[y];left=b.proposal_rhs(c,proxy,op,-1.)
            for k in range(7):
                center=b.proposal_rhs(c,proxy,op,float(F(2*k+1,7)-1))
                right=b.proposal_rhs(c,proxy,op,float(F(2*k+2,7)-1))
                r0=left(y);r1=center(y+h*r0/2);r2=center(y+h*r1/2);r3=right(y+h*r2)
                y=y+h/6*(r0+2*r1+2*r2+r3);verts.append(y);left=right
            trials.append(verts)
        mismatch=y1-y
        assert np.isfinite(mismatch).all()
        print('macro uncorrected endpoint norms',np.linalg.norm(mismatch,axis=0),flush=True)
        polynodes=np.empty((stop-start,8,385,4),dtype='<f8')
        for i,trial in zip(range(start,stop),trials,strict=True):
            lo,hi=plan[i][2:];width=hi-lo
            nodes=[lo+width*F(k,7) for k in range(8)]
            polynodes[i-start]=[y+float((r-begin)/span)*mismatch for r,y in zip(nodes,trial)]
        polynodes[0,0]=y0;polynodes[-1,-1]=y1
        assert np.array_equal(polynodes[:-1,-1],polynodes[1:,0])
        with saved.with_suffix('.saving').open('wb') as fp:np.save(fp,polynodes,allow_pickle=False)
        saved.with_suffix('.saving').replace(saved)
    assert np.array_equal(polynodes[0,0],y0) and np.array_equal(polynodes[-1,-1],y1)
    assert np.array_equal(polynodes[:-1,-1],polynodes[1:,0])
    weights=[]
    for power in (-c.exact(2)/3,c.exact(-1)):
        ws=[c.arb_box((c.exact(1+16*int(j)**2).log()*power).exp()) for j in c.modes]
        weights.append(c.Box(np.array([float(a.lo) for a in ws]),np.array([float(a.hi) for a in ws])))
    masks={k:w for k,w in r210.modal_masks(c).items() if k in ('whole','mean','tent','low64','high65')}
    prefix=b''
    if a.resume>start:
        original=folder/('positive-%d-%d.jsonl'%(start,stop))
        prefix=original.read_bytes()
        assert (start,a.resume,stop)==(224,232,256) and sha(prefix)=='9f60bc5b91a1dea3d9d37431b8a4eb02676840151a1a5b35c56cd46f96be8599'
        rows0=prefix.splitlines(keepends=True);assert len(rows0)==a.resume-start
        for i,r in enumerate(rows0,start):
            st=polynodes[i-start];entry=json.loads(r)
            assert entry['cell']==i and entry['left']==sha(st[0].tobytes()) and entry['right']==sha(st[-1].tobytes())
            assert r==canon(entry)
    target=folder/('continued-%d-%d.jsonl'%(start,stop));prev=None
    previous=target.read_bytes() if target.is_file() else prefix
    assert previous.startswith(prefix)
    lines=previous.splitlines(keepends=True)
    if lines and not lines[-1].endswith(b'\n'):
        target.rename(target.with_suffix('.interrupted-'+sha(previous)[:16]));lines.pop()
    assert len(lines)<=stop-start
    for i,line in enumerate(lines,start):
        rr=json.loads(line);node=polynodes[i-start]
        assert line==canon(rr) and rr['cell']==i and rr['r']==list(map(str,plan[i][2:]))
        assert rr['left']==sha(node[0].tobytes()) and rr['right']==sha(node[-1].tobytes())
    with target.open('ab') as file:
        if not target.stat().st_size:
            file.write(b''.join(lines));file.flush()
        if len(lines)<stop-start:
            libc=ctypes.CDLL(None,use_errno=True)
            libc.fallocate.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_longlong,ctypes.c_longlong]
            assert libc.fallocate(file.fileno(),1,target.stat().st_size,4096*(stop-start-len(lines)))==0
        for i in range(start+len(lines),stop):
            states=polynodes[i-start]
            lo,hi=plan[i][2:];width=hi-lo;mid=(hi+lo)/2
            nodes=[lo+width*F(k,7) for k in range(8)]
            assert prev is None or np.array_equal(prev,states[0]);prev=states[-1]
            assert all(np.isfinite(y).all() for y in states)
            weights_r=v.lagrange(nodes,mid,width/2)
            pp=r210.poly(c,tc,weights_r,states,width/2,mid,hi,None,0,4)
            op=operator(i)
            res=tuple(angular.add(par,f.radial_derivative(c.exact(2/width)),-af)
                      for par,f,af in zip((-1,1),pp,angular.apply(op,pp)))
            assert all(f.degree<=384 and f.error_degree<=384 for f in res)
            costs=r210.modal_costs(v,c,tc,res,masks,weights)
            item={'cell':i,'r':[str(lo),str(hi)],'left':sha(states[0].tobytes()),'right':sha(states[-1].tobytes()),
                  'bands':{k:[str(bn+le) for bn,le in zip(x[0],lift)] for k,x in costs.items()}}
            file.write(canon(item));file.flush()
            if i%8==0:print('positive signed',i,flush=True)
    obj={'source':sha(Path(__file__).read_bytes()),'context':sha(Path(ctx.__file__).read_bytes()),'directions':sha(seed),
         'range':[start,stop],'reused_prefix':[a.resume-start,sha(prefix)],'proposal':sha(saved.read_bytes()),'radial':[str(begin),str(end)],'archived':[anchors[str(start)],anchors[str(stop)]],
         'midpoint_ends':[sha(y0.tobytes()),sha(y1.tobytes())],'affine_source':list(map(str,lift)),
         'rows':sha(target.read_bytes()),'bytes':target.stat().st_size}
    out=canon(obj);target.with_suffix('.receipt.json').write_bytes(out);print(len(out),sha(out),flush=True)
if __name__=='__main__':
    main()
