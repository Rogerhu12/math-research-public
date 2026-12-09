// The original q=157 marked value, primitive character J(5)=1 in Z/13.
const q=157,p=13,I=28,d=219,a=11,b=-6;
const mod=(n,l=q)=>(n%l+l)%l;
const residue=n=>mod(n,p);
const log=new Int16Array(q).fill(-1);
for(let j=0,x=1;j<156;j++,x=mod(5*x))log[x]=j;
if(log.slice(1).some(n=>n<0))throw Error("5 must be primitive");
const J=n=>{n=mod(n);if(!n)throw Error("zero angle");return log[n]%p;};
const inv=n=>{let x=1;for(let j=0;j<155;j++)x=mod(x*n);return x;};
const chi=n=>!mod(n)?0:log[mod(n)]%2?-1:1;
const eta=n=>[1,7].includes(mod(n,8))?1:-1;
const zp=mod((14973-37440*I)*inv(mod(121*d)));
const zm=mod((14973+37440*I)*inv(mod(121*d)));
const jf=2*(J(zp)-J(zm));
function Phi(t){
  const x=mod(I*(t+1)),y=mod(t-1);
  if(!chi(x*y))return 0;
  const g=z=>mod(mod(x*x+y*y)**2-4*mod(z*z)*mod(x*x)*mod(y*y));
  return -chi(x*y)*(J(g(zp))-J(g(zm)));
}
let jOld=0,jSingle=0,jNorm=0,jTarget=0,countIdeals=0,openOldWeight=0;
for(let z=1;z*z<d*q*q;z+=2){
  if(z%q===0)continue;
  const m=(d*q*q-z*z)/2;
  let A=0,D=0;
  for(let u=1-2*Math.floor((Math.sqrt(m)+1)/2);u*u<=m;u+=2){
    const vAbs=Math.sqrt(m-u*u);
    if(!Number.isInteger(vAbs)||vAbs%2)continue;
    for(const v of new Set([vAbs,-vAbs])){
      if(mod(u+v,4)!==1)continue;
      const x=u-v,y=u+v, r=mod(u+I*v),s=mod(u-I*v);
      if(!r||!s)throw Error("depletion");
      const t=mod(I*r*inv(s));
      if(chi(t)!==1)throw Error("wrong torus coset");
      const g=j=>mod(mod(x*x+y*y)**2-4*mod(j*j)*mod(x*x)*mod(y*y));
      const raw=-chi(x*y)*(J(g(zp))-J(g(zm)));
      if(residue(Phi(t)-raw))throw Error("physical mark");
      A++; D+=eta(u+v);
      jTarget+=2*Phi(t); countIdeals+=2;
    }
  }
  jOld+=4*(eta(z)*A+(1+eta(z))*D)*J(z);
  jSingle+=4*eta(z)*A*J(z);
  jNorm+=2*eta(m)*A*J(m);
  openOldWeight+=eta(m)*A;
}
const exFull=8*(3*J(35)-J(97)-J(109)-2*J(17));
const exSingle=8*(J(35)+J(97)-2*J(17)-J(109));
const JB=J(75),JC=J(71),N=q+1+2*a;
const vals=[JB,residue(jOld+exFull),residue(3*(jSingle+exSingle)),
 residue(3*(jNorm+exSingle)),residue(4*N*(JB-12*JC)),
 residue(12*N*exSingle+12*N*jNorm+b*jTarget),
 countIdeals,openOldWeight,residue(exFull),residue(exSingle),residue(jTarget)];
if(String(vals)!=="6,6,6,6,0,0,3744,0,11,12,5")throw Error("marked coefficient mismatch");
console.log(JSON.stringify(vals));
