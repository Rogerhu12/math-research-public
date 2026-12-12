'use strict';

const {config}=require('./r940_price_the_two_marks_the_initial_center_diameter_and_both_focal_signs_of_the_truncated_screw.js');
const {certifyCurrentMetric}=require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');
const {verifyCurvaturePolynomial}=require('./r940_cover_both_curvature_signs_of_a_screw_meridian_without_dividing_by_the_turning_principal_entry.js');
const {phaseCells,checkStationaryPairs}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');

function refine(rows) {
    const children=[];
    for(const [i,j,z,mask] of rows) {
        const times=z<0?[z]:[2*z,2*z+1];
        for(const t of times) for(const di of [0,1]) for(const dj of [0,1])
            children.push([2*i+di,2*j+dj,t,mask]);
    }
    return children;
}

function run(timeNeighborhood=false) {
    const cfg={...config,radiusNumerator:905,radiusDenominator:1000,focalNumerator:95,focalDenominator:100};
    const base=certifyCurrentMetric(cfg,1024,128);
    if(!base.defined) throw Error('frequency cover failed');
    const focal=[];
    for(let band=0;band<64;band+=8)
        focal.push(verifyCurvaturePolynomial(base,cfg,band,band+8,32,95,100));
    if(focal.some(v=>v.failed)) throw Error('focal price failed at the short-path radius');
    const endpoint=base.g.Q(cfg.h1,1000),h=timeNeighborhood?[base.g.Q(155499,100000)[0],endpoint[1]]:endpoint,pair=[],layers=[[320,64,8],[640,112,16],[1280,144,32]];
    let rows;
    for(const [F,n,bins] of layers) {
        const cells=phaseCells(base,cfg,...h,F,n);
        const {unresolved,...stat}=checkStationaryPairs(base,cfg,cells,bins,rows);
        pair.push({F,n,bins,...stat,remaining:unresolved.length});
        rows=refine(unresolved);
    }
    if(rows.length) throw Error('terminal latitude or longitudinal pairs remain');
    return {cfg,pitchInterval:h,focal,pair};
}

if(require.main===module) console.log(JSON.stringify(run(process.argv.includes('--time-neighborhood')),null,2));
module.exports={run};
