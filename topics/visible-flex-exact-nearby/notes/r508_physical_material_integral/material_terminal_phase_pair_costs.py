"""R607 field, cut and border defects of the recovered phase and material pulse.""" 
import argparse, json
from pathlib import Path
import numpy as np
from material_terminal_phase_row import digest, only
from material_terminal_joint_source import common_weights

UP=1.0000001
ACT=["7a09451bd73fba9a06806b1f0002c73b6433a65a76341fbaf28e2fc6dd60b8fd","d87eba435006140e7b2d575cf88cb4619846fe557a0f52ec9be2c416905139d0","be0a5d9f8666b53a05c7395d0b7f31ddf536c6358eaf7e5bb10645c504790def","08a7ffbea3924ce8ffacf3df9d6eadaa846cb4685167b109e62226b5ad5693ff","74eba5c4f301a5de32d4178481bdf512efe703fc987eb70f902e24ba8fa4fe1b","02a2b9adf37f788ff3366a79f639e3f40d5d5c7cb8ea33f5c8e5bf4449f7b5b6","aef0002ce8c7d8e2589dce672622be48cc6948b144f29e19d1b64a282c2571c9","650deffed9b551770f6e9a36ab1f7471c302ce94fb5ec34054ab634fd8143ac6"]
ZSHA=["3300bf4c86de612bc4439dd9d1c27edc7d130ff0ea84c307f764e24d28e8f5e0","a0f7987ebe5d4630eeb251d370c46c0c428f4814c2d1a0d16d5acb003718409a","b04c7da66efb2b6c8c855710fcab0b528638af2f38eeb7e4da5f2af8e00360ba","39e603cb7123c87c2cb2ed8b74e79962495bc3f1dc39fd8fa1989817f1edc9a5","a52b563943ff9849daa1a85b5ef36430dbf055f66f07e1fe4c9bf33f3b0e54ef","fd715d6cfd80530dbf3ea8fd89ec5865d90ea8aab44cbedc9d73f9aea9253b3b","15a2c79a87a407786dc106a8959b5fd5ea5a729e1f5b69c4b6d744fcaac31ba3","52c20a18578eeb104370b118670db4183ac522e6e00e4b87af59ffdd82edcccb"]
OLD='e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848'
POST='fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff'
RHO=4.79154174e-10

def verified(root,name,key):
    for p in root.rglob(name):
        if digest(p)==key:return p
    raise ValueError('missing '+name+' '+key)

def run(root,out):
    file=verified(root,'energies.bin','68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868')
    raw=file.read_bytes()
    if raw[:8]!=b'MEREN001':raise ValueError('changed radial price record')
    mesh=np.frombuffer(raw,offset=8,dtype='<f8').reshape(4119,12)
    nodes=np.r_[mesh[:,0],mesh[-1,1]];width=np.diff(nodes)
    tr=verified(root,'trace-pair.npy','eebeeaf75aeffc0d706b446adbc1dd158ac80c5b6ef31728b52e290216cb6f71')
    if not np.array_equal(nodes,np.load(tr.with_name('nodes.npy'))):raise ValueError('changed time cells')
    m=np.where(np.arange(355),.5,1.);w2=1+(3*np.arange(355))**2
    y=np.load(tr,mmap_mode='r'); a=np.array(json.loads(tr.with_name('two-sided.json').read_text())['directPhysicalCoordinates'])
    energy=np.empty((4119,3,2));zsq=np.empty((4119,355,2));bubb=np.empty((4119,2))
    ends=np.zeros((4120,355,2));er=np.zeros_like(ends);border=np.zeros((4119,2))
    for part in range(8):
        i,j=part*4119//8,(part+1)*4119//8
        f=verified(root,'weak-actions.npz',ACT[part]);g=verified(root,'phase-radial-complement.npz',ZSHA[part])
        with np.load(f) as u,np.load(g) as z:
            if not (i==u['first']==z['first'] and j==u['end']==z['end']):raise ValueError('changed part')
            energy[i:j]=u['energy'];bubb[i:j]=u['bubble'];border[i:j]=u['physicalBorder']
            ends[i:j+1]+=u['endpoints'];er[i:j+1]+=5e-14*(u['endpointSum']+abs(u['endpoints']))+1e-140
            zsq[i:j]=z['unrestricted2']
    if min(np.min(energy),np.min(bubb),np.min(zsq),np.min(mesh[:,8:]))<0:raise ValueError('negative density')
    H=np.sqrt(np.sum(energy,axis=(0,1)))*UP
    E=np.sqrt(energy)*UP;zder=np.sqrt(np.sum(zsq,axis=(0,1)))*UP
    dualmass=(np.r_[width,0.]+np.r_[0.,width])[:,None]*(m*w2)[None,:]/56
    ref=np.sqrt(np.sum((abs(ends)+er)**2/dualmass[:,:,None],axis=(0,1))+np.sum(bubb,axis=0))*UP
    # Field centers measured by the signed, centered-basis reapplication.
    # Nominal physical columns and the two gauges are irreducible ports.
    ref+=3e-11*(H+[0.,np.sum(abs(a))])+1e-132
    pts=y[[0,-1]];cut=np.sqrt(np.sum((m*np.sqrt(w2))[None,:,None]*pts**2,axis=1))*UP
    gn=np.array(json.loads(tr.with_name('two-sided.json').read_text())['directGauge'])
    cols=np.sum(border.astype(np.longdouble),axis=0)
    W=common_weights(root,nodes)
    fields=[];allrows=[]
    for name,key in [('new.ndjson',OLD),('posterior.ndjson',POST)]:
        rows=np.array([json.loads(l) for l in verified(root,name,key).read_text().splitlines()])
        change=np.stack([np.max(rows[(rows[:,0]<r)&(rows[:,1]>l),2:],axis=0) for l,r in zip(nodes[:-1],nodes[1:])])
        if change.shape!=(4119,6) or np.min(change)<0:raise ValueError('incomplete physical change record')
        price=(mesh[:,8:]+change[:,:4])*UP+1e-140
        d,s,g,v=price.T
        loads=np.stack([d[:,None]*E[:,0]+s[:,None]*E[:,1],s[:,None]*E[:,0]+g[:,None]*E[:,1],v[:,None]*E[:,2]],axis=1)*UP
        K=(mesh[:,8:]+change[:,:4]);ds,ss,gs,vs=K.T
        if np.min(ds*gs)<=0:raise ValueError('degenerate Young diagonal')
        k=np.sqrt(ds/gs)
        oldW=(.05*np.stack([ds+ss*k,gs+ss/k,vs],axis=1)+[1e-10,1e-10,1e-9])*UP
        wq=np.sqrt(np.sum(oldW[:,:,None]*energy,axis=(0,1)))*UP
        Z=np.sqrt(np.sum((loads[:,0]+width[:,None]*(1062*loads[:,1]+loads[:,2])/11)**2,axis=0))*UP
        V=np.sqrt(np.sum(loads**2/W[:,:,None],axis=(0,1)))
        if np.any(~np.isfinite(V)):raise ValueError('invalid field weights')
        fields.append(dict(fieldWeighted=(V*UP).tolist(),fieldZero=Z.tolist(),physicalWeightNorm=wq.tolist(),
                           ordinary=(np.sqrt(np.sum(loads**2,axis=(0,1)))*UP).tolist()))
        allrows.append(loads)
    # The regular signed clocks use the R606 two free parameter rows in
    # the original Young norm. The retained dual below uses W/34+rho.
    regular=np.sqrt(.002062864)*abs(a[0])+np.sqrt(1.463023e-7)*abs(a[1])
    rzero=(np.sqrt(.000048153)*abs(a[0])+np.sqrt(2.354e-11)*abs(a[1]))
    qww=max(d['physicalWeightNorm'][0] for d in fields)
    trans=np.array([np.sqrt(.002062864),np.sqrt(1.463023e-7)])*qww
    cap=(.000090*cut[0]+.000017*cut[1])*1.000001
    cap[1]+=(1.000001*8e-6+1.6e-7)*abs(a[0])
    # Joint supported ordinary adjustment; both cut terms used the full
    # original allowances. The ordinary budgets include both gauges.
    Htot=np.hypot(H,[0.,np.linalg.norm(a)])*UP
    ordinary=ref+cap+2.253431e-10*Htot
    ordinary[1]+=np.linalg.norm(gn)+2e-12*1e-5
    trans[0]+=8e-6*cut[1,0]+1.6e-7*H[0]+3e-11*H[0]
    trans[1]+=3e-11*H[0]
    peak=np.max(np.array([d['fieldWeighted'] for d in fields]),axis=0)
    zbase=zder+np.max(np.array([d['fieldZero'] for d in fields]),axis=0)
    zbase+=1.533*2.253431e-10*Htot
    zbase[1]+=rzero
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'phase-pair-prices.npz',nodes=nodes,commonWeight=W,energy=energy,fieldError=np.stack(allrows))
    info=dict(H=H.tolist(),capHalfNorm=cut.tolist(),parameters=a.tolist(),gauge=gn.tolist(),referenceRetained=ref.tolist(),
        physicalBorder=cols.astype(float).tolist(),referenceZero=zder.tolist(),twoTubes=fields,
        ordinary=(ordinary*UP).tolist(),regularPulse=regular*UP,transposeParameter=(trans*UP).tolist(),
        fieldWeighted=(peak*UP).tolist(),zeroDerivative=(zbase*UP).tolist(),
        scope='base defects for the two encoded rows: add the true phase, both actual source/model measurements, and independent port scalar differences')
    (out/'phase-pair-prices.json').write_text(json.dumps(info)+'\n')
    print('R607_TWO_TRIAL_PRICES',json.dumps(info),flush=True)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--inputs',type=Path,required=True);a.add_argument('--out',type=Path,required=True)
    o=a.parse_args();run(o.inputs,o.out)
