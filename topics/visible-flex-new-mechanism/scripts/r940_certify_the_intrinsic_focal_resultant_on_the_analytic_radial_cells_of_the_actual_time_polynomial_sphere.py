"""Directed point witnesses for the binary focal-condition resultant of the physical sphere metrics."""
import importlib.util
import json
from math import comb, factorial
from flint import arb as A, arb_mat as Matrix

import r940_118_physical_source as source
import r940_calibrate_the_three_complete_mirror_arcs_on_every_time_of_the_certified_118_chord_motion as arcs


indices = [(i,n-i) for n in range(4) for i in range(n+1)]
at = {ij:i for i,ij in enumerate(indices)}
products = [[(at[x,y],at[i-x,j-y]) for x in range(i+1) for y in range(j+1)] for i,j in indices]


class Jet:
    """Normalized Taylor array through total degree three."""
    def __init__(self, coefficients):
        self.c = coefficients

    def __add__(self, other):
        if isinstance(other, Jet):
            return Jet([a+b for a,b in zip(self.c, other.c)])
        return Jet([self.c[0]+other,*self.c[1:]])

    __radd__ = __add__

    def __neg__(self):
        return Jet([-a for a in self.c])

    def __sub__(self, other):
        return self+(-other)

    def __mul__(self, other):
        if isinstance(other, Jet):
            return Jet([sum(self.c[a]*other.c[b] for a,b in pairs) for pairs in products])
        return Jet([x*other for x in self.c])

    __rmul__ = __mul__

    def inverse(self):
        if self.c[0].contains(0):
            raise ArithmeticError('singular jet denominator')
        z = [1/self.c[0]]
        for pairs in products[1:]:
            z.append(-sum(self.c[a]*z[b] for a,b in pairs if a)/self.c[0])
        return Jet(z)

    def derivative(self, axis):
        dx,dy=int(axis==0),int(axis==1)
        return Jet([self.c[at[i+dx,j+dy]]*((i+1) if dx else (j+1)) if i+j<3 else A(0)
                    for i,j in indices])


def derivatives(raw, cell, fraction, width, half_angle, scale):
    outputs=[]
    for axis in range(3):
        line=raw[18*cell+6*axis:18*cell+6*axis+6]
        pos={}
        for k in range(6):
            degree=5-k
            weights=[comb(degree,i)*fraction**i*(1-fraction)**(degree-i) for i in range(degree+1)]
            for j in range(6-k):
                pos[k,j]=(scale*comb(5,k)/width**k/half_angle**j*
                          sum(w*term[j] for w,term in zip(weights,line)))
            line=[[y-x for x,y in zip(a,b)] for a,b in zip(line,line[1:])]
        def jet(ix,iy):
            return Jet([pos[ix+i,iy+j]*(factorial(ix+i)//factorial(i))*
                        (factorial(iy+j)//factorial(j)) for i,j in indices])
        outputs.append([jet(i,j) for i,j in [(1,0),(0,1),(2,0),(1,1),(0,2)]])
    return outputs


def intrinsic(position, weights):
    # The diagonal immersion with component sqrt(weight_i) X_i realizes the true W.
    # Use only the positive real weights themselves in each dot product.
    def dot(i,j):
        return sum(sum(axis[i]*axis[j] for axis in field)*w
                   for field,w in zip(position,weights) if w!=0)
    g=[dot(0,0),dot(0,1),dot(1,1)]
    a,b,c=g
    det=a*c-b*b
    if not det.c[0]>0:
        raise ArithmeticError('singular physical tangent plane')
    inv=det.inverse()
    lower=[[dot(j,k) for k in (0,1)] for j in (2,3,4)]
    gamma=[[(c*x-b*y)*inv,(a*y-b*x)*inv] for x,y in lower]
    normal_difference=dot(2,4)-dot(3,3)
    for k in (0,1):
        normal_difference+=lower[1][k]*gamma[1][k]-lower[0][k]*gamma[2][k]
    return g,gamma,normal_difference*inv


def focal_resultant(g,gamma,K,t):
    first=[K.derivative(0),K.derivative(1)]
    f=(-K*t)+1
    H=[]
    for ij,(i,j) in enumerate([(0,0),(0,1),(1,1)]):
        cov=first[i].derivative(j)-sum(z*d for z,d in zip(gamma[ij],first))
        H.append(cov*f*t+first[i]*first[j]*(2*t*t)+K*f*f*g[ij])
    def nabla(i,j,k):
        # In two dimensions i+j indexes the symmetric coordinate pair.
        return (H[j+k].derivative(i)-sum(gamma[i+j][m]*H[m+k]+gamma[i+k][m]*H[m+j]
                                          for m in (0,1))).c[0]
    h=[H[0].c[0],2*H[1].c[0],H[2].c[0]]
    c=[nabla(0,0,0),nabla(1,0,0)+2*nabla(0,0,1),
       nabla(0,1,1)+2*nabla(1,0,1),nabla(1,1,1)]
    rows=[[A(0)]*5 for _ in range(5)]
    for i in range(3):
        rows[i][i:i+3]=h
    for i in range(2):
        rows[3+i][i:i+4]=c
    return Matrix(rows).det()


def run(options,root,out,cfg,raw):
    spec=options['joint_time_sections']['intrinsic_point_witnesses']
    physical_file=root/'joint-time-certified-source.py'
    module=importlib.util.spec_from_file_location('invariant_physical_disk',physical_file)
    jt=importlib.util.module_from_spec(module);module.loader.exec_module(jt)
    V,shared,old_K,n=arcs.controls(cfg,raw)
    assert len(V)==19
    jt.waist_k=shared
    scale=source.exact(raw['x'][0]).exp()
    nt=spec['quadrant'];order=spec['angle_order'];h=jt.pi/(4*nt)
    cfg.update(fine=cfg['knots'],L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),
               k0=A(1),top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n))
    cfg['mesh']=[A(str(v)) for v in cfg['knots']]
    jt.cfg=cfg
    # The genuine angular center coefficients through order five are used; the terminal enclosure is kept above order five.
    assert order>=9 and order%2==1
    traces=[(jt.bernstein(cfg,v[n:],old_K),jt.angles(A(0),v[:n],cfg['top'],2*nt,order,cfg['C'])[1]) for v in V]
    fraction=A(str(cfg['fraction']))
    weights=[fraction*(A('.5') if i in (0,18) else A(1))/18 + (1-fraction if i==9 else 0) for i in range(19)]
    zero=[A(int(i==0)) for i in range(19)]
    assert sum(weights).contains(1)
    results={}
    for panel,m,nf in spec['stations']:
        arrays=[(coeff*angles[panel]).tolist() for coeff,angles in traces]
        p=A(m)/nf
        assert 0<p<1 and 0<=panel<nt
        for cell,(left,right) in enumerate(zip(cfg['mesh'],cfg['mesh'][1:])):
            position=[derivatives(arr,cell,p,right-left,h,scale) for arr in arrays]
            for name,ww in [('frozen-W',weights),('actual-initial',zero)]:
                wanted=[r for r in spec['radii'] if (name,cell,r) not in results]
                if not wanted:continue
                g,ga,K=intrinsic(position,ww)
                for r in wanted:
                    res=focal_resultant(g,ga,K,A(r)**2)
                    if res>0 or res<0:
                        results[name,cell,r]=dict(radial_cell=cell,fraction=[m,nf],angle_panel=panel,quadrant=nt,
                            K=str(K.c[0]),radius=r,resultant=str(res))
        if len(results)==2*(len(cfg['mesh'])-1)*len(spec['radii']):
            break
    missing=[(name,i,r) for i in range(len(cfg['mesh'])-1) for name in ('frozen-W','actual-initial')
             for r in spec['radii'] if (name,i,r) not in results]
    record=dict(missing=missing,radial_cells=len(cfg['mesh'])-1,
                witnesses={name:[v for key,v in results.items() if key[0]==name] for name in ('frozen-W','actual-initial')})
    (out/'directed-intrinsic-focal-resultants-on-the-actual-two-metrics.json').write_text(json.dumps(record,indent=2)+'\n')
    print('DIRECTED PHYSICAL FOCAL-RESULTANT WITNESSES',len(results),'MISSING',missing,flush=True)
    if missing:raise ArithmeticError('retain the undecided cells and choose additional physical stations')
