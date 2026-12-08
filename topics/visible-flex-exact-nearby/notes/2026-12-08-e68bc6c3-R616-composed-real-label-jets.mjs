import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function pinned(name,expected){
 const text=readFileSync(new URL(name,import.meta.url),'utf8');
 const actual=createHash('sha1').update('blob '+Buffer.byteLength(text)+'\0').update(text).digest('hex');
 if(actual!==expected)throw Error('kernel checksum '+name);
 return text;
}

const source=pinned('2026-12-08-e68bc6c3-R609-actual-locked-labels.mjs','0d339a665fa4246bd0acb9827504fe9ed3f0ff96');
const older=pinned('2026-12-08-e68bc6c3-R592-forty-seven-curvature-labels.mjs','f1f103d95fa51324f0e37539e8273820541d0e3b');
function edit(s,x,y){if(s.split(x).length!==2)throw Error('Fourier interface');return s.replace(x,y)}
let kernel=source.slice(source.indexOf('const U=1n<<160n'),source.indexOf('export function phaseBodyNeighborhood'));
kernel=edit(kernel,'let expn=U,V=0n,D=0n;','let expn=U,V=0n,D=0n,B=0n,C=0n;');
kernel=edit(kernel,'V+=w;D+=n*n*w;','V+=w;D+=n*n*w;B+=n**4n*w;C+=n**6n*w;');
kernel=edit(kernel,'root((D+tail(4))*U)+1n];','root((D+tail(4))*U)+1n,root((B+tail(6))*U)+1n,root((C+tail(8))*U)+1n];');
const evaluate=Function(kernel+"\nreturn (s,e)=>fourier(decimal(s,false)).map(x=>up(x,decimal(e)).toString());")();
function realReturns(A,head){
 const {I,U,add,sub,mul,div,sq,exp,log,scale,toFloat}=A;
 const T=x=>[BigInt(x),BigInt(x)],gs=head.map(row=>row.map(T)),m=(...xs)=>xs.reduce(mul,U),p=(...xs)=>xs.reduce(add,I(0));
 const tail=div(U,sub(U,I('.000696')));const tails=gs[2].map(t=>mul(t,tail));
 const sum1=p(gs[0][1],gs[1][1],tails[1]),sum2=p(gs[0][2],gs[1][2],tails[2]),sum3=p(gs[0][3],gs[1][3],tails[3]);
 const hp=exp(sum1),hlo=sub(U,sum1),hpp=m(hp,sq(hp),sum2),hppp=m(hp,p(m(hp,sq(hp),sum3),m(I(3),hp,hpp,sum2)));
 const E=I('1.5e-9'),r0=I('.0015999'),e1=div(E,r0),e2=div(scale(E,2),sq(r0)),e3=div(scale(E,6),mul(r0,sq(r0)));
 const ref=[['.8114271879','1.527263026','8.248126865','2354.760596'],['.9027163832','1.137957557','1.057008376','586.471367']];
 const pi=I('3.14159265358979'),rad=I('.0004869'),fee=div(I('.000025'),sub(U,I('.000025'))),dg=add(fee,I('.0000635'));
 const ball=(d,k)=>div(scale(d,k===1?4:8),mul(pi,k===1?rad:sq(rad)));
 const rows=ref.map(([m0,M0,B0,C0],i)=>{
  const lo=i?hlo:mul(hlo,sub(U,e1)),bp=i?hp:mul(hp,add(U,e1)),z1=div(exp(fee),lo),g0=div(exp(dg),lo);
  const bb=i?hpp:p(m(hpp,sq(add(U,e1))),m(hp,e2));
  const bc=i?hppp:p(m(hppp,add(U,e1),sq(add(U,e1))),m(I(3),hpp,add(U,e1),e2),m(hp,e3));
  const l1=div(bb,sq(lo)),l2=p(div(bc,m(lo,sq(lo))),scale(div(sq(bb),sq(sq(lo))),2));
  const g1=add(l1,ball(dg,1)),g2=add(l2,ball(dg,2)),z2=m(z1,add(l1,ball(fee,1)));
  const M=I(M0),B=I(B0),C=I(C0),low=div(I(m0),m(exp(dg),bp));
  return {side:i?'north':'south',bounds:[low,m(M,g0),m(g0,p(m(B,z1),m(M,g1))),m(g0,p(m(C,sq(z1)),m(B,z2),m(I(2),B,z1,g1),m(M,p(sq(g1),g2))))].map(x=>toFloat(x)),g1:toFloat(g1),g2:toFloat(g2)};
 });
 return {sum:[sum1,sum2,sum3].map(x=>toFloat(x)),h:[hlo,hp,hpp,hppp].map(x=>toFloat(x)),rows};
}
const oldHead=[['.00719','.000000089'],['.00414','.000000001223908'],['.00074','.00000000000113']].map(r=>evaluate(...r));
const currentHead=[['.001549','.00000000285'],['.000811','.00000000002644433'],['.000500','.00000000000004806']].map(r=>evaluate(...r));
function bound(table,want){
 for(let j=0;j<4;j++){const index=j?1:0;
  if(j?table[j][index]>=Number(want[j]):table[j][index]<=Number(want[j]))throw Error('outward real jet bound '+j);}
}
const refH=['.99758808','1.00241483','.451746','189.912479'];
bound(realReturns(A,oldHead).h,refH);
const names=['I','U','add','sub','mul','div','exp','log','sqrt','toFloat'];
const comp=older.slice(older.indexOf('const S='),older.indexOf('const oldChi='));
const oldPsi=Function(...names,edit(comp,'[".9926651","1.0073413","5.38","3886"]',JSON.stringify(refH))+'\nreturn inverseLabels;')(...names.map(k=>A[k]));
const ref=[['.8114271879','1.527263026','8.248126865','2354.760596'],['.9027163832','1.137957557','1.057008376','586.471367']];
oldPsi.forEach((row,i)=>bound(row.map(A.toFloat),ref[i]));
export const capJets=[['.8103879867','1.529222600','11.363128','9108.462'],['.9015611125','1.139416560','3.363889','5581.584']];
const result=realReturns(A,currentHead);
result.rows.forEach((r,i)=>bound(r.bounds,capJets[i]));
if(process.argv[1]?.endsWith('R616-composed-real-label-jets.mjs'))console.log(JSON.stringify({oldHead,currentHead,refH,oldPsi:oldPsi.map(r=>r.map(A.toFloat)),...result}));