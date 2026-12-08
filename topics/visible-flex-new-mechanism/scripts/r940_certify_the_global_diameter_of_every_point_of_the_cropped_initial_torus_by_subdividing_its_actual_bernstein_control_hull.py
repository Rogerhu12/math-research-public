"""Dyadically shrink exact Bernstein hulls of the *same* frozen initial torus."""
import json,math,pathlib,subprocess
import numpy as np
import r940_make_one_exact_periodic_biquintic_torus_movie_and_price_its_entire_initial_diameter_two_terminal_witnesses_and_focal_obstructions as body


def split(p,axis):
    # Controls at scale 2^32. A half casteljau elevation takes at most
    # five averages, each rounding down by at most 1/2 of the integer unit.
    t=np.moveaxis(p,axis,0)
    l=[];r=[]
    for i in range(len(t)):
        l.append(t[0]);r.append(t[-1])
        t=(t[:-1]+t[1:])//2
    return np.concatenate([np.moveaxis(np.stack(k),0,axis) for k in (l,r[::-1])],axis=0)


def integer_diameter(p):
    a=np.ascontiguousarray(p,dtype='<i8')
    assert abs(a).max()<=20_000_000
    a.tofile('cropped-initial-actual-controls.bin')
    v,i,j,visited,tested,nodes=map(int,subprocess.check_output(
        ['./exact_diameter','cropped-initial-actual-controls.bin',str(len(a))],text=True).split())
    z=a[i]-a[j];assert int(z@z)==v
    return v,dict(rows=len(a),witness=[i,j],squared_distance=v,tree_nodes=nodes,
                  candidate_box_pairs=visited,exact_leaf_pairs=tested)


def main():
    obj=np.load(next(pathlib.Path('.').rglob('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz')))
    j0=obj['J'][0]
    a=body.control(j0).reshape(-1,6,6,3)
    # These integer lower controls are within one 2^-32 unit in each coordinate.
    a=a//(body.D//(2**32)); hi=[];lo=[];audit=[]
    for level in range(3):
        err32=1+6*level
        count=a.shape[0]
        q=a.reshape(-1,3)//4096
        q=np.unique(q,axis=0)
        v,tree=integer_diameter(q)
        d=body.U;scale=2**20
        root=math.isqrt(v*d*d);basehi=body.updiv(root+1,scale)
        # Any point is a convex combination of controls. The diameter of the
        # convex hull is the diameter of its vertices. We round each control
        # downward coordinatewise, so the error of the difference has norm
        # at most sqrt(3)*(2^-20+err32*2^-32); a rational upper bound is 7/4.
        err=body.updiv(7*d*(4096+err32),4*2**32)
        hi.append(basehi+err)
        if level==0:
            e=body.endpoint_facts(body.control(j0),j0)
            lo.append(e['grid_diameter_lower'])
        else:
            vertices=np.unique((a[:,0,0]//4096),axis=0)
            u,nodeproof=integer_diameter(vertices)
            lo.append(math.isqrt(u*d*d)//scale-err)
            tree['corner_diameter_tree']=nodeproof
        audit.append(dict(level=level,subpatches=count,whole_upper=min(hi),
            whole_lower=max(lo),rounding_allowance=err,all_controls=tree))
        print('HULL',audit[-1],flush=True)
        if min(hi)<9_480_000*10:break
        if level<2:
            a=split(split(a,1),2)
    with open(next(pathlib.Path('.').rglob('exact-cropped-biquintic-torus-geometry-and-metric-witnesses.json'))) as f:prev=json.load(f)
    ilo=max(lo);ihi=min(hi)
    ml=prev['marked_displacement_lower'];end=prev['endpoints'][1]['grid_diameter_lower']
    result=dict(integer_unit=body.U,initial_whole_diameter=[ilo,ihi],
        marked_displacement_lower=ml,image_displacement_lower=(end-ihi)//2,
        marked_surplus_lower=ml-body.updiv(3*ihi,10),
        required_radius_upper=body.updiv(ihi,10),audit=audit)
    with open('exact-complete-initial-diameter-and-both-displacements-on-the-cropped-biquintic-torus.json','w') as f:json.dump(result,f)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':main()
