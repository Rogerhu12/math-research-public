'use strict';
const {certifyCurrentMetric} = require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');

const cfg = {J:2684,B:1441,width:90,h0:0,h1:1565,C:-79,C3:7,D:43,D2:4,
             tilt:0,L1:780,L7:699,LC:241,LS:225};
const witness = [
    [[47,15,1148],[50,361,1208],[378,624,917]],
    [[44,741,688],[390,259,1594]]
];

function certifyDirectionalProbe(base, N=393216) {
    const {I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root,trig}=base.g;
    const {evaluate,extrema,profile}=base.analytic;
    const h=Q(1565,1000), R=Q(89,100), width=Q(9,100);
    const x=[Q(43,100),Q(22,10),Q(104,100)];
    const {peak,omega}=extrema(h), omega2=sq(omega), h2=sq(h), step=div(scale(pi,4),I(N));
    if(!base.defined || N%192) throw Error('unverified frequency or material stations');
    const station=new Map();
    for(let k=0;k<2;k++) for(const [id,weight,slope] of witness[k]) {
        const n=Math.floor(id/3)*(N/192);
        if(!station.has(n)) station.set(n,[]);
        station.get(n).push({k,id,weight,slope,s:scale(width,id%3-1)});
    }
    const last=Math.max(...station.keys()), rows=[];
    let Z=zero,U=zero;
    function derivative(d,w) {
        const gap=sub(sq(d.j),h2);
        const rad=mul(div(sq(d.j),gap),mul(d.K,sub(one,div(profile(d,h2),omega2))));
        if(rad[1]<0) throw Error('signed square');
        const v=root([Math.max(0,rad[0]),rad[1]]);
        const sign=trig(scale(sub(w,peak),.5),false);
        return sign[0]>0?v:sign[1]<0?neg(v):[-v[1],v[1]];
    }
    for(let i=0;i<=last;i++) {
        const a=scale(step,i);
        if(station.has(i)) {
            const d=evaluate(a), g=root(sub(sq(d.j),h2)), r=div(g,omega);
            const rp=div(mul(d.j,d.jp),mul(omega,g)), zp=derivative(d,a);
            const det=mul(d.j,root(d.K)), nr=div(mul(g,zp),det), nt=div(mul(h,rp),det);
            for(const entry of station.get(i)) {
                const xi=add(add(entry.s,d.L),U), angle=mul(omega,xi);
                const cs=trig(angle,true),sn=trig(angle,false);
                const pos=[mul(r,cs),mul(r,sn),add(Z,mul(h,xi))];
                const normal=[sub(mul(nr,cs),mul(nt,sn)),add(mul(nr,sn),mul(nt,cs)),neg(div(mul(g,rp),det))];
                // u = c+ - x in the positive group; u = x - c- in the other.
                const u=pos.map((v,k)=>add(scale(sub(v,x[k]),entry.k ? -1:1),mul(R,normal[k])));
                const q=sub(scale(sq(R),4),u.map(sq).reduce(add,zero));
                if(q[0]<=0) throw Error('this foot has not enclosed the spatial probe');
                rows.push({...entry,u,q});
            }
        }
        if(i===last) break;
        const w=[a[0],scale(step,i+1)[1]],d=evaluate(w),v=derivative(d,w);
        Z=add(Z,mul(step,v));
        U=sub(U,mul(step,div(mul(h,v),sq(d.j))));
    }
    let intercept=zero, linear=[zero,zero,zero];
    for(let k=0;k<2;k++) {
        const group=rows.filter(row=>row.k===k);
        const total=group.reduce((z,row)=>z+row.weight,0);
        for(const row of group) {
            const p=Q(row.weight,total), v=Q(row.slope,1000);
            intercept=add(intercept,mul(p,root(mul(row.q,mul(v,sub(I(2),v))))));
            linear=linear.map((q,j)=>add(q,mul(mul(p,v),row.u[j])));
        }
    }
    const norm=root(linear.map(sq).reduce(add,zero));
    const excess=sub(sub(intercept,norm),scale(R,2));
    if(excess[0]<=0) throw Error('the dual does not separate');
    return {N,rows,intercept,norm,excess};
}
if(require.main===module) {
    const base=certifyCurrentMetric(cfg,1024,128);
    console.log(JSON.stringify(certifyDirectionalProbe(base),null,2));
}
module.exports={cfg,certifyDirectionalProbe};
