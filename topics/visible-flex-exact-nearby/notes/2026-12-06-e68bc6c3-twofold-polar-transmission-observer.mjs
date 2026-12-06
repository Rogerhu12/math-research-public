import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';

// Observe only two polar rings of the previously archived 18-mode field.
const prefix='2026-12-06-e68bc6c3-';
function dependency(name,blob) {
  const data=readFileSync(new URL(prefix+name,import.meta.url));
  const actual=createHash('sha1').update('blob '+data.length+'\0').update(data).digest('hex');
  if(actual!==blob)throw new Error(name+' changed from the archived trial');
  return data.toString('utf8');
}
const hs=dependency('amplitude-twofold-fourth-order-closed-image-and-ray-return.mjs','8bbf7ec15fe7fe848d16b6cfa9b34f15614062de');
const original=dependency('amplitude-twofold-whole-sphere-resonant-branch.mjs','a20945b828d7421753e8bf3eefcfcbef304711bc');
const seed=JSON.parse(dependency('amplitude-twofold-regular-18-mode-seed.json','0f4e90bc723c6070d970f2a3f8cd048522d08351'));
const mesh=new Function('original',hs.slice(hs.indexOf('const MOD=2;'),hs.indexOf('const cfg='))+';return F.mesh')(original);
const decoded=new Function('Buffer',hs.slice(hs.indexOf('function decoded('),hs.indexOf("if(process.argv[2]==='check-seed'"))+';return decoded')(Buffer);
const {c,v}=decoded(seed),{R}=mesh(v.gamma,c);
for(const [side,i,ring] of [['start',0,R[0].at(0)],['end',v.Z.length-1,R.at(-1).at(1)]]){
  const q2=v.eps*v.Z[i][0],q4=v.eps*v.Z[i][1];
  const u=Math.abs(ring.u),curvatureRatio=ring.k/(1-u*u),h=Math.hypot(1,q2);
  const radialCorrection=q2*(curvatureRatio-1-(u-1)*q2*q2-2*h*q4)/(2+q2*q2);
  const t=Math.abs(q2)/(1+h),s=2*t/(1-t);
  const relativeNorm=2*s+(1+s)*2*t*t/(1-t*t);
  console.log(JSON.stringify({side,w:ring.w,u,curvatureRatio,q2,q4,
    outwardMixedMinusAngular:radialCorrection,relativeNorm,
    inverseNormUpper:1/(1-relativeNorm)}));
}
