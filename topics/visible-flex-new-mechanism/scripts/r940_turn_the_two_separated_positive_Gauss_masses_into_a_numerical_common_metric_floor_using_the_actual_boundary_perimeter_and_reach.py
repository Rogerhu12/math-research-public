"""Quantify the two complete Gauss masses using only new boundary-length bounds."""
import json
from pathlib import Path
from flint import arb,ctx
import initial_normal_support_cover as base
from integrate_actual_gauss_mass_and_remaining_initial_contacts import compile_run
from raw_first_slab_support_curvature import FOOT,Parent,fr,exact_parameter,report

RUN=48560325013
ZIP='b5ee50d8f5abdabef3702368401776e4c607871b72596e75713553fa01fcc1ff'
RESULT='total_positive_Gauss_mass_of_the_two_actual_complete_phases_from_boundary_flux_and_certified_sign_errors.json'

CPP=r"""
struct Pair {I u,v;};
Pair speeds(const Bank& z,int level){
    V x=bound(z.src[0]);I w=1-2*dot3(b,x)+bb*length_sq(x);
    if(w.l>0)return {root(length_sq(bound(z.src[1])))/w,root(length_sq(bound(z.src[2])))/w};
    if(level>16)throw 37;
    int axis=level&1;Bank a,c;for(int i=0;i<3;i++)divideP(z.src[i],a.src[i],c.src[i],axis);
    auto l=speeds(a,level+1),r=speeds(c,level+1);
    return {I(0.,max(l.u.h,r.u.h)),I(0.,max(l.v.h,r.v.h))};
}
int run(){
    setup();ifstream in("perimeter-field.txt");int edges;in>>edges;
    for(auto& u:b){double lo,hi;in>>lo>>hi;u=I(lo,hi);}if(!in||edges!=916)throw 38;
    bb=length_sq(b);auto patches=loadphase(0);vector<double> lengths;
    for(const auto& patch:patches){Bank z;z.src[0]=patch;
        z.src[1]=derivative(patch,0);z.src[2]=derivative(patch,1);
        auto out=speeds(z,0);
        // Four possible lower-left pixel vertices in this knot rectangle carry one
        // positive-oriented half-edge in each coordinate direction.
        for(int i=0;i<4;i++){lengths.push_back((I(.5)*out.u).h);lengths.push_back((I(.5)*out.v).h);}
    }
    sort(lengths.rbegin(),lengths.rend());I sum(0);
    for(int i=0;i<edges;i++)sum=sum+I(lengths[i]);
    ofstream o("world/largest-initial-registered-mask-perimeter.txt");o<<hexfloat<<sum.h<<"\n";return 0;
}
}
int main(){return odd_initial::run();}
"""

def main():
    ctx.prec=205;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);A=Parent(p,expected=RUN)
    if A.B.bound['sha256']!=ZIP or A.h>=0 or A.rec['source_world']!='eb7f7b728a8820b0d16ac7a28a8aa47087b05d47356af06d8b4ea6f0e2d7e600':raise ArithmeticError('wrong raw Gauss map')
    data=json.loads((p/RESULT).read_text());v0,v1=data['sections']
    if not data['separated'] or v0['boundary_edges']!=916:raise ArithmeticError('wrong signed-area trial domain')
    flux=arb(float.fromhex(v0['intervals'][0])).lower();P=arb(float.fromhex(v1['intervals'][5])).upper()
    old=json.loads((p/FOOT).read_text());scale0=arb(A.B.proof['physical_s0'][0]).union(arb(A.B.proof['physical_s0'][1]))
    lower=(scale0.lower()*arb(old['true_initial_raw_diameter_lower']).lower()).lower()
    upper=(scale0.upper()*arb(old['upper']).upper()).upper()
    r=min(arb(24)/100,(lower/10).lower());R=arb(24)/100;L=arb(13)/100
    if r<=0 or upper>3:raise ArithmeticError(('unusable physical diameter',str(lower),str(upper)))
    fields=[x for u in exact_parameter(A.B.g['maps'],0.) for x in base.endpoints(fr(u))]
    Path('perimeter-field.txt').write_text('916 '+' '.join(format(v,'.17g') for v in fields)+'\n')
    src=base.CPP[:base.CPP.index('bool pay(const Bank& z){')]+CPP
    compile_run('upper-perimeter-on-existing-gauss-mask',src,A.B.K[0],o)
    raw=(scale0.upper()*arb(float.fromhex((o/'largest-initial-registered-mask-perimeter.txt').read_text().strip()))).upper()
    perimeter=(raw*(1+L/R)).upper()
    pi=arb.pi();kap=1/(r*r);A0=(2*pi*(upper+R)**3/(3*R)*(1+L/R)**2).upper()
    B=arb(1000002)/1000000;Astar=(A0*B*B).upper()
    best=arb(0);chosen=None
    for power in range(5,26):
        for m in range(8,16):
            s=arb(m)/2**(power+3);c=s/r
            if not 2*B*s<pi*r:continue
            a=1-c*c/30;b=1+c*c*c.cosh()/30
            strip=pi*(2*perimeter*s+4*916*s*s)*(2*c).sinh()/(2*c)
            delta=flux-(b-a)*kap*A0-b*kap*strip-b*P
            error=12*Astar*(B*c).sinh()/(B*c)/(s*s)*arb(400002)/100000+kap*Astar*b*arb(200001)/100000
            floor=min((delta/error).lower(),(arb(1)/1000000).lower())
            if floor>best:best=floor;chosen=[str(s),str(delta.lower()),str(strip.upper()),str(error.upper())]
    rec=dict(source_positive_initial_flux_lower=str(flux),source_positive_terminal_upper=str(P),source_initial_size=[str(lower),str(upper)],
             source_reach=str(R),allowed_support_hessian=str(L),candidate_reach_lower=str(r),initial_area_upper=str(A0),
             original_boundary_length_upper=str(raw),changed_boundary_length_upper=str(perimeter),radius_and_comparison=chosen,
             relative_tensor_floor=str(best))
    report(o,'a_quantified_registration_independent_common_metric_floor_for_bounded_regular_gauss_supports_of_the_actual_two_tori.json',rec)
    print('actual quantitative Gauss obstruction with free registrations',rec,flush=True)


if __name__=='__main__':main()
