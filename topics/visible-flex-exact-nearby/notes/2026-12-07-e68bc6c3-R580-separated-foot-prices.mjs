import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {I,add,sub,mul,div,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const data=readFileSync(process.argv[2]);
if(createHash('sha256').update(data).digest('hex')!=='c716a90b7d1a5bfe8fb4e883f64fbc3e1a0935a33c5e4c0bca3fbfb8eb204638')throw Error('metric identity');
const interpolated=process.argv.includes('--interpolated');
const rows=JSON.parse(data).sort((a,b)=>a.l-b.l);
const A=(...a)=>a.map(I).reduce(add),P=(...a)=>a.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),S=x=>sqrt(I(x));
const up=x=>toFloat(I(x))[1],lo=x=>toFloat(I(x))[0],atom=(x,y)=>[I(x)[0],I(y)[1]],abs=x=>x[1]>-x[0]?x[1]:-x[0];
const floor=P(D(2,3),S(2),'.0007979',S('.0007979'));
const d=rows.map(a=>sub(I(a.r),I(a.l))),q=rows.map(a=>atom(...a.q));
const action=rows.map((a,i)=>P(d[i],S(q[i])));
const side=[[],[]];
for(let k=0;k<2;k++){let sum=floor;for(let h=0;h<rows.length;h++){
 const i=k===0?h:rows.length-1-h;side[k][i]=sum[0];sum=A(sum,action[i]);}}
let clock=I(0),pole=I(0),mass=I(0);
const w=P(D(5,36),'1.5708','1.5708'), br=I('.27147');
for(let i=0;i<rows.length;i++){
 if(i&&rows[i-1].r!==rows[i].l)throw Error('gap');
 const z=S(q[i]),z2=S(z),qt=abs(atom(...rows[i].qt)),qtt=abs(atom(...rows[i].q2));
 const q1=[qt,qt],q2=[qtt,qtt],a=side[0][i]<side[1][i]?side[0][i]:side[1][i],dist=P(br,[a,a]);
 if(interpolated&&q[i][1]>=I(1)[0])throw Error('curvature normalization');
 const t0=D(P(D(5,16),q1,q1),P(q[i],q[i],z,z2));
 const t1=D(A(q2,P(interpolated?2700:'1e6',q1)),P(4,q[i],z,z2));
 const t2=D(interpolated?'1.33e8':'5.83e12',P(z,z2));
 clock=A(clock,P(d[i],13,A(t0,t1,t2)));pole=A(pole,D(P(d[i],10,z2,w),P(dist,dist)));
 mass=A(mass,P(d[i],D(1,P(z,z2))));
}
const rho=I('.00362'),ratio=I('.636'),real=P(13,146672),height=P('3.765903',D(A('.00380',D(P('2.883','.00003'),'.954469'),'1e-8'),'.862')),
 effective=interpolated?P(real,exp(P(D('.017','.080'),log(D(clock,real))))):clock,
 weighted=P('1.93',A(effective,pole));
const pref=D(P(2,'8.70',weighted),S(P(sub(I(1),exp(P(-2,rho,ratio))),sub(I(1),exp(P(-2,rho))))));
const near=P(3,'1.004',D(2,3),S('20.55'),'.00080001',S('.00080001'));
if(interpolated&&(height[1]>=I('.017')[0]||pref[1]>=I('1.705e11')[0]))throw Error('interpolation gate '+up(pref));
if(near[1]>=P('.06',rho)[0])throw Error('near-foot comparison');
console.log(JSON.stringify({rows:rows.length,clock:up(clock),pole:up(pole),weighted:up(weighted),prefactor:up(pref),nearPhase:up(near),qMass:up(mass)}));
