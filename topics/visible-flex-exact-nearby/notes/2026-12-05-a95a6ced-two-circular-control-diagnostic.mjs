// Independent floating-point diagnostic on a different positive meridian, with the same
// frozen donor. This meridian changes the spherical curvature to .008. R395/R412
// shape and primitive-chart estimates therefore do not certify it. The two rows
// below are compared with centers of genuine donor enclosures, whose radii are
// about 5.75e-7. Higher circular rows remain. See R407 for their true intervals.
// At 394 modes, 620 radial cells and 36 iterations, the normalized n=2,4 residuals
// from center are -5.73819e-11 and -1.09906e-10, while n=6,8 give
// +7.72595e-5 and +2.64047e-4. This is neither a root enclosure nor full matching.
import fs from "node:fs";
import crypto from "node:crypto";
const dir=new URL("./",import.meta.url);
function pinned(file,want){
 const raw=fs.readFileSync(new URL(file,dir),"utf8");
 const actual=crypto.createHash("sha1").update("blob "+Buffer.byteLength(raw)+"\0").update(raw).digest("hex");
 if(actual!==want)throw Error("Unexpected source "+file);
 return raw;
}
const spectral=pinned("2026-12-05-a95a6ced-root-moment/gauss-design.mjs","2829d234d917ff2b5672e91f4e971c52e1000554");
const donor=JSON.parse(pinned("2026-12-05-a95a6ced-exact-384-mixed-cap-input.json","3b75d82c71b012eb0ee3f8f76e49a0098efd6f4c"));
const parameters=[0.2799444740415508,0.18510474855877027,7.0966888364102445,13.267029352348793,106.3512543659991,0.547842861058785,0.18563396228002546,0.6968224857416931,0.002,0.22654109979072715,0.008];
const [center,width,linear,quadratic,cubic,shelfCenter,shelfWidth,shelf,lead,blend,floor]=parameters;
function step(x){return x<=0?0:x>=1?1:x**3*(10+x*(-15+6*x));}
function K(y,amplitude){
 const weight=step((y-lead)/blend),tail=1-step((y-center-2.5*width)/(.8*width));
 const base=linear*y+quadratic*y*y+cubic*y**3;
 const inner=floor+amplitude*Math.exp(-(((y-center)/width)**2))*tail*Math.exp(shelf*Math.exp(-(((y-shelfCenter)/shelfWidth)**2)));
 return (1-weight)*base+weight*inner;
}
function rk4(state,h,f){
 const shifted=(w,k)=>state.map((a,i)=>a+w*k[i]);
 const a=f(state),b=f(shifted(h/2,a)),c=f(shifted(h/2,b)),d=f(shifted(h,c));
 return state.map((z,i)=>z+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);
}
function sampleMetric(rootRadius,rootSlope,count,xmax){
 const end=center+3.3*width+.00005;
 function energy(amplitude){
  let z=[rootRadius,rootSlope,0];
  for(let i=0;i<900;i++)z=rk4(z,end/900,([a,v,y])=>[v,-K(y,amplitude)*a,1]);
  return z[1]**2+floor*z[0]**2;
 }
 let lo=.1,hi=9;
 if(!(energy(lo)<1&&energy(hi)>1))throw Error("Energy bracket");
 for(let i=0;i<35;i++){const m=(lo+hi)/2;if(energy(m)<1)lo=m;else hi=m;}
 const amplitude=(hi+lo)/2,pieces=[];
 let state=[rootRadius,rootSlope,0];
 const evolve=([a,v,y])=>[a*v,-K(y,amplitude)*a*a,a];
 for(let i=0;i<=count;i++){
  const [a,v,y]=state,d0=y>=end?Math.sqrt(floor):Math.sqrt(1-v*v)/a;
  pieces.push({a,v,y,d0,d:K(y,amplitude)/(d0*d0)});
  state=rk4(state,xmax/count,evolve);
 }
 return {amplitude,samples:pieces};
}
const h=Function("sampleR395Metric","process",spectral.slice(spectral.indexOf("function highCap"),spectral.indexOf("const o=JSON.parse"))+";return highCap;")(sampleMetric,process);
const m=Number(process.argv[2]||394),N=Number(process.argv[3]||620),iters=Number(process.argv[4]||36);
const o=h(donor.mixedNumerators.map(v=>v/2**52),m,N,iters,0,5,.65,.055,0);
const reference=[-.04726590502636,.0030805108834,-.00137902408322,-.00697527925318];
const observed=reference.map((v,i)=>o.V[i+1]/2-v);
console.log(JSON.stringify({parameters,meridianAmplitude:o.amp,m,N,iters,lastIteration:o.err.at(-1),
 normalizedDifferenceToSelectedDonorCenters:observed,rootModes:o.V.slice(1,17),bulkModes:o.bulk.slice(1,5)}));
