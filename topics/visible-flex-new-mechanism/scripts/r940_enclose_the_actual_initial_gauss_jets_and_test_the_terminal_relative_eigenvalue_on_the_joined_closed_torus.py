"""Resolve the real initial shape operator on demand for a sharper whole-torus tensor cover."""
from fractions import Fraction as F
from pathlib import Path
import json
import os
import subprocess
import numpy as np
import complete_joined_tensor_cover as previous

joint=previous.joint
RUN=48954056589
HASH='4e063d6092d724953a2725b667346a69140b35d7c6eba70b1f8bec8489f26600'
OUT='stronger_true_initial_supported_metric_cover_and_directed_two_net_terminal_witnesses.json'


def replace(s,a,b):
    if s.count(a)!=1:raise ValueError(('pinned interval kernel changed',a))
    return s.replace(a,b)


def compile_source():
    previous.prefix();p=Path('joined_cardinal_prefix.hpp');s=p.read_text()
    k='I control(const Grid&g,int k,int i,int j,int c,int dx,int dy){'
    extra="""
    if(dx+dy==2){
        I a=ctrl(g,k,i,j,c);
        if(dx==2)return I(g.nx)*I(g.nx)*(a-2*I(ctrl(g,k,i-1,j,c))+I(ctrl(g,k,i-2,j,c)));
        if(dy==2)return I(g.ny)*I(g.ny)*(a-2*I(ctrl(g,k,i,j-1,c))+I(ctrl(g,k,i,j-2,c)));
        return I(g.nx)*I(g.ny)*(a-I(ctrl(g,k,i-1,j,c))-I(ctrl(g,k,i,j-1,c))+I(ctrl(g,k,i-1,j-1,c)));
    }
"""
    p.write_text(replace(s,k,k+extra));src=Path('joined_metric.cpp').read_text()
    src=replace(src,'bool pass(int i,int j,const Tile& t){','#include "true_initial_gauss_reference.hpp"\nbool pass(int i,int j,const Tile& t){')
    tail='return pd(L[0],L[1],L[2])&&pd(U[0],U[1],U[2]);'
    src=replace(src,tail,"""
    if(pd(L[0],L[1],L[2])&&pd(U[0],U[1],U[2]))return true;
    Tang actual;if(!supported_initial(i,j,t,actual))return false;
    ref=gram(whiten(actual,f,c,h));
    for(int k=0;k<3;k++){L[k]=small*movie[k]-(I(1)-tolerance)*ref[k];U[k]=(I(1)+tolerance)*ref[k]-large*movie[k];}
    """+tail)
    src=replace(src,'    rest.open(', '    load_normal_terms();terminal_points();\n    rest.open(')
    src=replace(src,'        int i=ij/ny,j=ij%ny;', '        initial_reference_cache.clear();int i=ij/ny,j=ij%ny;')
    Path('exact_joined_metric.cpp').write_text(src)
    subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-ffp-contract=off','-fno-fast-math','exact_joined_metric.cpp','-o','exact_joined_metric'],check=True)


def relative_coord(q,n):
    x=(F(float(q))%1)*n;i=int(x);u=x-i;v=float(u)
    return i,(np.nextafter(v,-np.inf) if F(v)>u else v),(np.nextafter(v,np.inf) if F(v)<u else v)


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    coarse=json.loads((p/previous.OUT).read_text())
    if not coarse['complete'] or coarse['left']!=0 or coarse['source']!=previous.RUN or coarse['tolerance']!=[27,32] or coarse['choice']!=6:raise ValueError('wrong completed all-domain tensor')
    data,rec,a0,end,axes,cut,res,oldlaws,Y,early,late=joint.restore(p);K,tk,den,ep,R,cap,guards,cells,nodes,scales,_=data
    d=json.loads((p/joint.OUT).read_text())
    with np.load(p/joint.PAR,allow_pickle=False) as z:
        pick=int(z['chosen']);a=z['normal_laws'][pick].copy();unit=int(z['unit'])
    if d['selected']!=pick or pick!=coarse['choice'] or np.max(abs(Y))>=2**53 or den&(den-1):raise ArithmeticError('different exact family')
    rho=F(*coarse['total_radius_norm']);r=cap/10;tol=F(25,32);nx,ny=Y.shape[1:3]
    terms=[]
    for i,x in enumerate(a0):
        if x:terms.append([*joint.early.axes[i][:3],int(x),joint.early.UNIT,-1])
    for e,c,x in zip(axes,cut,a):
        if x:terms.append([*map(int,e),int(x),unit,int(c)])
    Path('actual-initial-support.meta').write_text(f'{r.numerator} {r.denominator} {len(terms)}\n'+''.join(' '.join(map(str,z))+'\n' for z in terms))
    coord=np.unique(np.asarray(d['worst'])[:,pick,:,1:].reshape(-1,2),axis=0);lines=[]
    for x,y in coord:
        i,x0,x1=relative_coord(x,nx);j,y0,y1=relative_coord(y,ny)
        lines.append(f'{i} {j} {x0} {x1} {y0} {y1}\n')
    Path('terminal-comparison.txt').write_text(f'{len(lines)} {int(scales[-1])/joint.old.UNIT}\n'+''.join(lines))
    bounds=[]
    for k in range(len(tk)-1):
        leaves=[(lo,hi,min(int(scales[z]),int(scales[z+1])),max(int(scales[z]),int(scales[z+1]))) for z,(j,lo,hi,_) in enumerate(cells) if j==k]
        if not leaves or leaves[0][0]!=0 or leaves[-1][1]!=1 or any(x[1]!=y[0] for x,y in zip(leaves,leaves[1:])):raise ArithmeticError('incomplete physical clock')
        bounds.append((min(x[2] for x in leaves)/joint.old.UNIT,max(x[3] for x in leaves)/joint.old.UNIT,float(rho) if k==0 else 0.))
    Path('joined-cover.meta').write_text(f'{len(tk)} {nx} {ny} {float(tol)} {float(rho)}\n'+''.join(f'{sl} {sh} {rt}\n' for sl,sh,rt in bounds))
    binary=Path('joined-cover.f64');older=Path('earlier-terminal.f64')
    with binary.open('wb') as fp:
        for x in Y:(x.astype('<f8')/den).tofile(fp)
    (K[-1].astype('<f8')/den).tofile(older)
    out=dict(finished=False,source=RUN,source_zip=HASH,choice=pick,tolerance=[25,32],baseline_complete_tolerance=[27,32],term_count=len(terms),terminal_material_points=coord.tolist())
    def save():(o/OUT).write_text(json.dumps(out))
    save()
    try:
        compile_source()
        subprocess.run(['./exact_joined_metric',str(int(os.environ['BOUR_SCIENCE_START'])+294*60)],check=True)
    finally:binary.unlink(missing_ok=True);older.unlink(missing_ok=True)
    v=np.loadtxt(o/'actual-terminal-rayleigh-intervals.txt',ndmin=2);count=np.loadtxt(o/'continuous-joined-material-tile-counts.txt',dtype=np.int64,ndmin=2)
    if len(v)!=2*len(coord) or np.any(v[:,2:3]>v[:,3:]) or count.shape!=(nx*ny,5) or len(set(map(tuple,count[:,:2])))!=nx*ny:raise ArithmeticError('coverage or point counts incomplete')
    visits,leaves,left=map(int,count[:,2:].sum(axis=0))
    out.update(finished=True,complete=left==0,visits=visits,leaves=leaves,left=left,directed_terminal_rayleigh=v.tolist());save()
    print('directed terminal Rayleigh ratios for both physical worlds against the same supported initial tensor',v,flush=True)
    print('whole exact support jet cover',pick,float(tol),visits,leaves,left,flush=True)


if __name__=='__main__':main()
