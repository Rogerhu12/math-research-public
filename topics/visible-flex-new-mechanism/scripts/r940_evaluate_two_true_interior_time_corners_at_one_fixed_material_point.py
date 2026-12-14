"""At fixed material establish the metric floor retained under variable clock sampling of true corners."""
from r940_an_unchanged_material_angle_gives_a_two_pose_lower_bound_for_the_eight_center_physical_fields import *


def point(P,angle,fraction):
    B=[A(c.comb(5,i))*fraction**i*(one-fraction)**(5-i) for i in range(6)]
    return [sum(w*f(angle) for w,f in zip(B,row)) for row in P]


def difference(x,y):
    return [a-b for a,b in zip(x,y)]


def sine_square(u,v):
    cross=[u[(i+1)%3]*v[(i+2)%3]-u[(i+2)%3]*v[(i+1)%3] for i in range(3)]
    norm=lambda z:sum(a*a for a in z)
    if not (norm(u)>0 and norm(v)>0):return zero
    return norm(cross)/(norm(u)*norm(v))


def main():
    d.initialize(sys.argv[4])
    j=166;k=66;angle=-A(9)/13;radial=one/2
    _,aff,cub,_=curves(panel(j),k,j)
    links=[[aff[i],aff[i+1]] for i in range(43)]+list(cub)
    assert len(links)==71
    out={}
    for i in range(1,71):
        left=links[i-1];right=links[i]
        q=point(right[0],angle,radial)
        incoming=difference(point(left[-1],angle,radial),point(left[-2],angle,radial))
        outgoing=difference(point(right[1],angle,radial),q)
        turn=sine_square(incoming,outgoing)
        if turn>A('.000000001'):
            out[i]=(turn,metric(right[0],k,radial,angle))
    assert len(out)>=2
    results=[]
    for i,(a,x) in out.items():
        for j,(b,y) in out.items():
            if i>=j or abs(i-j)<4:continue
            lo,hi=ratio_e(x,y)
            row=(float(lo),i,j,str(lo),str(hi),str(a),str(b))
            results.append(row)
    results.sort(reverse=True)
    result=dict(eligible=list(out),top=results[:10],middle_only=next((r for r in results if r[1]>=5 and r[2]<=66),None))
    print('TRUE_INTERIOR_CORNER_PRICES',json.dumps(result),flush=True)
    Path('clock-corners.json').write_text(json.dumps(result))
if __name__=='__main__':main()
