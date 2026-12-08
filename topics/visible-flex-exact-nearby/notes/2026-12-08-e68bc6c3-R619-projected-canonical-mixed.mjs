import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,U,add,sub,mul,div,sq,sqrt,exp,log,toFloat}=A;
const p=(...v)=>v.map(I).reduce(add),m=(...v)=>v.map(I).reduce(mul),d=(a,b)=>div(I(a),I(b));
const hyp=(...v)=>d(sqrt(p(...v.map(x=>sq(m('1e24',x))))),'1e24');
function pin(file,id){
 const b=readFileSync(new URL('2026-12-08-e68bc6c3-R607-'+file+'.mjs',import.meta.url));
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==id)throw Error(file);
 return b.toString();
}
function part(s,a,b){const i=s.indexOf(a),j=s.indexOf(b,i);if(i<0||j<=i)throw Error(a);return s.slice(i,j);}
function change(s,a,b){if(!s.includes(a))throw Error(a);return s.replace(a,b);}
const four=pin('four-head-conjugacy-and-positive-ports','0b50d19ea70e4daa4b8f4d50f8893e4470cf39bc'),
 full=pin('complete-forced-shooting-ports','ff2804e50887f3438575510a05ac57cdfaa7b84d'),
 negative=pin('forced-negative-material-to-exterior','786d76ad036e91c82e01188e60ad7bfd71948ba2');
const own=Function('A','four','part',change(part(full,'const pre=','export function complete'),'const incoming=form(true),own=form(false);','return form(false);'))(A,four,part);
const pcode=change(part(four,'export function widerPort','function pinned').replace('export ',''),'return {s,dp,dist','return {canon,s,dp,dist');
function port(s0,s1){return Function('A','sS','sN',change(pcode,"I(side?'.000281':'.000284')","I(side?sN:sS)")+'\nreturn widerPort;')(A,s0,s1);}
let base=part(negative,'export function forcedInterior','export {port').replaceAll('export ','');
const begin=base.indexOf('const lift=sqrt('),end=base.indexOf('return {ceilQ160:',begin);
if(begin<0||end<begin)throw Error('root reader');
base=base.slice(0,begin)+[
 'const pnew=p(pp,m(psi,2,10000,y));',
 "const fast=m(pw('1.5',1,3),'1.05',pw(3*J,1,6),Q.me,pnew);",
 'const slow=m(3,y,p(m(4,1+J),38));',
 'const expo=m(3,J,Q.s),L2=log(I(2)),U0=1n<<160n,k=expo[0]/L2[1],scale=[k*U0,k*U0];',
 'const coeff=m(sqrt(I(2)),p(fast,slow),exp(sub(m(scale,L2),expo)));'
 ].join('\n')+base.slice(end);
function evaluator(extra,row=''){
 let b=change(base,'side,J,N,incident:',extra+'side,J,N,incident:');
 if(row)b=change(b,"width=I('.000759')",'width=I(r0)');
 return Function('r0','gphase',b+'\nreturn forcedOutput;');
}
const primary=evaluator('gauge:read([I(0),m(6,u.ix),I(0)],I(1)),')();
function up(v){const z=1n<<BigInt(-v.scale2);return [0n,(BigInt(v.ceilQ160)+z-1n)/z];}
function covector(){
 const osc=I('.267335669'),qlo=I('.911511'),rK=I('.000865'),dz=I('.0305'),rZ=I('.000805'),ro=I('.0032'),g=I('.00015'),zm=exp(dz),zb=m(zm,rZ),B0=I('1.057009'),M=I('1.139416560');
 const gd=m(dz,log(d(rK,sub(rK,rZ)))),bp=m(B0,exp(m(d(zb,ro),log(d('1.671',m(B0,sub(I('.00384893'),ro))))))),
  mu=sub(I('.9015611125'),p(m(zm,zb,bp),m(M,sub(exp(gd),U))));
 if(m(3,g,exp(osc))[1]>=m(rZ,mu)[0])throw Error('north inverse image');
 const G=m(3,d('5.225',qlo),'1.000230',exp(osc),d(1,mu)),Wl=I('.612'),wl=I('.89'),cl=I('.242'),w=I('1.726'),W=I('7.278'),t=d(m('.961',sqrt(W)),wl),c=d(p('1.477',t),cl),pu=m(w,'1.531');
 const b0=d(t,m(Wl,cl)),bt=d(p(m(c,'1.003'),d(m(t,pu),Wl)),m(sq(wl),cl)),
  ba=d(p(d(m('1.003','8.218'),cl),d(m(t,c,pu),Wl)),m(sq(wl),cl));
 const g2=m('.107',sq(G)),a=d(m(W,sqrt(W)),cl),b=d('1.477',cl),gap=sub(g,I('.000145'));
 const gy=m(g2,a,bt),gp=m(g2,p(m('2.353704',b0),d(p(m(b,bt),ba),gap)));
 const phase=evaluator("phase:read(gphase,I('1.561')),",true)('.000145',[gy,gp,d(gy,gap)]),narrow=port('.00002485','.00003328');
 return [0,1].map(i=>up(phase(A,i,170000,354,narrow).phase));
}
export function mixed(cf,L,hi){
 const b=131072,ss=['.000284','.000281'],canonical=port(...ss),factor=ss.map(s=>m(d(L,b),exp(m(-3,s,L-b))));
 const caps=[0,1].map(i=>Object.fromEntries(Object.entries(own(i,b,354)).map(([k,v])=>[k,m(v,factor[i])])));
 const sides=[0,1].map(i=>{
  const j=1-i,ns=primary(A,i,b,354,canonical),ng=k=>m(up(ns[k]),factor[i]),wing=k=>p(caps[i][k],m(20,caps[j][k]));
  const cut=p(m(i?'.144':'.226',caps[i].cut),m(20,i?'.226':'.144',caps[j].cut));
  const field=p(ng('jac'),wing('jac'),m('1.146',cut)),eta=p(ng('eta'),wing('eta')),kap=p(ng('kappa'),wing('kap')),xi=ng('xi'),
   gauges=p(ng('gauge'),m(4,wing('cut'))),raw=p(ng('actual'),wing('gauss'));
  return {field,eta,kap,xi,gauges,raw,toP:hyp(field,eta,kap,xi),fromP:hyp(field,gauges)};
 });
 const mx=k=>sides.map(t=>t[k]).reduce((x,y)=>x[1]>y[1]?x:y),f=m(2,mx('toP')),rev=m(2,mx('fromP')),phase=m(2,cf[0][1]>cf[1][1]?cf[0]:cf[1]);
 const H=I(hi),K=I('5.034e10'),B=p(m(K,rev),m(410,phase)),q=m(H,f,B);
 if(q[1]>=U[0])throw Error('Schur feedback');
 const Hm=d(H,sub(U,q)),z=I('1e26'),prod=p(K,m(p(U,d(B,z)),Hm,p(U,m(z,f,K))));
 const raw=m(2,mx('raw')),aux=m(2,mx('kap')),trueHigh=m(Hm,p(raw,m(f,'9.63e-7'))),trueLow=m(B,trueHigh),perAux=m(Hm,aux);
 const out={sides,phaseLegs:cf,f,rev,phase,B,q,Hm,prod,raw,aux,trueHigh,trueLow,perAux};
 function display(x){if(Array.isArray(x)&&typeof x[0]==='bigint')return {lo:x[0].toString(),hi:x[1].toString(),upper:toFloat(x)[1]};return Object.fromEntries(Object.entries(x).map(([k,v])=>[k,display(v)]));}
 return display(out);
}
if(process.argv[1]?.endsWith('R619-projected-canonical-mixed.mjs')){
 const phase=covector();
 for(const [L,H] of [[229376,'4.486064'],[170000,'8.760918']])console.log(JSON.stringify({L,...mixed(phase,L,H)}));
}
