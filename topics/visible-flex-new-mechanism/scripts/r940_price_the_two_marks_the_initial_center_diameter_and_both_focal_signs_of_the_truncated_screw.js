'use strict';
const {certifyCurrentMetric} = require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');
const {certifyNewEndpointMarks} = require('./r940_replace_the_screw_meridian_and_certify_the_initial_inward_center_hull_and_macroscopic_marks.js');
const {verifyCurvaturePolynomial} = require('./r940_cover_both_curvature_signs_of_a_screw_meridian_without_dividing_by_the_turning_principal_entry.js');

const config = {"J":2684,"B":1441,"width":90,"h0":0,"h1":1555,"C":-79,"C3":7,"D":43,"D2":4,"tilt":0,"L1":780,"L7":699,"LC":241,"LS":225};

function initialDiameter(base, count) {
    const {I,Q,one,pi,add,sub,mul,div,scale,sq,root,trig} = base.g;
    const width=Q(config.width,1000), radius=Q(905,1000), step=scale(pi,4/count);
    const radiusBoxes=[];
    const angleCells=16384, cosines=[];
    for(let k=0;k<=angleCells;k++) cosines.push(trig(mul(pi,Q(k,angleCells)),true)[0]);
    for(let k=0;k<count;k++){
        const w=[scale(step,k)[0],scale(step,k+1)[1]];
        const d=base.analytic.evaluate(w), speed=root(d.K);
        const r=sub(d.j,div(mul(radius,d.z),speed));
        const z=add(d.Z,div(mul(radius,d.jp),speed));
        if(r[0]<=0) throw Error('inward center radius changed sign');
        radiusBoxes.push({r,z,j:d.j,Z:d.Z,L:d.L});
    }
    let centerSquared=0, footSquared=0;
    for(let k=0;k<count;k++) for(let j=0;j<=k;j++){
        const a=radiusBoxes[k], b=radiusBoxes[j], angle=sub(a.L,b.L);
        const theta=add(I(Math.max(-angle[0],angle[1])),scale(width,2))[1];
        const index=theta>=pi[0]?angleCells:Math.min(angleCells,Math.ceil(div(scale(I(theta),angleCells),pi)[1]));
        const chord=(r,z,s,y)=>add(add(sq(sub(z,y)),sq(sub(r,s))),scale(mul(mul(r,s),sub(one,I(cosines[index]))),2))[1];
        centerSquared=Math.max(centerSquared,chord(a.r,a.z,b.r,b.z));
        footSquared=Math.max(footSquared,chord(a.j,a.Z,b.j,b.Z));
    }
    return {centerDiameter:root([0,centerSquared])[1],footDiameter:root([0,footSquared])[1]};
}

function certifyShortScrew() {
    const base=certifyCurrentMetric(config,2048,128);
    if(!base.defined) throw Error('frequency is not defined on the entire pitch interval');
    const H=base.g.Q(config.h1,1000),{peak,omega}=base.analytic.extrema(H);
    const initial=initialDiameter(base,2048);
    const endpoints=certifyNewEndpointMarks({...base,H,omega,terminalPeak:peak},131136);
    const focal=[];
    for(let k=0;k<64;k+=8) focal.push(verifyCurvaturePolynomial(base,config,k,k+8,19,905,1000));
    if(initial.centerDiameter>=7.24||endpoints.marked.some(z=>z.certifiedFloor<=2.715)||focal.some(s=>s.failed!==0)) throw Error('strict short-screw test failed');
    return {initial,marks:endpoints.marked,focal};
}
if(require.main===module) console.log(JSON.stringify(certifyShortScrew(),null,2));
module.exports={certifyShortScrew,initialDiameter,config};
