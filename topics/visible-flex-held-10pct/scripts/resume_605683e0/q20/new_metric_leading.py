"""Evaluate the physical linear response of the true new metric at both ends of every span."""
import argparse
import base64
import gzip
import hashlib
import json
from pathlib import Path
import numpy as np
def read(p):return json.loads(p.read_bytes())
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('graph_dir',type=Path);p.add_argument('out',type=Path);p.add_argument('--m2',required=True,type=float);a=p.parse_args();d=a.graph_dir
    port=read(d/'linear-port.json')
    assert port['config_sha256']=='6d838a020a439d130010569986af80a980550bc4781219ede80044fecc94fa9b'
    assert port['graph_sha256']==digest(d/'graph.json.gz')=='e84793443f7cb7a9f53a9da613e09cf825d9b26f40b65453ff9bb1bb73eee2e7'
    assert port['geometry_sha256']==digest(d/'geometry.json')=='9180a0b616e7b1555810ccc12e1503c1b92157693de1dac4331740471227068e'
    with gzip.open(d/'graph.json.gz') as f:grid=json.load(f)
    def data(key):return np.stack([np.frombuffer(base64.b64decode(b),dtype='<f8') for b in grid[key]])
    G=data('graphs');V=data('gains')
    mu,ri,wi,ro,wo,ratio,cell,part=np.asarray(read(d/'geometry.json')).T
    assert G.shape==(1153,24) and V.shape==(1152,24) and np.isfinite(V).all() and (V[:,0]!=0).all()
    h=a.m2;m=2;q=np.empty(1153);q[0]=h/ro[0]**4
    for i in range(1152):q[i+1]=q[i]/V[i,0]
    pi=q*G[:,0]
    def coefficients(r,w,u,z):
        height=r**4*u
        hr=m*m*height/r+np.sqrt(12)*mu*z/(r**4*w)
        A=(hr-(1+w*w)*m*m*height/r)/w
        direct=np.sqrt(12)*mu*z/(r**4*w*w)-w*m*m*r**3*u
        assert np.max(abs(A-direct)/(1+abs(direct)))<2e-12
        return direct,height,hr
    inner=coefficients(ri,wi,q[1:],pi[1:]);outer=coefficients(ro,wo,q[:-1],ratio*pi[:-1])
    rows=[]
    for side,(fields,r) in enumerate([(inner,ri),(outer,ro)]):
        for n in range(1152):
            c,hh,hh_r=(v[n] for v in fields)
            rows.append(dict(n=n,side=['inner','outer'][side],cell=int(cell[n]),piece=int(part[n]),r=float(r[n]),A_cos2=float(c),H2=float(hh),Hr2=float(hh_r)))
    rows.sort(key=lambda s:abs(s['A_cos2']),reverse=True)
    worst=rows[0];peak=abs(worst['A_cos2'])
    assert abs(outer[0][0]-(port['D'][0]-(1+wo[0]**2)*4/ro[0])*h/wo[0])<1e-12
    assert all(np.isfinite(q).all() for q in (G,V,inner,outer))
    directory=a.out;directory.mkdir(exist_ok=True,parents=True)
    with (directory/'all-ends.json.gz').open('wb') as f:
        with gzip.GzipFile(fileobj=f,filename='',mode='wb',mtime=0) as z:z.write(json.dumps(rows,separators=(',',':'),allow_nan=False).encode())
    ranked=[]
    for n in range(8):
        w=next(s for s in rows if s['cell']==n)
        ranked.append(w)
    result=dict(m2_height=h,scanned_ends=2304,spacing=2,cut_Acos=float(outer[0][0]),amplitude_derivative_min=-peak,linear_floor_at_amplitude_one=1-peak,
                worst=worst,theta_of_min='pi/2 modulo pi' if worst['A_cos2']>0 else '0 modulo pi',cell_worst=ranked,
                nominal_linear_guard_crossing=.99/peak,all_ends_sha256=digest(directory/'all-ends.json.gz'),
                scope='Exact angular cosine extrema for the numerical linear mode, at both ends of every one of the 1152 spans. No nonlinear root or continuous radial bound follows.')
    (directory/'summary.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
if __name__=='__main__':main()
