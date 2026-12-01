"""A directed regular connection at energy zero on the two primary faces of the saved secondary rectangle."""
from fractions import Fraction as Q
from math import comb
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box,ONE,ZERO,DEN
from r935_whole_regular_meridian_wronskians_from_both_analytic_endpoints import plus,times,scaled,engine
from r935_two_directed_L2_sturm_counts_on_a_new_octic_parameter_rectangle import coefficients
from r935_signed_meridian_energy_gaps_by_two_oriented_sturm_counts import hull


def local(a,b,d,c,side):
    # f=(1-z^2)^2 A. Coefficients already contain the exact right-end cancellation.
    z=[Box.exact(c),Box.exact(side)];v=times(z,z);S=plus([ONE],scaled(v,-1))
    A1=1-b+a-d;A2=-a+3*d;A3=-2*d
    def poly(co):
        p=[]
        for x in co[::-1]:p=plus(times(p,z),[x]) if p else [x]
        return p
    U=poly([b,ZERO,A1,ZERO,A2,ZERO,A3])
    Uz=poly([ZERO,2*A1,ZERO,4*A2,ZERO,6*A3])
    Uzz=poly([2*A1,ZERO,12*A2,ZERO,30*A3])
    U2=times(U,U);Sz=scaled(z,-2)
    H=plus(scaled(U2,-48),plus(scaled(times(Sz,times(U,Uz)),16),
                scaled(times(S,plus(scaled(times(U,Uzz),2),scaled(times(Uz,Uz),-1))),8)))
    return scaled(times(S,U2),4),scaled(times(Sz,U2),16*side),H


def jump(a,b,d,c,side,h,r,singular,opt):
    poly=local(a,b,d,c,side)
    for factor in (3,2,Q(3,2),Q(5,4)):
        try:
            A,Ap=engine(poly,[ONE] if singular else [ONE,ZERO],singular,h,factor*h,opt['terms'])
            if singular:
                if A.a<=0:raise ValueError('first regular scale not positive')
                return Ap/A
            B,Bp=engine(poly,[ZERO,ONE],False,h,factor*h,opt['terms'])
            ends=[]
            for v in (Box(r.a),Box(r.b)):
                den=A+B*v
                if den.a<=0:raise ValueError('positive regular chart unresolved')
                ends.append((Ap+Bp*v)/den)
            return hull(*ends)
        except ValueError:continue
    raise ValueError('positive Taylor step not enclosed')


def face(a,b,dr,opt):
    d=Box.bounds(*dr);ab=Box.exact(a);bb=Box.exact(b)
    _,_,cap=coefficients(ab,bb,d,3,Q(0))
    counts=[];logs=[]
    for side in (1,-1):
        z=Q(0 if side==1 else 1);r=ZERO;n=0
        while z!=Q(1,2):
            h=min(Q(1,opt['steps']),abs(Q(1,2)-z))
            while True:
                try:
                    if cap*h*h>=9:raise ValueError('step too long for two-zero separation')
                    rr=jump(ab,bb,d,z,side,h,r,side==-1 and z==1,opt);break
                except ValueError as ex:
                    if h<=Q(1,opt['max_split']):
                        return dict(sign=0,reason=str(ex),at=str(z),side=side,nodes=n)
                    h/=2
            z+=side*h;r=rr;n+=1
        counts.append(n);logs.append(r)
    gap=logs[0]+logs[1]
    return dict(sign=1 if gap.a>0 else -1 if gap.b<0 else 0,connection=gap.serialized(),
                oriented_log_derivatives=[v.serialized() for v in logs],positive_half_steps=counts)


def primary_faces(doc,opt,pay,checkpoint):
    old=doc['selected_secondary_L2_enclosures'][-1]
    if not old['keeps_one_side']:raise ValueError('requested rectangle lacks its inherited secondary certificate')
    b=list(map(Q,old['b']));d=list(map(Q,old['d']));a=Q.from_float(doc['descriptor']['profile']['a'])
    conditions=dict(positive_d=d[0]>0,negative_constant=b[1]-1-2*a+4*d[1]<0,
                    positive_at_center=1-2*b[1]+a-d[1]>0,logarithmic_variation=abs(a)+max(map(abs,d))<1,
                    positive_regular_factor=min(b[0],1)-(abs(a)+max(map(abs,d)))/4>0)
    out=dict(b=old['b'],d=old['d'],a=str(a),transverse_at_every_zero=all(conditions.values()),
             signs_of_profile=conditions,sides=[[],[]],secondary_receipt=old['all_binary_parameter_spectra_between'])
    for i,bi in enumerate(b):
        pending=[(*d,0)]
        while pending:
            lo,hi,depth=pending.pop()
            rec=pay('new primary zero-energy face '+str(i),lambda:face(a,bi,(lo,hi),opt))
            out['sides'][i].append(dict(d=[str(lo),str(hi)],depth=depth,**rec))
            checkpoint(out)
            if rec['sign']==0 and depth<opt['depth']:
                mid=(lo+hi)/2;pending.extend(((mid,hi,depth+1),(lo,mid,depth+1)))
    signs=[]
    for rows in out['sides']:
        leaves=[r['sign'] for r in rows if r['sign'] or r['depth']==opt['depth']]
        signs.append(leaves[0] if leaves and all(x==leaves[0] for x in leaves) else 0)
    out['whole_primary_faces']=signs
    out['continuous_unique_primary_branch']=out['transverse_at_every_zero'] and signs==[-1,1]
    return out
