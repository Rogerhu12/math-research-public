"""Directed comparison of the two physical Cartan charts at the terminal circle."""
import hashlib
import json
import sys
from fractions import Fraction as F
from pathlib import Path

def exact_float(v):
    return F.from_float(v)

def read(p):
    return json.loads(Path(p).read_bytes())

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def ceil_at(x,scale=10**18):
    z=x*scale
    return -(-z.numerator//z.denominator)

def last_height_bounds(w):
    lo,hi=(F(*row) for row in w['radial'][-2:])
    h=hi-lo
    n=len(w['jets'][-1][0]); total=[F(0)]*4
    for k in range(n):
        z,v,j=[exact_float(row[k]) for row in w['jets'][-2]]
        Z,V,J=[exact_float(row[k]) for row in w['jets'][-1]]
        b=h*v;c=h*h*j/2;D=Z-z-b-c;S=h*V-b-2*c;A=h*h*J/2-c
        a=[z,b,c,10*D-4*S+A,-15*D+7*S-2*A,6*D-3*S+A]
        v0=sum(map(abs,a));v1=sum(k*abs(t) for k,t in enumerate(a))/h
        v2=sum(k*(k-1)*abs(t) for k,t in enumerate(a))/h**2
        modes=2*k
        total[0]+=v2
        total[1]+=modes*modes*v0/lo
        total[2]+=modes*modes*v1
        total[3]+=modes*v1
    return total

def enclosure(field,rawf,rowsf,spinsf,directf,wholef):
    w,raw,rows,spins,direct,whole=map(read,(field,rawf,rowsf,spinsf,directf,wholef))
    if (sha(field)!=direct['field'] or sha(rowsf)!=direct['rows'] or sha(spinsf)!=direct['spins']
        or sha(directf)!=whole['continuous_guard'] or whole['seam']['files'][0]!=sha(field)
        or whole['seam']['files'][3]!=sha(rawf)):
        raise ValueError('The annulus, initial-circle, and full disk receipts must refer to the same exact field')
    r=[F(*row) for row in w['radial']]; R=F.from_float(float.fromhex(raw['R_hex']))
    W=F.from_float(float.fromhex(raw['W_hex']));g=F(int(direct['gradient_upper_scaled']),int(direct['scale']))
    if not (len(rows)==len(r)-1==727 and r[-2]<R<=r[-1] and r[-2]>F(29,100)
            and W<F(7,100) and g<F(95,1000) and direct['maximum_E']<1.005):
        raise ValueError('Outside the audited terminal cap range')
    if len(spins)!=2 or [x['ix'] for x in spins]!=[0,727]:
        raise ValueError('The two signed turns are needed')
    E=F(1005,1000); speed=F(1003,1000); halfpi=F(11,7)
    s2,t2,sqq,sq=last_height_bounds(w)
    # On the last cell no compact radial bump is active and |E'| < 1.
    tr=(sq+g)/r[-2]; vr=(sqq+t2)/r[-2]; U=1-g*g
    abar=1+g*t2/U; ar=(s2*t2+g*vr)/U+2*g*g*t2*tr/U**2
    ur=1+2*E*g*tr+2*g*s2; omega_r=ar/F(99,100)+abar*ur/(2*F(99,100)**3)
    def turn(row):
        return F(max(abs(int(row['scaled_lower'])),abs(int(row['scaled_upper']))),int(direct['scale']))
    endturn=turn(spins[-1])+(r[-1]-R)*omega_r
    x0=F(whole['seam']['root_position_ceil_at_1e24'],10**24)
    eta0=F(whole['seam']['root_turn_ceil_at_1e24'],10**24)+turn(spins[0])
    eta=eta0;D=x0
    for i,row in enumerate(rows):
        if row[0]!=i or row[2]<=0:raise ValueError('Directed cell mismatch')
        h=min(r[i+1],R)-r[i]
        if h<=0:break
        f=exact_float(row[1])*F(direct['conversion_thousandths'],1000)
        D+=speed*(eta*h+f*(r[i]*h*h/2+h**3/6))
        eta+=f*h*(r[i]+h/2)
    # A periodic function with zero mean is bounded by (pi/2) times its Lipschitz constant.
    phase=halfpi*(eta+endturn); dtheta=R*phase+D; pos=halfpi*dtheta
    r0,r1=F(6,100),F(27,100)
    pos_in=pos+speed*(R-r0)*phase; Din=speed*(R-r0)*(endturn+eta-eta0)
    radial=speed*phase+F(15,8)/(r1-r0)*pos_in
    tang=phase+(Din+D)/r0
    jac=radial+tang; oldgram=F(whole['global']['whole_cap_spectral_upper_at_1e20'],10**20)
    gram=oldgram+2*(1+oldgram)*jac+jac**2
    proj=max(F(whole['global']['disk_DP_minus_I_upper_1e18'],10**18),
             F(whole['global']['annulus_DP_minus_I_upper_1e18'],10**18)+jac)
    B=min(exact_float(row[2]) for row in rows)
    # z-component of the unit normal is >=.98, since graph gradient <.095 and E<1.005.
    normal=R**2*B/E-R*speed*endturn*g/F(98,100)
    kgap=R*speed*endturn; angle=2*kgap/normal; first=speed*angle
    if not (normal>F(6,1000) and angle<F(1,10**5) and gram<F(1,10**6) and proj<1 and first<F(1,10**8)):
        raise ValueError('A terminal-chart or joining margin failed')
    vals=dict(last_abs_omega_r=omega_r,outer_turn=endturn,inner_to_outer_eta=eta,inner_to_outer_D=D,
              phase_misalignment=phase,R_position_alignment=pos,blend_radial=radial,blend_tangential=tang,
              derivative_difference=jac,whole_switched_gram=gram,whole_switched_projection=proj,
              cone_direction_rotation=angle,cone_first_normalized_error=first)
    return dict(field=sha(field),rows=sha(rowsf),spins=sha(spinsf),disk=sha(wholef),
                upper_at_1e18={k:ceil_at(v) for k,v in vals.items()},
                lower_normal_at_1e18=-ceil_at(-normal))

def packet(wpath,rawpath,comparison):
    w,raw=read(wpath),read(rawpath)
    rr=F.from_float(float.fromhex(raw['R_hex']))
    ww=F.from_float(float.fromhex(raw['W_hex']))
    left,right=map(lambda x:F(*x),w['radial'][-2:])
    h=right-left
    u=(rr-left)/h
    assert F(0)<=u<=F(1)
    words=[[],[],[]]
    for k in range(len(w['jets'][-1][0])):
        z,v,j=[exact_float(row[k]) for row in w['jets'][-2]]
        Z,V,J=[exact_float(row[k]) for row in w['jets'][-1]]
        b=h*v;c=h*h*j/2;D=Z-z-b-c;S=h*V-b-2*c;A=h*h*J/2-c
        a=[z,b,c,10*D-4*S+A,-15*D+7*S-2*A,6*D-3*S+A]
        for i in range(3):
            val=sum(t*u**p for p,t in enumerate(a))/h**i
            words[i].append([str(-ceil_at(-val,2**240)),str(ceil_at(val,2**240))])
            a=[j*a[j] for j in range(1,len(a))]
    return dict(field=sha(wpath),R=[str(rr.numerator),str(rr.denominator)],
                W=[str(ww.numerator),str(ww.denominator)],words=words,
                turn=str(comparison['upper_at_1e18']['outer_turn']),
                proj=str(comparison['upper_at_1e18']['whole_switched_projection']))

if __name__=='__main__':
    out,field,raw,*guards=sys.argv[1:]
    comparison=enclosure(field,raw,*guards)
    Path(out).write_text(json.dumps(packet(field,raw,comparison),separators=(',',':'))+'\n')
    print(json.dumps(comparison,separators=(',',':')))
