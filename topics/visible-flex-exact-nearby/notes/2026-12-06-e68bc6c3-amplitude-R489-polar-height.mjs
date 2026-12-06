/** An all-angle height enclosure on the two true positive caps in the R489 radius tube. */
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
import {scalarParts,decodeScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
const {ONE,I,as,qr,hex,add,sub,mul,div,sq,scalar,absTop,min,max,upper,cd}=pairedFieldPrimitives();
const pre='2026-12-06-e68bc6c3-',read=n=>JSON.parse(readFileSync(new URL('./'+n,import.meta.url),'utf8'));
function sqrtFloor(n){let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
export function polarAngularDistance(){
 const parts=scalarParts.map(read),ns=decodeScalarNodes(parts),scale=[1e14,1e13,1e12],clock=read(pre+'amplitude-scalar-witness-R487-848-clock.json').nodes.map(s=>hex(s)),
  W=supportMetricLadder(read(pre+'amplitude-frozen-conformal-metric-data.json'));
 for(const p of parts)if(p.scale!==scale[['v','vt','vtt'].indexOf(p.quantity)])throw Error('unknown archive scale');
 const old=ns.map(n=>n.map(row=>row.map((x,k)=>{const z=Math.round(x*scale[k]);if(Math.abs(z)>=2**50||z/scale[k]!==x)throw Error('integer ambiguity');return qr(BigInt(z),BigInt(scale[k]));})));
 const caps=[0,1].map(()=>({angle:div(I('.01834'),I('1.96'))[1],r:I('1.96')[0],panels:0}));
 for(let i=0;i<old.length-1;i++){const l=clock[i],r=clock[i+1],h=sub(r,l),south=l[0]<=I('.040')[1],north=r[1]>=I('1.5989')[0];if(!south&&!north)continue;
  const h5=div(h,I(5)),h20=div(sq(h),I(20)),co=Array(6).fill(0n);
  for(let j=0;j<129;j++){
   const [v,p,q]=old[i][j],[V,P,Q]=old[i+1][j],a=mul(h5,p),b=mul(h5,P);
   const bez=[v,add(v,a),add(add(v,scalar(a,2)),mul(h20,q)),add(sub(V,scalar(b,2)),mul(h20,Q)),sub(V,b),V];
   for(let k=0;k<6;k++)co[k]+=j?-absTop(bez[k]):bez[k][0];
  }
  const rlo=sqrtFloor(2n*min(...co)*ONE)-I('.0001')[1];if(rlo<=0n)throw Error('nonpositive radius');
  const w=W(Number(l[0])/2**128-1e-14,Number(r[1])/2**128+1e-14)[1],price=div(mul(mul(h,as(w)),I('1.000105')),[rlo,rlo])[1],
   cap=caps[south?0:1];cap.angle+=price;cap.r=min(cap.r,rlo);cap.panels++;
 }
 return caps.map(c=>{const d=[c.angle,c.angle],d2=sq(d),d4=sq(d2),cos=sub(add(sub(I(1),div(d2,I(2))),div(d4,I(24))),div(mul(d4,d2),I(720)));
  if(c.angle>=I('1.56')[0]||cos[0]<=0n)throw Error('hemisphere not certified');
  const lo=mul([c.r,c.r],cos)[0];return {panels:c.panels,angleUpper:upper(c.angle),radiusLower:Number(c.r)/2**128-1e-12,axialSeparationLower:Number(lo)/2**128-1e-12};});
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(polarAngularDistance()));
