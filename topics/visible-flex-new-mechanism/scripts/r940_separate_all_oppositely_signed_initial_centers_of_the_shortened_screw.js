'use strict';
const {certifyCurrentMetric}=require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');
const {config}=require('./r940_price_the_two_marks_the_initial_center_diameter_and_both_focal_signs_of_the_truncated_screw.js');

function certifyInitialPairs(base, initialGrid=32, depthLimit=24) {
    const {I,Q,one,zero,pi,add,sub,mul,div,sq,scale,root,trig}=base.g;
    const period=scale(pi,4), radius=Q(905,1000), limit=scale(sq(radius),4);
    const cache=new Map(), maxabs=x=>Math.max(Math.abs(x[0]),Math.abs(x[1]));
    function cached(t,u) {
        const key=t+' '+u;
        if(cache.has(key))return cache.get(key);
        const z=base.analytic.evaluate([mul(I(t),period)[0],mul(I(u),period)[1]]);
        const length=root(z.K), dr=div(mul(radius,z.z),length), dh=div(mul(radius,z.jp),length);
        const c={...z,plusR:add(z.j,dr),minusR:sub(z.j,dr),plusZ:sub(z.Z,dh),minusZ:add(z.Z,dh)};
        cache.set(key,c);
        return c;
    }
    let jmax=0,kmax=0;
    for(let i=0;i<512;i++){
        const x=cached(i/512,(i+1)/512);
        jmax=Math.max(jmax,x.j[1]);
        kmax=Math.max(kmax,x.K[1]);
    }
    const options=[],unresolved=[];
    let visits=0,near=0,far=0,highWater=0;
    for(let i=0;i<initialGrid;i++)for(let j=0;j<=i;j++)
        options.push([i/initialGrid,(i+1)/initialGrid,j/initialGrid,(j+1)/initialGrid,0]);
    function cosUpper(l,r) {
        // All material angles lie in (-2 pi,2 pi). Any maximizer in this
        // interval that is not an endpoint must be zero.
        if(l<=-scale(pi,2)[0]||r>=scale(pi,2)[0]||(l<=0&&r>=0))return 1;
        return Math.max(trig(I(l),true)[1],trig(I(r),true)[1]);
    }
    while(options.length){
        const [a,b,c,d,k]=options.pop(); visits++;highWater=Math.max(highWater,k);
        const x=cached(a,b),y=cached(c,d);
        const shifted=sub(y.L,x.L), delta=add(shifted,[Q(-18,100)[0],Q(18,100)[1]]);
        // Fix a single lift of the second meridian containing the two
        // midpoint parameters at circular distance at most half a period.
        const shift=Math.round((a+b-c-d)/2);
        const dw=mul(period,sub([c+shift,d+shift],[a,b]));
        const remaining=sub(sq(radius),mul(I(kmax),sq(dw)));
        const cut=remaining[0]>0?div(root(I(remaining[0])),I(jmax))[0]:0;
        if(cut>0&&maxabs(delta)<cut){near++;continue;}
        let bestCos=-1;
        if(delta[0]<=-cut)bestCos=Math.max(bestCos,cosUpper(delta[0],Math.min(delta[1],-cut)));
        if(delta[1]>=cut)bestCos=Math.max(bestCos,cosUpper(Math.max(delta[0],cut),delta[1]));
        function clears(ra,za,rb,zb) {
            if(ra[0]<=0||rb[0]<=0)return false;
            const value=add(add(sq(sub(ra,rb)),sq(sub(za,zb))),scale(mul(mul(ra,rb),sub(one,I(bestCos))),2));
            return value[0]>limit[1];
        }
        if(clears(x.plusR,x.plusZ,y.minusR,y.minusZ)&&clears(x.minusR,x.minusZ,y.plusR,y.plusZ)){far++;continue;}
        if(k>=depthLimit){unresolved.push([a,b,c,d]);continue;}
        if(b-a>=d-c){const m=(a+b)/2;options.push([a,m,c,d,k+1],[m,b,c,d,k+1]);}
        else{const m=(c+d)/2;options.push([a,b,c,m,k+1],[a,b,m,d,k+1]);}
    }
    return {visits,near,far,highWater,jmax,kmax,unresolved};
}
if(require.main===module){
    const base=certifyCurrentMetric(config,1024,128);
    if(!base.defined)throw Error('uncertified common metric');
    const result=certifyInitialPairs(base);
    console.log(JSON.stringify(result));
    if(result.unresolved.length)process.exitCode=1;
}
module.exports={certifyInitialPairs};
