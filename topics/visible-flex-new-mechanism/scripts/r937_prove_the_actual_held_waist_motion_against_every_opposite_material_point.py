"""Verify the physical held witness against every point of the previous certified 2400-cell R937 shell."""
import argparse,hashlib,io,json,zipfile
from fractions import Fraction as Q
from pathlib import Path
from r894_certified_mass_energy_on_registered_tangent_boxes import hull
from r912_displaced_circular_meridian_and_folded_sheet import atq,DRIFT

START=Q(1,25);T=Q(4,5);END=Q(41,50)
ETA=Q(1,80);R=Q(105,1000);BEND=Q(14,10)/400;ALTER=Q(1,65536)
WITNESS=Q(11,8)+3*ETA/4


def receive(path):
    raw=path.read_bytes()
    if len(raw)!=96167 or hashlib.sha256(raw).hexdigest()!='d99003aa488826c520d74dd42d737bb38757f98157d6f5269ee977934877f763':
        raise ValueError('different verified accepted surface')
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        def take(base):
            found=[x for x in z.namelist() if x.rsplit('/',1)[-1]==base]
            if len(found)!=1:raise ValueError('missing unique spatial proof member')
            return z.read(found[0])
        cells=take('all-spatial-cells.json');head=json.loads(take('summary.json'))
    dig=hashlib.sha256(cells).hexdigest()
    if (dig!='1c41a413cd9ac677d1c1a5e2e6e71307e6b2c1f0ad9092ff2a8a762283da0cbd' or
        head['cells_sha256']!=dig or not head['full_mixed_both_signs_both_orders_all_times'] or
        head['source_contact_scale_1_over_32']!='46326928039' or head['cell_count']!=2400):
        raise ValueError('different angular and radial certificate')
    rows=json.loads(cells);groups={}
    for v in rows:
        a,b,p,q=map(Q,v['cell'])
        groups.setdefault((a,b),[]).append((p,q,Q(v['displacement_upper'])))
    if len(rows)!=head['cell_count']:raise ValueError('incomplete previously certified table')
    end=START;slabs=[]
    for (a,b),angles in sorted(groups.items()):
        if a!=end or not a<b or a<T<b:raise ValueError('radial gap')
        p0=Q(0);d=Q(0)
        for p,q,val in sorted(angles):
            if p!=p0 or not p<q or val<0:raise ValueError('incomplete positive displacement enclosure')
            p0=q;d=max(d,val)
        if p0!=1:raise ValueError('angular gap')
        slabs.append((a,b,d));end=b
    if end!=END:raise ValueError('missing physical return')
    return head,slabs


def drift(t):
    x=(t/T-Q(1,20))/(1-Q(1,20))
    if x<=0:return Q(0)
    for a,b,pos,_,_ in DRIFT:
        a,b=Q(a),Q(b)
        if a<=x<=b:return atq(pos,(x-a)/(b-a))
    raise ValueError('outside the original increasing clock')


def root(x):return hull(x,x).sqrt()


def prove(head,slabs,splits):
    # Each complete base section is contained in the stated horizontal disk. For moving-moving
    # pairs both centers rotate together. For a stationary target the horizontal center is zero.
    # Buffer is a Euclidean displacement (parallel normal + bend + actual local correction).
    records=[('straight waist',Q(55,100),Q(55,100),Q(72,100)+ETA,Q(30,100),R),
             ('folded wing',Q(0),Q(0),Q(4,5),Q(47,40),BEND),
             ('stationary marked cap',Q(0),Q(0),Q(305,1000),Q(1186,1000),Q(0))]
    held=[('straight waist',2*Q(55,100)+ETA/2),('folded wing',Q(47,40)-BEND),
          ('stationary marked cap',Q(117,100))]
    for a,b,d in slabs:
        for k in range(splits):
            l=a+(b-a)*Q(k,splits);h=a+(b-a)*Q(k+1,splits)
            lab='/'.join(map(str,(l,h)));extra=R+BEND+ALTER+d
            if h<=T:
                fl,fh=drift(l),drift(h)
                cmin=Q(55,100)*(1-fh);cmax=Q(55,100)*(1-fl)
                radius=Q(72,100)+fh/10+ETA*(1-fh)
                records.append((lab,cmin,cmax,radius,Q(26,100)+h,extra))
                # The exact support at horizontal normal -e_x uses h(pi)=1/4.
                left=cmin-Q(72,100)-fh/10-ETA*(1-fh)/4
                dz=Q(26,100)+l
            else:
                records.append((lab,0,0,Q(82,100),Q(107,100),extra))
                left=-Q(82,100);dz=Q(106,100)
            dx=max(Q(0),WITNESS+left)
            held.append((lab,root(dx*dx+dz*dz).lo-extra))
    # The point is identical for every allowed bridge coefficient and rotation comparison.
    winner=min(held,key=lambda x:x[1])
    bound=Q(0);who=None
    for i,(name,lo,hi,a,z,pad) in enumerate(records):
        for name2,lo2,hi2,b,y,pad2 in records[i:]:
            dx=max(hi-lo2,hi2-lo)+a+b
            sq=dx*dx+(z+y)**2
            sup=root(sq).hi+pad+pad2
            if sup>bound:bound=sup;who=[name,name2]
    D=min(bound,Q(head['whole_motion_diameter_upper']))
    excess=winner[1]-Q(3,10)*D
    return dict(parent_run='46329390379',shape_run='46321831598',accepted_contact_run='46326928039',
                source_material_label=dict(component='unchanged waist',z='0',phi='0',theta='0'),
                source_world_coordinates=[str(WITNESS),str(3*ETA/4),'0'],
                whole_diameter_from_this_table=str(bound),diameter_worst_pair=who,
                whole_motion_diameter_upper=str(D),held_lower=str(winner[1]),held_worst_band=winner[0],
                ratio_lower=str(winner[1]/D),held_minus_point30_diameter_lower=str(excess),
                entire_held_displacement_proved=excess>0,entire_grip_diameter_proved=Q(61,100)>D/5,
                complete_mixed_ball_proof_from_parent=head['full_mixed_both_signs_both_orders_all_times'],
                entire_moving_to_moving_proved=False,whole_fixed_gram_proved=False,
                examined_diameter_slabs=len(records),source_normal_displacement_debit='0',
                held_all_slabs=[[n,str(v)] for n,v in held])


def main():
    ap=argparse.ArgumentParser();ap.add_argument('previous',type=Path);ap.add_argument('out',type=Path)
    ap.add_argument('--splits',type=int,default=4);a=ap.parse_args()
    if a.splits<1:raise ValueError('positive refinement required')
    a.out.mkdir(parents=True,exist_ok=True);head,slabs=receive(a.previous);r=prove(head,slabs,a.splits)
    rows=r.pop('held_all_slabs');tab=a.out/'held-lower-by-complete-material-band.json'
    tab.write_text(json.dumps(rows,separators=(',',':'))+'\n');r['table_sha256']=hashlib.sha256(tab.read_bytes()).hexdigest()
    msg=json.dumps(r,separators=(',',':'));(a.out/'summary.json').write_text(msg+'\n');print(msg)


if __name__=='__main__':main()
