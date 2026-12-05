import os,sys,json,subprocess,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from scipy.optimize import minimize
import argparse,hashlib,tempfile
parser=argparse.ArgumentParser()
parser.add_argument('--iterations',type=int,default=3)
parser.add_argument('--seed',type=Path)
args=parser.parse_args()
jsfile=Path(__file__).resolve().with_suffix('.mjs')
here=Path(tempfile.mkdtemp(prefix='material-cap-closure-'))
state=here/'optics-high-active.json'
if args.seed:
    state.write_text(args.seed.read_text())
else:
    config=dict(nw=63,nj=30,n=1024,nx=850,m=64,res=500,pole=8,end=.00003,steps=3,fold=True)
    controls=[0.]*(config['nw']+config['nj']+8)+[-.00055,.342]
    state.write_text(json.dumps(dict(cf=config,v=controls)))
def call(s,tag='base',j=0):
    p=subprocess.run(['node',str(jsfile),str(s),tag,str(j)],capture_output=True)
    if p.returncode:raise ValueError(p.stderr.decode()[:500])
    return json.loads(p.stdout)
for it in range(args.iterations):
    spec=json.loads(state.read_text());cf=spec['cf'];v=np.array(spec['v']);nw,nj,m=cf['nw'],cf['nj'],cf['m'];npz=cf.get('npsi',0);nf=int(cf.get('freeMoment',False));total=len(v)
    b=call(state);e=np.array(b['err']);geo=np.array(b['geo']);C=np.array(b['C'][:m]);M=np.array(b['M'][:m]);cap=np.array(b['cap']);f=np.array(b['fold'][:7]);wgrid=np.array(b['wgrid'])
    print('BASE',it,'m',m,'norms',np.linalg.norm(e[:48]),np.linalg.norm(e[48:]),'fold',f,'metric',b['range'],geo[0],max(geo[1:]),flush=True)
    spec['b']={k:b[k] for k in ('a','s','C','M','cm','fold','wgrid','gp','rmin','rmax')}
    state.write_text(json.dumps(spec))
    anchors=sorted(set(min(z,m-1) for z in [0,1,2,3,4,5,7,9,11,14,17,20,23,27,31,35,39,43,47,51,55,59,63,71,79,95,m-1]))
    jobs=[('C',j) for j in anchors]+[('pos',j) for j in range(8)]+[('ang',j) for j in range(nw)]+[('mer',j) for j in range(nj)]+[('dt',0),('H',0)]+[('psi',j) for j in range(npz)]+[('free',j) for j in range(nf)]
    with ThreadPoolExecutor(max_workers=4) as ex:
        vals=dict(zip(jobs,ex.map(lambda x:call(state,*x),jobs)))
    jcData={j:(vals['C',j]['cap']-cap)/.00001 for j in anchors};JC=np.zeros((m,m))
    for off in range(1-m,m):
        valid=[j for j in anchors if 0<=j+off<m]
        if not valid:continue
        js=np.arange(max(0,-off),min(m,m-off));JC[js+off,js]=np.interp(js,valid,[jcData[j][j+off] for j in valid])
    J=[];JF=[];JG=[];JW=[];JO=[]
    for k,n,h in [('ang',nw,.000006),('mer',nj,.00015),('pos',8,.0002),('psi',npz,.000003),('free',nf,.000006),('dt',1,.00002),('H',1,.00015)]:
        for j in range(n):
            z=vals[k,j]
            if k in ('H','pos'):der=(z['cap']-cap-(np.array(z['M'][:m])-M))/h
            else:der=(JC@(z['C'][:m]-C)-(z['M'][:m]-M))/h
            J.append(der)
            JF.append((np.array(z.get('fold',f)[:7])-f)/h if k!='pos' else np.zeros(len(f)))
            JG.append((np.array(z.get('geo',geo))-geo)/h if k in ('H','pos') else np.zeros(len(geo)))
            JW.append((np.array(z['wgrid'])-wgrid)/h)
            JO.append((z['O']-b['O'])/h if k in ('ang','psi','free') else 0.)
    J,JF,JG,JW=(np.array(x).T for x in (J,JF,JG,JW))
    weight=np.ones(m);weight[48:]=.70; weight[::3]*=1.15
    fw=np.array([.13,.10,.10,.075,.075,.05,.05])
    D=np.vstack((1000*weight[:,None]*J,1000*fw[:,None]*JF));r=np.r_[1000*weight*e,1000*fw*f]
    reg=np.r_[14*(1+np.arange(nw)/38)**1.2,.08*(1+np.arange(nj)/21)**.7,np.full(8,.35),np.full(npz,24.),np.full(nf,28.),5,.4]
    H=D.T@D+np.diag(reg**2);y=D.T@r
    A=np.vstack((JG,JW,-JW,np.array(JO),-np.array(JO)));cb=np.r_[1.674-geo[0],np.full(len(geo)-1,58.3)-geo[1:],np.full(len(wgrid),1.30)-wgrid,wgrid-np.full(len(wgrid),.72),.0018+.207356125-b['O'],.0018-.207356125+b['O']]
    lim=np.r_[.003/(1+np.arange(nw)/80),np.full(nj,.11),np.full(8,.065),np.full(npz,.0009),np.full(nf,.0012),.0009,.004]
    As=A*lim[None,:];Hs=lim[:,None]*H*lim[None,:];ys=lim*y
    sol=minimize(lambda x:.5*x@Hs@x+ys@x,np.zeros(total),jac=lambda x:Hs@x+ys,constraints=[dict(type='ineq',fun=lambda x:cb-As@x,jac=lambda x:-As)],bounds=[(-1.,1.)]*total,method='SLSQP',options=dict(maxiter=900,ftol=1e-12))
    sol.x=sol.x*lim
    print('PRED',np.linalg.norm(e+J@sol.x),np.linalg.norm(f+JF@sol.x),np.max(np.abs(sol.x[:nw])),sol.success,flush=True)
    best=None;old=np.linalg.norm(r)
    for alf in [1.,.65,.35,.16]:
        tv=v+alf*sol.x;tp=here/'optics-high-trial.json';tp.write_text(json.dumps(dict(cf=cf,v=tv.tolist())))
        a=call(tp);rr=np.array(a['err']);ff=np.array(a['fold'][:7]);cost=1000*np.linalg.norm(np.r_[weight*rr,fw*ff]);cm=max(a['geo'][1:])
        print('TRIAL',alf,np.linalg.norm(rr[:48]),np.linalg.norm(rr[48:]),cost,cm,a['range'],flush=True)
        if cm<61.5 and (not best or cost<best[0]):best=(cost,tv,a)
        if cost<.75*old and cm<58.0:break
    if not best or best[0]>=old:break
    dest=json.dumps(dict(cf=cf,v=best[1].tolist()))
    state.write_text(dest);(here/f'optics-high-step{it}.json').write_text(dest)
    print('EXACT_VECTOR',dest,flush=True)
    print('VECTOR_SHA256',hashlib.sha256(dest.encode()).hexdigest(),flush=True)

# Separate angular and radial discretizations. This includes 16 rows outside
# the complete training band. Keep only the controls and short metrics.
spec=json.loads(state.read_text())
spec.pop('b',None)
verify={**spec,'cf':{**spec['cf'],'n':2*spec['cf']['n'],'nx':max(1450,round(1.65*spec['cf']['nx'])),'m':spec['cf']['m']+16,'res':round(1.5*spec['cf']['res']),'pole':spec['cf']['pole']+1.,'end':spec['cf']['end']/2,'steps':4}}
check=here/'independent.json';check.write_text(json.dumps(verify))
a=call(check)
err=np.array(a['err'])
print('INDEPENDENT',json.dumps(dict(config=verify['cf'],l2=float(np.linalg.norm(err)),first48=float(np.linalg.norm(err[:48])),rows49to64=float(np.linalg.norm(err[48:64])),untrained=float(np.linalg.norm(err[spec['cf']['m']:])),max_row=int(2*(np.argmax(np.abs(err))+1)),max_abs=float(np.max(np.abs(err))),mean_delta=a['mean']-a['cm'],fold=a['fold'][:7],length=a['geo'][0],sampled_cofactor=max(a['geo'][1:]),sampled_shape=a['peak'],waist_min=a['rmin'],waist_gradient=a['gp'],warp=a['range'],bulk_vs_direct_l2=float(np.linalg.norm(a['bulk'])),bulk_vs_direct_smoothed_l2=float(np.linalg.norm(np.array(a['bulk'])/(2*np.arange(1,len(a['bulk'])+1))**2))),allow_nan=False),flush=True)
try:
    conversion=call(check,'qcheck')
    print('INDEPENDENT_PHYSICAL_B_DIRICHLET',json.dumps(conversion,allow_nan=False),flush=True)
except (ValueError,subprocess.CalledProcessError) as failure:
    print('INDEPENDENT_PHYSICAL_B_DIRICHLET_FAILED',str(failure)[:550],flush=True)
vec=json.dumps(spec,sort_keys=True,separators=(',',':'),allow_nan=False)
print('FINAL_VECTOR',vec,flush=True)
print('FINAL_VECTOR_SHA256',hashlib.sha256(vec.encode()).hexdigest(),flush=True)
