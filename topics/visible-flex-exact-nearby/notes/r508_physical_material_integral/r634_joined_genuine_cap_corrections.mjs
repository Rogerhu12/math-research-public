/* Genuine cap families and annulus-side two-jet joining, including the R497 shape transfer. */
import * as q from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync,mkdtempSync,writeFileSync,rmSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {join} from 'node:path';
import {tmpdir} from 'node:os';
import {pathToFileURL} from 'node:url';
const {I,add,sub,mul,div,toFloat}=q, ONE=I(1);
const times=(k,v)=>mul(I(k),v),sum=(...a)=>a.reduce(add,I(0));
const square=v=>mul(v,v),top=v=>toFloat(v)[1];
function cap(side){
 const north=side==='north',w=I(north?'.009734':'.018317'),c=I(north?'.63471':'1.001');
 const height=I(north?'.000184206648':'.000035937466'),mean=I(north?'6.153486e-12':'1.098486e-12');
 const d0=I(north?'1.007e-8':'3.087e-9'),h2=I(north?'6.355e-6':'1.996e-6');
 const l=I(north?'.0058':'.0115'),L=times('2.12',c),D=mul(L,square(w)),mm=add(mean,I('2e-13'));
 const U=k=>add(times(k,mul(height,I('1.000000000001'))),I('3e-16'));
 function R(u){return sum(times('5.35',square(u)),times('1.2',mul(u,mm)),times('1.6',square(mm)),I('2e-14'));}
 const uw=U('2.626'),us=U('1.023');if(top(uw)>=.0005||top(mm)>=.0005)throw Error('fixed cap chart');
 const P=mul(L,R(uw)),Ps=mul(L,R(us));
 const p=mul(L,sum(times('.529',uw),times('1.002',mm))),ht=times('.5',mul(L,uw)),htt=times('1.5',mul(L,uw));
 const pt=mul(L,sum(times('1.5431',uw),times('.00027',mm)));
 const c1=add(htt,p),m1=add(pt,ht),c2=P,m2=times(224,P);
 const w1=sum(times(2,mul(square(I('2.12')),mm)),div(mul(D,uw),I(3)),times(2,mul(w,sum(times('.086',p),times('.001',ht)))));
 const w2=sum(times('.172',mul(w,P)),mul(square(w),sum(square(add(p,P)),square(ht))));
 const x1=times('.77',sum(times('.02',m1),times('2.51',w1),times('3.01',c1)));
 const x2=div(sum(times('.02',m2),square(add(m1,m2)),times('2.51',w2),times('3.01',c2),mul(x1,add(c1,c2))),sub(div(ONE,I('.77')),add(c1,c2)));
 const a=sum(times(6,add(h2,d0)),c2,x2,I('1e-11'));
 const dW=add(times('2.626',d0),P);
 const ds=[sum(times('1.024',d0),Ps),times(113,dW),times(51000,dW)],as=[a,times(226,a),times(204000,a)];
 const f=ds.map((v,j)=>sum(times('.2',mul(l,v)),times('.018',mul(square(l),as[j]))));
 const t=ds.map((v,j)=>sum(times('1.01',v),times('.07',mul(l,as[j]))));
 const slots=[mul(square(w),f[0]),times('1.05',mul(w,t[0])),times('1.05',mul(w,f[1])),
  times('1.05',sum(times(4,div(ds[0],l)),times('1.01',a),times('1.003',t[0]))),
  times('1.05',sum(t[1],times('1.003',f[1]))),times('1.05',sum(f[2],times('1.003',t[0]))),
  times('1.05',t[0]),times('1.05',f[1])];
 const length=l,Z=I(0);
 const broadP=times('30',mul(q.sqrt(length),mul(square(w),add(t[0],f[1]))));
 const broadV=times('12',mul(q.sqrt(length),mul(times('1.02',mul(w,square(w))),f[0])));
 const cut=times('.24',mul(square(w),ds[0]));
 const rawChange=sum(broadP,broadV,times(3,cut));
 const disk=add(times('5',div(U('1'),I('.998'))),sum(times('5',div(mm,square(I('.998')))),I('1e-10')));
 if(top(disk)>.00093||top(rawChange)>1e-9)throw Error('genuine disk or weak source');
 const capSlots=(north?['3.25e-14','2.98e-9','2.38e-9','.00025122','.00021058','.00011373','3.06e-7','2.44e-7']:
 ['2.48e-14','5.63e-10','6.82e-10','.00002071','.00001564','.00002018','3.08e-8','3.73e-8']);
 for(let k=0;k<8;++k)if(mul(I('1.00001'),slots[k])[1]>=I(capSlots[k])[0])throw Error('slot '+side+' '+k);
 return {side,annularPhysicalDual:top(rawChange),diskEight:top(disk),halfCoordinateAcceleration:top(a),slope:[top(ds[0]),top(dW)],fixedRemainder:[top(Ps),top(P)],slots:slots.map(top),outwardBox:capSlots};
}
// Dyadic de Casteljau of the two degree-five polynomials and their first two derivatives.
const diff=a=>a.slice(1).map((b,i)=>times(a.length-1,sub(b,a[i])));
function split(a){const left=[],right=[];while(a.length){left.push(a[0]);right.unshift(a.at(-1));a=a.slice(1).map((b,i)=>times('.5',add(a[i],b)));}return [left,right];}
for(const [coeff,bounds] of [[['0','.2','.4','0','0','0'],['.2','1.01','4']],[['0','0','.05','0','0','0'],['.018','.07','1.01']]]){
 let p=coeff.map(x=>I(x));for(const B of bounds){let leaves=[p];for(let d=0;d<5;++d)leaves=leaves.flatMap(split);
 for(const b of leaves.flat())if(b[0]<=-I(B)[0]||b[1]>=I(B)[0])throw Error('Hermite Bernstein');
 p=diff(p);}
}
const caps=[cap('south'),cap('north')];
const input=new URL('./r634_receiving_the_complete_measured_positive_box.mjs',import.meta.url);
const original=readFileSync(input);
if(createHash('sha256').update(original).digest('hex')!=='03b842f0e0f79bbb278642278a8477a3231579c17391da12bbf2e143c182f374')throw Error('baseline implementation');
let code=original.toString();
function exact(a,b){if(code.split(a).length!==2)throw Error('replay anchor');code=code.replace(a,b);}
exact("const out=[];","const localAddition="+JSON.stringify(caps.map(a=>a.outwardBox))+";const ends=known.map((r,i)=>{const n=geo.nodes;const which=(n[i]<=n[0]+.011500001)?0:(n[i+1]>=n[4119]-.005800001?1:-1);if(which<0)return [];return r.physical.map((v,k)=>up(add(I(v),I(localAddition[which][k]))));}).filter(r=>r.length);const closedMaximum=ends.map(a=>Math.max(...a));if(ends.length!==3||Math.max(...closedMaximum)>=.001)throw Error('real closed collars');const out=[];");
exact("return {room,reference:","return {room,closedMaterialSleeveMaxima:closedMaximum,dW:summary.map(x=>x.dW),dC:summary.map(x=>x.dC),reference:");
const reserve=caps.map(x=>x.outwardBox.slice(0,6));
exact('if(elasticEnd)v=add(v,I(k===3?\'.0002\':\'.000001\'));',
 'if(elasticEnd)v=add(v,I(k===3?\'.0002\':\'.000001\'));const collars='+JSON.stringify(reserve)+';if(lo<=geo.nodes[0]+.011500001)v=add(v,I(collars[0][k]));if(hi>=geo.nodes[4119]-.005800001)v=add(v,I(collars[1][k]));');
exact(')>.0008||Math.max',')>.003||Math.max');exact(')>.0048||',')>.012||');exact(')>.00033||',')>.0015||');
exact(')>.000014)',')>.00003)');
exact("side?'1.399':'1.723'","side?'1.4':'1.723'");
exact("console.log(JSON.stringify({strips:stripBounds,boxes:","console.log(JSON.stringify({caps:"+JSON.stringify(caps)+",strips:stripBounds,boxes:");
const scratch=mkdtempSync(join(tmpdir(),'r634-joined-'));
try{
 const p=join(scratch,'ground.mjs');
 const base=new URL('../',input);
 exact("from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs'","from "+JSON.stringify(new URL('2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs',base).href));
 exact("new URL('../'+s,import.meta.url)","new URL(s,"+JSON.stringify(base.href)+")");
 writeFileSync(p,code);await import(pathToFileURL(p));
}finally{rmSync(scratch,{recursive:true,force:true});}
