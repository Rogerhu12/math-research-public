"""Two signed meridional responses from a single unshifted 47-mode factorization."""
import ast, hashlib, json, math, sys
from pathlib import Path
import numpy as np
from scipy.linalg import solve_banded
notes=Path(__file__).resolve().parent
area=Path(sys.argv[1]).resolve()
stage=sys.argv[2]
prefix="2026-12-07-e68bc6c3-"
def read(name):return json.loads((area/name).read_text())
def replace(s,a,b):
    if s.count(a)!=1:raise ValueError(a)
    return s.replace(a,b)
def streams(first):
    tag,size=('packed',25) if first==0 else ('tail',22)
    clocks=[];blocks=[]
    for i in range(4):
        name=f'{tag}-{i}';c=np.array(read(name+'.json'))
        f=area/(name+'.bin')
        if f.stat().st_size!=len(c)*size*10*8:raise ValueError('source byte count')
        clocks.append(c);blocks.append(np.memmap(f,dtype='<f8',mode='r',shape=(len(c),size,10)))
    c=np.concatenate(clocks);order=np.argsort(c[:,0]);c=c[order]
    if c[0,0]!=0 or np.any(c[1:,0]!=c[:-1,1]) or np.any(c[:,1]<=c[:,0]):raise ValueError('source gap')
    return c,np.concatenate(blocks)[order]
def shell():
    # The held angular direction and its normalized radial kernel are unchanged.
    src=(notes/(prefix+'R577-interior-shell-response.py')).read_text().split('def apply(kind):')[0]
    for a,b in [('np.zeros(25)','np.zeros(47)'),('    for a in out:a[:]=0','    # New w+ files already contain zero outside the active support.'),
        ('range(0,len(active),48)','range(0,len(active),8)'),('active[j:j+48]','active[j:j+8]'),('8,49,5','8,97,4'),('range(4)],dt,v[:,:,:,4]','range(3)],dt,v[:,:,:,3]'),
        ('core.cball(c,k),24,k','core.cball(c,k),46,k'),('slice(25)','slice(47)'),('(len(ix),25,1)','(len(ix),47,1)'),
        ('(len(L),25,10)','(len(L),47,10)'),('np.r_[cm[:,0],cm[-1,1],np.linspace','np.r_[cm[:,0],cm[-1,1],old[:,0],np.linspace')]:
        src=replace(src,a,b)
    c=np.concatenate([np.asarray(read(f'packed-{i}.json')) for i in range(4)])
    c=c[np.argsort(c[:,0])]
    if c[0,0]!=0 or np.any(c[1:,0]!=c[:-1,1]):raise ValueError('incomplete scalar clock')
    (area/'specific-load-head.json').write_text(json.dumps(c.tolist(),separators=(',',':')))
    scope={'__file__':str(notes/(prefix+'R577-interior-shell-response.py'))}
    exec(compile(src,scope['__file__'],'exec'),scope);scope['prepare']()
    for a,b in [('specific-load.bin','shell-value.bin'),('specific-flux.bin','shell-flux.bin'),('specific-load-head.json','shell-clock.json')]:
        (area/a).rename(area/b)
def polar():
    s=(notes/(prefix+'R570-packed-material-response.py')).read_text()
    low=ast.literal_eval(s.split('polar = ',1)[1].split('\n',1)[0])
    high=read('material47-signed-caps.json')
    if high['state']!='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203':raise ValueError('cap identity')
    center=[];err=[]
    for i,row in enumerate(high['rows']):
        bounds=[(a*1e-24,b*1e-24) for a,b in low[i]]
        bounds.extend((int(a)/2**128,int(b)/2**128) for a,b in row['intervals'][1:])
        if len(bounds)!=47:raise ValueError('polar moments')
        center.append([.5*(a+b) for a,b in bounds])
        err.append([.5*(b-a)+3e-15*(abs(a)+abs(b))+1e-40+row['primitiveRemainder'] for a,b in bounds])
    return np.array(center),np.array(err)
def loadpart(grid,c,model,dest,flux=False):
    edges=np.unique(np.r_[grid,c[:,0],c[-1,1]]);L,R=edges[:-1],edges[1:]
    i=np.searchsorted(grid,L,side='right')-1;j=np.searchsorted(c[:,0],L,side='right')-1
    if grid[0]!=c[0,0] or grid[-1]!=c[-1,1] or np.any(R>grid[i+1]) or np.any(R>c[j,1]):raise ValueError('source clock')
    for n in range(0,len(L),256):
        ix=slice(n,n+256);a,b=L[ix],R[ix];u,v=i[ix],j[ix];lo,hi=c[v,:2].T;h=grid[u+1]-grid[u]
        for x,w in zip(*np.polynomial.legendre.leggauss(5)):
            t=(a+b+x*(b-a))/2;s=(2*t-lo-hi)/(hi-lo);f=model[v,:,8].copy()
            for k in range(7,-1,-1):f=f*s[:,None]+model[v,:,k]
            f*=((b-a)*w/2)[:,None]
            if flux:p=-f/h[:,None];q=-p
            else:
                z=(t-grid[u])/h;p=f*(1-z[:,None]);q=f*z[:,None]
            np.add.at(dest,u,p);np.add.at(dest,u+1,q)
def select():
    head=read('directional-head.json');grid=np.array(head['grid']);rhs=np.zeros((len(grid),47,2))
    for first,last in [(0,25),(25,47)]:
        clock,data=streams(first);loadpart(grid,clock,data,rhs[:,first:last,0]);del data
    c=np.array(read('shell-clock.json'))
    for which in ('value','flux'):
        data=np.memmap(area/f'shell-{which}.bin',mode='r',dtype='<f8',shape=(len(c),47,10))
        loadpart(grid,c,data,rhs[:,:,1],flux=which=='flux')
    cap,_=polar();rhs[0,:,0]+=cap[0];rhs[-1,:,0]+=cap[1]
    src=(notes/(prefix+'R570-selected-three-responses.py')).read_text()
    src=src[src.index('def select():'):src.index('    base=json.loads',src.index('def select():'))]
    for a,b in [('physical25-caps','material47-polar-design'),('e=25','e=47'),('!=24','!=46'),('2075','7003')]:
        if a not in src:raise ValueError(a)
        src=src.replace(a,b)
    src+="""
    y=np.zeros((n,4),order='F');y[:,:2]=-rhs.reshape(n,2);y[:,2:]=columns.reshape(n,2)/np.array([16,1])
    X=solve_banded((w,w),A,y,overwrite_ab=True,overwrite_b=True,check_finite=False)
    g=np.zeros((2,n));g[0,0]=1;g[0,n-e]=-1
    g[1,head['anchor']*e+modes[1:]]=(1-.43**2)*modes[1:]*.43**(modes[1:]-1)
    M=g@X;target=np.zeros((2,2));target[:,0]=[-150339791332564632726461/2**128,-29756493648893159442542/2**128]
    params=np.linalg.solve(M[:,2:],M[:,:2]-target)
    for k,name in enumerate(('negative-newton','unit-shell')):
        z=np.r_[X[:,k]-X[:,2:]@params[:,k],params[:,k]].astype('<f8')
        if not np.isfinite(z).all():raise ValueError('nonfinite design')
        z.tofile(directory/(name+'.bin'))
        print('SELECTED_MATERIAL47',name,hashlib.sha256(z.tobytes()).hexdigest(),params[:,k].tolist(),flush=True)
"""
    context=dict(globals(),directory=area,rhs=rhs)
    exec(compile(src,'47-mode-selection','exec'),context);context['select']()
if __name__=='__main__':
    if stage=='shell':shell()
    elif stage=='select':select()
    else:raise ValueError(stage)

