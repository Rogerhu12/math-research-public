"""Directed checks joining the raw oblique-cap path to the original uncut receivers."""
from flint import arb,ctx
from r940_enclose_the_complete_rounded_parabolic_cap_while_two_oblique_supports_move_to_its_poles import b,r,q,pi,clip
import r940_certify_the_parabolic_initial_cap_area_at_fixed_diameter_and_marked_distance as core

ctx.prec=128

def main():
    stack=[(arb(0),arb(1075)/1000,0)];bounds=[];visits=0
    while stack:
        lo,hi,k=stack.pop();visits+=1
        core.C=lo.union(hi)
        ok=False
        if k>=5:
            price=core.lower_area(q,512 if k<9 else 4096)
            ok=price<arb(12155)/1000
        if ok:bounds.append(price.upper());continue
        if k>=26:raise ArithmeticError((lo,hi,price))
        mid=(lo+hi)/2
        stack.extend([(lo,mid,k+1),(mid,hi,k+1)])
    print('UNCLIPPED_TO_ORIGINAL',visits,len(bounds),str(max(bounds)),flush=True)

    u=(arb(12)/10).cos();w=(arb(12)/10).sin()
    h=b*(arb(38)/100).cos()
    p=arb(6)/10
    normals=[];margins=[];norms=[]
    for i in range(12):
        off=(arb(i)/100).union(arb(i+1)/100)
        for j in range(10):
            v=(arb(985+j)/1000).union(arb(986+j)/1000)
            c=(arb(105)/100).union(arb(115)/100)
            co=v.cos();sn=v.sin();xx=-co*off.cos();yy=co*off.sin()
            den=-u*(xx-p)+w*sn
            scale=(h+r+u*p)/den
            x=p+scale*(xx-p)+r*u
            y=scale*yy
            z=scale*sn-r*w
            slack=x-q+c*z*z
            rad2=x*x+y*y+z*z
            # The linear term in the azimuthal squared stretch is nonpositive.
            e2=scale**2*(1+(u*off.sin()/den)**2*(1+p*p-2*p*xx))
            assert rad2 < b*b and slack>0 and e2<arb(952)/1000
            normals.append(e2.upper());margins.append(slack.lower());norms.append(rad2.upper())
    area=4*arb(12)/100*((arb(995)/1000).sin()-(arb(985)/1000).sin())
    assert area*(1-max(normals))>arb(12)/100000
    print('TRUE_INITIAL_TENSOR_PATCHES',str(max(normals)),str(min(margins)),str(max(norms)),
          str((area*(1-max(normals))).lower()),flush=True)


if __name__=='__main__':main()
