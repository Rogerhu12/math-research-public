"""Choose a fully constrained radial metric with the two returned turning curves kept fixed."""
from fractions import Fraction as F
from math import factorial, isqrt
import numpy as np
from scipy.optimize import linprog
import r938_fit_two_independent_physical_mirror_turns_and_one_curvature_compatible_radius_to_the_wide_sphere as ax


def dyadic(x):
    return F.from_float(float(x))


def outward_sqrt(x):
    scale=1<<62
    n=(x.numerator*scale*scale+x.denominator-1)//x.denominator
    a=isqrt(n)
    return F(a+(a*a<n),scale)


def reduced(x):
    n=1<<60
    return F(round(x*n),n)


def trig_mid(x):
    # Angle is the exact integral of a frozen cubic turning function, plus
    # the published dyadic initial angle. Round only to center a Taylor ball.
    y=reduced(x)
    if abs(y)>12:raise ValueError('Taylor enclosure needs a wider angular range')
    sine=sum((-1)**j*y**(2*j+1)/factorial(2*j+1) for j in range(19))
    cosine=sum((-1)**j*y**(2*j)/factorial(2*j) for j in range(19))
    s,c=reduced(sine),reduced(cosine)
    e=abs(x-y)+max(abs(s-sine)+abs(y)**38/factorial(38),
                   abs(c-cosine)+abs(y)**37/factorial(37))
    n=1<<72
    return (s,c),F(-((-e.numerator*n)//e.denominator),n)


def split_rows(co,depth):
    if depth==0:return [co]
    a,b=ax.split_half(co)
    return split_rows(a,depth-1)+split_rows(b,depth-1)


def midpoint(co):
    while len(co)>1:co=[(x+y)/2 for x,y in zip(co[:-1],co[1:],strict=True)]
    return co[0]


def quarter_bounds(geometry,base_intervals,sub,quad):
    """Bound the registered distance throughout each cell by one true physical axis integral."""
    L=F(geometry['exact_length']);source_knots=list(map(dyadic,geometry['knots']))
    cf=[list(map(F,a)) for a in geometry['rational_f']]
    pos=[[dyadic(t) for t in a['X']] for a in geometry['left']]
    angles=[dyadic(a['theta']) for a in geometry['left']];errors=[F(),F()]
    cells=base_intervals*(1<<sub);micro=1<<quad;h=L/(cells*micro)
    if micro<2:raise ValueError('An even number of midpoint substeps is required')
    def distance():
        x,y=pos
        d=[abs(x[0])+errors[0],abs(y[0])+errors[1],abs(y[1]-x[1])+sum(errors)]
        return outward_sqrt(sum(q*q for q in d))
    samples=[];initial=distance()
    for j in range(cells):
        lo=F(j,cells);hi=F(j+1,cells)
        fs=[split_rows(ax.cubic_on(lo,hi,source_knots,row),quad) for row in cf]
        for n in range(micro):
            for i in range(2):
                f=fs[i][n]
                angle=ax.primitive(f,angles[i],h);theta=midpoint(angle);angles[i]=angle[-1]
                T,e=trig_mid(theta)
                # The midpoint integral error is bounded componentwise by
                # h^3(max|f'|+max f^2)/24, since T'=f U and U'=-f T.
                H=3*max(abs(b-a) for a,b in zip(f[:-1],f[1:],strict=True))/h+max(map(abs,f))**2
                errors[i]+=h*e+h**3*H/24
                for k in range(2):pos[i][k]+=h*T[k]
            if n==micro//2-1:mid=distance()
        # Distance between the two space curves is 2-Lipschitz in arclength.
        # 103993/33102 is below pi. Use a rational UPPER bound for 2/pi.
        samples.append((mid+h*micro)*F(2*33102,103993))
    return samples,dict(initial_chord_upper=float(initial),terminal_chord_upper=float(distance()),
        maximum_chord_requirement=float(max(samples)),maximum_component_integration_error=float(max(errors)),
        cells=cells,midpoint_substeps=micro,pi_lower='103993/33102')


class System:
    def __init__(self,data,nspan,sub,quad,op):
        self.data=data;self.nspan=nspan;self.sub=sub
        nodes=[F(i,nspan) for i in range(nspan+1)]
        K=[nodes[0]]*3+nodes+[nodes[-1]]*3;self.knots=K;self.n=len(K)-4;self.d=self.n-2
        eye=np.array([[F(i==j) for j in range(self.d+1)] for i in range(self.d+1)],dtype=object)
        one=eye[0];self.one=one
        oldk=list(map(dyadic,data['knots']))
        if not set(oldk).issubset(nodes):raise ValueError('Every genuine cubic turning knot must belong to the new rational partition')
        turns=[list(map(F,a)) for a in data['rational_f']]
        E=list(map(dyadic,data['radius_jets']));self.E=E;L=F(data['exact_length'])
        self.z0=E[2]/(turns[0][0]*turns[1][0]);self.z1=E[5]/(turns[0][-1]*turns[1][-1])
        basis=[self.z0*one,*eye[1:],self.z1*one]
        p=E[0]*one;v=E[1]*one;self.rows=[];self.tags=[];self.blocks=[];self.bounds=op
        dmin,diag=quarter_bounds(data,nspan,sub,quad);self.chords=diag
        B=dyadic(op['b']);floor=dyadic(op['p_floor']);eps=int(data['orientation_product'])
        if max(abs(c) for row in turns for c in row)>B:raise ValueError('The frozen axis curvature exceeds the hard budget')
        def add(tag,rows):
            self.tags.extend([tag]*len(rows));self.rows.extend(rows)
        for j,(a,b) in enumerate(zip(nodes[:-1],nodes[1:],strict=True)):
            z=ax.cubic_on(a,b,K,basis)
            fa,fb=[ax.cubic_on(a,b,oldk,f) for f in turns]
            ff=ax.bern_product(fa,fb)
            acc=ax.bern_product(ff,z);vs=ax.primitive(acc,v,(b-a)*L);ps=ax.primitive(vs,p,(b-a)*L)
            p,v=ps[-1],vs[-1];self.blocks.append(ps)
            terms=[ps,z,ff,*[ax.elevate(ax.bern_product(z,f),11) for f in (fa,fb)]]
            for i,(pc,zc,fc,za,zb) in enumerate(zip(*[split_rows(g,sub) for g in terms],strict=True)):
                add('positive_radius',[q-floor*one for q in pc])
                add('registered_quarter_chord',[q-dmin[(j<<sub)+i]*one for q in pc])
                for tag,w in [('axis_zero',za),('axis_one',zb)]:
                    add(tag+' angular curvature',[B*q+sign*r for q,r in zip(pc,w,strict=True) for sign in (-1,1)])
                if min(eps*q for q in fc)<0:add('positive_circle',[-eps*t for t in zc])
        self.ends=[p-E[3]*one,v-E[4]*one]
        self.A=np.asarray(self.rows,dtype=float);self.Z=np.asarray(self.ends,dtype=float)

    def solve(self):
        # First maximize one positive interior margin for all four physical tests.
        # Then select a smooth z within a reserved portion of that exact same margin.
        d=self.d;n=self.n;A=self.A;Z=self.Z
        bounds=[(-self.bounds['z_limit'],self.bounds['z_limit'])]*d
        sol=linprog(np.r_[np.zeros(d),-1.],A_ub=np.column_stack((-A[:,1:],np.ones(len(A)))),
                    b_ub=A[:,0],A_eq=np.column_stack((Z[:,1:],np.zeros(2))),b_eq=-Z[:,0],
                    bounds=bounds+[(-100.,.035)],method='highs')
        report=dict(splits=self.nspan,variables=d,hard_inequalities=len(A),solver=sol.message,chord=self.chords)
        if not sol.success:return None,report
        slack=float(sol.x[-1]);w=sol.x[:-1];report['linear_full_cell_margin']=slack
        if slack<=0:
            value=A[:,0]+A[:,1:]@w
            report['active_groups']={key:float(np.min(value[np.array(self.tags)==key])) for key in set(self.tags)}
            return None,report
        # Bound variation in the controls while retaining the positive feasibility gap.
        offset=np.r_[float(self.z0),np.zeros(d),float(self.z1)]
        D=np.diff(np.eye(n),n=2,axis=0);V=D[:,1:-1];y=D@offset
        k=len(y);delta=min(.012,.5*slack)
        result=linprog(np.r_[np.zeros(d),np.ones(k)],A_ub=np.vstack((np.column_stack((-A[:,1:],np.zeros((len(A),k)))),
                         np.column_stack((V,-np.eye(k))),np.column_stack((-V,-np.eye(k))))),
             b_ub=np.r_[A[:,0]-delta,-y,y],A_eq=np.column_stack((Z[:,1:],np.zeros((2,k)))),
             b_eq=-Z[:,0],bounds=bounds+[(0,None)]*k,method='highs')
        report['smooth_solve']=result.message
        if result.success:w=result.x[:d]
        c=[F(1)]+list(map(dyadic,w));ep=self.ends
        a=sum(q*t for q,t in zip(ep[0],c,strict=True));b=sum(q*t for q,t in zip(ep[1],c,strict=True))
        det,i,j=max((abs(ep[0][i]*ep[1][j]-ep[0][j]*ep[1][i]),i,j)
                    for i in range(1,len(c)) for j in range(1,i))
        if not det:raise ArithmeticError('Two independent exact radius moment directions are required')
        det=ep[0][i]*ep[1][j]-ep[0][j]*ep[1][i]
        c[i]+=(-a*ep[1][j]+b*ep[0][j])/det;c[j]+=(a*ep[1][i]-b*ep[0][i])/det
        dot=lambda row:sum(q*v for q,v in zip(row,c,strict=True))
        if any(dot(x) for x in ep):raise ArithmeticError('Exact endpoint closure failed')
        mins={}
        for tag,row in zip(self.tags,self.rows,strict=True):
            val=dot(row);mins[tag]=val if tag not in mins else min(mins[tag],val)
        report['exact_minima']={k:str(t) for k,t in mins.items()};report['physical_minima']={k:float(t) for k,t in mins.items()}
        if min(mins.values())<=0:return None,report
        return dict(passed=True,exact_length=self.data['exact_length'],rational_z=list(map(str,[self.z0,*c[1:],self.z1])),
             degree_eleven_p_controls=[[str(dot(v)) for v in p] for p in self.blocks],
             z_knots=list(map(str,self.knots)),original_f=self.data['rational_f'],original_knots=list(map(str,map(dyadic,self.data['knots']))),
             orientation_product=self.data['orientation_product'],height_shift=self.data['height_shift'],
             radius_jets=list(map(str,self.E)),exact_minima=report['exact_minima'],bound=str(dyadic(self.bounds['b']))),report
