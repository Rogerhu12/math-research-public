'use strict';
// The two endpoints use different reflection planes in the co-rotating frame.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const {createHash} = require('node:crypto');
const source = fs.readFileSync(path.join(__dirname,
    '3f95_strong_waist_positive_variable_collar.cjs'), 'utf8');
const expected = '0e7199bfe2bb18a1131042f5558a0a2263f894d96c18d8beff5974fae242fbac';
if (createHash('sha256').update(source).digest('hex') !== expected)
    throw Error('changed R449 endpoint integrator');
const boundary = source.indexOf('function endpoint(');
const exportsNeeded = 'prepareSoft,endpoint,rat,pt,one,zero,div,mul,add,sub,sqrt,dim,cz,local,arrAdd,act,mat';
const ops = vm.runInNewContext(source.slice(0,source.indexOf('function certificate(')) +
    ';({' + exportsNeeded + '})', {require,__dirname});
const {prepareSoft,endpoint,rat,pt,one,zero,div,mul,add,sub,sqrt,dim,cz,local,arrAdd,act,mat} = ops;
function lastChord(pre,f,b) {
    const cosine=rat(1,2), sine=div(sqrt(pt(3)),pt(2)), delta=rat(1,100);
    const er=[cosine,sine,zero];
    function forcing(cell) {
        const w=cell.ww[0].map((q,i)=>q.plus(cell.ww[1][i].scale(f)).plus(cell.ww[2][i].scale(b)));
        return {w0:w,w1:dim(3,()=>cz(zero)),p:cell.p};
    }
    let displacement=dim(3,()=>zero), rotation=dim(9,()=>zero);
    for(const cell of pre.cells) {
        const [step,straight,extra]=local(forcing(cell.lo),forcing(cell.box),one,zero,pre.h);
        displacement=arrAdd(displacement,arrAdd(act(rotation,straight),arrAdd(extra,act(rotation,extra))));
        rotation=arrAdd(rotation,arrAdd(step,mat(rotation,step)));
    }
    // T(0)=(0,1,0).  The L mirror ruling has beta(L)=0 and er(L)
    // equals (I+rotation) er.  Its y component relative to gamma(0) is
    // (R-delta)sin(L) + displacement_y - delta*(rotation*er)_y.
    const y=add(mul(rat(101,100),sine),sub(displacement[1],mul(delta,act(rotation,er)[1])));
    if(y[0]<=0)throw Error('unknown orientation');
    return mul(pt(2),y);
}
function certificate(n=512) {
    if(boundary<0||!Number.isInteger(n)||n%2||n<256||n>8192)throw Error('partition');
    const data=prepareSoft(n);
    const start=endpoint(data,rat(1,10),30985);
    const finish=endpoint(data,rat(1,5),69025);
    const moving=lastChord(data,rat(1,5),finish.b);
    const difference=sub(start.chord,moving);
    if(difference[0]<=0 && difference[1]>=0)throw Error('end chords overlap');
    return {panels:n,first_fixed_material_chord:start.chord,
        last_fixed_material_chord:moving,first_minus_last:difference};
}
module.exports={certificate};
if(require.main===module) console.log(JSON.stringify(certificate(Number(process.argv[2]||512))));
