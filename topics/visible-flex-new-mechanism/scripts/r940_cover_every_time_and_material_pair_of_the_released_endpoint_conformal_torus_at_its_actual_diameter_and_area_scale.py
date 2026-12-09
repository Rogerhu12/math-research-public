"""Cover focal and separated double-normal incidence on the released-endpoint 80/256 family."""
from pathlib import Path
import subprocess
import numpy as np
from flint import arb,ctx
from conformal_weighted_area import actual,enclose,DEN
from certify_dynamic_full_step import NET,MAIN
from complete_static_harmonic_torus_reach import strings
from constant_area_parallel_repair import report

def edit(s,a,b):
    if s.count(a)!=1:raise ValueError('source anchor '+a[:80])
    return s.replace(a,b)

GEOM=r'''
V par;
I sign_r[2],rr_max;
I denominator(const V&x){
    return I(1)-2*dot3(par,x)+length_sq(par)*length_sq(x);
}
bool set_radii(const V&x,const array<V,5>&w){
    V z=cross3(w[0],w[1]);I q=length_sq(z);
    if(q.l<=0)return false;
    V unit=scalev(I(1)/root(q),z);
    I weight=denominator(x);
    I shift=2*dot3(unit,subv(scalev(length_sq(par),x),par));
    if(weight.l<=0)return false;
    for(int s:{-1,1}){
        I factor=1+s*r*shift;if(factor.l<=0)return false;
        // Dividing G+s*r*(w II+shift G) by its positive scalar prefactor
        // leaves G+s*r_s II. The upper endpoint suffices by convexity with G.
        sign_r[s>0]=I((r*weight/factor).h);
    }
    rr_max=I(max(sign_r[0].h,sign_r[1].h));
    return true;
}
'''

def source():
    base,path,pairs=strings()
    base=edit(base,'bool positive(array<V,5> W){',GEOM+'\nbool positive(array<V,5> W){')
    base=edit(base,'double worst=1e100;for(int s:{-1,1}){',
              'double worst=1e100;for(int s:{-1,1}){I r=sign_r[s>0];')
    net=edit(NET,'struct Net{array<V,5> z[2][6][6];};','struct Net{array<V,5> z[2][6][6];P pos[2];};')
    net=edit(net,'const P&q=e?h:l;','const P&q=e?h:l;a.pos[e]=q;')
    net=edit(net,'void bisect(const Net&p,Net&l,Net&h,int d){',r'''void bisect(const Net&p,Net&l,Net&h,int d){
        Slab raw{{p.pos[0],p.pos[1]}},ll,hh;divideS(raw,ll,hh,d);
        for(int e=0;e<2;e++){l.pos[e]=ll.ends[e];h.pos[e]=hh.ends[e];}
    ''')
    net=edit(net,'err[k]=r*','err[k]=rr_max*')
    net=edit(net,'for(int s:{-1,1}){','for(int s:{-1,1}){I r=sign_r[s>0];')
    net=edit(net,'if(positive(w)){fastpass++;return;}\n    if(affine_positive(p,w)){affpass++;return;}',r'''
    V pos=p.pos[0][0][0];
    for(const auto& patch:p.pos)for(const auto& row:patch)for(const auto& point:row)cover(pos,point);
    if(set_radii(pos,w)){
        if(positive(w)){fastpass++;return;}
        if(affine_positive(p,w)){affpass++;return;}
    }
    ''')
    pairs=edit(pairs,'}return q;\n}\nSpatialBounds together',r'''}
    I w=denominator(q.x);if(w.l<=0)throw runtime_error("pole on tile");
    V x=q.x;I bb=length_sq(par);
    q.x=scalev(I(1)/w,subv(x,scalev(length_sq(x),par)));
    auto push=[&](V v){
        I dx=2*dot3(x,v),dw=-2*dot3(par,v)+bb*dx;
        return scalev(I(1)/w,subv(subv(v,scalev(dx,par)),scalev(dw,q.x)));
    };
    q.u=push(q.u);q.v=push(q.v);return q;
}
SpatialBounds together''')
    main=edit(MAIN,'while(choose>>t>>scaleq){',r'''
    long long co[6];double wmin;
    while(choose>>t>>scaleq){
        for(auto &c:co)if(!(choose>>c))throw runtime_error("missing conformal coefficient");
        if(!(choose>>wmin)||wmin<=.5)throw runtime_error("missing positive length factor");
        for(int k=0;k<3;k++)par[k]=I(ldexp(double(co[k]),-45),ldexp(double(co[k+3]),-45));
    ''')
    main=edit(main,'path_limit=(PI*r).l;','path_limit=(PI*r*I(wmin)).l;')
    return base+path+pairs+net+main

def main():
    ctx.prec=180
    o=Path('world');o.mkdir(exist_ok=True)
    K,ts,b,proof=actual()
    if np.max(abs(K))>=2**52:raise ArithmeticError('raw dyadic control conversion')
    tables,low,high,bs,wm=enclose(K,ts,b,proof,o)
    # The true A* cancels in D0/s_t = D(Y0)*sqrt(A(Y_t)/A(Y0)).
    exact_D=arb(proof['raw_diameter']);dd=2**36
    dn=int(np.ceil(float(exact_D.upper())*dd))+1
    if not arb(dn)/dd>exact_D:raise ValueError('raw initial diameter upper')
    lines=[]
    for i in range(len(low)):
        lines.append(' '.join(map(str,[i,int(low[i]),*(int(x) for x in bs[i]),format(float(wm[i]),'.17g')])))
    Path('chosen-full-step-slabs.txt').write_text('\n'.join(lines)+'\n')
    W=o/'world-time-spline-sites.bin'
    (K.astype('<f8')/DEN).tofile(W)
    try:
        Path('dynamic-conformal.cpp').write_text(source())
        subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','dynamic-conformal.cpp','-o','dynamic-conformal'],check=True)
        subprocess.run(['./dynamic-conformal',str(dn),str(dd)],check=True)
    finally:
        W.unlink(missing_ok=True)
    rows=np.loadtxt(o/'continuous-new-full-step-slab-counts.txt',dtype=np.int64,ndmin=2)
    if not np.array_equal(rows[:,0],np.arange(len(ts)-1)):raise ValueError('incomplete coverage')
    np.savez_compressed(o/'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz',area=tables,
        lower=low,upper=high,time=ts,b_boxes=bs,wmin=wm,raw_cap=[dn,dd],counts=rows)
    info=dict(raw_diameter=[dn,dd],area_ratio_lower=int(low.min()),area_ratio_upper=int(high.max()),scale_den=2**32,
        separated_and_focal_counts=rows.sum(axis=0).tolist(),focal_remaining=int(rows[:,5].sum()),
        pair_remaining=int(rows[:,-1].sum()),focal_phases=rows[rows[:,5]>0,0].tolist(),pair_phases=rows[rows[:,-1]>0,0].tolist())
    report(o,'actual_continuous_focal_and_two_foot_cover_of_the_nonconstant_conformal_eighty_over_256_torus.json',info)
    print('all slabs of the genuinely released conformal torus',info,flush=True)

if __name__=='__main__':main()
