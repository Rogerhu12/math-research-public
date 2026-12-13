'use strict';

const {certifyCurrentMetric,input}=require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');

function verifyPairedRulingLengths(steps=4096) {
    const base=certifyCurrentMetric(input,1024,128);
    if(!base.defined) throw Error('physical frequency');
    const {I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root,trig}=base.g;
    const {evaluate,extrema,profile}=base.analytic;
    const h=[Q(-245,1000),Q(1557,1000)],ph=h.map(extrema);
    const br=[[167162175,167162177],[461156354,461156356]];
    const roots=br.map(([a,b],i)=>{
        const lo=Q(a,100000000),hi=Q(b,100000000);
        const left=evaluate(lo).jp,right=evaluate(hi).jp;
        if(i===0?!(left[0]>0&&right[1]<0):!(left[1]<0&&right[0]>0)) throw Error('no true radius extremum');
        return [lo[0],hi[1]];
    });
    const j=roots.map(w=>evaluate(w).j);
    const a=h.map(v=>j.map(J=>root(sub(sq(J),sq(v)))));
    const om=ph.map(v=>v.omega), y=sq(om[0]);
    const d=evaluate(Q(12,100)),J2=sq(d.j),u=div(sq(d.jp),d.K);
    const K=neg(div(sub(d.jpp,div(mul(d.jp,d.Kp),scale(d.K,2))),mul(d.j,d.K)));
    const numerator=add(sub(mul(J2,K),u),y);
    const denominator=sub(mul(y,sub(J2,sq(h[0]))),mul(J2,u));
    const focalResidual=sub(mul(denominator,sq(add(one,K))),sq(numerator));
    if(denominator[0]<=0||focalResidual[1]>=0||K[0]<=-1)throw Error('initial upper radius');
    // Initial normalized reach now forces D0 < 10. Each retained normal
    // chord is at most D0. The sum of the two signed ruling lengths then
    // first bounds the endpoint u's without assuming a regular parallel box.
    const eps=Q(1,1000000),eps2=scale(eps,2);
    const determinant=sub(mul(a[1][0],a[0][1]),mul(a[1][1],a[0][0]));
    if(determinant[0]<=0)throw Error('independent time rows');
    let u0=scale(om[0],10),u1=root(div(add(mul(add(one,eps),sq(u0)),mul(eps2,sq(j[0]))),sub(one,eps)));
    let both=[u0,u1],single=[u0,u1];
    for(let pass=0;pass<5;pass++){
        const C=j.map(J=>mul(eps,add(sq(J),scale(add(sq(both[0]),sq(both[1])),.5))));
        both=[div(add(mul(a[1][1],C[0]),mul(a[1][0],C[1])),determinant),
              div(add(mul(a[0][1],C[0]),mul(a[0][0],C[1])),determinant)];
        const D=mul(eps,add(sq(j[1]),scale(add(sq(single[0]),sq(single[1])),.5)));
        const sum=add(add(mul(a[0][1],single[0]),mul(a[1][1],single[1])),scale(sq(a[1][1]),2));
        const b=root(div(mul(D,sum),sub(sq(h[1]),sq(h[0]))));
        single=[b,root(add(sq(b),scale(D,2)))];
    }
    const twoHeight=both.map((v,i)=>div(v,om[i])[1]);
    const latitudeHeight=single.map((v,i)=>div(v,om[i])[1]);
    // Even free longitudinal clocks and unequal widths between times
    // cancel in the ratio of the two lengths when the paired widths agree.
    const eta=div(eps2,add(one,sq(eps))),contrast=div(a[1][1],j[1]);
    const c=div(add(contrast,eta),add(one,mul(contrast,eta)));
    const rad=root(sub(sq(a[0][1]),sq(mul(c,j[1]))));
    const small=div(mul(c,sq(j[1])),mul(om[0],add(a[0][1],rad)));
    const large=div(add(a[0][1],rad),mul(c,om[0]));
    const radDiff=div(sub(a[0][0],a[0][1]),om[0]);
    const w=roots[1],end=add(w,scale(pi,2)),step=div(scale(pi,2),I(steps));
    let integr=zero;
    for(let i=0;i<steps;i++){
        const loc=add(w,mul(step,I(i,i+1))), v=evaluate(loc);
        const gap=sub(sq(v.j),sq(h[0]));
        const s=trig(scale(sub(loc,ph[0].peak),.5),false);
        const rr=mul(div(sq(v.j),gap),mul(v.K,sub(one,div(profile(v,sq(h[0])),y))));
        if(rr[1]<0)throw Error('meridian derivative square');
        let dz=root([Math.max(0,rr[0]),rr[1]]);
        if(s[1]<0)dz=neg(dz);else if(s[0]<=0)dz=[-dz[1],dz[1]];
        integr=sub(integr,div(mul(mul(step,h[0]),dz),sq(v.j)));
    }
    const dtheta=mul(om[0],add(add(sub(evaluate(end).L,evaluate(w).L),integr),[Q(-92,1000)[0],Q(92,1000)[1]]));
    const twoRadial=root(scale(add(one,trig(dtheta,true)),2));
    const largeDiameter=mul(large,twoRadial);
    // Reach at the front bounds the retained normal chord from below.
    // The two back feet and the original curvature upper bound it from above.
    const depthMin=I(div(radDiff,I(5))[0]),depthMax=I(div(I(10),twoRadial)[1]);
    const oldContrast=depth=>{
        const u=mul(om[0],depth);
        return div(scale(mul(u,a[0][1]),2),add(sq(j[1]),sq(u)));
    };
    const lower=I(Math.min(oldContrast(depthMin)[0],oldContrast(depthMax)[0]));
    const clockFactor=root(div(mul(add(one,lower),sub(one,contrast)),
                               mul(sub(one,lower),add(one,contrast))));
    const necessaryE=div(sub(clockFactor,one),add(clockFactor,one));
    const widthChange=mul(clockFactor,div(sub(one,eps),add(one,eps)));
    if(!(necessaryE[0]>.047482&&widthChange[0]>1.09969))throw Error('paired speed bound');
    if(!(twoHeight[0]<.000005337&&twoHeight[1]<.000007897
       &&latitudeHeight[0]<.000935&&latitudeHeight[1]<.002017
       &&5*small[1]<radDiff[0]&&largeDiameter[0]>10)) throw Error('insufficient separation');
    return {roots,j,omega:om,focalResidual,determinant,twoHeight,latitudeHeight,
            pairedClockSmall:small,pairedClockLarge:large,oldRadialDifference:radDiff,
            dtheta,twoRadial,largeDiameter,depthMin,depthMax,oldContrastLower:lower,clockFactor,necessaryE,widthChange};
}
if(require.main===module)console.log(JSON.stringify(verifyPairedRulingLengths(),null,2));
module.exports={verifyPairedRulingLengths};
