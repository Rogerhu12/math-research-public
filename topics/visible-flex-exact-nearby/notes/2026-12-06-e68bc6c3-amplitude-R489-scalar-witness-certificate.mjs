import {readFileSync} from 'node:fs';
import {scalarParts} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';
import {positiveMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-radial-metric-enclosures.mjs';
import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
import {axisIntegral,localCertificate,supportTube,shapeTube} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-coordinate-intervals.mjs';
/**
 * Decode the three physical cos(3j theta) scalar jets at every one of the 539
 * nodal material rings. The array node[i][j] is [v_j,(v_tau)_j,(v_tautau)_j].
 */
function decodeScalarNodes(parts,count=539){
 const modes=129,nodes=Array.from({length:count},()=>Array.from({length:modes},()=>[0,0,0]));
 const seen=Array.from({length:3},()=>new Uint8Array(count));
 for(const p of parts){
   const column=['v','vt','vtt'].indexOf(p.quantity);
   if(column<0||p.harmonics!==modes-1||p.first<0||p.first+p.rows>count)throw Error('Invalid scalar part dimensions');
   const bytes=typeof Uint8Array.fromBase64==='function'?Uint8Array.fromBase64(p.payload):Uint8Array.from(Buffer.from(p.payload,'base64'));
   let off=0;
   function word(){let value=0,place=1,x;do{if(off===bytes.length)throw Error('Truncated scalar part');x=bytes[off++];value+=(x%128)*place;place*=128;}while(x>=128);return value;}
   for(let m=0;m<modes;m++){let val=0,step=0,j=0;
     while(j<p.rows){const z=word();let run=1;
       if(z===0)run=word()+1;else step+=z%2?-(z+1)/2:z/2;if(!Number.isSafeInteger(z)||!Number.isSafeInteger(step)||!Number.isSafeInteger(p.scale))throw Error("noninteger coefficient");
       if(j+run>p.rows)throw Error('Scalar run exceeds the radial rows');
       for(let a=0;a<run;a++){val+=step;if(!Number.isSafeInteger(val))throw Error("unsafe integer coefficient");nodes[p.first+j++][m][column]=val/p.scale;}
     }
   }
   if(off!==bytes.length)throw Error('Trailing scalar data');
   for(let i=p.first;i<p.first+p.rows;i++){if(seen[column][i]++)throw Error('Duplicate scalar row');}
 }
 if(seen.some(s=>s.some(x=>x!==1)))throw Error('Incomplete scalar columns');
 return nodes;
}

const read=name=>JSON.parse(readFileSync(new URL('./'+name,import.meta.url),'utf8')), data=read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json');
const clock=read('2026-12-06-e68bc6c3-amplitude-scalar-witness-R487-848-clock.json'),dv=new DataView(new ArrayBuffer(8)),ts=clock.nodes.map(s=>{dv.setBigUint64(0,BigInt('0x'+s),false);return dv.getFloat64(0,false);});
const times=read('2026-12-06-e68bc6c3-R487-46-scalar-material-time.json').tau;
if(ts.length!==848||!ts.every((t,i)=>t===times[i]-4.631767316312726))throw Error('physical clock identity');
const nodes=decodeScalarNodes(scalarParts.map(read),848),w=positiveMetricLadder(data),full= supportMetricLadder(data);
const a=axisIntegral(nodes,ts,w),geo=localCertificate(nodes,ts,w),support=supportTube(nodes,ts,full),shape=shapeTube(nodes,ts,full);
if(a.lowDifference[0]<=.00012||a.highDifference[1]>=-.00015||geo.minDist<=.2108||geo.outside<.23||geo.cutRadius>=2.1036||support.annularSupport<=.4||Math.min(support.southCutRadiusLower,support.northCutRadiusLower)<2.10||shape.largest>=7.08)throw Error('geometry threshold');
console.log(JSON.stringify({metric:'R487',eta:0,lambda:0,radialNodes:848,physicalModes:128,a,geo,support,shape}));
