"""Price the updated five meridian responses against the actual R608 differential."""
import argparse,json
from pathlib import Path
import numpy as np
from material_terminal_phase_row import only,digest
from material_terminal_original_phase_gate import rows
from material_terminal_phase_pair_costs import verified,OLD,POST
from material_terminal_joint_source import common_weights
from material_two_turn_meridian_center import NODE_SHA

UP=1.0000001
MU=4.79154174e-10

def run(root,out):
    base=only(root,'border-residual.npy').parent
    info=json.loads((base/'summary.json').read_text())
    if info['mesh']!=NODE_SHA or info['files']['nodes.npy']!=NODE_SHA or info['kind']!=['normal']*5 or info['meet']!=2032:
        raise ValueError('wrong increment or orientation')
    def read(name):
        p=base/name
        if digest(p)!=info['files'][name]: raise ValueError(name)
        return np.load(p,mmap_mode='r',allow_pickle=False)
    grid=read('nodes.npy'); values=read('values.npy'); pars=read('parameters.npy')
    gr=abs(read('border-residual.npy'))*UP+1e-138
    if (values.shape,pars.shape,gr.shape)!=((4120,355,5),(2,5),(2,5)):
        raise ValueError('wrong physical trace or parameter shape')
    h=np.diff(grid);j=np.arange(355);m=np.where(j,.5,1.);freq=1+9*j*j
    energy=np.zeros((4119,3,5));edges=np.zeros((4120,355,5));radius=np.zeros_like(edges)
    bubble=np.zeros((4119,5))
    for part in info['parts']:
        a,b=part['first'],part['end'];path=only(root/part['side'],'weak-actions.npz')
        if digest(path)!=part['files'][path.name]: raise ValueError('changed original action')
        with np.load(path) as f:
            energy[a:b]=f['energy'];bubble[a:b]=f['bubble']
            edges[a:b+1]+=f['endpoints']
            radius[a:b+1]+=5e-14*(f['endpointSum']+abs(f['endpoints']))+1e-138
    both=(np.r_[h,0]+np.r_[0,h])[:,None]*m*freq/56
    H=np.sqrt(energy.sum(axis=(0,1)))*UP
    Htotal=np.hypot(H,np.linalg.norm(pars,axis=0))*UP
    reference=np.sqrt(((abs(edges)+radius)**2/both[:,:,None]).sum(axis=(0,1))+bubble.sum(axis=0))*UP
    reference+=3e-11*(H+abs(pars).sum(axis=0))
    cuts=np.sqrt(np.sum(values[[0,-1]]**2*(m*np.sqrt(freq))[None,:,None],axis=1))*UP
    ordinary=reference+2.253431e-10*Htotal+UP*(.000090*cuts[0]+.000017*cuts[1])+8.16001e-6*abs(pars[0])
    tape=verified(root,'energies.bin','68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868')
    mer=np.fromfile(tape,offset=8,dtype='<f8').reshape(-1,12)
    if not(np.array_equal(mer[:,0],grid[:-1]) and np.array_equal(mer[:,1],grid[1:])):
        raise ValueError('different scalar model clock')
    W=common_weights(root,grid);param=np.empty((4119,4));seen=np.zeros(4119,dtype=bool)
    for p in root.rglob('eight-radial-complements.npz'):
        with np.load(p) as f:
            a,b=int(f['first']),int(f['end']);v=f['parameterError']
            if v.shape!=(b-a,4) or np.any(seen[a:b]) or np.min(v)<0:
                raise ValueError('wrong archived parameter radius')
            param[a:b]=v;seen[a:b]=True
    if not seen.all() or not np.isfinite(param).all(): raise ValueError('missing physical border cells')
    E=np.sqrt(energy)*UP;cs=[];us=[]
    for n,c in [('new.ndjson',OLD),('posterior.ndjson',POST)]:
        drift=rows(root,n,c,grid)
        d,s,g,v=((mer[:,8:]+drift[:,:4])*UP+1e-135).T
        A=np.stack((d[:,None]*E[:,0]+s[:,None]*E[:,1],
                    s[:,None]*E[:,0]+g[:,None]*E[:,1],v[:,None]*E[:,2]),axis=1)
        fd,fv,klo,khi=(param*UP).T;rt=np.sqrt(h)[:,None]*UP
        A[:,0]+=rt*(fd+drift[:,4])[:,None]*abs(pars[0])
        A[:,1]+=rt*khi[:,None]/291*abs(pars[1])
        A[:,2]+=rt*((fv+drift[:,5])[:,None]*abs(pars[0])+klo[:,None]*abs(pars[1]))
        cs.append(np.sqrt(np.sum(A*A/W[:,:,None],axis=(0,1)))*UP)
        us.append(np.sqrt(np.sum(A*A,axis=(0,1)))*UP)
    retained=np.max(cs,axis=0)+ordinary/np.sqrt(MU)
    # Only the action on the increment is charged here. Its finite-cell source
    # has a separate independently certified extension to the radial complement.
    z=1.533*(67.1*H+654*abs(pars[0])+229*abs(pars[1]))*UP
    price=np.hypot(retained,np.sqrt(306/.0998)*z)*UP
    result=dict(meridian=H.tolist(),parameters=pars.tolist(),physicalProductNorm=Htotal.tolist(),
       referenceRetained=reference.tolist(),capAndOrdinary=ordinary.tolist(),
       retained=retained.tolist(),ordinaryRetained=(np.max(us,axis=0)+ordinary).tolist(),
       completeComplementaryAction=z.tolist(),commonRoot=price.tolist(),gauges=gr.tolist())
    out.mkdir(exist_ok=True,parents=True)
    text=json.dumps(result)
    (out/'five-increment-gate.json').write_text(text+'\n')
    print('FIVE_CARTAN_INCREMENT_GATE',text,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();run(a.input,a.out)
