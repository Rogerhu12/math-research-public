"""Directed moments, full tube, two signed measures and phase coverage for an opened convex roll."""
import sys,json,math
from pathlib import Path
from fractions import Fraction as F
from flint import arb,ctx
from r940_enclose_the_actual_anisotropic_steiner_controls_on_finite_rolling_phase_intervals import (
    ar,enc,front,Directed,Boundary,load_single,material_sites,normal_bank,transverse,pieces,interval,norm)
from r940_enclose_both_signed_hard_motions_and_their_complete_ellipsoidal_phase_addresses import (
    geom_end,signed_enclosure,brarb,gate,prepare)


def interval_pair(a,b):
    values=[math.floor(float(a.lower())*1e10-2)/1e10,math.ceil(float(b.upper())*1e10+2)/1e10]
    assert ar(str(values[0]))<a and ar(str(values[1]))>b
    return values


def main():
    ctx.prec=192;q=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text())
    ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4])
    out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    d=Directed(Boundary(ws[pg['waist']],pg).waist);d.k=[k*ar(str(q['factor'])) for k in d.k];d.r=ar('.955')
    assert all(k>=0 and k*d.r<1 for k in d.k)
    L=ar(str(q['lo']));U=ar(str(q['hi']));xl,xr=front(d,L),front(d,U);_,alpha=d.at(U)
    e=[i-j for i,j in zip(xl,xr)]
    corners=[-e[1],alpha.cos()*e[1]-alpha.sin()*e[0]];pi=arb.pi()
    assert d.k[0]==0 and d.k[-1]==0 and all(v>ar('.01') for v in corners) and norm(e)>ar('.001')
    assert pi<alpha and alpha<2*pi
    sites=material_sites(geo);knots=q['knots'];cy=transverse(d,q['transverse'],q['lo'],q['hi'])
    rad=d.r+ar(str(q['parallel']));need=(ar('3.77')+rad)/5;D0=10*need
    fine=normal_bank(q['endpoint_directions']);results=[pieces(d,sites,cy,fine,[str(i),str(i)],knots) for i in (0,1)]
    ((al0,ml0),(ah0,mh0)),((al1,ml1),(ah1,mh1))=results
    e0=interval(ml0,mh0)**2-4*pi*interval(al0,ah0);e1=interval(ml1,mh1)**2-4*pi*interval(al1,ah1)
    assert e0>0 and e1>0
    S=(e0/e1).sqrt();M0=interval(ml0,mh0);M1=interval(ml1,mh1)
    def cuts(a,b,n):return [(a+(b-a)*i/n,a+(b-a)*(i+1)/n) for i in range(n)]
    signs=[];clock=q['clock']
    for row in q['supports']:
        X=geom_end(d,q,row['mat'],0,clock,arb(1),arb(0),arb(0));best=arb(100)
        for a,b in cuts(S.lower(),S.upper(),q['scale_parts']):
            for c,e in cuts(ml1.lower(),mh1.upper(),q['mean_parts']):
                for h,i in cuts(ml0.lower(),mh0.upper(),q['mean_parts']):
                    Y=geom_end(d,q,row['mat'],1,clock,brarb(a,b),brarb(c,e),brarb(h,i))
                    best=min(best,signed_enclosure(X,Y,row['weights'],row['sign']))
        signs.append(best)
    # Move axially by .218 from each of two actual cloud sites, still on the
    # unaltered transverse face. The two non-cylinder constraints stay inactive.
    dy=ar('.218');assert (dy/ar(str(knots[-1][1])))**2/2+ar('.0000041')<ar('.499998')
    for v,y,sg in [('-2','4.465',1),('2.05','-4.54',-1)]:
        gx,gz=front(d,ar(v));ds=(gx-ar('.67'))**2+(gz-ar('.91'))**2+(ar(y)+sg*dy)**2
        assert ds<(ar('3.77')+ar('5.4')*ar('.86')-ar('.001'))**2
    rawspan=ar('9.005')+2*dy;D1=2*rad+M0/(2*pi)+S*(rawspan-M1/(2*pi))
    ep=dict(edge=[str(x) for x in corners],D0=str(D0),D1=str(D1),scale=str(S),signed=list(map(str,signs)),moments=[[str(e) for r in v for e in r] for v in results])
    (out/'opened-endpoints.json').write_text(json.dumps(ep,indent=2));print('CERTIFIED OPENED ENDPOINTS',json.dumps(ep),flush=True)
    marks=[v for row in q['supports'] for v in row['mat']];limits=[q['lo'],q['hi'],q['parallel']]
    banks=[normal_bank(v) for v in q['cover_directions']]
    queue=[(F(i,q['start']),F(i+1,q['start']),0) for i in reversed(range(q['start']))]
    report=[];failed=[];splits=0
    while queue:
        a,b,depth=queue.pop();bounds=[str(a),str(b)];last=None
        for bank in banks[:1] if depth<2 else banks:
            (al,ml),(ah,mh)=pieces(d,sites,cy,bank,bounds,knots);A=interval(al,ah);M=interval(ml,mh);E=M*M-4*pi*A
            if not(E>0 and ml**2>4*pi*ah):
                last='moment';continue
            scale=(e0/E).sqrt();up=1/(1-4*pi*ah/ml**2).sqrt();low=1/(1-4*pi*al/mh**2).sqrt()
            rl=rad+(mh0-up*(mh0**2-4*pi*al0).sqrt())/(4*pi);rh=rad+(ml0-low*(ml0**2-4*pi*ah0).sqrt())/(4*pi)
            direct=rad+(M0-scale*M)/(4*pi);R=interval(max(rl.lower(),direct.lower()),min(rh.upper(),direct.upper()))
            row=dict(t=bounds,scale=interval_pair(scale,scale),R=interval_pair(R,R),M=interval_pair(M,M))
            if not R>need+ar('.001'):
                last=['radius',row['R']];continue
            f,length=prepare(d,sites,(a,b),knots);ok,detail=gate(d,marks,clock,(a,b),row,M0,f,length,q['segments'],limits)
            if not ok:
                last=['exposure',detail];continue
            row['exposure']=detail;report.append(row);last=None;break
        if last is not None:
            if depth<q['depth']:
                m=(a+b)/2;queue.extend([(m,b,depth+1),(a,m,depth+1)]);splits+=1
            else:
                failed.append([bounds,last])
                if len(failed)>=q['max_unsolved']:
                    print('FIRST UNRESOLVED OPENED CELLS',json.dumps(failed),flush=True);break
        if (len(report)+len(failed))%16==0 and last is None:print('OPENED PHASE BLOCK',len(report),str(b),splits,flush=True)
        (out/'opened-interval-addresses.json').write_text(json.dumps({'accepted':report,'failed':failed},separators=(',',':')))
    alltime=not failed and not queue and report and report[0]['t'][0]=='0' and report[-1]['t'][1]=='1' and all(x['t'][1]==y['t'][0] for x,y in zip(report,report[1:]))
    summary=dict(alltime=bool(alltime),count=len(report),failed=failed,splits=splits,remaining=len(queue),leastR=min((x['R'][0] for x in report),default=None),minExposure=[min((x['exposure'][j] for x in report),default=None) for j in range(2)],D0=str(D0),D1=str(D1),signs=list(map(str,signs)))
    (out/'opened-interval-addresses.json').write_text(json.dumps({'accepted':report,'failed':failed},separators=(',',':')))
    (out/'opened-summary.json').write_text(json.dumps(summary,indent=2));print('OPENED ROLL COVER',json.dumps(summary),flush=True)
if __name__=='__main__':main()
