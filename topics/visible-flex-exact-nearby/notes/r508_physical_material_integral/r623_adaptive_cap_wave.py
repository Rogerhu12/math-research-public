"""Two numerical cap launches through the complete negative band, with resumable signed P7 records."""
import argparse
import shutil
import json
import math
import os
import subprocess
import time
from pathlib import Path

import numpy as np
from scipy.integrate import DOP853
from r607_negative_wave_trials import FourierFlow, SOUTH, NORTH
from r607_south_physical_dtn import CollarBank, digest

BANK_SHA = """
94e4bc770f162d086618172fad9b0ae5ade874afe4c0d688407755959e750978
4c240d7bb29d92e09048a3731204fb34164e0f680306ee0b1e73247932d7b132
3f826557b0f9f84f27a1c3643a8eba5e74a531b839d9664b0045bbb95886b6a9
073f91d11006e34078e3c8230a71c2851629a304d964b3f96378145f4884d64d
79665c8d00e395b2bafee6d89a9025a8434f45036c9bce82f549291d6437730e
293a8ae0b211e83731cded2601f70f5a639f10ac78477288177541b8e92dfac9
fddca39e9116f61287c5ac3cb91fccad35a31256c5a3196e5cf7b11236fe245c
21701fbcea0acc3bc99492f3578d31a0099aa198ccaeb91e02a66f983f217f06
d3eb41f94f6a7b3fd579d548ef86961e4d1310cb6a8d5e77c47daddf06a2847e
4320e2ac39c6aaf56579c9dfd6dc7df2062023197d78eec7aeafdd622aeda2b1
465467da6941ec435cd4eced3cb5e66b2a59705ba1164d488329ba219af6ebd1
f7882a2d063c08dc53b0afdee2bca445ad58c709e10eae9a0e1053fa523f3efb
f28ee3ab37b1b0abfbb2b0fec1d7c91203145c4b90b03d439c522869c4234320
2aaa0563f5e2f9cfa752b59a2f7876a830a5e4f8922d50b569792f4c34331f8c
f199dec1fca2b6adc106516e10f28ae1d3bf8b2231887fd3dbaa688f6471937e
9211080c1dfc39b3c97876d95c0e6a828f02a386e35e4ac516733031f4070488
36bb6386e0fe3140a04b3e5510be6e2d4f82aa2f4721b0ad5d0be77eaed33ba7
917dcf50fbe1989badefb0f1eb5a3fd2541233940692c8cdd94d1789a030efc2
98b5dc42355f2c732b265a6a9aaeede546b02052117edc17daf29012eeaa8941
d92a931f38272e8e80d17babb82b1d8f16b71825ae76182533e47179d723531e
7dbcb46caddc1dbc82e7fcecec7c3c1a7c77663c8d0060115edd4f3253fdfcba
3c46daf8ad850a59f9d757ff6dd0ed2b08ffad7e88cd35bd0b09f06f537701e2
5db18e82927e4a767e72b6bf16e2e62f5fb719695d08bc570a1482332f2e2e7c
d904106bd753308511e190b50f9c6dcc7269470aed01de9035edc4c41d9c7175
""".split()

CAPS = {
    "south-to-north": ("55af2e3ec22cac68466d490499d84b08d91aa8bce391bc6392e104340f5d5542", 1136, 1., .170993),
    "north-to-south": ("a654ad3676d1959b9a854cfa47a22159d1f5bef00935e3c6b8653c443618ee02", 1100,-1., .445134),
}
RTOL, ATOL, TAIL_LIMIT = 2e-12, 2e-15, 1e-22
START_K, FINAL_K = 2048, 16384
BLOCK_BYTES, UPLOAD_BYTES = 12 << 20, 448 << 20
NODES = .5*(1-np.cos(np.pi*np.arange(8)/7))
NODES[0], NODES[-1] = 0., 1.
INVERSE = np.linalg.inv(np.array([[math.comb(7,j)*u**j*(1-u)**(7-j)
                                   for j in range(8)] for u in NODES]))


def grid(k):
    return 1 << (2*(k+708)).bit_length()


def padding(value, k):
    if len(value) == k+1:
        return value
    if len(value) > k+1:
        raise ValueError('decreasing Fourier order')
    return np.pad(value, ((0,k+1-len(value)),(0,0),(0,0)))


def same(left, right):
    return left.shape == right.shape and left.tobytes() == right.tobytes()


def write_json(path, obj):
    path.write_text(json.dumps(obj, sort_keys=True, separators=(',',':'))+'\n')


def run(args):
    cap_sha, modes, sign, remainder = CAPS[args.direction]
    if digest(args.cap) != cap_sha:
        raise ValueError("wrong true cap input")
    with np.load(args.cap) as cap:
        pressure = cap['pressure']
        if int(cap['mode']) != 355 or pressure.shape != (modes,) or not np.array_equal(cap['order'], np.arange(modes)):
            raise ValueError("incompatible cap order")
    bank = CollarBank(args.archive, SOUTH[1], NORTH[0])
    for f in args.archive.rglob('rows.bin'):
        recorded = {line.split()[-1]:line.split()[0] for line in f.with_name('hashes.txt').read_text().splitlines() if line.split()}
        if bank.files[f.parent.name] != recorded['rows.bin']:
            raise ValueError("changed original cubic bank")
    pinned = {f'material-eight-shard-{i}-47927124421':v for i,v in enumerate(BANK_SHA)}
    if bank.files != pinned or len(bank.rows) != 3930:
        raise ValueError("incomplete physical coefficient tape")
    backward = sign < 0
    indices = list(range(len(bank.rows)))
    if backward:
        indices.reverse()
    edges = [(i*len(indices))//8 for i in range(9)]
    source_sha = digest(Path(__file__))
    identity = dict(direction=args.direction, cap=cap_sha, source=source_sha,
                    bank=bank.files, south=list(SOUTH), north=list(NORTH),
                    rtol=RTOL, atol=ATOL, threshold=TAIL_LIMIT, edges=edges)
    fs = args.folder
    fs.mkdir(parents=True,exist_ok=True)
    batch = fs/'data'
    ck = fs/'checkpoint'
    for d in (batch,ck):
        d.mkdir(exist_ok=True)
        if any(d.iterdir()):
            raise ValueError("output directories must be empty")
    k, position = START_K, 0
    flow = FourierFlow(bank,k,grid(k),1)
    scaled = np.zeros((k+1,1,2))
    scaled[355,0,0] = 1.
    scaled[:modes,0,1] = sign*pressure/flow.lam[355]
    physical = flow.physical(scaled)
    initial = physical.copy()
    history, ledger = [], []
    peak_outer = 0.
    accepted_steps = 0
    if args.resume:
        meta = json.loads((args.resume/'checkpoint.json').read_text())
        cp = args.resume/'state.npz'
        if meta['identity'] != identity or meta['stateSHA256'] != digest(cp):
            raise ValueError("incompatible or damaged checkpoint")
        k,position = meta['K'],meta['end']
        if k not in (2048,4096,8192,16384) or not 0 < position <= len(indices):
            raise ValueError("invalid checkpoint extent")
        flow = FourierFlow(bank,k,grid(k),1)
        with np.load(cp) as z:
            scaled, physical = z['scaled'], z['physical']
            if not same(z['initial'],initial) or not same(flow.physical(scaled),physical):
                raise ValueError("checkpoint physical data disagree with the launch or scaling")
        history,ledger = meta['history'],meta['ledger']
        accepted_steps, peak_outer = meta['steps'],meta['acceptedOuterMaximum']
        if ledger[-1]['end'] != position or ledger[0]['first'] != 0 or any(a['end']!=b['first'] for a,b in zip(ledger,ledger[1:])):
            raise ValueError("incomplete checkpoint manifest chain")
    minimum, maximum = edges[args.piece:args.piece+2]
    if position >= maximum:
        return
    if position < minimum:
        raise ValueError("previous physical piece is required")
    batch_start = position
    block_no = 0
    serialized, pending, pending_bytes, rows, expansions = 0, [], 0, [], []
    start = time.monotonic()

    def flush():
        nonlocal pending_bytes, serialized, block_no
        if not pending:
            return
        path = batch/f'wave-{block_no:05d}.npz'
        np.savez_compressed(path, native=np.array([r[0] for r in pending],dtype=np.int64),
            interval=np.array([r[1] for r in pending]), local=np.array([r[2] for r in pending]),
            bernstein=np.stack([r[3] for r in pending]))
        n = pending[0][3].shape[1]-1
        size = path.stat().st_size
        rows.append(dict(name=path.name,sha256=digest(path),bytes=size,cells=len(pending),K=n,
                         samples=grid(n),nativeFirst=int(pending[0][0]),nativeLast=int(pending[-1][0])))
        block_no += 1
        serialized += size
        pending.clear()
        pending_bytes = 0

    def upload(folder,name):
        reply = fs/'upload.json'
        reply.unlink(missing_ok=True)
        subprocess.run(['node',str(args.uploader),str(folder),name,str(reply)],check=True)
        result = json.loads(reply.read_text())
        if int(result['id']) <= 0:
            raise RuntimeError("artifact upload missing remote receipt")
        return dict(name=name,id=int(result['id']),digest=result.get('digest'),run=os.environ['GITHUB_RUN_ID'])

    def publish(end):
        nonlocal serialized, block_no, batch_start
        flush()
        if end <= batch_start or not rows:
            raise ValueError("empty physical upload")
        tag=('sn' if not backward else 'ns')+f'-{end:04d}-'+os.environ['GITHUB_RUN_ID']+'-'+os.environ['GITHUB_RUN_ATTEMPT']
        manifest = batch/'blocks.json'
        write_json(manifest,dict(piece=args.piece,first=batch_start,end=end,blocks=rows,expansions=expansions,
                                 intervals="physical increasing clock in every P7 array",identity=identity))
        data = upload(batch,'cap-wave-data-'+tag)
        ledger.append(dict(first=batch_start,end=end,artifact=data,manifestSHA256=digest(manifest)))
        state_path=ck/'state.npz'
        np.savez_compressed(state_path,scaled=scaled,physical=physical,initial=initial)
        meta=dict(identity=identity,stateSHA256=digest(state_path),K=k,end=end,steps=accepted_steps,
                  acceptedOuterMaximum=peak_outer,history=history,ledger=ledger,launch=355,
                  outwardPressureMultiplier=sign,trueLaunchConormalRadiusBeforeScaling=remainder)
        if end==len(indices):
            endpoint = ck/'endpoints.npz'
            np.savez_compressed(endpoint,initial=padding(initial,k),terminal=physical,order=np.arange(k+1))
            meta['endpointSHA256']=digest(endpoint)
        write_json(ck/'checkpoint.json',meta)
        print('SIGNED_ADAPTIVE_CHECKPOINT',end,k,accepted_steps,upload(ck,'cap-wave-ck-'+tag),flush=True)
        latest=fs/'latest'
        latest.mkdir(exist_ok=True)
        for f in ck.iterdir():
            shutil.copy2(f,latest/f.name)
        for d in (batch,ck):
            for f in d.iterdir():
                f.unlink()
        rows.clear()
        expansions.clear()
        serialized,block_no,batch_start=0,0,end

    for count in range(position,maximum):
        index=indices[count]
        left,right=bank.rows[index][0][:2]
        lo,hi=max(left,SOUTH[1]),min(right,NORTH[0])
        if not lo < hi:
            raise ValueError("empty native segment")
        coord=0.
        while coord < 1.:
            step=flow.prepare(index,lo,hi,backward)
            ode=DOP853(flow.fun,coord,scaled.reshape(-1),1.,rtol=RTOL,atol=ATOL,
                       max_step=step,first_step=min(step,1-coord))
            grow=False
            while ode.status=='running':
                old=scaled
                a=ode.t
                message=ode.step()
                if ode.status=='failed':
                    raise RuntimeError(message)
                b=ode.t
                values=ode.dense_output()(a+(b-a)*NODES).T.copy()
                values[0],values[-1]=old.reshape(-1),ode.y
                samples=values.reshape(8,k+1,1,2)
                tails=[float(np.max(np.sum(samples[:,-n:]*samples[:,-n:],axis=(1,2,3)))) for n in (128,256)]
                if not np.isfinite(tails).all() or not np.isfinite(values).all():
                    raise ValueError("nonfinite trial")
                if max(tails)>TAIL_LIMIT:
                    # Nothing from the rejected step enters the P7 tape.
                    if k==FINAL_K:
                        raise RuntimeError(f"resolved-order limit at native {index}, local {a}, outer energies {tails}")
                    flush()
                    event=dict(native=index,local=a,rawK=k,outer128=tails[0],outer256=tails[1])
                    history.append(event)
                    expansions.append(event)
                    k*=2
                    scaled=padding(old,k)
                    physical=padding(physical,k)
                    flow=FourierFlow(bank,k,grid(k),1)
                    if not same(flow.physical(scaled),physical):
                        raise ValueError("loss of physical C0 on Fourier enlargement")
                    coord=a
                    grow=True
                    print('GROW_FOURIER_ORDER',event,'newK',k,flush=True)
                    break
                peak_outer=max(peak_outer,*tails)
                poly=(INVERSE@values).reshape(8,k+1,1,2)
                poly[:,:,:,0] /= flow.lam[None,:,None]
                scaled=ode.y.reshape(k+1,1,2).copy()
                next_physical=flow.physical(scaled)
                poly[0],poly[-1]=physical,next_physical
                physical=next_physical
                local=(a,b)
                if backward:
                    poly=poly[::-1].copy()
                    local=(1-b,1-a)
                pending.append((index,(lo,hi),local,poly))
                pending_bytes+=poly.nbytes
                accepted_steps+=1
                if pending_bytes>=BLOCK_BYTES:
                    flush()
                coord=b
            if not grow and coord!=1.:
                raise ValueError("incomplete native interval")
        if serialized>=UPLOAD_BYTES or count+1==maximum:
            publish(count+1)
        if (count+1)%64==0:
            print('ADAPTIVE_NATIVE_ROWS',count+1,'K',k,'steps',accepted_steps,'elapsed',time.monotonic()-start,flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('archive','cap','folder','uploader'):
        ap.add_argument(name,type=Path)
    ap.add_argument('--direction',required=True,choices=tuple(CAPS))
    ap.add_argument('--piece',type=int,required=True,choices=range(8))
    ap.add_argument('--resume',type=Path)
    run(ap.parse_args())
