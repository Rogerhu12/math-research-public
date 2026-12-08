import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function pinned(name,id){const v=readFileSync(new URL('2026-12-08-e68bc6c3-R607-'+name+'.mjs',import.meta.url));if(createHash('sha1').update('blob '+v.length+'\0').update(v).digest('hex')!==id)throw Error(name);return v.toString();}
const ns=pinned('forced-negative-material-to-exterior','786d76ad036e91c82e01188e60ad7bfd71948ba2');
const four=pinned('four-head-conjugacy-and-positive-ports','0b50d19ea70e4daa4b8f4d50f8893e4470cf39bc');
const {I,U,add,sub,mul,div,sq,sqrt,exp,log,toFloat}=A,m=(...v)=>v.map(I).reduce(mul),p=(...v)=>v.map(I).reduce(add),d=(a,b)=>div(I(a),I(b)),pow=(x,n,a)=>exp(d(m(n,log(I(x))),a));
const part=(s,a,b)=>s.slice(s.indexOf(a),s.indexOf(b,s.indexOf(a))),mk=(s)=>Function('A','s2',part(four,'export function widerPort','function pinned').replace('export ','').replace("I(side?'.000281':'.000284')","I(s2)").replace("return {s,dp,dist","return {canon,s,dp,dist")+';return widerPort;')(A,s);
function wt(s,r){const v=exp(m(-2,sub(I(s),I(r))));return sqrt(m(2,d(p(1,v),sub(U,v))));}
function Kwt(q,s,r){const v=exp(m(-2,sub(I(s),I(r)))),z=sub(U,v),k0=p(d('1.5',q.l),d(q.l,3)),k1=m('1.5',pow(d(q.kt,6),1,3),pow(3,2,3));return sqrt(m(2,p(m(k0,p(1,d(m(2,v),z))),d(m(2,v,k1),pow(z,5,3)))));}
const J=170000,init=mk('.000265'),mid=mk('.0000244'),end=mk('.000020'),N=0;
const zm=exp(I('.0305')),rz=I('.00079'),zb=m(zm,rz),rd=I('.0032'),rad=I('.000865');
const mu=[0,1].map(i=>{
 const bg=I(i?'1.057009':'8.248127'),M=I(i?'1.139416560':'1.529222600'),mp=I(i?'.9015611125':'.8103879867');
 const newB=m(bg,exp(m(d(zb,rd),log(d('1.671',m(bg,sub(I('.00384893'),rd)))))));
 const delta=p(m(zm,zb,newB),m(M,sub(exp(m('.0305',log(d(rad,sub(rad,rz))))),U)));
 return sub(mp,delta);
});
if(mu.some(x=>m(rz,x)[0]<=I('.00051')[1]||m(x,'.00071')[0]<=I('.000435')[1]))throw Error('input curvature chart');
const rows=[];
for(let i=0;i<2;i++){
 const j=1-i,a=init(i,J,N),b=mid(j,J,N),term=end(j,J,N);
 if(a.me[1]>=I(3)[0])throw Error("m inverse");
 const h0=I(7),hx=p(m(d(1,'.44'),a.dmRoot),m(3,h0)),Ez=sqrt(p(m(p(d(1,a.l),d(a.l,3)),sq(h0)),d(m(a.kt,sq(a.l),sq(hx)),12)));
 const Pwt=m(a.MU,Ez,Kwt(a,'.000795','.000750')),mwt=m(3,wt('.000790','.000750')),shift=m(wt('.000790','.000750'),3,'1.8',2,10000,h0),fast=m(4,p(m(Pwt,mwt),shift));
 const dFac=sqrt(p(1,d(1,m(2,'.00004','2.71828')))),gp=p(m(2,10000,h0),m(d(3,'.64'),3,dFac,fast),d(m(3,3),'0.64'));
 const gi=[h0,gp,d(h0,'.000015')];
 let cr=part(ns,'export function forcedInterior','export {port').replaceAll("export ","").replace("width=I('.000759')","width=I('.000145')");
 cr=cr.slice(0,cr.indexOf("const lift=sqrt("))+"return {Y:y,Yx:yx,P:pp};\n }\n return read(g0,I(1),true);\n}";
 const state=Function('g0',cr+';return forcedOutput;')(gi)(A,j,J,N,mid),zw=m(3,b.s);
 const hterm=m(3,3,wt(zw,'.000064'),state.Y),dq=d(m(3,hterm),'.000004'),Et=sqrt(p(m(p(d(1,term.l),d(term.l,3)),sq(hterm)),d(m(term.kt,sq(term.l),sq(dq)),12)));
 const capShift=m(sqrt(I(2)),pow('1.5',1,3),'1.05',pow(3*J,1,6),3,'1.8',2,10000,hterm),capOutput=p(m(term.MU,term.canon,Et),capShift); // extraction with e^{-3Js} restored after scaling
 const pp=p(state.P,m('1.8',2,10000,state.Y)),rp=m(sqrt(I(2)),p(m(pow('1.5',1,3),'1.05',pow(3*J,1,6),3,pp),m(3,state.Y,p(m(4,1+J),38))));
 const total=m(4,p(rp,capOutput)),res=m(total,exp(m(-3,J,term.s)));
 rows.push({side:i,inverseDerivativeLower:toFloat(mu[i])[0],launchCoercivity:toFloat(a.crc)[0],terminalCoercivity:toFloat(term.crc)[0],prices:Object.fromEntries(Object.entries({hx,Ez,Pwt,fast,gp,arrivedY:state.Y,arrivedP:state.P,hterm,Et,capOutput,total,res}).map(([k,z])=>[k,{upper:toFloat(z)[1],q160:z[1].toString()}]))});}
console.log(JSON.stringify(rows));