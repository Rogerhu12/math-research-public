"""Rebuild a fixed recorded q151 steering branch from its real .736 M32 Lobatto field."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from annulus_steer import Annulus,Q,fl,SOURCES,digest,control_shapes,split_window,geometry,sensitivities,assemble,condensed_step,curv

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','original_history','port','config','out'):
        p.add_argument('--'+k.replace('_','-'),type=Path,required=True)
    p.add_argument('--through',type=int,help='Only replay the first n recorded controls')
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True);z=np.load(a.field)
    inp=json.loads(a.config.read_text());hist=json.loads(a.original_history.read_text())
    assert tuple(hist['source_sha256'])==SOURCES and all(v['metric']==inp['base_metric'] for v in hist['history'])
    assert z['geometry'].item()==inp['base_metric'] and float(z['scale'])==inp['base_scale']
    matched=json.loads((a.field.parent/'history.json').read_text());assert any(v['accepted'] and v['field_sha256']==digest(a.field) for v in matched)
    port=json.loads(a.port.read_text());assert port['config_sha256']==fl.CONFIG and port['verified_prefix_graph_sha256']==fl.GRAPH
    assert digest(a.port.with_name('graph.json.gz'))==port['graph_sha256']
    s=inp['base_scale'];t=z['x'];H=z['Hphysical']/s;M=len(H);D=np.array(port['D'][:M])
    assert M==inp['modes']==32 and len(t)==685
    x=np.column_stack((z['y'].T,z['dy'].T));base=[(Q(l),Q(u),list(map(Q,c))) for l,u,c in hist['geometry']]
    previous=np.array([]);fl.RO=Q(1,10**5);output=[];explicit_basis=None;new=None
    for i,r in enumerate(inp['steps'][:a.through]):
        if 'reset_base' in r:
            assert new is not None
            reset=r['reset_base'];base=split_window(new,*reset['split_window'])
            explicit_basis=[tuple(v) for v in reset['basis']];previous=np.array([])
        params=np.array(r['controls']);basis=explicit_basis or control_shapes(base,inp['first'],len(params)>2*(len(base)-inp['first']))
        assert len(basis)==len(params) and len(params)>=len(previous)
        old=np.zeros(len(params));old[:len(previous)]=previous
        pre=Annulus(fl.numerical(geometry(base,basis,old)),H,D,inp['angles']);pre.scale=s;pre.qr=True
        new=geometry(base,basis,params)
        encoded=[[str(l),str(u),list(map(str,c))] for l,u,c in new]
        key=hashlib.sha256(json.dumps(encoded,separators=(',',':')).encode()).hexdigest();assert key==r['metric']
        m=Annulus(fl.numerical(new),H,D,inp['angles']);m.qr=True;goal=r['scale']
        sen=sensitivities(pre,t,x,base,basis);x=x+sen@np.r_[goal-s,params-old];del sen
        norms=[]
        for j in range(12):
            f,dom=assemble(m,t,x,goal);norms.append(float(np.max(abs(f))))
            if norms[-1]<3e-9 and dom>0:break
            dx=condensed_step(m,t,x,goal);merit=f@f
            for k in range(12):
                trial=x-2.**(-k)*dx;fz,dz=assemble(m,t,trial,goal)
                if dz>0 and fz@fz<merit:x=trial;break
            else:break
        if norms[-1]>=3e-9:raise ValueError(('The recorded physical root was not recovered',goal,norms))
        y,v=np.split(x,2,axis=1);path=a.out/f'field-{i:03d}.npz'
        np.savez_compressed(path,x=t,y=y.T,dy=v.T,geometry=key,scale=goal,Hphysical=goal*H)
        K,S=curv(t,x,M,m.background(t),97)
        rec=dict(accepted=True,field_sha256=digest(path),original_field_sha256=r['original_field'],modes=M,angles=inp['angles'],scale=goal,
                 radial_nodes=len(t),controls=r['controls'],control_basis=basis,minS=float(S.min()),sampled_local_principal=float(K.max()),
                 source_sha256=SOURCES,port_sha256=digest(a.port),iterations=norms)
        output.append(rec);(a.out/'history.json').write_text(json.dumps(output,indent=2)+'\n')
        (a.out/f'geometry-{i:03d}.json').write_text(json.dumps(dict(source_sha256=SOURCES,geometry=encoded,history=[dict(accepted=True,metric=key,scale=goal)]),indent=2)+'\n')
        print(i,goal,key,rec['field_sha256'],norms[-1],flush=True)
        previous=params;s=goal
if __name__=='__main__':main()
