"""Physical nodal traces of the three calibrated normal trials and five source controls."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np


def one(root,name):
    f=list(root.rglob(name))
    if len(f)!=1:raise ValueError(('one exact material array required',name,len(f)))
    return f[0]


def checked(file,sha):
    with file.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=sha:raise ValueError(('different material array',file.name))
    return np.load(file,allow_pickle=False,mmap_mode='r')


def run(root,out):
    b=one(root,'border-residual.npy').parent
    s=json.loads((b/'summary.json').read_text())
    if s['meet']!=2032 or s['mesh']!='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff':
        raise ValueError('different two-cut meridian')
    y=checked(b/'values.npy',s['files']['values.npy'])
    pulse=checked(one(root,'trace-pair.npy'),'eebeeaf75aeffc0d706b446adbc1dd158ac80c5b6ef31728b52e290216cb6f71')
    if y.shape!=(4120,355,8) or pulse.shape!=(4120,355,2):raise ValueError('missing original physical normal trials')
    j=np.arange(355);n=3*j
    # Column 1 of the two-foot pair is the normal pulse. In the eight-RHS
    # array columns 0 and 1 are the genuine southern/northern mean sources.
    normal=(abs(pulse[:,:,1])+3.358096e-11*abs(y[:,:,0])+1.002192e-11*abs(y[:,:,1]))*(1+1e-10)+1e-149
    base=normal*1.349704e-8
    cuts=[]
    for side,k in enumerate([0,-1]):
        # The original projected polar lift is zero at these exact nodes.
        # The five old+increment heights are unchanged by the R620 reconstruction.
        x5=np.array([6.67505e-21,1.829266e-26,5.498069e-26]) if side==0 else np.array([6.67504e-21,5.707771e-28,1.721682e-27])
        widths=np.array([[np.sum(base[k]*n**d*np.cosh(n*b))+x5[d] for d in range(3)]
                         for b in (0.,.0009,.00225,.005)])*(1+1e-10)
        # Both polar clocks have .9997 < outward u < 1.003.
        dn=(.000698,.0001255)[side]
        angular=(((1.01**j)*n*(n+.003+1.))@base[k]+x5[2]+1.003*x5[1])/dn
        mean=(base[k,0]+x5[0])/2.09**2
        cuts.append(dict(strip=widths.tolist(),angular=float(angular*(1+1e-10)),mean=float(mean*(1+1e-10))))
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'calibrated-normal-nodal-majorants.npz',normal=normal,nodes=checked(b/'nodes.npy',s['mesh']))
    (out/'trial-endpoint-prices.json').write_text(json.dumps(cuts)+'\n')
    shape_samples(root,s,y,pulse,out)
    print('CALIBRATED_ANALYTIC_END_TRIAL',json.dumps(cuts),flush=True)

def shape_samples(root,s,y,pulse,out):
    from material_terminal_complete_element_observations import shapes,SAMPLES
    w=np.array([shapes(d) for d in SAMPLES])
    n=3*np.arange(355)
    mass=np.where(n,.5,1.)
    obs=np.zeros((4119,7,4,3));l2=np.zeros_like(obs)
    nodes=np.load(one(root,'trace-pair.npy').parent/'nodes.npy',allow_pickle=False)
    roots=np.array([np.sqrt(1+n*n)]).T
    source_parts=sorted(s['parts'],key=lambda z:z['first'])
    if [(p['first'],p['end']) for p in source_parts]!=[(0,2032),(2032,4119)]:raise ValueError('unequal mean cover')
    old_parts=[]
    for a in source_parts:
        f=one(root/'means'/a['side'],'interiors.npy')
        old_parts.append(checked(f,a['files']['interiors.npy']))
    pulses=sorted([(json.loads(x.read_text()),x) for x in (root/'pulse-body').rglob('part.json')],
                  key=lambda pair:pair[0]['first'])
    if [x['first'] for x,_ in pulses]!=[i*4119//8 for i in range(8)]:raise ValueError('unequal pulse cover')
    for rec,f in pulses:
        l=rec['first'];r=rec['end']
        if rec['traceSHA']!='eebeeaf75aeffc0d706b446adbc1dd158ac80c5b6ef31728b52e290216cb6f71':
            raise ValueError('different original pulse field')
        ib=checked(f.with_name('interiors.npy'),rec['interiorSHA'])
        for i in range(l,r):
            side=int(i>=2032);start=source_parts[side]['first']
            c=np.concatenate((pulse[i:i+2,:,1],ib[i-l,:,:,1]),axis=0)
            m=np.concatenate((y[i:i+2,:,:2],old_parts[side][i-start,:,:,:2]),axis=0)
            v=abs(w@c)+2e-14*(abs(w)@abs(c))
            for k,fee in ((0,3.358096e-11),(1,1.002192e-11)):
                v+=fee*(abs(w@m[:,:,k])+2e-14*(abs(w)@abs(m[:,:,k])))
            v=(v*1.349704e-8+1e-147)*(1+1e-9)
            for k,b in enumerate((0.,.0009,.00225,.005)):
                for d in range(3):
                    nrm=n**d*np.cosh(n*b)
                    sup=v@nrm
                    mean=np.sqrt((v*v)@(mass*n**(2*d)*np.cosh(2*n*b)))
                    ordinary=np.sqrt(np.sum(nrm*nrm/(mass*roots[:,0])))*1.00002
                    ordinary_l2=np.sqrt(np.max(n**(2*d)*np.cosh(2*n*b)/roots[:,0]))*1.00002
                    obs[i,:,k,d]=(sup+1.44401e-19*ordinary)*(1+1e-9)
                    l2[i,:,k,d]=(mean+1.44401e-19*ordinary_l2)*(1+1e-9)
                    # The radial P6 projector preserves endpoint heights.
                    # The true projected polar correction may fill its two
                    # support cells after radial projection, but is zero outside.
                    if i in (0,4118):
                        obs[i,1:-1,k,d]+=2.533*3.91701e-17*ordinary
                        l2[i,1:-1,k,d]+=2.533*3.91701e-17*ordinary_l2
                        j=0 if i==0 else -1
                        x5=((6.67505e-21,1.829266e-26,5.498069e-26),
                            (6.67504e-21,5.707771e-28,1.721682e-27))[side][d]
                        obs[i,j,k,d]=(sup[j]+x5)*(1+1e-9)
                        l2[i,j,k,d]=(mean[j]+x5)*(1+1e-9)
    if not np.isfinite(obs).all() or np.min(obs)<=0:raise ValueError('unpriced physical trial')
    np.savez_compressed(out/'actual-seven-shape-trial.npz',sup=obs*(1+1e-9),l2=l2*(1+1e-9),nodes=nodes)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();run(a.root,a.out)
