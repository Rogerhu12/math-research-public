"""Enclose every positive-height weak mirror between the registered hard cuts under both physical curvature signs."""
import argparse,hashlib,json,math,subprocess,tempfile,time
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from flint import arb,ctx

def aq(v):
    if isinstance(v,arb):return v
    q=Q(v);return arb(q.numerator)/q.denominator

def down(v):return math.floor(np.nextafter(float(v.lower()),-np.inf))
def up(v):return math.ceil(np.nextafter(float(v.upper()),np.inf))

# The recurrence uses only certified integer shifts and upper weights. Rows are stored
# by horizontal-velocity bin. The deque computes a maximum over all prior ordinates.
SOLVER=r"""
#include <algorithm>
#include <deque>
#include <iostream>
#include <vector>
#include <limits>
using namespace std;
struct Edge { int ij, dj, yl, yh; vector<int> weight; };
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    int nq,ny,ns,nw,m,lq,uq,ly,uy,rq,sq,ry,sy;
    if(!(cin>>nq>>ny>>ns>>nw>>m>>lq>>uq>>ly>>uy>>rq>>sq>>ry>>sy))return 2;
    vector<int> a(nq),b(nq),cost(nw);
    for(int i=0;i<nq;i++)cin>>a[i]>>b[i];
    vector<Edge> edges(m);
    for(auto &e:edges){cin>>e.ij>>e.dj>>e.yl>>e.yh;e.weight.resize(nw);for(auto &v:e.weight)cin>>v;}
    for(int w=0;w<nw;w++){
        const int bad=-2000000000;vector<int> prev(nq*ny,bad),next(nq*ny,bad);
        for(int i=max(0,lq);i<=min(nq-1,uq);i++)for(int y=max(0,ly);y<=min(ny-1,uy);y++)prev[i*ny+y]=0;
        vector<int> start(nq),end(nq);
        for(int k=0;k<ns;k++){
            fill(next.begin(),next.end(),bad);
            for(int i=0;i<nq;i++){
                start[i]=ny;end[i]=-1;
                for(int y=max(0,a[i]);y<=min(ny-1,b[i]);y++)if(prev[i*ny+y]!=bad){start[i]=min(start[i],y);end[i]=y;}
            }
            for(auto const&e:edges){
                int i=e.ij,j=e.dj;if(end[i]<0)continue;
                int low=max({0,a[j],start[i]+e.yl}),high=min({ny-1,b[j],end[i]+e.yh});
                if(low>high)continue;
                deque<int> de;int p=max(start[i],low-e.yh);
                for(int y=low;y<=high;y++){
                    int stop=min(end[i],y-e.yl);
                    for(;p<=stop;p++){int val=prev[i*ny+p];if(val==bad)continue;while(!de.empty()&&prev[i*ny+de.back()]<=val)de.pop_back();de.push_back(p);}
                    while(!de.empty()&&de.front()<y-e.yh)de.pop_front();
                    if(!de.empty())next[j*ny+y]=max(next[j*ny+y],prev[i*ny+de.front()]+e.weight[w]);
                }
            }
            prev.swap(next);
        }
        int ans=bad;
        for(int i=max(0,rq);i<=min(nq-1,sq);i++)for(int y=max(0,ry);y<=min(ny-1,sy);y++)ans=max(ans,prev[i*ny+y]);
        cout<<ans<<" ";
    }
    return 0;
}
"""

def one(binpath,receipt,opt,deltaH,r,N,qscale,yscale,div):
    S,h,H0,r0,W,eps=[aq(opt[k]) for k in ('S','h','initial_H','center_offset','halfwidth','epsilon')]
    s,h0,q0=map(arb,receipt['weak_true_cut'])
    h1=arb(receipt['result']['upper_center_support']);q1=arb(receipt['result']['upper_center_q'])
    c0=(1-q0*q0).sqrt();c1=(1-q1*q1).sqrt();Y0=h0+r0*c0;Y1=h1+r0*c1
    D=arb(receipt['result']['center_height_span'])+deltaH-r0*(q1-q0)
    if not (q0>0 and q1<0 and Y0>r*(2-c0) and Y1>r*(2-c1) and D>0):raise ArithmeticError('Uncertified rolling-width hypotheses')
    cmin=(3*r-W)/(2*r)
    if not (cmin>0 and cmin<1):raise ArithmeticError('The transverse slab is too wide for the slope enclosure')
    qmax=(1-cmin*cmin).sqrt();M=up(qmax*qscale);nq=2*M;ny=up(W*yscale)+2
    tau=D/N;L=tau/r;Q0=[];Q1=[];ys=[];shell=up(L*qscale)+1
    for i in range(-M,M):
        l=aq(Q(i,qscale)).max(-qmax);u=aq(Q(i+1,qscale)).min(qmax)
        Q0.append(l);Q1.append(u)
        v=arb(0).max(l).max(-u);c=arb(0).max(1-v*v).sqrt()
        ys.append((down(r*(2-c)*yscale),up((W-r*(1-c))*yscale)))
    edges=[];lambdas=[aq(x) for x in opt['tilts']];price=1000000
    for i in range(nq):
        for j in range(max(0,i-shell),min(nq,i+shell+1)):
            if Q0[j]>Q1[i]+L or Q0[i]>Q1[j]+L:continue
            low=arb(0);high=arb(0);lengths=[arb(0) for f in lambdas];impossible=False
            for k in range(div):
                x=aq(Q(k,div));y=aq(Q(k+1,div))
                l=Q0[i]-L*y;l=l.max(Q0[j]-L*(1-x)).max(-qmax)
                u=Q1[i]+L*y;u=u.min(Q1[j]+L*(1-x)).min(qmax)
                if l>u:impossible=True;break
                icl=1/(1-l*l).sqrt();icu=1/(1-u*u).sqrt()
                low+=l*icl;high+=u*icu
                for n,m in enumerate(lambdas):
                    lengths[n]+=((1-m*l)*icl).max((1-m*u)*icu)
            if impossible:continue
            line=[i,j,down(tau*low*yscale/div),up(tau*high*yscale/div),*[up(tau*v*price/div) for v in lengths]]
            edges.append(' '.join(map(str,line)))
    def qbin(q):return [down(q*qscale)+M,up(q*qscale)+M]
    def ybin(y):return [down(y*yscale),up(y*yscale)]
    head=[nq,ny,N,len(lambdas),len(edges),*qbin(q0),*ybin(Y0),*qbin(q1),*ybin(Y1)]
    data='\n'.join([' '.join(map(str,head)),*['%d %d'%a for a in ys],*edges])+'\n'
    out=subprocess.run([str(binpath)],input=data,text=True,stdout=subprocess.PIPE,check=True)
    vv=list(map(int,out.stdout.split()))
    if len(vv)!=len(lambdas):raise ArithmeticError('Missing directed dynamic envelope')
    if any(v<0 for v in vv):return dict(no_feasible_cells=True,edges=len(edges),N=N,qscale=qscale,yscale=yscale)
    upper=[aq(Q(v,price))+m*(Y1-Y0) for v,m in zip(vv,lambdas)]
    ar=min(upper,key=lambda x:float(x.upper()))
    hard=arb(receipt['result']['native_shoulder_lead_upper'])+arb(receipt['result']['upper_hard_disk_length'])
    full=ar+hard;R,Z=map(arb,receipt['terminal_strong_material_ring23']);k=((1+eps)/(1-eps)).sqrt()
    best=Z+arb(0).max((full*k)**2-R**2).sqrt()
    labels=[]
    for H in opt['terminal_heights']:
        d=(R**2+(aq(H)-Z)**2).sqrt()
        labels.append(dict(pole=H,absolute_length_gap_lower=str((d/k-full).lower()),epsilon_lower=str(((d*d-full*full)/(d*d+full*full)).lower())))
    return dict(no_feasible_cells=False,N=N,qscale=qscale,yscale=yscale,edges=len(edges),q_component_cap=str(qmax.upper()),
         full_arclength_upper=str(full.upper()),free_arclength_upper=str(ar.upper()),upper_by_tilt=[str(a.upper()) for a in upper],
         maximum_terminal_pole_upper=str(best.upper()),rows=labels)
def main():
    pa=argparse.ArgumentParser()
    for k in ('config','input','out'):pa.add_argument('--'+k,type=Path,required=True)
    a=pa.parse_args();c=json.loads(a.config.read_bytes());q=c['outer_mirror'];a.out.mkdir(exist_ok=True)
    pin=c['weak_return']['field'];raw=(a.input/'weak_return'/pin['name']).read_bytes()
    assert len(raw)==pin['bytes'] and hashlib.sha256(raw).hexdigest()==pin['sha256'];old=json.loads(raw);ctx.prec=128
    start=time.perf_counter_ns();doc=dict(status='building',source_run=c['weak_return']['run'],poses=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    try:
        with tempfile.TemporaryDirectory() as d:
            src=Path(d)/'sweep.cpp';binpath=Path(d)/'sweep';src.write_text(SOLVER)
            subprocess.run(['g++','-std=c++17','-O3','-Wall',str(src),'-o',str(binpath)],check=True)
            for H in q['initial_heights']:
                dh=aq(H)-aq(q['initial_H']);R=arb(old['necessary_hard_radius_lower']).lower().max(aq(H)/5)
                rec=dict(initial_H=H,radius=str(R),levels=[]);doc['poses'].append(rec)
                for N,Qn,Yn,k in q['levels']:
                    result=one(binpath,old,q,dh,R,N,Qn,Yn,k);rec['levels'].append(result);write()
                    if result['no_feasible_cells']:break
        doc['status']='complete';write()
    except BaseException as e:doc.update(status='partial',issue=repr(e));write();raise
if __name__=='__main__':main()
