import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {physicalPolarMoments} from './2026-12-07-e68bc6c3-R570-verified-polar-meridian.mjs';

const meta=readFileSync(process.argv[2]),jets=JSON.parse(readFileSync(process.argv[3]));
if(createHash('sha256').update(meta).digest('hex')!=='ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b'||jets.data!=='10927deabb9c31c04eaf388301119c4c5d9de9085be4aa106da296913075aaba')throw Error('different physical endpoint data');
const {start,end}=JSON.parse(meta);
const rows=physicalPolarMoments({warp:.43,degree:96,Z:[start,end]},104);
const width=2**-16, radius=.019, acoustic=.015;
const bound=(x)=>x*(1+2e-8)+1e-140;
const bin=(n,k)=>k===0?1:k>n?0:bin(n-1,k-1)*n/k;
function basis(poly){
 const ret=[];
 for(let k=0;k<3;k++){
  const n=poly.length-1,B=[];
  for(let i=0;i<=n;i++)B.push(poly.slice(0,i+1).reduce((a,x,j)=>a+x*bin(i,j)/bin(n,j),0));
  ret.push(Math.max(...B.map(Math.abs))*(1+2e-13));poly=poly.slice(1).map((x,j)=>x*(j+1));
 }
 return ret;
}
const A=basis([0,1,0,-6,8,-3]),B=basis([0,0,.5,-1.5,1.5,-.5]);
const fields=rows.map((o,side)=>{
 const data=jets.cuts[side],w=[.01831563,.00973327][side],w2=w*w*(1-1e-10);
 const whi=[.018316,.009734][side];
 const D=[.000712,.000128][side],dm=[.000698,.0001255][side],gamma=data.gamma;
 const [v,a,aa,pt,,qtt]=data.raw[2];const T=aa/dm,m=data.mean;
 const DU=1.00001*T+2.00001*gamma*.002218,DM=1.00001*m+2.00001*gamma*.500802;
 if(o.oldTraceInput+DU>=.00296745)throw Error('new cap input outside domain');
 const newCapChange=1.03*D*(.529*DU+1.002*DM)+2.00001*gamma*.00201;
 const dp=bound(newCapChange+o.normalMismatch),gap1=bound(dp+pt);
 const p=o.oldSlopeUpper,ang=o.oldThetaUpper,mix=o.oldMixedUpper;
 const dc=bound((aa+1.002*dp)/w2+2.01*gamma*50);
 const cmin=o.angularPivotLower-dc;
 if(!(cmin>.1&&p<.01&&ang<.001&&mix<10))throw Error('positive cap pivot');
 const dmix=bound((3*dp/(Math.E*(Math.log(1.04)-radius))+1.002*a)/w2+2.01*gamma*mix);
 const dW=bound(2*v+((2*p+dp)*dp+(2*ang+a)*a+2.01*gamma*(p*p+ang*ang))/w2);
 // Original real F is below 1.884828e-9. Its strip at .07158 costs .052249.
 function qdelta(r){
  const f=bound((1.884828e-9)**(1-r/.07158)*.052249**(r/.07158));
  const dx=bound((f+(2*mix+dmix)*dmix+2.478*dW+2.01*gamma*2.478*8.7+9*dc)/cmin);
  return bound(1.002*dp+qtt+whi**2*(2.01*gamma*10+dx));
 }
 const qr=qdelta(0),qw=qdelta(radius);
 function sizes(s,ql){
  const ph=[1,3/(Math.E*(Math.log(1.04)-s)),(6/(Math.E*(Math.log(1.04)-s)))**2];
  const qh=[1,3/(radius-s),18/(radius-s)**2];
  function jet(i,j){return bound(width**(1-i)*A[i]*gap1*ph[j]+width**(2-i)*B[i]*(j?qw:ql)*qh[j]);}
  const wmin=w*(1-2*width-1e-10),iw=1/wmin,iu=1.003;
  const z=jet(0,0),p=jet(1,0),a=jet(0,1);
  return [z,iw*p,iw*a,iw**2*(jet(2,0)+iu*p),iw**2*(jet(1,1)+iu*a),
          iw**2*(jet(0,2)+iu*p),iw**2*p,iw**2*a].map(bound);
 }
 const real=sizes(0,qr),strip=sizes(acoustic,qw),h1=bound(Math.sqrt(width)*Math.hypot(real[0],whi*real[1],whi*real[2]));
 return {originalNormalMismatch:o.normalMismatch,oldTrace:o.oldTraceInput,cmin,newCapChange,gap1,qr,qw,real,strip,h1};
});
const h1=bound(Math.hypot(...fields.map(a=>a.h1)));
console.log(JSON.stringify({weight:1.04,width,radius,fields,h1,rawChange:bound(2.1*h1)}));
