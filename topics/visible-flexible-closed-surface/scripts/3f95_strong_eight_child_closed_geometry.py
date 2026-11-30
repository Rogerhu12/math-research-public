"""Complete closed reach, original holding set and endpoint noncongruence for actual eight-packet updates."""
import argparse,hashlib,importlib.util,inspect,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
p=importlib.util.spec_from_file_location('G',HERE/'3f95_strong_eight_child_correlated_gram.py');G=importlib.util.module_from_spec(p);p.loader.exec_module(G)
S=G.S;J=G.J;P=S.P
def constants():
    raw=inspect.getsource(S.proof)
    lines=raw.splitlines()
    if len(lines)<20 or not lines[-1].startswith('    return dict(count=len(boxes),values='):raise ValueError('native geometry closure')
    lines[-1]='    return locals()'
    nn=dict(vars(S));exec(compile('\n'.join(lines),str(S.__file__),'exec'),nn)
    return nn['proof']()
def proof(files):
    if J.filehash(S.__file__)!='69a0ab94555d1da16737b2c53ad1e2f7bc25326d6939da15629139a38eaae15e':raise ValueError('unbound geometry')
    hs,fields=G.inputs(files);old=constants();bounds={k:[Q(0)]*3 for k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))}
    for c,m,tx,ty in fields:
        # Each nonzero Cartesian control is supported away from the full closed H.
        for i,j in np.argwhere(np.any(c!=0,axis=(2,3))):
            if not (tx[i+3]>=Q('.1079999') or ty[j+9]<=Q('.0048') or ty[j+3]>=Q('.0052')):raise ValueError('occupied held grip')
        for k in bounds:
            v=list(map(Q.from_float,J.derivative_controls(c,tx,ty,*k)[1]));bounds[k]=[a+b for a,b in zip(v,bounds[k])]
    xi,eta=old['nx'],old['ny'];oldV,oldU,lo=G.extras()
    s0=Q(999,1000)
    if lo<s0*s0:raise ArithmeticError('singular floor')
    # l1 bounds dominate the vector 2-norms. For the vector Hessian use
    # |v_x|^2+|v_y|^2=1 and 2|v_x v_y|<=1.
    l=lambda k:sum(bounds[k]);c0=l((0,0));eps=l((1,0))+l((0,1));ss=s0-eps
    hess=max(l((2,0)),l((0,2)))+l((1,1))
    B=old
    xx=B['xxx']+B['a2']*(B['y1']+B['z1'])+B['a1']**2*(B['y2']+B['z2'])
    xy=B['xxy']+B['a1']*(B['cy']+B['cz'])
    yy=B['a1']*B['qyy']+2*(4*B['b']*B['slope']+B['lam']*B['curl'])
    h0=max(xx,yy)+xy
    # For any new normal, its projection onto the old tangent plane has magnitude
    # <=eps/s0 since its old derivative pairing equals minus the new correction pairing.
    # The sign of the normal is fixed along the homotopy; 2sin(alpha/2)<=2sin(alpha).
    dn=2*eps/s0
    K=Q('9.21')
    if (K-B['kxx'])*(K-B['kyy'])<=B['kxy']**2 or min(K-B['kxx'],K-B['kyy'])<=0:raise ValueError('native matrix wall')
    knew=K*(1+eps/ss)**2+(dn*h0+hess)/ss**2
    reach=Q('.107')
    # |X-O|<1 on every moving patch point; only that patch changes.
    if Q('.38')+Q('.04')+B['hhi']+B['height']>=1:raise ValueError('support stability')
    support=B['supp']-dn-c0
    diam=B['diam']+2*c0
    if not (knew*reach<1 and support>reach and reach>diam/10 and B['held']>diam/20 and Q('.2159998')>diam/5):raise ValueError(('closed geometry',float(knew),float(support)))
    # Strong positive native terminal separation in volume. At phi=0, for each
    # |x|<.1 and 3w<y<3.5w, the remaining half of the final, negatively tilted
    # packet has p-integral at least m1/2. Reflection in z at phi=pi gives the other sign.
    # Cross-section x projection is 1 here and the true horizontal y speed exceeds co.
    m1=B['m1'];v=Q('.96')*S.T;sn=v-v**3/6
    if -S.maxq(S.phases()[3][0])<=Q('.96'):raise ArithmeticError('last phase')
    volume=Q('.2')*S.W/2*B['co']*S.W*sn*m1/2
    # Both enclosed volumes can change only over the horizontal .8 by .09 neighborhood.
    # Comparing a perturbed material point with its identical native point moves its
    # height by at most |delta z|+Lip(z_native)|delta XY|, using the whole static-plane extension.
    vp=bounds[(0,0)];loss=Q('.8')*Q('.09')*(vp[2]+(xi+eta)*(vp[0]+vp[1]))
    if not (B['sign_margin']>0 and B['det']>0 and volume>loss):raise ArithmeticError('volume or graph proof')
    # Horizontal projection remains one-to-one by local invertibility and unchanged boundary,
    # degree one. Each material deformation stays a graph for the comparison above.
    if 1-xi-eta-dn<=0:raise ArithmeticError('upward normal')
    return dict(fields=hs,bounds={str(k):[float(v) for v in t] for k,t in bounds.items()},K=float(knew),
         native_second_bound=float(h0),normal_difference=float(dn),support=float(support),diameter=float(diam),
         reach=float(reach),held_ratio=float(B['held']/diam),reach_ratio=float(reach/diam),fixed_ratio=float(Q('.2159998')/diam),
         volume_difference_lower=float(2*(volume-loss)),endpoint_noncongruent=True,source=J.filehash(__file__))
if __name__=='__main__':
    q=argparse.ArgumentParser();q.add_argument('files',nargs='+',type=Path);print(json.dumps(proof(q.parse_args().files)),flush=True)
