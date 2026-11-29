"""Re-evaluate every changed native collocation cell after a C2 endpoint correction."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import argparse
import gc
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from scipy.integrate import _bvp
from resume_f9f458c8_newton import make_model


def measure(a):
    index=int(np.argmax(abs(a)))
    return {'inf':float(abs(a[index])),'index':index}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('inputs','state','out'):ap.add_argument(key,type=Path)
    ap.add_argument('--side',choices=('inlet','terminal'),default='terminal')
    ap.add_argument('--widths',nargs='+',type=float,default=[.005,.02,.08])
    ap.add_argument('--reference-cells',nargs='+',type=int,default=[178,244,456,1357])
    args=ap.parse_args()
    if min(args.widths)<=0 or max(args.widths)>=1:raise ValueError('Ramp widths must lie in (0,1)')
    args.out.mkdir(parents=True,exist_ok=True)
    opt=json.loads(args.inputs.read_text())['options']
    model=make_model(opt)
    with np.load(args.state,allow_pickle=False) as ar:
        x,y,p,scale=[ar[k].copy() for k in ('x','y','p','pscale')]
    model.initial(p)
    ya,yb=y[:,0].copy(),y[:,-1].copy()
    inlet=args.side=='inlet'
    endpoint=ya if inlet else yb
    old=endpoint.copy();projection=[]
    for k in range(4):
        val=model.bc(ya,yb,p)
        block=val[:len(ya)] if inlet else val[len(ya):]
        base=measure(block)
        projection.append(base)
        if base['inf']<=1e-12:break
        if inlet:
            # All inlet equations have the exact form ya - model.initial(p).
            implied=ya-model.initial(p)
            if not np.array_equal(implied,block):raise ValueError('Actual inlet equation differs')
            ya[:]=model.initial(p)
            continue
        A,B,_=model.bc_jac(ya,yb,p)
        matrix=A[:len(ya)] if inlet else B[len(ya):]
        dy,_,rank,_=np.linalg.lstsq(matrix,-block,rcond=None)
        if rank!=len(block):raise ValueError('Incomplete endpoint rank')
        endpoint+=dy
    correction=endpoint-old
    print('endpoint projected',projection,flush=True)
    def rms(Y,left,end):
        vals=[]
        for start in range(left,end,4):
            stop=min(start+4,end);t=x[start:stop+1];v=Y[:,start:stop+1];h=np.diff(t)
            coll,_,f,fm=_bvp.collocation_fun(model.fun,v,p,t,h)
            pp=_bvp.create_spline(v,f,t,h)
            vals.extend(_bvp.estimate_rms_residuals(model.fun,pp,t,h,p,1.5*coll/h,fm))
            del pp,coll,f,fm
            gc.collect()
        return np.asarray(vals)
    n=len(x)-1
    def extent(width):
        if inlet:
            return 0,min(n,int(np.searchsorted(x,width,side='left')))
        return max(0,int(np.searchsorted(x,1-width,side='right'))-1),n
    left,end=extent(max(args.widths))
    other={i:float(rms(y,i,i+1)[0]) for i in args.reference_cells if i<left or i>=end}
    original=rms(y,left,end)
    def worst(a,offset):
        i=int(np.argmax(a))
        return {'rms':float(a[i]),'cell':i+offset,'x':float(x[i+offset])}
    record={'state_sha256':sha256(args.state.read_bytes()).hexdigest(),'inputs_sha256':sha256(args.inputs.read_bytes()).hexdigest(),
        'side':args.side,'projected_endpoint_weighted':projection,'inlet_weighted':measure(val[:len(ya)]),'total_correction':measure(correction),
        'unchanged_reference_cells':other,'original_entire_test_range':worst(original,left),'widths':[]}
    print('reference',other,'unmodified measured range',record['original_entire_test_range'],'correction',record['total_correction'],flush=True)
    for width in args.widths:
        first,stop=extent(width)
        ramp=np.clip((width-x)/width if inlet else (x-(1-width))/width,0,1)
        ramp=ramp**3*(10+ramp*(-15+6*ramp));ramp[0 if inlet else -1]=1.
        Y=y+correction[:,None]*ramp
        fixed=slice(stop,None) if inlet else slice(0,first+1)
        if not np.array_equal(Y[:,fixed],y[:,fixed]):raise ValueError('Unexpected change outside the ramp')
        # The map outside [x[first],1] agrees also in its native endpoint slopes.
        revised=rms(Y,first,stop)
        before=original[first-left:stop-left]
        unchanged=np.r_[original[:first-left],original[stop-left:]]
        ref=max(max(other.values(),default=0.),float(max(unchanged,default=0.)))
        after_worst=worst(revised,first)
        bound=max(0.,after_worst['rms']-max(ref,float(max(before))))
        bc=model.bc(Y[:,0],Y[:,-1],p)
        filename=f'unaccepted-{args.side}-ramp-{width}.npz'
        np.savez(args.out/filename,x=x,y=Y,p=p,pscale=scale)
        result={'width':width,'changed_cells':len(revised),'first_cell':first,
            'before':worst(before,first),'after':after_worst,'max_cellwise_rms_increase':float(max(revised-before)),
            'whole_grid_max_RMS_increase_upper':bound,'uncorrected_reference_lower':ref,
            'inlet':measure(bc[:len(ya)]),'terminal':measure(bc[len(ya):]),'output':filename,
            'sha256':sha256((args.out/filename).read_bytes()).hexdigest()}
        print(result,flush=True)
        result['global_max_RMS_exactly_preserved_by_unchanged_witness']=max(float(max(before)),after_worst['rms'])<=ref
        record['widths'].append(result)
        (args.out/(args.side+'-ramp.json')).write_text(json.dumps(record,indent=2)+'\n')

if __name__=='__main__':main()
