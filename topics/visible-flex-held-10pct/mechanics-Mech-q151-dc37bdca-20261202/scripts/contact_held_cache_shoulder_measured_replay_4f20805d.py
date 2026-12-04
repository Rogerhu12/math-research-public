import ast,time,json,sys,hashlib,math,argparse,resource
from pathlib import Path
import numpy as np
from numpy.polynomial import polynomial as P
from contact_held_cache_shoulder_factors_4f20805d import attach_shoulder_factors
parser=argparse.ArgumentParser(description='Small exact-shoulder sampler comparison on the original tensor; no equilibrium or cap polynomial construction.')
parser.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parent)
parser.add_argument('--topic-scripts',type=Path,default=Path(__file__).resolve().parents[2]/'scripts')
parser.add_argument('--tensor',type=Path,required=True)
parser.add_argument('--out',type=Path,required=True)
args=parser.parse_args()
source={'geo.py':args.scripts/'q151_geometry.py','basis.py':args.topic_scripts/'smallcut_c2_representative.py','center.py':args.topic_scripts/'smallcut_center_lift.py'}
def run_nodes(file,condition,scope):
 tree=ast.parse(source[file].read_bytes());tree.body=[node for node in tree.body if condition(node)]
 exec(compile(tree,file,'exec'),scope)
def assigned(n,k):
 return isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id==k for t in n.targets)
g=dict(np=np,P=P,math=math)
run_nodes('basis.py',lambda n:isinstance(n,ast.ClassDef) and n.name=='SharedJetQuintic',g)
run_nodes('center.py',lambda n:assigned(n,'H'),g);g['CENTER_HERMITE']=g.pop('H')
tree=ast.parse(source['geo.py'].read_text())
wanted=('_shoulder','_rotate','_r','_step','_core','_fourier','_inverse_phi')
nodes=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in wanted or assigned(x,'JET_ORDERS') or assigned(x,'LENGTH')]
c=next(x for x in tree.body if isinstance(x,ast.ClassDef) and x.name=='Q151Geometry')
c.body=[n for n in c.body if (isinstance(n,ast.FunctionDef) and n.name=='_shoulder') or assigned(n,'L')]
nodes.append(c);tree.body=nodes;exec(compile(tree,'geo.py','exec'),g)
geo=g['Q151Geometry']();tensor=args.tensor
assert hashlib.sha256(tensor.read_bytes()).hexdigest()=='8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07'
with np.load(tensor,allow_pickle=False) as data:geo.data=dict(data)
geo.rep=g['SharedJetQuintic'](geo.data['knots'],geo.data['jets'])
print('raw shoulder tensor ready',flush=True)
u=np.arange(512)*2*np.pi/512
knots=geo.data['knots']
gauss_source=args.scripts/'amplitude_radial_equilibrium_4f20805d.py'
gauss_code=ast.parse(gauss_source.read_bytes())
gauss_code.body=[n for n in gauss_code.body if isinstance(n,ast.FunctionDef) and n.name=='gauss']
gauss_globals={'np':np}
exec(compile(gauss_code,str(gauss_source),'exec'),gauss_globals)
ss={k:gauss_globals['gauss'](knots[k:k+2],5)[0][:4] for k in (3,175,784)}
angles=[0.,*np.arange(7.5,180,15)]
def series():
 times={};sig={}
 for side in (1,-1):
  for k,q in ss.items():
   t=time.perf_counter()
   for ang in angles:
    a=np.deg2rad(ang);y=np.empty((6,4,512,3))
    for i in (0,2):
     for j in range(0,len(u),64): y[:,i:i+2,j:j+64]=g['_rotate'](geo._shoulder(q[i:i+2],u[j:j+64]-a),a,side)
    sig[f'{side}/{k}/{ang}']=hashlib.sha256(y.tobytes()).hexdigest()
   times[f'{side}/{k}']=time.perf_counter()-t
 return sig,times
r,a=series();print('reference',sum(a.values()),flush=True)
metrics=attach_shoulder_factors(geo);s,b=series();assert r==s
out=dict(gauss_source_sha256=hashlib.sha256(gauss_source.read_bytes()).hexdigest(),sample_radii_sha256={str(k):hashlib.sha256(q.tobytes()).hexdigest() for k,q in ss.items()},operator_sha256=hashlib.sha256(Path(sys.modules[attach_shoulder_factors.__module__].__file__).read_bytes()).hexdigest(),source_files_sha256={k:hashlib.sha256(path.read_bytes()).hexdigest() for k,path in source.items()},peak_process_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,source_tensor_sha256=hashlib.sha256(tensor.read_bytes()).hexdigest(),rules='Four true G5 nodes in each shoulder span and full 512-circle with the original 2x64 split',phases=angles,spans=list(ss),comparisons=len(r),reference_seconds=a,cache_seconds=b,stats=metrics,all_raw_hashes_identical=True,individual_six_jet_sha256=s,scope='Local shoulder source coordinates before unchanged common scale. This times the evaluation of these raw six jets only.')
args.out.parent.mkdir(parents=True,exist_ok=True)
args.out.write_text(json.dumps(out,indent=2)+'\n')
print('cached',sum(b.values()),'matches',len(s),metrics,flush=True)
