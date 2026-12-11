"""Directed area drift of the four-step shell, and the geometric budgets of a constant-core replacement."""
from pathlib import Path
import json
import sys

from flint import arb, ctx, fmpq

from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import Boundary,Directed,ar,load_single,norm,sector,prove,second_graph


def exact(x):
    p,q=float(x).as_integer_ratio()
    return arb(fmpq(p,q))


def main():
    ctx.prec=192
    cfg=json.loads(Path(sys.argv[1]).read_text())
    data=json.loads(Path(sys.argv[2]).read_text())['waists'];pg=load_single(sys.argv[3]);waist=data[pg['waist']]
    parent=Path(sys.argv[4]);entries=json.loads((parent/'changed/entire-physical-correction.json').read_text())['entries']
    out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    d=Directed(Boundary(waist,pg).waist);rad=ar('.9');O=[ar('.67'),ar(0),ar('.91')];S=ar('3.52')
    tr=[]
    for s in ['-6.6928','5.9498']:
        g,T=d.at(ar(s))
        x=g[0]-rad*T.sin();z=g[1]+rad*T.cos()
        ymax=ar('.24')+4*(x+ar('2.795'))-ar('.00032')
        assert ymax>ar('.15') and ((x-O[0])**2+ymax**2+(z-O[2])**2-S*S)/(2*S)<ar('-.025')
        assert ar('.00032')/ar(17).sqrt()>ar('.00006')
        tr.append(T)
    assert abs(tr[0])<ar('1e-35') and ar('3.2872')<tr[1]<ar('3.2874')
    pi=arb.pi();N=cfg['angle_cells'];M=cfg['vertical_cells']
    val=arb(0);positive=0
    for i in range(N):
        beta=((arb(i)/N-arb(1)/2)*pi).union((arb(i+1)/N-arb(1)/2)*pi)
        cs=beta.cos();sn=beta.sin()
        for j in range(M):
            y=(arb(j)/(4*M)).union(arb(j+1)/(4*M))
            g=(1-y*y).sqrt()
            vx=-g*cs+4*y;vz=g*sn
            floor=min((-vx).lower(),(tr[1].cos()*vx+tr[1].sin()*vz).lower())
            gain=ar('.0048')*floor-ar('.00032')*y
            if gain>0:
                val+=gain.lower();positive+=1
    support=2*pi/(4*M*N)*val;convex_gain=2*rad*support
    assert support>ar('.00161')
    # The affected portion lies on a convex cap contained in the ball about (-2.45,0,.91) of radius 3.14.
    R=S+rad; L=(R*R-(ar('2.45')+O[0])**2);small=L.sqrt()
    assert small<ar('3.14')
    area=4*pi*R**2;shear=arb(0)
    for delta in [arb(1)/2**21,arb(1)/2**20]:
        shear+=2*delta*L*4*pi*small+area*(94*delta)**2/(2*(1-94*delta))
    correction=arb(0)
    for e in entries:
        c=list(map(exact,e['center']));h=exact(e['radius']);assert c[0]-h>ar('-2.45')
        A=norm([exact(z) for row in e['matrix'] for z in row]);k=norm(list(map(exact,e['shift'])))
        v=ar('2.91')*A+ar('1.91')*k/h
        correction+=4*pi*h*h*(2*v+v*v)
    bour_area=ar(2)*ar('.16')*ar('.012')*ar(7)*(2*ar('.00019')+ar('.00019')**2)
    drift=convex_gain-shear-correction-bour_area
    assert drift>ar('.0008')
    excluded=drift/ar(494)
    assert excluded>ar('.0000016')
    result=dict(support_lower=str(support.lower()),positive_cells=positive,convex_area_gain=str(convex_gain.lower()),shear_upper=str(shear.upper()),
                four_fields_upper=str(correction.upper()),two_bour_upper=str(bour_area.upper()),physical_area_gap=str(drift.lower()),all_markings_epsilon=str(excluded.lower()))
    print(json.dumps(result),flush=True)
    pg.pop('bour_side_index')
    pg['rolling_background']['left']=[-6.688,-6.688];pg['rolling_background']['right']=[5.945,5.945]
    proof=prove(waist,pg)
    ctx.prec=192
    sd=sector(d,pg);bd=second_graph(d,pg,Boundary(waist,pg).waist)
    # The independent smooth static transverse shear is a beta(6,6) step. On [0,1],
    # its derivative is at most 2772/1024 and its second derivative has magnitude at most 13860/256.
    G=ar(81);H=ar(1320);delta=arb(1)/2**24
    reach=(1-G*delta)**2/((1+G*delta)/ar('.885')+H*delta)
    D=ar('8.84')+2*ar('20.25')*delta
    marks=[d.mark(pg[key],sign)-ar('.0288') for key,sign in [('positive',1),('negative',-1)]]
    assert reach>ar('.8848') and D<ar('8.84001') and min(marks)>ar('.3')*D
    result['new_world']=dict(reach=str(reach.lower()),diameter=str(D.upper()),mark=[str(q.lower()) for q in marks],base=proof,sector=sd,second_graph=bd)
    (out/'directed-area-and-static-world.json').write_text(json.dumps(result,indent=2));print(json.dumps(result['new_world']|{'base':'see artifact','sector':'see artifact','second_graph':'see artifact'}),flush=True)
if __name__=='__main__':main()
