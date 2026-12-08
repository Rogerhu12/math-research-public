"""Full angular leakage of the two signed P46 trials above material index 46."""
import hashlib, importlib.util, json, math, sys
from pathlib import Path
import numpy as np

root = Path(sys.argv[1])
notes = Path(__file__).resolve().parent
def read(name):
    paths = list(root.rglob(name))
    if len(paths) != 1:
        raise ValueError((name, len(paths)))
    return paths[0]
def local(name):
    spec = importlib.util.spec_from_file_location('ritzpoly', notes/name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
b = local('2026-12-06-e68bc6c3-R487-low-schur-ritz-polynomial.py')
j = np.arange(47)
head = json.loads(read('directional-head.json').read_text())
grid = np.asarray(head['grid'])
anchor = head['anchor']
assert len(grid)==19602
# L2 norm of the high Fourier part of each unnormalized multiplier.
# The last 7 columns bound the entire |k|>=93 tail in one contour estimate.
wide = json.loads((notes/'2026-12-07-e68bc6c3-R567-balanced-angular-strip-receipt.json').read_text())['rows'][-1]
assert wide['ReW']>.37684 and wide['C']<36.019 and wide['X']<8.355 and wide['M']<2.815
# On the .07158 physical strip w<1.725, |K|<5, |p|/w<1.564, |a|/w<1.325.
# |v| <= (8.661 + 1.564^2 + 1.325^2)/2. J=W^-3/2.
contour = np.array([157.,12.3,36.3,130.,1.64,2860.,454.])
unseen = np.sqrt(2.)*np.exp(-93*.07158)*contour*(1+1e-10)
full=[]
for role,sha in [('negative-newton','08193f119493fd303f34ecfcc782d15b2bf322eb04533a072f69203ea4661d10'),('unit-shell','ca70cbdbcbc4b5e7af1316376722883ed4d2620ef5b42c47a541432b3bcc28e0')]:
    data=read(role+'.bin').read_bytes()
    assert hashlib.sha256(data).hexdigest()==sha
    f=-np.frombuffer(data,dtype='<f8')
    y=f[:-2].reshape(len(grid),47,1); ds,dds=b.slopes(y,grid,anchor)
    for derivative in (ds,dds):
        v=(derivative[anchor-1,1]+derivative[anchor,0])/2
        derivative[anchor-1,1]=derivative[anchor,0]=v
    full.append((y,ds,dds,abs(f[-2])/16,abs(f[-1])))
results=np.zeros((2,6))
length=0.; count=0
for shard in range(4):
    clock=np.array(json.loads(read(f'operator6-{shard}.json').read_text()))
    rows=np.memmap(read(f'operator6-{shard}.bin'),dtype='<f8',mode='r',shape=(len(clock),7,93,8))
    for c in clock:
        l,r=c[:2]; ci=int(c[2]); count+=1
        if not r>l:raise ValueError('empty clock cell')
        h=r-l;length+=h
        y=np.concatenate(([l],grid[np.searchsorted(grid,l,'right'):np.searchsorted(grid,r,'left')],[r]))
        L,R=y[:-1],y[1:];ii=np.searchsorted(grid,L,'right')-1
        assert np.all(ii>=0) and np.all(R<=grid[ii+1])
        coord=b.coordinates(L,R,grid[ii],grid[ii+1],True)
        cmax=(np.sum(np.abs(rows[ci,:,:,:7]),axis=-1)+rows[ci,:,:,7])*(1+2e-12)+1e-245
        # The physical series contains two copies of the (normalized) nonzero moments.
        tails=np.sqrt(2*np.cumsum(cmax[:,::-1]**2,axis=1)[:,::-1]+unseen[:,None]**2)*(1+2e-12)+1e-240
        t=tails[:,47-j]; single=tails[:,47]
        c1=min(13.261,(sum(abs(c[3:10]))+c[10])*(1+2e-12))
        g=min(1.235,(sum(abs(c[11:18]))+c[18])*(1+2e-12))
        for n,(v,ds,dds,eta,kw) in enumerate(full):
            amp,rad,_,_=b.hfield(v,ds,dds,grid,ii,coord)
            a,p=[q.norm()[:,:,0] for q in [amp,rad]]
            angle=a*(3*j)
            fr=p@t[0]+angle@t[1]+eta*c1*single[4]
            ft=p@t[1]+angle@t[2]
            fv=a@t[3]+eta*(g*single[5]+c1*single[6])
            # Keep the external column separate. Both tests share the H1 energy.
            values=np.array([fr**2,ft**2,(fv/math.sqrt(1+141**2))**2,np.sum(a,axis=1)**2,np.sum(p,axis=1)**2,np.sum(angle,axis=1)**2])
            results[n]+=np.sum(values*(R-L),axis=1)*(1+2e-12)
if count!=11906 or abs(length-grid[-1]+grid[0])>1e-8: raise ValueError('incomplete clock')
for n,(field,ds,dds,eta,kw) in enumerate(full):
    prices=np.sqrt(results[n])*(1+4e-10)+1e-220
    total=math.hypot(prices[0],prices[1]+prices[2]*math.sqrt(19882)/141)*(1+2e-12)
    print('P46_SIGNED_TRIAL_LEAK',n,repr(prices.tolist()),repr(float(total)),eta,kw,flush=True)
