// Principal transfer for u''+n^2 x u=0. Columns and derivatives are in the physical x variable.
const airyThreshold=18,g=5/36,splitter=134217729;
function twoProduct(a,b){
 const p=a*b,as=splitter*a,bs=splitter*b,ah=as-(as-a),bh=bs-(bs-b),al=a-ah,bl=b-bh;
 return [p,((ah*bh-p)+ah*bl+al*bh)+al*bl];
}
function addDouble(a,b){
 const s=a[0]+b[0],z=s-a[0],e=(a[0]-(s-z))+(b[0]-z)+a[1]+b[1],v=s+e;
 return [v,e-(v-s)];
}
function timesDouble(a,b){const p=twoProduct(a[0],b);return addDouble(p,[a[1]*b,0]);}
function divideDouble(a,b){
 const hi=a[0]/b,p=twoProduct(hi,b),rem=addDouble(a,[-p[0],-p[1]]);
 return addDouble([hi,0],[(rem[0]+rem[1])/b,0]);
}
function regular(n,x){
 if(x===0)return [1,0,0,1];
 const q=-(n*x)*(n*x)*x;
 function column(offset){
  let sum=[1,0],der=[offset,0],term=[1,0];
  for(let k=1;k<=64;k++){
   const m=3*k+offset;
   term=divideDouble(timesDouble(term,q),m*(m-1));
   sum=addDouble(sum,term);der=addDouble(der,timesDouble(term,m));
   if(k>=32&&Math.abs(term[0])<1e-33)break;
  }
  return [(sum[0]+sum[1])*(offset?x:1),(der[0]+der[1])*(offset?1:1/x)];
 }
 const f=column(0),h=column(1);
 return [f[0],h[0],f[1],h[1]];
}
function outgoing(n,x,t,phase){
 let pr=1,pi=0,dpr=0,dpi=0,v=1;
 for(let k=1;k<=35;k++){
  v*=((k-1)*k+g)/(2*k*t);
  const r=(k&3)===0?v:(k&3)===2?-v:0,i=(k&3)===3?v:(k&3)===1?-v:0;
  pr+=r;pi+=i;dpr-=k*r/t;dpi-=k*i/t;
  if(v<5e-18)break;
 }
 const co=Math.cos(phase),si=Math.sin(phase),w=x**.25,a=(co*pr-si*pi)/w,b=(si*pr+co*pi)/w,
  dr=dpr-pi,di=dpi+pr;
 return [a,b,n*w*(co*dr-si*di)-a/(4*x),n*w*(si*dr+co*di)-b/(4*x)];
}
function between(a,b){
 const det=a[0]*a[3]-a[1]*a[2];
 return [(b[0]*a[3]-b[1]*a[2])/det,(b[1]*a[0]-b[0]*a[1])/det,
         (b[2]*a[3]-b[3]*a[2])/det,(b[3]*a[0]-b[2]*a[1])/det];
}
function product(a,b){return [a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];}
export function airyPrincipalStep(n,l,r){
 if(!(n>0&&l>=0&&r>=l))throw Error('Airy wave clock domain');
 if(l===r)return [1,0,0,1];
 const s=Math.sqrt(l),t=Math.sqrt(r),tl=2*n*l*s/3,tr=2*n*r*t/3,
  high=(a,b)=>{const sa=Math.sqrt(a),sb=Math.sqrt(b),dt=2*n/3*(b-a)*(a+sa*sb+b)/(sa+sb);
   return between(outgoing(n,a,2*n*a*sa/3,0),outgoing(n,b,2*n*b*sb/3,dt));};
 if(tr<=airyThreshold)return between(regular(n,l),regular(n,r));
 if(tl>=airyThreshold)return high(l,r);
 const middle=(1.5*airyThreshold/n)**(2/3);
 return product(high(middle,r),between(regular(n,l),regular(n,middle)));
}
