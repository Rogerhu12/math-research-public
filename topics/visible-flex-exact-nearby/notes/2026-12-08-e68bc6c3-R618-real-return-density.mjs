import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';

export function realLabelDerivatives(K){
 const {U,decimal,fourier,up,down,div,upperExp}=K;
 const p=(x)=>decimal(x,true),n=(x)=>decimal(x,false);
 const calc=(widths,errors,totalTail)=>{
  let low=U,high=U;const steps=[];
  for(let i=0;i<widths.length;i++){
   const fee=up(fourier(n(widths[i]))[1],p(errors[i]));
   if(fee>=U)throw Error('positive derivative gate');
   low=down(low,U-fee);high=up(high,U+fee);steps.push(String(fee));
  }
  low=down(low,U-totalTail);high=up(high,upperExp(totalTail));
  const l=low< U*U/high?low:U*U/high;
  const r=high>div(U,low)?high:div(U,low);
  return {steps,tail:String(totalTail),l,r};
 };
 // Input radii below subtract the actual analytic losses, displacement,
 // and previous error. Real coefficient functions are evaluated at real points.
 const a=calc(['.00719999','.00414568','.00254234','.00169290','.00124269','.00100409'],
  ['.00000008900001','.000000001223908','.00000000000112800','.00000000000000000308655',
   '.0000000000000000000000000001341','.0000000000000000000000000000000000000000000000014'],
  p('.000000000000000000000000000000000000004'));
 // After two finite steps the radius never drops below .00050187565.
 // E_i <= s^2 4^{-i} q^{2^i}/(8C); add their real derivative prices.
 const q=p('.002775075'),s=p('.00004');
 const errSum=div(up(up(s,s),q),down(8n*n('11.56'),U-(q+3n)/4n));
 const tail=up(fourier(n('.0005018'))[1],errSum);
 const b=calc(['.00154999','.00081202'],['.000000002850001','.00000000002644433'],tail);
 const diff=up(div(p('.184295'),n('.86290')),p('.000022242'));
 const endpointLow=[a.l,b.l,U-p('.000021'),U-p('.000007'),U-diff].reduce(down,U);
 const endpointHigh=[a.r,b.r,U+p('.000021'),U+p('.000007'),U+diff].reduce(up,U);
 const fixed=[down(endpointLow,endpointLow),up(endpointHigh,endpointHigh)];
 const loScale=n('.98'),hiScale=p('1.0197');
 if(down(loScale,fixed[0])<=p('.9729')||up(hiScale,fixed[1])>=n('1.0272'))
   throw Error('fixed-foot rescaling');
 const low=down(endpointLow,U*U/upperExp(p('.00327')));
 const high=up(endpointHigh,upperExp(p('.00327')));
 const bounds=[down(low,low),up(high,high)];
 if(a.l<=p('.99759')||a.r>=n('1.00242')||b.l<=p('.99880')||b.r>=n('1.00120')||
    bounds[0]<=p('.98628')||bounds[1]>=n('1.01392'))throw Error('true density bounds');
 return {reference:{...a,l:String(a.l),r:String(a.r)},added:{...b,l:String(b.l),r:String(b.r)},
  fixedFootQ160:fixed.map(String),densityQ160:bounds.map(String),reported:[.98628,1.01392]};
}

if(process.argv[1]===fileURLToPath(import.meta.url)){
 const buffer=readFileSync(new URL('2026-12-07-e68bc6c3-R556-full-return-kam.mjs',import.meta.url));
 if(createHash('sha1').update('blob '+buffer.length+'\0').update(buffer).digest('hex')!=='a53a9b4d78c7b637e015696ff7454a7f4a3c6fa4')throw Error('Fourier kernel changed');
 const raw=buffer.toString('utf8');const end=raw.indexOf('export function northKAM');
 if(end<0)throw Error('kernel source boundary');
 const K=Function(raw.slice(0,end)+'return {U,decimal,fourier,up,down,div,upperExp}')();
 console.log(JSON.stringify(realLabelDerivatives(K)));
}