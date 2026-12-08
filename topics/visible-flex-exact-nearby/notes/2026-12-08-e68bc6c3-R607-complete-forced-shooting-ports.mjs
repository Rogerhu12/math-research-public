import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-07-e68bc6c3-R557-wider-positive-langer.mjs';
import {forcedOutput,canonicalPort} from './2026-12-08-e68bc6c3-R607-forced-negative-material-to-exterior.mjs';
const {I,U,Z,add,sub,div,scale,abs,hull,toFloat}=A;
function pinned(name, expected) {
 const data=readFileSync(new URL(name,import.meta.url));
 if(createHash('sha1').update('blob '+data.length+'\0').update(data).digest('hex')!==expected)throw Error(name);
 return data.toString();
}
function part(s,from,to) {
 const i=s.indexOf(from),j=s.indexOf(to,i);
 if(i<0||j<=i)throw Error(from);
 return s.slice(i,j);
}
export function northClock(data,original){ const models=[original.eta-1.336e-10,original.eta+1.336e-10].map(eta=>directedR487Metric(data,{eta,lambda:original.lambdaMetric,order:2}));
 const join=models[0].southJoin,R=[I('6.23092033107525')[0]-join[1],I('6.23092033108071')[1]-join[0]],groups=[],edges=['.006','.009','.012','.015'].map(I);
 for(let k=0;k<edges.length;k++){const lo=k?edges[k-1]:Z,hi=edges[k];let uMax=0n,klow=null,kmax=0n,kup=0n,blocks=0;
 function run(l,r,dep=0){const t=[l[0],r[1]],b=add(R,t);try{const ent=models.map(a=>a.evaluate(b,U,b));const kv=hull(ent[0].k[0],ent[1].k[0]),uv=hull(ent[0].u[0],ent[1].u[0]);if(ent.some(a=>a.kError[1]||a.uError[1]))throw Error('unpaid metric gap');const rat=t[0]===0n?hull(ent[0].k[1],ent[1].k[1]):div(kv,t);klow=klow===null||rat[0]<klow?rat[0]:klow;kup=rat[1]>kup?rat[1]:kup;kmax=kv[1]>kmax?kv[1]:kmax;uMax=abs(uv)>uMax?abs(uv):uMax;blocks++;}catch(e){if(!/split|wide switch/.test(String(e))||dep>40)throw e;const m=scale(add(l,r),1,2);run(l,m,dep+1);run(m,r,dep+1);}}
 for(let j=0;j<64;j++)run(add(lo,scale(sub(hi,lo),j,64)),add(lo,scale(sub(hi,lo),j+1,64)));
 if(uMax>=I('.38956')[0]||kmax>=I('.04142')[0]||(k>0&&(klow<I('2.5')[1]||kup>I('5.32')[0])))throw Error('north extension price');const show=v=>toFloat([v,v]);groups.push([k,blocks,show(uMax),show(klow),show(kup),show(kmax)]);}return groups;}
const four=pinned('2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.mjs','0b50d19ea70e4daa4b8f4d50f8893e4470cf39bc');
const pre=part(four,'export function widerPort',' const rb=I(').replace('export ',''),optical=part(four,' const rb=I('," const uu=I('1.002')"),loads=part(four," const uu=I('1.002')",' return {s,dp,dist');
const extra=" const fReal=I(side?'.000159047':'.000278767'),gReal=d(m(sq(I('1.724')),fReal),m(Wfloor,sqrt(Wfloor))),dGauss=m(l,sqrt(l),Jb,'.79'),gauss=m(normal,p(m(nl,sqrt(nl),Jb,'.79'),d(m(beta,sqrt(K0),p(m(sqrt(L),Cy,gReal),m(sqrt(K0),dGauss))),crc)));\n // All three physical low functions may first be multiplied by analytic coefficient rows.\n const J0=d(1,m('.612',sqrt(I('.612')))),Dcoef=m('12.252',J0),S=m('1.477',J0),G=p(m('8.218',J0),d('.79',m(sq(I('.898')),'.242'))),Vcoef=p(m('29.30',J0),d(m(3,'.79'),'.612'));\n const Pt=sqrt(p(sq(Dcoef),sq(S))),Pa=sqrt(p(sq(S),sq(G))),c0=d('1.142',bmin),\n       c1=d(p('1.477',m(c0,'12.252')),m(R,bmin)),realB=p(m(Cy,p(Vcoef,m(p(nmat,d(1,R)),p(Pa,m(c0,Pt))),m(p(g,c1),Pt))),m(sqrt(d(m(Wm,sqrt(Wm)),bmin)),Pt));\n const angular=p(Vcoef,m(p(nmat,d(1,sub(R,dist))),p(Pa,m(c,Pt))),m(dc,Pt));\n const sideD=a=>m(ga,Jb,sqrt(p(sq(p(Pt,m(a,angular))),sq(m(shear,Pt))))),jac=m(normal,p(sideD(nl),d(m(beta,sqrt(K0),sqrt(p(sq(realB),m(K0,sq(sideD(l)))))),crc)));\n";
function checked(s,a,b){if(!s.includes(a))throw Error('changed port: '+a);return s.replace(a,b);}
function form(inward){let first=pre;
 if(inward){
 first=checked(first,"I(side?'.000281':'.000284')","I(side?'.00090':'.00096')");
 first=checked(first,"const mpsi=I(side?'.9015611125':'.8103879867'),Mpsi=I(side?'1.139416560':'1.529222600');","const mpsi=I(1),Mpsi=I(1);");
 first=checked(first,'const dp=delta(m(3,s))','const dp=I(0)');
 first=checked(first,"const l=I('.005999')","const l=I(side?'.014999':'.005999')");
 first=checked(first,"km=sidePair('.125856','.03163')","km=sidePair('.125856','.04142')");
 first=checked(first,'Wr=m(Wroot,exp(m(l,p(u,d(p(ra,rd),2)))))',"Wr=m(Wroot,exp(m(l,side?I('.172'):p(u,d(p(ra,rd),2)))))"); }
 const initial=`const tau=sub(s,I('.000759'));pos(s,I('.000759'));const sr=exp(m(-6,tau)),one=sub(I(1),sr);
 const k0=p(d('1.5',l),d(l,3)),k23=m('1.5',pow(d(kt,6),d(1,3)),pow(3,d(2,3)));
 const sum=p(m(k0,p(1,d(m(2,sr),one))),d(m(2,k23,sr),pow(one,d(5,3))));const trace=sqrt(m(2,sum));
 return {crc,dist,trace,weak:m(trace,weak),cut:m(trace,polar),gauss:m(trace,gauss),eta:m(trace,eta),kap:m(trace,kap),jac:m(trace,jac)};}`;
 const tail=inward?initial:'return {weak,cut:polar,gauss,eta,kap,jac};}';
 return Function('A',first+(inward?'const nl=l,normal=I(1);':optical)+loads+extra+tail+';return widerPort;')(A);
}
const incoming=form(true),own=form(false);
export function complete(side,J){
 const {I,add,mul,sq,sqrt}=A,neg=forcedOutput(A,side,J,354,canonicalPort),seed=incoming(1-side,J,354),here=own(side,J,354);
 const upper=(b,factor=I(1))=>{const n=BigInt(b.ceilQ160)*factor[1],den=1n<<(160n-BigInt(b.scale2));const c=(n+den-1n)/den;return [0n,c];};
 const opposite=k=>upper(neg.incident,seed[k]),hyp=(...z)=>sqrt(z.map(sq).reduce(add)),sum=(...z)=>z.reduce(add);
 const cut=hyp(opposite('cut'),here.cut),jac=hyp(opposite('jac'),upper(neg.jac),here.jac),ct=I('1.146'),cs=I('.226'),cn=I('.144');
 const out={weak:hyp(opposite('weak'),upper(neg.weak),here.weak),cut,jacWithCuts:add(jac,mul(ct,hyp(mul(side?cs:cn,opposite('cut')),mul(side?cn:cs,here.cut)))),gauss:sum(opposite('gauss'),upper(neg.actual),here.gauss),eta:sum(opposite('eta'),upper(neg.eta),here.eta),kap:sum(opposite('kap'),upper(neg.kappa),here.kap),xi:upper(neg.xi)};
 return Object.fromEntries(Object.entries(out).map(([k,v])=>[k,{upper:toFloat(v)[1],q160:v[1].toString()}]));
}
if(process.argv[1]?.endsWith('R607-complete-forced-shooting-ports.mjs')){
 pinned('2026-12-07-e68bc6c3-R557-wider-positive-langer.mjs','5a5ab316c4e85d64ef0eca64f435bd8531e8ae93');
 const parse=(p,h)=>JSON.parse(pinned(p,h));
 console.log(JSON.stringify(northClock(parse('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json','b844742506799542ecd964a445608022326d098d'),parse('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json','d593df4b9ce3130ca00fc10c3c2facbc354ae243'))));
 for(const J of [65536,73728,81920,98304,114688,131072])for(const side of [0,1])console.log(JSON.stringify({side,J,prices:complete(side,J)}));
}
