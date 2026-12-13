"""Check every initial fraction and every first-edge time of the physical quintic triangle."""
from collections import deque
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
from math import isqrt
import os
import subprocess
import time
import numpy as np
from flint import arb
from localized_focal_scale_repairs import law


def template(cover):
    def replace(a,old,new):
        if a.count(old)!=1:raise ValueError('unexpected rolling source '+old[:45])
        return a.replace(old,new)
    read=cover.read_string
    base=replace(read('spline','CPP'),'constexpr int n=81,m=73;','constexpr int n=97,m=101;')
    base=replace(base,'int main(int argc,char**argv){','int old_spline_main(int argc,char**argv){')
    paths=read('intrinsic_path_rectangles','SOURCE').split('void halve(')[0]+'\n}\n'
    pairs=read('spatial_double_pairs','EXTRA').split('int main(){')[0]
    pairs=replace(pairs,'void search_pair(int a,int b,int t){',read('complete_static_harmonic_torus_reach','SHORT')+'\nvoid search_pair(int a,int b,int t){')
    pairs=replace(pairs,'if(near_pair(A,B)){near++;return;}','if(near_pair(A,B)){near++;return;} if(close_path(A,B)){bypath++;return;}')
    main=read('certify_dynamic_full_step','MAIN')
    main=replace(main,'early=loadphase(t);late=loadphase(t+1);',r'''
        if (t!=0 || argc!=6) return 25;
        const I alpha=I(double(stoll(argv[3])))/I(double(stoll(argv[5])));
        const I beta=I(double(stoll(argv[4])))/I(double(stoll(argv[5])));
        const auto A=loadphase(0),B=loadphase(1);late=loadphase(2);
        auto mix=[](const P& a,const P& b,I s){
            P out;
            for(int u=0;u<6;u++) for(int v=0;v<6;v++)
                out[u][v]=addv(a[u][v],scalev(s,subv(b[u][v],a[u][v])));
            return out;
        };
        auto left=A,right=B;early=A;
        for(int i=0;i<n*m;i++){
            left[i]=mix(A[i],B[i],alpha);right[i]=mix(A[i],B[i],beta);
            early[i]=left[i];
            for(int u=0;u<6;u++)for(int v=0;v<6;v++)cover(early[i][u][v],right[i][u][v]);
        }
    ''')
    main=replace(main,'auto q=net(early[i],late[i]);',r'''
        auto q=net(left[i],late[i]),other=net(right[i],late[i]);
        for(int u=0;u<6;u++)for(int v=0;v<6;v++)for(int a=0;a<5;a++)
            cover(q.z[0][u][v][a],other.z[0][u][v][a]);
    ''')
    return base+paths+pairs+read('certify_dynamic_full_step','NET')+main


def rolling_fractions(first,other,common,den,cap_a,cap_b,stop,report,save):
    root=Path.cwd();cover=law.parent.cover
    if den<=0 or den&(den-1):raise ValueError('the binary rolling input needs a dyadic denominator')
    if max(int(np.abs(x).max()) for x in (first,other,common))>=2**53:raise OverflowError('inexact control conversion')
    sources=template(cover)
    queue=deque([(0,0)]);closed=[];unresolved=[]
    report.update(closed=closed,unresolved=unresolved,runs=[])
    with TemporaryDirectory(prefix='first-torus-sweep-',dir=root) as folder:
        work=Path(folder);(work/'world').mkdir()
        (work/'core.hpp').symlink_to((root/'core.hpp').resolve(strict=True))
        (work/'sweep.cpp').write_text(sources)
        binary=work/'world/world-time-spline-sites.bin'
        with binary.open('wb') as output:
            for a in (first,other,common):(a.astype('<f8')/den).tofile(output)
        (work/'chosen-full-step-slabs.txt').write_text('0 4294967296\n')
        subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','sweep.cpp','-o','sweep'],cwd=work,check=True)
        while queue:
            depth,index=queue.popleft();size=2**depth
            low,high=F(index,size),F(index+1,size)
            limit=max((1-s)*cap_a+s*cap_b for s in (low,high))
            unit=10**12
            numeric=(limit.numerator*unit+limit.denominator-1)//limit.denominator
            if not 0<numeric<2**53 or F(numeric,unit)<limit:raise ValueError('rounded diameter argument')
            if time.time()+120>=stop:
                unresolved.extend([[depth,index],*map(list,queue)]);queue.clear();break
            cmd=['./sweep',str(numeric),str(unit),str(index),str(index+1),str(size)]
            try:subprocess.run(cmd,cwd=work,check=True,timeout=max(1,stop-time.time()-40))
            except subprocess.TimeoutExpired:
                unresolved.extend([[depth,index],*map(list,queue)]);queue.clear();break
            rows=(work/'world/continuous-new-full-step-slab-counts.txt').read_text().splitlines()
            if len(rows)!=1:raise ValueError('missing triangle radius ledger')
            row=list(map(int,rows[0].split()))
            if len(row)!=13 or row[:2]!=[0,2**32]:raise ValueError('different first physical edge')
            report['runs'].append(dict(depth=depth,index=index,diameter_numerator=numeric,counts=row))
            if row[5]==row[-1]==0:closed.append([depth,index])
            elif depth<9:queue.extend([(depth+1,2*index),(depth+1,2*index+1)])
            else:unresolved.append([depth,index])
            report['pending']=list(map(list,queue));save()
    cells=sorted((F(i,2**h),F(i+1,2**h)) for h,i in closed+unresolved)
    if not cells or cells[0][0]!=0 or cells[-1][1]!=1 or any(x[1]!=y[0] for x,y in zip(cells,cells[1:])):
        raise ArithmeticError('missing or repeated shape intervals')
    report['complete']=not unresolved;report['pending']=[]
    save()


def exact_rigid_sweep(first,other,terminal,den,records,cap_a,cap_b):
    """Certify both true marked rigid minima on the entire interval of initial shapes."""
    cert=law.parent.certified;cert.DEN=den
    def dot(x,y):return sum(a*b for a,b in zip(x,y))
    def homogeneous_rotation(q,x):
        s=q[0];v=q[1:];h=s*s-dot(v,v);m=2*dot(v,x)
        return [h*x[j]+m*v[j]+2*s*(v[(j+1)%3]*x[(j+2)%3]-v[(j+2)%3]*x[(j+1)%3]) for j in range(3)]
    def center(points,weights):
        mean=[sum(w*x[k] for w,x in zip(weights,points)) for k in range(3)]
        return [[a-b for a,b in zip(x,mean)] for x in points]
    def matrix(A,B,weights):
        energy=sum(w*(dot(a,a)+dot(b,b)) for a,b,w in zip(A,B,weights))
        def scalar(q):
            return dot(q,q)*energy-2*sum(w*dot(homogeneous_rotation(q,a),b) for a,b,w in zip(A,B,weights))
        basis=[[int(i==j) for i in range(4)] for j in range(4)]
        h=[[F(0) for j in range(4)] for i in range(4)]
        for i in range(4):h[i][i]=scalar(basis[i])
        for i in range(4):
            for j in range(i):
                t=scalar([v+w for v,w in zip(basis[i],basis[j])])
                h[i][j]=h[j][i]=(t-h[i][i]-h[j][j])/2
        return h
    def positive(source):
        a=[row.copy() for row in source]
        for k in range(4):
            if a[k][k]<=0:return False
            for i in range(k+1,4):
                t=a[i][k]/a[k][k]
                for j in range(k+1,4):a[i][j]-=t*a[k][j]
        return True
    def average(a,b):
        return [[(u+v)/2 for u,v in zip(x,y)] for x,y in zip(a,b)]
    def all_positive(a,m,b,depth):
        if not positive(a) or not positive(b):return False
        if positive(m):return True
        if depth==0:return False
        l=average(a,m);r=average(m,b);c=average(l,r)
        return all_positive(a,l,c,depth-1) and all_positive(c,r,b,depth-1)
    rows=[]
    for sign,record in zip((1,-1),records):
        weights=[F(int(w),sum(map(int,record['weights']))) for w in record['weights']]
        if sum(weights)!=1 or min(weights)<0 or len(weights)!=len(record['points']):raise ValueError('invalid signed witness')
        charts=[center([cert.exact_point(net,q,0,0) for q in record['points']],weights) for net in (first,other,terminal)]
        A,B,Y=charts;Y=[[sign*x[0],x[1],x[2]] for x in Y]
        mid=[[(u+v)/2 for u,v in zip(a,b)] for a,b in zip(A,B)]
        node=[matrix(x,Y,weights) for x in (A,mid,B)]
        caps=[cap_a,(cap_a+cap_b)/2,cap_b]
        def certifies(ratio):
            v=[[[a-(ratio*cap)**2*int(i==j) for j,a in enumerate(row)] for i,row in enumerate(z)] for z,cap in zip(node,caps)]
            a,m,b=v;control=[[2*m[i][j]-(a[i][j]+b[i][j])/2 for j in range(4)] for i in range(4)]
            return all_positive(a,control,b,10)
        lo=F(0);hi=F(1)
        for _ in range(18):
            ratio=(lo+hi)/2
            if certifies(ratio):lo=ratio
            else:hi=ratio
        rows.append(dict(sign=sign,uniform_normalized_lower=str(lo),minimum_three_tenths=certifies(F(3,10))))
    return dict(complete=bool(len(rows)==2 and all(v['minimum_three_tenths'] for v in rows)),witnesses=rows)


def all_signed_marks(first,second,terminal,den,raw,cap,other_cap):
    cert=law.parent.certified
    law.DEN=den;cert.DEN=den
    variances=[]
    dif=second-first
    for record in raw['weighted_marks']:
        weights=[F(int(w),sum(map(int,record['weights']))) for w in record['weights']]
        dis=[cert.exact_point(dif,q,0,0) for q in record['points']]
        if len(dis)!=len(weights):raise ValueError('different signed mark support')
        avg=[sum(w*x[k] for w,x in zip(weights,dis)) for k in range(3)]
        var=sum(w*sum((x[k]-avg[k])**2 for k in range(3)) for w,x in zip(weights,dis))
        variances.append(var)
    def upper_root(x):
        n=10**12;q=isqrt(x.numerator*n*n//x.denominator);return F(q+(q*q*x.denominator<x.numerator*n*n),n)
    rates=[upper_root(v)/cap for v in variances]
    def as_arb(x):return arb(x.numerator)/arb(x.denominator)
    marks=[]
    for divisions in [4,8,16,32]:
        if max(int(np.abs(a).max()) for a in (first,second,terminal))*divisions>=2**53:break
        sites={}
        for i in range(divisions+1):
            if divisions!=4 and i%2==0:
                sites[i]=marks[i//2];continue
            law.DEN=cert.DEN=divisions*den
            start=(divisions-i)*first+i*second
            ep=law.endpoints([start,divisions*terminal],raw,cap)
            sites[i]=ep
        marks=[sites[i] for i in range(divisions+1)]
        low=[min(arb(v['signed'][j]).lower() for v in marks)-as_arb(rate)/(2*divisions) for j,rate in enumerate(rates)]
        image=min(arb(v['image']).lower() for v in marks)
        if min(low)>arb(3)/10 and image>0:break
    if not marks:raise ArithmeticError('could not generate exact intermediate marked nets')
    exact=exact_rigid_sweep(first,second,terminal,den,raw['weighted_marks'],cap,other_cap)
    return dict(complete=bool((min(low)>arb(3)/10 or exact['complete']) and image>0),grid=len(marks)-1,quaternion=exact,
                signed_lower=list(map(str,low)),unmarked_world_lower=str(image),
                centered_rates=list(map(str,rates)),stations=marks)
