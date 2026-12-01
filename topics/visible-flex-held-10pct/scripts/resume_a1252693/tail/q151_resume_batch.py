"""Finish an interrupted all-stage native batch using authentic completed shard records."""
import argparse,concurrent.futures,hashlib,importlib.util,json,os,struct,subprocess
from pathlib import Path


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('work','input','output','blocks'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--partial',type=Path,help='Previously interrupted original parallel batch shard directory');p.add_argument('--workers',type=int,default=2);p.add_argument('--span',type=int,default=36);a=p.parse_args();work=a.work.resolve();a.blocks.mkdir(exist_ok=True,parents=True);a.output.parent.mkdir(exist_ok=True,parents=True)
    orig=work/'native-source-template/parallel_native_batch.py';sp=importlib.util.spec_from_file_location('native_wire',orig);fmt=importlib.util.module_from_spec(sp);sp.loader.exec_module(fmt)
    wire=a.input.read_bytes();s=fmt.split_wire(wire);n=s['count'];m=s['modes'];width=8+8*(2*m+2)*(1+s['jac']*2*m)+64;found={};plan=json.loads((work/'native/native-parallel-plan.json').read_text());exe=Path(plan['native_cli']['path']);assert fmt.digest(exe.read_bytes())==plan['native_cli']['sha256'] and 1<=a.workers<=32 and a.span>=1
    def source(indices):
        h=bytearray(s['header']);struct.pack_into('<i',h,36,len(indices));h[44:108]=b'0'*64
        src=h+b''.join(wire[s['spans'][i][0]:s['spans'][i][1]] for i in indices);token=fmt.digest(src).encode();src[44:108]=token;return src,token
    def records(blob,idx,token,whole):
        head=b'VFN4OUT1'+struct.pack('<4i',1,m,len(idx),s['jac'])+token;assert blob[:88]==head
        count=(len(blob)-88)//width;assert count<=len(idx)
        if whole:assert count==len(idx) and len(blob)==88+count*width
        arr={}
        for j in range(count):
            rec=blob[88+j*width:88+(j+1)*width];assert struct.unpack_from('<2i',rec)==(j,0);arr[idx[j]]=rec[4:]
        return arr
    if a.partial:
        files=sorted(a.partial.glob('child-*-input.bin'));assert len(files)==plan['workers']
        for j,f in enumerate(files):
            ids=list(range(j,n,len(files)));expected,tk=source(ids);assert f.read_bytes()==expected;out=f.with_name(f.name.replace('input.bin','output.bin'));v=out.read_bytes()
            if len(v)>=88:found.update(records(v,ids,tk,False))
    used=len(found);missing=[j for j in range(n) if j not in found];groups=[missing[i:i+a.span] for i in range(0,len(missing),a.span)];print('verified complete existing native records',used,'remaining',len(missing),flush=True)
    def run_group(ids):
        src,tk=source(ids);prefix=a.blocks/tk.decode();ipt=prefix.with_suffix('.input');opt=prefix.with_suffix('.output')
        if not opt.exists():
            ipt.write_bytes(src);tmp=prefix.with_suffix('.part');subprocess.run([exe,ipt,tmp],check=True);os.replace(tmp,opt);ipt.unlink()
        return records(opt.read_bytes(),ids,tk,True)
    with concurrent.futures.ThreadPoolExecutor(a.workers) as worker:
        for result in worker.map(run_group,groups):found.update(result)
    assert set(found)==set(range(n));dest=a.output.with_suffix('.assembled');
    with dest.open('wb') as io:
        io.write(b'VFN4OUT1'+struct.pack('<4i',1,m,n,s['jac'])+s['token']);
        for j in range(n):io.write(struct.pack('<i',j));io.write(found[j])
    os.replace(dest,a.output);report=dict(success=True,parent_returncode=0,original_input=fmt.reference(a.input),complete_output=fmt.reference(a.output),native_cli=fmt.reference(exe),source=fmt.reference(Path(__file__)),parent_parallel_source=fmt.reference(orig),with_jacobian=bool(s['jac']),stages=n,modes=m,completed_original_records=used,computed_additional_records=len(missing),all_original_stage_payloads_verified=True)
    a.output.with_suffix(a.output.suffix+'.parallel.json').write_text(json.dumps(report,indent=2)+'\n');print(report,flush=True)
if __name__=='__main__':main()
