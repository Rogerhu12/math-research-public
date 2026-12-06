"""One continuous pair of exact positive duration choices and the two perpendicular planes' ordered balls."""
import json, math, sys, time
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from flint import arb, arb_mat, ctx
import r940_certify_the_entire_initial_diameter_and_the_terminal_unmarked_displacement_of_the_four_complete_oblique_cap_meridians_after_removing_the_separate_receiver as first
arc=first.arc;probe=first.probe;band=first.band;Q=first.Q;r=first.r
scale=10**6
def integer_box(z):
    a=int(np.floor(float(z.lower())*scale))-1;b=int(np.ceil(float(z.upper())*scale))+1
    if not (z>=Q(F(a,scale)) and z<=Q(F(b,scale)) and abs(a)<5*10**7 and abs(b)<5*10**7):raise ArithmeticError('integer conversion')
    return a,b
def divbox(L,R):
    return band.interval(L,R)
def rowarray(Z):
    return np.array([[float(t.mid()) for t in row] for row in Z])
def node(t,k,p,cfg,cache):
    key=p,t
    if key in cache:return cache[key]
    A,B,H,C=probe.constants(t,t,k,p,cfg);M=rowarray(A)
    if t==1:
        z=np.array(cfg['initial_durations'][p]);idx=cfg['initial_pivots'][p]
        L=np.zeros((5,3));L[idx]=np.linalg.inv(M[:,idx])
    else:
        Y=rowarray(H);q=linprog([0,0,0,0,0,-1],A_eq=np.column_stack((M,np.zeros(3))),b_eq=[float(a.mid()) for a in B],A_ub=np.column_stack((-np.vstack((np.eye(5),Y)),np.ones(10))),b_ub=np.r_[np.zeros(5),[float(a.mid()) for a in C]],bounds=[(None,None)]*6,method='highs')
        if not q.success:raise ValueError(('point LP',str(t),p,q.message))
        z=q.x[:5];L=np.linalg.pinv(M)
    cache[key]=z.tolist(),L.tolist()
    return cache[key]
def linear(a,b,v):
    return Q(a)+(Q(b)-Q(a))*v
def profile(p,k,lo,hi,cfg,cache):
    A,B,H,C=probe.constants(lo,hi,k,p,cfg)
    v=divbox(F(0),F(1));a,l=node(lo,k,p,cfg,cache);b,h=node(hi,k,p,cfg,cache)
    Z=arb_mat([[linear(i,j,v)] for i,j in zip(a,b)])
    # A single fixed right correction at each lambda; both adjacent closed
    # cells agree at every shared node, even with different subdivisions.
    L=arb_mat([[linear(i,j,v) for i,j in zip(ra,rb)] for ra,rb in zip(l,h)])
    M=arb_mat(A);Z=Z+L*(M*L).solve(arb_mat([[u] for u in B])-M*Z)
    D=[Z[j,0] for j in range(5)]
    slack=min([v.lower() for v in D]+[(c+sum(h*d for h,d in zip(row,D))).lower() for c,row in zip(C,H)])
    if not slack>0:raise ArithmeticError('continuous fiber clearance')
    row0,row1=cfg['paths'][p][k:k+2];t=(Q(row0[0])-divbox(lo,hi))/(Q(row0[0])-Q(row1[0]))
    x,y,g=probe.heading_frame(lo,hi,p);a=linear(row0[2],row1[2],t);b=linear(row0[3],row1[3],t)
    return x,y,[g,a,(a+b)/2,b,arc.gEnd+arc.bw/(2*arc.S)],D,slack
def pieces(a,b):
    kn=arc.clipped((b-a)/arc.bw,-arc.K,arc.K);mid=arc.pos(abs(a-b)/arc.K-arc.bw)
    h=a+kn*arc.bw/2
    return [(arc.bw,lambda t:a+kn*arc.bw*arc.quart(t),'ramp'),(mid,lambda t:h+kn*mid*t,'mid'),(arc.bw,lambda t:b-kn*arc.bw/2+kn*arc.bw*(t-arc.quart(t)),'ramp')]
def point(D,h,kind,t):
    if kind=='straight':return (D*t*h(Q(0)).cos(),D*t*h(Q(0)).sin())
    if kind=='mid':
        p0=h(Q(0));dh=h(Q(1))-p0
        z=dh*t/2;z2=z*z
        # sinc at the signed midpoint. The integral cosine remainder is bounded by
        # |z|^22/23! for the ten retained even powers, including z=0.
        val=Q(1);term=Q(1)
        for k in range(1,11):
            term=-term*z2/((2*k)*(2*k+1));val+=term
        Z=abs(z).upper();error=Z**22/math.factorial(23) if Z>0 else Q(0);val+=band.box(-error,error)
        return D*t*val*(p0+z).cos(),D*t*val*(p0+z).sin()
    n=6;xx=Q(0);yy=Q(0)
    for j in range(n):
        g=h(t*Q(F(2*j+1,2*n)));xx+=g.cos();yy+=g.sin()
    err=((arc.bw*arc.K)**2+Q(F(15,8))*arc.bw*arc.K)/(24*n*n)
    return D*t*(xx/n+band.box(-err,err)),D*t*(yy/n+band.box(-err,err))
def tube(data,step):
    x,y,H,D,gap=data;parts=[]
    for i,hh in enumerate(H):
        parts.append((D[i],lambda t,z=hh:z,'straight'))
        if i<4:parts.extend(pieces(hh,H[i+1]))
        else:parts.append((arc.bw,lambda t,z=hh:z-arc.bw/arc.S*arc.quart(t),'ramp'))
    cloud=[]
    for d,h,kind in parts:
        if d==0:continue
        n=max(1,math.ceil(float(d.upper())/step))
        for j in range(n):
            mid=F(2*j+1,2*n);dx,dy=point(d,h,kind,Q(mid))
            pad=d.upper()/(2*n);xx=x+dx+band.box(-pad,pad);yy=y+dy+band.box(-pad,pad)
            q=h(divbox(F(j,n),F(j+1,n)));c=q.cos();s=q.sin()
            box=[]
            for sign in [0,1,-1]:
                box.extend([integer_box(xx-sign*r*s),integer_box(yy+sign*r*c)])
            cloud.append(box)
        dx,dy=point(d,h,kind,Q(1));x+=dx;y+=dy
    return np.array(cloud,dtype=np.int64)
def gap2(a,b):
    # Squared perpendicular distance. Each source-center ordinate lies in
    # one mirror plane, and the full target radius lies in the orthogonal one.
    a=a[:,None];b=b[None,:]
    return np.maximum(0,np.maximum(a[...,0]-b[...,1],b[...,0]-a[...,1]))**2
def mag2(z):
    return np.maximum(0,np.maximum(z[...,0],-z[...,1]))**2
def verify(data,step):
    T=[tube(d,step) for d in data];margin=[]
    for src,tar in [T,T[::-1]]:
        for col in [2,4]:
            DD=gap2(src[:,col],tar[:,0])+mag2(src[:,col+1])[:,None]+mag2(tar[:,1])[None,:]
            margin.append(int(DD.min())-(991000**2))
    return margin
def actual_violation(data,step):
    T=[tube(d,step) for d in data]
    for k,(src,tar) in enumerate([T,T[::-1]]):
        for col in [2,4]:
            L=gap2(src[:,col],tar[:,0])+mag2(src[:,col+1])[:,None]+mag2(tar[:,1])[None,:]
            ix,iy=np.nonzero(L<=991000**2)
            if not len(ix):continue
            A=src[ix,col];B=tar[iy,0];cx=np.maximum(abs(A[:,0]-B[:,1]),abs(A[:,1]-B[:,0]))
            cy=np.max(abs(src[ix,col+1]),axis=1);cz=np.max(abs(tar[iy,1]),axis=1);U=cx*cx+cy*cy+cz*cz;h=U.argmin()
            if U[h]<991000**2:return [k,col,int(ix[h]),int(iy[h]),int(U[h])-991000**2]
    return None
def main(cfg,out):
    ctx.prec=128;out.mkdir(exist_ok=True);cache={};done=[];left=[];reason={}
    import os
    old=json.loads((Path(os.environ['RUNNER_TEMP'])/'registered'/'checked-duration-cells.json').read_text())
    cache={(p,F(t)):(z,L) for p,t,z,L in old['nodes']}
    previous=F(10539,409600)+sum((F(b)-F(a) for a,b,*_ in old['done']),F(0))
    tasks=[(F(a),F(b),k,d) for a,b,k,d,*_ in old['pending']+old['left']]
    assert len(tasks)==850 and previous==F(400983,409600)
    tasks.reverse()
    print('RESTORED_PRIMITIVES_AND_CERTIFICATES',len(cache),previous,len(old['done']),flush=True)
    count=0;start=time.perf_counter();viol=[]
    while tasks and count<cfg['cell_limit']:
        a,b,k,d=tasks.pop();count+=1
        try:
            data=[profile(p,k,a,b,cfg,cache) for p in range(2)]
            for step in [.045,.018,.007]:
                margin=verify(data,step)
                if min(margin)>0:break
            if min(margin)<=0:raise ArithmeticError(('cross-ball',margin))
            done.append([str(a),str(b),k,d,margin,[str(row[-1]) for row in data]])
            continue
        except (ValueError,ArithmeticError,ZeroDivisionError) as error:
            s=str(error);rname=s.split(',')[0];reason[rname]=reason.get(rname,0)+1
        if 'cross-ball' in s and d in [13,16,19]:
            m=(a+b)/2
            try:w=actual_violation([profile(p,k,m,m,cfg,cache) for p in range(2)],.004)
            except (ValueError,ArithmeticError,ZeroDivisionError):w=None
            if w is not None:
                viol.append([str(m),w]);left.append([str(a),str(b),k,d,'specific-real-canonical-foot-violation']);continue
        if d>=cfg['max_depth']:left.append([str(a),str(b),k,d,s])
        else:
            m=(a+b)/2;tasks.extend([(a,m,k,d+1),(m,b,k,d+1)])
        if count%2500==0:print('CONTINUOUS_ORTHOGONAL_MERIDIANS',count,len(done),len(left),len(tasks),flush=True)
    needed={(p,t) for a,b,*_ in left+tasks for t in [F(a),F(b)] for p in [0,1]}
    saved=[[p,str(t),z,L] for (p,t),(z,L) in cache.items() if (p,t) in needed or t==1]
    # Retain exact endpoint controls for every newly certified cell separately.
    done_nodes={(p,t) for a,b,*_ in done for t in [F(a),F(b)] for p in [0,1]}
    (out/'completed-node-definitions.json').write_text(json.dumps([[p,str(t),z,L] for (p,t),(z,L) in cache.items() if (p,t) in done_nodes])+'\n')
    covered=previous+sum((F(b)-F(a) for a,b,*_ in done),F(0));assert covered<=F(49,50)
    (out/'actual-midpoint-negative-witnesses.json').write_text(json.dumps(viol)+'\n')
    row=dict(negative_midpoints=len(viol),previously_certified=len(old['done']),previously_certified_phase=str(previous),combined_certified_phase=str(covered),evaluated=count,passed=len(done),remaining=len(left),pending=len(tasks),exact_phase_covered=str(sum((F(b)-F(a) for a,b,*_ in done),F(0))),reason=reason,seconds=time.perf_counter()-start)
    print('CONTINUOUS_ORDERED_BALL_RETURN',json.dumps(row),flush=True)
    (out/'summary.json').write_text(json.dumps(row)+'\n')
    (out/'checked-duration-cells.json').write_text(json.dumps(dict(done=done,left=left,pending=[[str(a),str(b),k,d] for a,b,k,d in tasks],nodes=saved))+'\n')
if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
