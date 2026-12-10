// Read only the uncapped repeated interaction from the original dyadic sources.
import {readFileSync} from 'node:fs';
import * as A from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const get = file => readFileSync(new URL('../'+file+'.mjs',import.meta.url),'utf8');
const joint=get('2026-12-09-e68bc6c3-R634-the-joint-material-and-optical-exterior');
const wide=get('2026-12-10-e68bc6c3-R634-wider-twelve-physical-rectangles');
const block=get('2026-12-09-e68bc6c3-R634-simultaneous-physical-signed-block');
const older=get('2026-12-08-e68bc6c3-R617-effective-matching');
const debit=[
 [3770,2731,1767,1272,856,502,365],
 [2731,2573,1764,1272,856,502,365],
 [1767,1764,1685,1263,856,502,365],
 [1272,1272,1263,1256,851,502,365],
 [856,856,856,851,849,502,365],
 [502,502,502,502,502,211,165],
 [365,365,365,365,365,165,149]
];
const L=[24576,27500,32000,38000,45000,64000,68500],F=[24576,27000,...L.slice(2)];
function extract(A,joint,wide,block,older) {
 const core=joint.slice(joint.indexOf('const {I,U'),joint.indexOf('const topic='));
 const old=block.replace("price('1.6e11'","price('2013500000'").replace("price('1.15e9'","price('14163000'")
   .replace('2150), Y=prod','1718), Y=prod').replace("'1.21582',8827)","'1.21582',3976)").replace("'1.21582',1902)","'1.21582',522)");
 const edge=joint.slice(joint.indexOf('const enames='),joint.indexOf("pinned('2026-12-09-e68bc6c3-R634-common"))
   .replace('j>=35000&&j<=120000?Array.from({length:22},(_,i)=>(i+1)*750)','j>=1024&&j<=120000?Array.from({length:44},(_,i)=>(i+1)*400)');
 const again=older.slice(older.indexOf('function repeat('),older.indexOf('export function schur('));
 const flat=wide.slice(wide.indexOf('function flatHistories('),wide.indexOf('function capGraph('));
 return Function('A','old',core+edge+'const P=prod,D=(a,b)=>div(I(a),I(b)),A0=sum;'+again.replace('1.000003\',A(', '1.000003\',A0(')+flat+'return {edges,repeat,flt:flatHistories(A)};')(A,old);
}
const {edges,repeat,flt}=extract(A,joint,wide,block,older);
const e=L.map(j=>edges(j));
function price(i,j){
 const pre=repeat(e[i],e[j])[1],post=flt(F[i],F[j]).price[1];
 return pre<post?pre:post;
}
for(let i=0;i<L.length;i++)for(let j=0;j<L.length;j++){
 const p=price(i,j),cut=BigInt(debit[i][j])*A.ONE;
 if(p<cut||p>=cut+A.ONE)throw Error('wrong debit '+i+' '+j);
}
for(const [a,b,g] of [[0,0,3771],[0,3,1273],[4,0,857]]){
 if(price(a,b)>=BigInt(g)*A.ONE)throw Error('cover cost');
}
console.log('covered');
