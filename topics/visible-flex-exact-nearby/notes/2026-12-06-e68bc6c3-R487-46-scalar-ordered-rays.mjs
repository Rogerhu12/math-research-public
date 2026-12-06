import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {materialTrial} from './2026-12-06-e68bc6c3-R487-46-scalar-optics.mjs';
function rationalRay(K,T,lambda,feet,p,nper){
 const R=K.mesh(T.data.gamma,T.data.c).R,L=2*Math.PI/3,q=feet.length,origin=[0];
 for(const r of R)origin.push(origin.at(-1)+r.dt);
 const root=[];
 for(let i=0;i<R.length;i++){const r=R[i],a=r.at(0),b=r.at(1);if(a.k*b.k<0){let lo=0,hi=1;for(let j=0;j<53;j++){const m=(lo+hi)/2;if(r.at(m).k*a.k>0)lo=m;else hi=m;}root.push(origin[i]+r.dt*(lo+hi)/2);}else if(a.k===0)root.push(origin[i]);}
 if(root.length!==2)throw Error('Expected exactly two observed roots; use the R487 global certificate independently');
 const [ta,tb]=root,span=tb-ta,mid=(ta+tb)/2,face=(t)=>Math.acos(Math.max(-1,Math.min(1,(mid-t)*2/span))),bounds=[0];
 for(const t of origin)if(t>ta&&t<tb)bounds.push(face(t));bounds.push(Math.PI);
 const rr=feet.map(f=>f*L);
 function profile(t){const x=(t-5.482363676240343)/.717374442700289;if(Math.abs(x)>=1)return [0,0,0];const d=.717374442700289,s=1-x*x,h=Math.exp(1-1/s),p=-2*x/(s*s*d);return [h,h*p,h*(p*p-(2+6*x*x)/(s*s*s*d*d))];}
 function stage(y){
  const t=mid-(span/2)*Math.cos(y),jac=(span/2)*Math.sin(y);let lo=0,hi=R.length;while(lo+1<hi){const m=(lo+hi)>>1;if(origin[m]<=t)lo=m;else hi=m;}const row=R[lo],s=Math.max(0,Math.min(1,(t-origin[lo])/row.dt)),r=row.at(s),[h,h1,h2]=profile(t),w=r.w*Math.exp(lambda*h),u=r.u+lambda*h1,k=r.k-lambda*h2,co=T.coefficients(lo,s),n=co.length-1,buf=new Float64Array(5*(n+1));for(let j=0;j<=n;j++){const m=3*j,v=co[j],id=5*j;buf[id]=v[0];buf[id+1]=v[1];buf[id+2]=-m*v[0];buf[id+3]=-m*m*v[0];buf[id+4]=-m*v[1];}
  return {jac,w2:w*w,u,k,buf,n};
 }
 function speed(state,x){
  const {jac,w2,u,k,buf,n}=state,cs=Math.cos(3*x),sn=Math.sin(3*x);let v=buf[0],p=buf[1],vt=0,vtt=0,pt=0,cn=1,si=0;
  for(let i=1;i<=n;i++){const nx=cn*cs-si*sn;si=si*cs+cn*sn;cn=nx;const j=5*i;v+=buf[j]*cn;p+=buf[j+1]*cn;vt+=buf[j+2]*si;vtt+=buf[j+3]*cn;pt+=buf[j+4]*si;}
  const C=vtt+u*p-w2,M=pt-u*vt,D=2*w2*v-p*p-vt*vt;
  if(C>=0||D<=0||k>1e-9)throw Error('optical chart invalid');
  return jac*(-M+Math.sqrt(Math.max(0,-k*D)))/C;
 }
 let prev=stage(0);
 for(let k=0;k<bounds.length-1;k++)for(let s=0;s<nper;s++){const d=(bounds[k+1]-bounds[k])/nper,y=bounds[k]+s*d,half=stage(y+d/2),end=stage(y+d);for(let i=0;i<q;i++){const x=rr[i],a=speed(prev,x),b=speed(half,x+d*a/2),c=speed(half,x+d*b/2),e=speed(end,x+d*c);rr[i]+=d*(a+2*b+2*c+e)/6;}prev=end;}
 const ray=j=>rr[(j%q+q)%q]+L*Math.floor(j/q),defect=rr.map((_,i)=>(ray(i)+ray(-i-p))/L);
 return {p,q,nper,root,rawSignedGaps: defect,rangeOfSignedGaps:[Math.min(...defect),Math.max(...defect)],feet,plusEndpointInTurns:rr.map(x=>x/L)};
}
export {rationalRay};
export async function observeOrdered(nper=8){
 const {K,T}=await materialTrial(),record=JSON.parse(await readFile(new URL('./2026-12-06-e68bc6c3-R487-46-scalar-ordered-feet.json',import.meta.url),'utf8'));
 return record.cases.map(c=>rationalRay(K,T,c.lambda,c.feet,c.p,nper));
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(await observeOrdered(Number(process.argv[2]||8))));
