"""Verify true material-clock exposure in each time slab, and sharpen both endpoint signed fits."""
import json,sys,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb,ctx
from r940_enclose_the_actual_anisotropic_steiner_controls_on_finite_rolling_phase_intervals import (
    ar,enc,norm,dot,front,Directed,Boundary,material_sites,load_single,axes,rounded,Q,EPS,
    transverse,pieces,interval,normal_bank)
from r940_enclose_the_literal_entropy_core_area_parameters_and_mean_widths_by_polar_polyhedra import face_data
from r940_select_roll_material_marks_under_the_certified_continuous_steiner_control_boxes import geom_end,signed_enclosure,br,brarb,bounded


def prepare(d,sites,bounds,knots):
    a,b=bounds;mid=(a+b)/2;ph=enc(F('.86')*(1-mid))
    ts=[a,b]+[F(k,8) for k in range(9) if a<F(k,8)<b]
    ab=[axes(t,knots) for t in ts];h,y=[min(q[j].lower() for q in ab) for j in range(2)]
    minax=min(h,y);e=enc(EPS+F('5.25')*F('.86')*(b-a)/2)
    margin=(e/minax+ar('.004')).upper()
    P=[]
    for x,z in sites:
        s=x*ph.cos()-z*ph.sin();v=front(d,s);P.append(rounded([v[0],x*ph.sin()+z*ph.cos(),v[1]]))
    P=np.array(P,dtype=np.int64)
    bank=normal_bank(716);normals=bank/np.linalg.norm(bank,axis=1)[:,None]
    dv=np.array([float(h),float(y),float(h)])
    winners=P[np.argmax((P/dv)@normals.T,axis=0)]
    G=np.rint(winners+Q*(1-float(margin))*dv*normals).astype(np.int64)
    for g,p in zip(G,winners):
        cost=norm([arb(int(x))/(Q*H) for x,H in zip(g-p,[h,y,h])])+e/minax
        assert cost**2/2+ar('.0000041')<ar('.5')-ar('.000002')
    _,fac,_=face_data(np.vstack((P,G)));f=np.asarray(list(fac),dtype=np.int64)
    # All subsequent products are bounded before evaluating on the signed 64-bit integers.
    assert np.max(abs(f))<2**61 and np.max(abs(f[:,:3]))<2**36
    length=np.array([math.isqrt(int(q[0])**2+int(q[2])**2)+1 for q in f],dtype=np.int64)
    return f,length


def address(d,mark,clock,ab,row,m0,limits=None):
    a,b=ab;t=enc(a).union(enc(b));x,y=map(lambda z:ar(str(z)),mark)
    angle=ar('.86')*(1-t)+ar(str(clock[0]))*t
    xi=x*angle.cos()-y*angle.sin()-ar(str(clock[1]))*t
    # Centered evaluation prevents dependency in .86*(1-t) + theta*t on a full slab.
    angle=ar('.86')+(ar(str(clock[0]))-ar('.86'))*t
    xi=x*angle.cos()-y*angle.sin()-ar(str(clock[1]))*t
    eta=x*angle.sin()+y*angle.cos();sc=br(*row['scale']);R=br(*row['R']);M=br(*row['M']);r=ar('.955')
    lo,hi,delta=(-5.92,5.18,.24) if limits is None else limits
    lo=ar(str(lo))+ar('.0001');hi=ar(str(hi))-ar('.0001');R0=r+ar(str(delta))
    def clock_at(x):
        _,theta=bounded(d,x);raw=sc*x+(R-sc*r)*theta
        vals=[c*(x-(r+m/(4*arb.pi()))*theta)+(R0+z/(4*arb.pi()))*theta
              for c in [sc.lower(),sc.upper()] for m in [M.lower(),M.upper()] for z in [m0.lower(),m0.upper()]]
        # The independent (s,R) corners give a tighter interval than repeating s in raw.
        independent=[c*(x-r*theta)+k*theta for c in [sc.lower(),sc.upper()] for k in [R.lower(),R.upper()]]
        return brarb(max(raw.lower(),min(v.lower() for v in vals),min(v.lower() for v in independent)),
                     min(raw.upper(),max(v.upper() for v in vals),max(v.upper() for v in independent)))
    if not (clock_at(lo)<xi and xi<clock_at(hi)):return None
    z=[]
    for sign in [1,-1]:
        left,right=lo,hi
        for _ in range(27):
            k=(left+right)/2;F0=clock_at(k)
            if sign==1:
                if F0<xi:left=k
                else:right=k
            else:
                if F0>xi:right=k
                else:left=k
        z.append(left if sign==1 else right)
    return z,eta/sc


def gate(d,marks,clock,bounds,row,m0,f,length,segments,limits=None):
    floors=[10.,10.]
    for j,m in enumerate(marks):
        val=address(d,m,clock,bounds,row,m0,limits)
        if val is None:return False,('end',j)
        (lo,hi),eta=val
        ymin=math.floor(float(eta.lower())*Q)-1;ymax=math.ceil(float(eta.upper())*Q)+1
        assert arb(ymin)/Q<eta and eta<arb(ymax)/Q
        dy=np.where(f[:,1]>0,ymax,ymin)
        step=(hi-lo)/segments;sag=step**2/2
        error=math.ceil(float((sag+enc(EPS)).upper())*Q)+1
        assert arb(error)/Q>sag+enc(EPS)
        for k in range(segments+1):
            v=front(d,lo+step*k);xz=rounded(v)
            assert max(abs(t) for t in xz+[ymin,ymax,error])<2**18
            slack=f[:,3]-f[:,0]*xz[0]-f[:,1]*dy-f[:,2]*xz[1]-length*error
            if int(slack.min())<=0:return False,('cloud',j,k,int(slack.min()),m)
            floors[0]=min(floors[0],float(np.min(slack/(Q*np.linalg.norm(f[:,:3].astype(float),axis=1)))))
            hz=max(abs(eta.lower()),abs(eta.upper()))
            w=norm([v[0]-ar('.67'),v[1]-ar('.91')])+sag
            S=ar('3.77')+ar('5.4')*ar('.86')*enc(bounds[0])
            gap=S-(w*w+hz*hz).sqrt()
            if not gap>ar('.00001'):return False,('sphere',j,k,str(gap),m)
            floors[1]=min(floors[1],float(gap.lower()))
    return True,floors


def main():
    ctx.prec=164;q=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text())
    ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4])
    out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    d=Directed(Boundary(ws[pg['waist']],pg).waist);sites=material_sites(geo)
    cy=transverse(d,12000);bank=normal_bank(q['endpoint_directions']);pi=arb.pi()
    hulls=[pieces(d,sites,cy,bank,[str(t),str(t)],q['knots']) for t in [0,1]]
    ((a0,m00),(b0,m01)),((a1,m10),(b1,m11))=hulls
    E0=interval(m00,m01)**2-4*pi*interval(a0,b0);E1=interval(m10,m11)**2-4*pi*interval(a1,b1)
    S=(E0/E1).sqrt()
    def cuts(a,b,n):return [(a+(b-a)*i/n,a+(b-a)*(i+1)/n) for i in range(n)]
    g=q['chosen'];clock=g['clock'];summary={'moments':[[str(x),str(y)] for box in hulls for x,y in box],'scale':str(S),'fits':[],'unresolved':[]}
    for row in g['sol']:
        m=row['mat'];w=row['weights'];X=geom_end(d,q,m,0,clock,arb(1),arb(0),arb(0));val=ar(100)
        for a,b in cuts(S.lower(),S.upper(),q['scale_split']):
            for c,e in cuts(m10.lower(),m11.upper(),q['mean_split']):
                for h,k in cuts(m00.lower(),m01.upper(),q['mean_split']):
                    Y=geom_end(d,q,m,1,clock,brarb(a,b),brarb(c,e),brarb(h,k))
                    val=min(val,signed_enclosure(X,Y,w,row['sign']))
        summary['fits'].append(str(val));print('TRUE SIGNED FIT',row['sign'],str(val),flush=True)
        (out/'actual-fits-and-addresses.json').write_text(json.dumps(summary,indent=2))
    marks=[m for sol in g['sol'] for m in sol['mat']];rows=json.loads(Path(q['cover']).read_text())
    m0=brarb(m00,m01);floors=[10.,10.]
    for j,row in enumerate(rows):
        bounds=tuple(F(z) for z in row['t']);f,l=prepare(d,sites,bounds,q['knots'])
        ok,detail=gate(d,marks,clock,bounds,row,m0,f,l,q['arc_segments'])
        if ok:
            floors=[min(t,v) for t,v in zip(floors,detail)]
        else:summary['unresolved'].append([j,row['t'],detail])
        if j%16==0:print('TRUE EXPOSURE',j,'unresolved',len(summary['unresolved']),flush=True)
    summary['floors_display']=floors;summary['slabs']=len(rows)
    (out/'actual-fits-and-addresses.json').write_text(json.dumps(summary,indent=2))
    print('EXPOSURE CERTIFICATE',json.dumps(summary),flush=True)
if __name__=='__main__':main()
