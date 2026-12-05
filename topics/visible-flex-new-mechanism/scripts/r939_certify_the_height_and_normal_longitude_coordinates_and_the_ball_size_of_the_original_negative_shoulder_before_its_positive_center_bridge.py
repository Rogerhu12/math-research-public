"""Directed height, longitude and center-radius transfer for the original six-body wide shoulder."""
import argparse,hashlib,json,time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r938_certify_only_the_far_normal_rim_of_the_original_wide_waist_at_ring_sixty_eight as source
o=source.old
I=o.I
down,up=o.DOWN,o.UP
names=('inward_height_speed','inward_height_longitude_jacobian','outward_height_longitude_jacobian',
    'center_section_orientation','horizontal_normal_squared','center_horizontal_normal_support')

def measure(fields,omega,r):
    X,V,S,B,U,W=(fields[i] for i in range(6))
    T=o.E2;tt=o.cross(omega,T);tu=o.cross(S,T);a=o.length(o.cross(U,T))
    area=I(np.maximum(a.l,down(.999999)),a.h)
    if np.any(area.l>area.h):raise ArithmeticError('Independent existing Gram enclosure inconsistent')
    N=-o.cross(U,T)/area[...,None]
    def Der(raw):return -o.scale(raw-o.scale(N,o.dot(N,raw)),I(1.)/area)
    F=o.dot(T,U);Up=U-o.scale(T,F);ett=o.dot(N,tt);etu=o.dot(N,tu);euu=o.dot(N,W)
    def wein(first,second):return -o.scale(T,first)-o.scale(Up,(second-F*first)/area.sq())
    nt=source.meet(Der(o.cross(tu,T)+o.cross(U,tt)),wein(ett,etu))
    nu=source.meet(Der(o.cross(W,T)+o.cross(U,tu)),wein(etu,euu))
    planar=lambda A,B:-o.dot(V,o.cross(A,B))
    altitude=lambda A:o.dot(V,A)
    nz=altitude(N);nh2=source.meet(I(1.)-nz.sq(),o.dot(N,N)-nz.sq())
    C=X-N*r;z=altitude(C);rr=o.length(C)
    H=o.dot(C,N)-z*nz
    G=o.dot(V,T);K=o.dot(V,U);dt=altitude(nt);du=altitude(nu)
    base=G*planar(N,nu)-K*planar(N,nt)
    slope=dt*planar(N,nu)-du*planar(N,nt)
    Jm=base-r*slope;Jp=base+r*slope
    Zt=G-r*dt;Zu=K-r*du;UT=U-nu*r;TT=T-nt*r
    section=Zt*planar(N,UT)-Zu*planar(N,TT)
    floors=np.stack([v.l for v in (Zt,Jm,Jp,section,nh2,H)])
    size=(rr+r).h
    # On the weak material mirror the horizontal center and the horizontal normal
    # lie in that vertical plane. The whole positive-curvature section lies inside its supports.
    weak=(source.meet(o.dot(C,C)-z.sq(),o.length(C).sq()-z.sq()).sqrt()+r).h
    ratio=np.zeros(Jm.l.shape)
    mask=(Jm.l>0)&(Jp.l>0)
    ratio[mask]=(Jp[mask]/Jm[mask]).l
    return floors,size,weak,z,ratio

def run(defn,opt,write):
    ctx.prec=144;rad=[Q(v) for v in opt['radii']];r=[o.arbI(o.base.aq(q)) for q in rad];top=o.arbI(o.base.aq(Q(opt['top'])))
    m=defn['mode'].astype(int)
    if not np.array_equal(m,np.arange(len(m))*2) or len(defn['t'])!=75 or not np.array_equal(defn['waist_parameters'],[.31,.21,.15,.01]):raise ValueError('Wrong true wide waist')
    if not(np.all(np.asarray(rad)<=Q(3005,10000)) and top.l>0):raise ValueError('Radius outside the established hard strip')
    cells=source.shifted_cells(defn,6,2,opt['last_ring']);waist=source.Waist(16384,1024)
    ns=opt['levels'];ans=dict(status='directed propagation',levels=[],radii=opt['radii'],target=opt['top'],definition_cells=len(cells),floors=names,
        held_ring=23,no_evolution=True,no_old_normal_strip_gates=True)
    active=np.arange(ns[0],dtype=int);sol=[[] for _ in r]
    for level,n in enumerate(ns):
        if level and n!=2*ns[level-1]:raise ValueError('Nested dyadic angular cells required')
        ini=waist.initial(active,n);start=ini.mid();E=o.normup(ini-I(start));tab=source.trig(n,active,m)
        nr=len(r);sz=len(active);done=np.zeros((nr,sz),bool);ratio=np.ones((nr,sz))*np.inf
        lows=np.full((nr,len(names),sz),np.inf);sizes=np.full((nr,sz),-np.inf);weak=np.full((nr,sz),-np.inf)
        hard_hi=np.full((nr,sz),-np.inf);endheight=np.zeros((nr,sz));reach_ring=np.zeros((nr,sz),int)
        for j,(cell,rows) in enumerate(cells):
            om,rem=source.omega(cell,rows,n,active,m,tab,6)
            y,cover,start,E=o.construct(start,om,rem,o.arbI(cell['h']),E,6)
            for it in range(opt['time_boxes']):
                u=I(down(it/opt['time_boxes']),up((it+1)/opt['time_boxes']))
                fields=o.inflate(o.polyvalue(y,u),cover[...,None]);omega=o.polyvalue(om[0],u)+rem[0]
                for k,R in enumerate(r):
                    mask=~done[k]
                    if not np.any(mask):continue
                    fields1=fields[:,mask];values,size,wz,Z,jr=measure(fields1,omega[mask],R)
                    lows[k][:,mask]=np.minimum(lows[k][:,mask],values)
                    sizes[k,mask]=np.maximum(sizes[k,mask],size);weak[k,mask]=np.maximum(weak[k,mask],wz)
                    ratio[k,mask]=np.minimum(ratio[k,mask],jr)
                    if cell['j']<23:hard_hi[k,mask]=np.maximum(hard_hi[k,mask],Z.h)
            final=o.inflate(I(start),E[...,None])
            for k,R in enumerate(r):
                x,v,_,_,uu,_=[final[i] for i in range(6)]
                a=o.length(o.cross(uu,o.E2));den=I(np.maximum(a.l,down(.999999)),a.h);N=-o.cross(uu,o.E2)/den[...,None]
                zz=o.dot(v,x-N*R);first=(~done[k])&(zz.l>top.h)&(cell['j']>=22)
                done[k,first]=True;endheight[k,first]=zz.l[first];reach_ring[k,first]=cell['j']+1
            if done.all():break
        peakmask=active==n-1
        local=np.all(lows>0,axis=1)&done
        for k,q in enumerate(rad):
            # Across sublevels retest a cell even if its other radius passed. Only
            # account jointly accepted cells, so exact quadrant weights sum to one.
            if not np.isfinite(lows[k]).all():raise ArithmeticError('Nonfinite coordinate enclosure')
        common=np.all(local,axis=0)
        for k,q in enumerate(rad):
            for i in np.where(common)[0]:
                sol[k].append((n,int(active[i]),lows[k,:,i].copy(),float(sizes[k,i]),float(weak[k,i]) if peakmask[i] else None,
                    float(hard_hi[k,i]),int(reach_ring[k,i]),float(ratio[k,i]),float(endheight[k,i])))
        ans['levels'].append(dict(quadrant=n,examined=sz,accepted=int(common.sum()),raw_floors=lows.min(axis=2).tolist(),
            failed_by_radius=(~local).sum(axis=1).tolist(),source_ring_max=reach_ring.max(axis=1).tolist(),
            unclosed_height_cells=(~done).sum(axis=1).tolist(),bad_bins=active[~common][:40].tolist()))
        ans['unresolved']=[(n,int(i)) for i in active[~common]];write(ans)
        if np.all(common):break
        active=np.column_stack((2*active[~common],2*active[~common]+1)).ravel()
    ans['certificates']=[]
    for q,rows in zip(rad,sol):
        covered=sum((Q(1,a[0]) for a in rows),Q(0))
        if covered+sum((Q(1,a[0]) for a in ans['unresolved']),Q(0))!=1:raise ArithmeticError('Incomplete degree-one material partition')
        if not rows:continue
        bounds=np.stack([x[2] for x in rows]).min(axis=0);wk=[x[4] for x in rows if x[4] is not None]
        ans['certificates'].append(dict(r=str(q),covered_fraction=str(covered),complete=covered==1,lower=bounds.tolist(),
            max_center_ball_origin_radius=max(x[3] for x in rows),weak_center_ball_halfwidth_upper=max(wk) if wk else None,
            max_ring23_center_height=max(x[5] for x in rows),reached_target_by_source_ring=max(x[6] for x in rows),
            min_positive_outer_to_inner_height_derivative=min(x[7] for x in rows),minimum_terminal_height_lower=min(x[8] for x in rows)))
    return ans

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());p=cfg['native']['definition'];f=a.input/'native'/p['name'];raw=f.read_bytes()
    if len(raw)!=p['bytes'] or hashlib.sha256(raw).hexdigest()!=p['sha256']:raise ValueError('Different frozen material shoulder')
    with np.load(f,allow_pickle=False) as b:defn=dict(b)
    a.out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    def write(d):
        d['elapsed_ns']=time.perf_counter_ns()-start
        (a.out/'summary.json').write_text(json.dumps(d,allow_nan=False)+'\n')
    doc=run(defn,cfg['true_center_chart'],write);doc.update(status='complete with directed coverage fractions',true_definition=p);write(doc)
if __name__=='__main__':main()
