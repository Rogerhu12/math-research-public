"""Read only the two donor heights and the frozen radial reference at the original angular labels."""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
from flint import ctx
import r938_enclose_a_single_material_height_speed_of_the_registered_wide_annulus_on_original_native_labels as probe

def main():
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    args=p.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    def get(slot,key):
        pin=cfg[slot][key];file=args.input/slot/pin['name'];b=file.read_bytes()
        if len(b)!=pin['bytes'] or hashlib.sha256(b).hexdigest()!=pin['sha256']:raise ValueError('Different source data')
        with np.load(file,allow_pickle=False) as data:return {k:data[k] for k in data.files}
    start=time.perf_counter_ns();r=dict(status='initial',old_shape_LPs=0,old_amplitudes=0,old_shape_layouts=0)
    def save():
        r['inner_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(r,allow_nan=False)+'\n')
    save()
    try:
        ctx.prec=160;n=get('native','samples');v=get('turn','controls');c=get('stretch','controls')
        if not np.array_equal(v['metric'],c['metric']) or not np.array_equal(c['cap'],v['cap']) or int(c['ring'])!=int(v['cut']):
            raise ValueError('Different ring, cap or metric')
        r['result']=probe.read(n,c['knots'],c['metric'],c['cap'],int(c['ring']),32)
        r.update(status='complete',reference_sha256=cfg['stretch']['controls']['sha256'])
        save()
    except BaseException as ex:r.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
