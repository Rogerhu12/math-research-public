"""Price the genuine nonmean free endpoint and changed coordinates on the reverse normalized low observation."""
import argparse,hashlib,json
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx

def A(x):return arb(str(x))
def sha(x):return hashlib.sha256(x).hexdigest()
def out(x):return str(F(int((x*(1<<95)).upper().ceil().unique_fmpz()),1<<95))
def main():
    s=argparse.ArgumentParser();s.add_argument('--work',required=True,type=Path);w=s.parse_args().work
    ctx.prec=192
    p=(w/'r326-unprojected-free.json').read_bytes()
    assert sha(p)=='2ca8ba70a280f5ba87e5a043df2f02ae8c58e99b9fe76179891564cdad3266c7'
    first=A(json.loads(p)['whole']);g=A('1.275676');g2=A('.000593962')
    v=A('1.08');a=A('.839');c=A('1.335');nu=A(37);gauge=A('.153033');gm=A('.032955845');nn=A('12.786868')
    ss=A('1.013');ci=A('1.11');er=A('.0000002211');r1=A('1.419623');rv=A('1.419063');gamma2=A('.007997667')
    rho=(A(5831714953207175)+A(5).sqrt())/21212218271020390
    def alpha(coeff,m):
        z=sum((A((4*j)**coeff)/((4*j)**3*(arb.pi()*j*rho).sin()))**2 for j in range(m,2049))
        return A(12044)*(2*z).sqrt()
    def compare(m):
        # A small final raw frequency crosses from an actual positive Hardy input >=97.
        tail=alpha(0,98-m)+A('.023')/A(8*2048).sqrt()
        p0=((a/(4*m))**2+(tail/4)**2).sqrt()*g
        d0=((A(90)/(4*m))**2+(alpha(1,98-m)/4)**2).sqrt()*g2
        # The whole >2048 derivative coefficient is only in L2. Its paired sign input has an actual Linfty estimate.
        d0+=A('.023')/4*g/(4*A(96).sqrt())
        return p0,d0
    u,d=compare(36)
    vtail=A(12044)*(A(2)/(5*4**6*97**5)).sqrt()
    dp=A('.022765')
    ip=A('7e-15')/4+A('85.233')*er*(1/((A('.899')/32).exp()-1)).sqrt()
    coord=c*A('.004491731')+vtail*g+v*u+nu*v*g2+nu*d+(dp+(nu+v)*ip)*rv
    # Every rank below is received on its genuine nonconstant output; physical mean rows stay independent.
    h0=A(1)/A('.984466')-1
    cp=A('.781686')+A('.162')*(nu+v)+A('1.0251')**2*A('2.374')/A('.9749').sqrt()
    cpt=cp/388
    uns=A('.012930175')+A('.021598945')+A('.000640148')+h0*cpt*r1
    fcoef=v+gauge/A('.9749')
    shear_rank=fcoef*ss*gamma2+fcoef*A('.162')/388*gamma2+h0*cpt*gamma2
    # Genuine noncommuting density multiplier [Gamma,R_d]G, measured also in the primitive on *all* its output labels.
    m=48;k=16384;comm=A('.148661998');eps=er
    low_model=2*gm*g*(A(m)*(-A('.8')*(A('.95')*97-m)).exp()/(1-(-A('.76')).exp())).sqrt()
    low_err=ss*eps*(gm*A('12261.515')+nn*g)
    gap=1-A('.026')-256*eps
    high_true=2*gm*g*(A(m)*(-(gap*(k+1)-m)/32).exp()/(1-(-gap/32).exp())).sqrt()
    lower=low_model+low_err+high_true
    icomm=(lower**2+(comm/(4*(m+1)))**2).sqrt()
    comm_main=ss*(comm+nu*icomm)
    comm_def=ci*A('.08')*ss*A('.431')*ci
    comp=ss*(1+nu/4)*2*gm*comm_def*g
    lead=ss*(1+nu/388)*gm*gauge*r1+(dp+nu*ip)*gamma2
    lead+=ss*gm*ci*(a*g+nu*u)
    lead+=comm_main+comp
    rest=coord+first+uns+shear_rank+lead
    h=A('1.180704');gamma=h*c/388
    # Apply the same mixed receiving map to P+the complete error. Qerr is already bounded by R285.
    reverse=h*rest+gamma*(1+A('.468285598'))
    vals=dict(full_coord=coord,alpha_primitive=u,alpha_derivative=d,
        cross_primitive=ip,free_endpoint=first,unsheared_ranks=uns,sheared_ranks=shear_rank,
        primitive_commutator=icomm,commutator_after_density=comm_main,commutator_defect=comp,
        leading_shear_total=lead,whole_error=rest,normalized_low=reverse,
        recalibrated_schur_product=A('.495698957')*reverse)
    raw=(json.dumps({'source':sha(Path(__file__).read_bytes()),'free':sha(p),'bounds':{k:out(z) for k,z in vals.items()}},sort_keys=True,separators=(',',':'))+'\n').encode()
    (w/'changed-coordinate-reverse.json').write_bytes(raw)
    print(len(raw),sha(raw));print({k:float(z) for k,z in vals.items()})
if __name__=='__main__':main()
