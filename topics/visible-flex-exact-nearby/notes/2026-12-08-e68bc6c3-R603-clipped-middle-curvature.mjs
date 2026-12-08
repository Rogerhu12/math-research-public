/* New clipped-middle curvature input for R603. Original 2952 boxes remain
 * coefficient enclosures; only this new eta/xi window is subdivided here. */
import {readFileSync,writeFileSync,readdirSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {I,U,add,sub,mul,abs,sym,toFloat,fromFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric,MetricSplit} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
const ids={
 '2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs':'7f6bc48900087f2fd2fe174210849a15fe3d9ab9',
 '2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs':'295ef390557a4d7339524db82c93c69926b8fbc9',
 '2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json':'b844742506799542ecd964a445608022326d098d',
 '2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json':'d593df4b9ce3130ca00fc10c3c2facbc354ae243'};
for(const [path,sha] of Object.entries(ids)){
 const b=readFileSync(new URL(path,import.meta.url));
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error(path);
}
function uniqueInput(root,name){
 const found=[];
 function walk(path){for(const d of readdirSync(path,{withFileTypes:true})){
  const p=path+'/'+d.name;if(d.isDirectory())walk(p);else if(d.isFile()&&d.name===name)found.push(p);
 }}
 walk(root);if(found.length!==1)throw Error('ambiguous input '+name);return found[0];
}
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8')),
 data=read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),
 old=read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'),
 models=[old.eta,0,1].map(eta=>directedR487Metric(data,{eta,lambda:old.lambdaMetric,order:2})),
 input=readFileSync(uniqueInput(process.argv[2],'metric.json'));
if(createHash('sha256').update(input).digest('hex')!=='6e3db1b9b6fc366477b66d8431643c643267677178a62e3ce3422b44e8073b5e')throw Error('metric identity');
const rows=JSON.parse(input),eta=I('1.000014e-7'),xi=I('.00010022'),
 rs=4.671418214845624,rn=6.230920331077978,pad=1e-10,output=[];
let count=0;
for(let index=0;index<rows.length;index++){
 const row=rows[index],l=Math.max(row.l,rs+.00014-pad),r=Math.min(row.r,rn-.00014+pad);
 if(l>r)continue;
 const active=row.r>=rn-.018066407-pad&&row.l<=rn-.000976561+pad;
 let lower=null,upper=null,pieces=0;
 function visit(a,b,depth=0){
  if(++count>200000||depth>32)throw Error('middle curvature subdivision budget');
  let k;
  try{
   const box=[a,b],v=models.map(m=>{const x=sub(box,m.southJoin);return m.evaluate(x,U,x);}),
    dk=add(mul(eta,[0n,abs(sub(v[2].k[0],v[1].k[0]))+abs(v[2].kError)+abs(v[1].kError)]),active?xi:I(0));
   k=add(add(v[0].k[0],sym(v[0].kError)),sym(dk));
  }catch(e){if(!(e instanceof MetricSplit))throw e;}
  if(!k||k[1]>=0n){
   if(b-a<I('1e-10')[0])throw Error('negative middle curvature failed at '+index);
   const m=(a+b)>>1n;visit(a,m,depth+1);visit(m,b,depth+1);return;
  }
  lower=lower===null||-k[1]<lower?-k[1]:lower;
  upper=upper===null||-k[0]>upper?-k[0]:upper;pieces++;
 }
 visit(fromFloat(l)[0],fromFloat(r)[1]);
 output.push({index,time:[l,r],pulse:active,pieces,
  minusK:toFloat([lower,upper]),minusKQ160:[String(lower),String(upper)]});
}
const result={inputs:ids,totalEta:'1.000014e-7',totalXi:'.00010022',
 middle:[rs+.00014-pad,rn-.00014+pad],rows:output,visitedBoxes:count};
writeFileSync(process.argv[3],JSON.stringify(result)+'\n');
console.log('R603_CLIPPED_MIDDLE_CURVATURE',JSON.stringify({rows:output.length,visitedBoxes:count,
 minimum:Math.min(...output.map(x=>x.minusK[0])),maxPieces:Math.max(...output.map(x=>x.pieces)),
 sha256:createHash('sha256').update(readFileSync(process.argv[3])).digest('hex')}));
