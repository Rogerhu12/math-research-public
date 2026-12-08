"""Only the unfinished three-layer geometric quantities. Reuse the complete
integer diameter tree and directed representative arithmetic from its actual
fourth-layer successor. No focal box or remote-normal search is repeated."""
import json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import squareform,pdist
import r940_certify_actual_diameter_macro_displacements_and_a_global_normal_radius_on_the_period_and_geometry_restored_four_layer_torus as fast
A,pi,mark,rep,prev=fast.A,fast.pi,fast.mark,fast.rep,fast.prev
class Id:
    C=[[A(0)]*3 for _ in range(3)]
    scales=[]
    center=[]
class Scene:
    def __init__(self,z):self.prev=z;self.outer=Id()
def main():
    def read(name):return np.load(next(Path('.').rglob(name)))
    book=read('repaired-whole-torus-after-strict-localized-world-fields.npz')
    field=read('whole-torus-coupled-period-pressure-and-rolling-update.npz')
    assert np.array_equal(book['final'],field['original_world'])
    P=rep.pa.bsh.prep(384,12288);model=mark.mov.PeriodicMovie([rep.pa.RegularOracle(P,0.,0.,6)],24,12,P[3])
    xyz=field['six'][-1,:,:,0].reshape(-1,3);ids=ConvexHull(xyz).vertices
    pos=np.unravel_index(squareform(pdist(xyz[ids])).argmax(),(len(ids),len(ids)))
    marks=[[F(float(q)) for q in field['material_coordinates'][ids[i]]] for i in pos]
    rows=[]
    for ns,nu,n in ((1152,256,16384),(2048,384,32768)):
        initial=prev.Actual(book,field,0,model,n);end=prev.Actual(book,field,1,model,n)
        v,e,stats=fast.cloud(Scene(initial),ns,nu)
        b=initial.base;cf=b.cf;amp=sum(fast.PARENT.length(cf[k:k+3]) for k in range(9,39,3));w=A(21)/10
        L=b.l*(1+fast.PARENT.length(cf[:9])/4+(-A(1)/2).exp()*amp/w);H=b.l*amp/w**2
        for layer in (b.layer,initial.layer):
            H=layer.hess*L**2+(1+layer.grad)*H
            L*=1+layer.grad
        q2=((1+A(1)/2)*(A(25)/3)*pi/ns)**2+(pi/nu)**2
        dh=A(v).sqrt()/fast.PQ+2*A(e)/fast.PQ+(L+H)*q2;dl=A(v).sqrt()/fast.PQ-2*A(e)/fast.PQ
        ch=[]
        for z in (initial,end):
            x,y=[z.marked(F(i,8),A(0)) for i in (1,5)];ch.append(fast.PARENT.length([a-b for a,b in zip(x,y)]))
        x,y=[end.marked(s,2*pi*fast.scalar(u)) for s,u in marks]
        ee=fast.PARENT.length([a-b for a,b in zip(x,y)])
        stats.update(initial_bounds=[mark.show(dl)[0],mark.show(dh)[1]],chord_bounds=[mark.show(v) for v in ch],
                     material_lower=mark.show(abs(ch[0]-ch[1])/2)[0],terminal_chord_lower=mark.show(ee)[0],image_lower=mark.show((ee-dh)/2)[0])
        rows.append(stats)
        if dh<A(949)/100:break
    out=dict(unit=mark.Q,records=rows)
    with open('recovered-three-layer-world-initial-diameter-and-two-macro-witnesses.json','w') as fp:json.dump(out,fp)
    print('RESULT '+json.dumps(out,separators=(',',':')))
if __name__=='__main__':main()
