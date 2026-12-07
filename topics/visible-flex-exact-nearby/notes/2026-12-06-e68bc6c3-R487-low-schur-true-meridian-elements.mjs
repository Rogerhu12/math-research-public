import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {I,as,ONE,absTop,upper,add,sub,neg,mul,div,sq,zero,one,two,max,cd}=pairedFieldPrimitives();
const point=n=>[n,n],mx=(x,y)=>cd(x*y,ONE),top=n=>upper(n);
function bandMatrix(n,w){
 const a=new Float64Array(n*(w+1)),error=new Float64Array(n);
 function put(i,j,v){if(i<0||j<0||i>=n||j>=n||i<j)return;const k=i*(w+1)+i-j,mid=(v[0]+v[1])>>1n,number=Number(mid)/2**128,old=a[k];a[k]=old+number;
  const round=(Math.abs(old)+Math.abs(number)+Math.abs(a[k]))*1e-15+1e-32,r=top(v[1]-v[0])+round;
  error[i]+=r;if(i!==j)error[j]+=r;
 }
 return {n,w,a,error,put};
}
export function centralElementAssembly(grid,m,projector,complexBounds=[25,5,200,3000],options={}){
 const commonGrid=options.paidCorrelatedGrid===true;
 const lowerTable=[[3,'.09978614'],[7,'.09877054'],[15,'.09605485'],[31,'.08788556'],[46,'.07691139'],[64,'.05950716'],[80,'.04015801'],[96,'.01715829'],[100,'.01083796'],[106,'.00092966']];
 const lower=commonGrid?lowerTable.find(row=>m<=row[0])?.[1]:'.01348';
 if(!lower)throw Error('unpriced angular range for the common physical grid');
 const ne=grid.length-1,e=m+1,free=options.freeBoundary===true,n=(free?ne+1:ne-1)*e,band=2*e-1,lo=bandMatrix(n,band),hi=bandMatrix(n,band),mass=bandMatrix(n,band),seen=new Uint8Array(ne),
  tail=projector.tailQ128[2*m],eg=BigInt(2*e)*tail,gram=ONE+eg,nu=[3,3,3,3],c0=I(lower)[0],maxima={d:0n,st:0n,tt:0n,V:0n,bd:0n,bt:0n,bv:0n},integrated={d:0n,st:0n,tt:0n,V:0n};
 let minH=1,hmax=0;
 function element(idx,samples){
  if(seen[idx]++)throw Error('duplicate closed finite element '+idx);
  const h=sub(as(grid[idx+1]),as(grid[idx])),hU=h[1],h2=sq(h),invh=div(one,h),ints=[],eps=[],sz=[];
  minH=Math.min(minH,Number(h[0])/2**128);hmax=Math.max(hmax,Number(h[1])/2**128);
  if(commonGrid?hU*1449n>=ONE:hU*(500n+100n*BigInt(m))>ONE)throw Error('not a coercive radial subdivision');
  for(let k=0;k<4;k++){
   let err=0n,mag=0n;const row=samples[k].map(x=>{const y=(x[0]+x[1])>>1n;err=max(err,y-x[0],x[1]-y);mag=max(mag,absTop(x));return point(y);});
   ints.push(projector.project(row,0n,k===1));const ae=mx(eg,as(complexBounds[k])[1]);eps.push(mx(gram,err)+ae);sz.push(mx(gram,mag)+ae);
  }
  const [de,se,ge,ve]=eps,[ds,ss,gs,vs]=sz,M=BigInt(m),kd=de+cd(5n*M*hU*ss,2n*ONE)+cd(h2[1]*(9n*M*M*gs+vs),6n*ONE),kt=se+mx(M*hU,gs),kv=cd(hU*vs,3n*ONE),
   bD=cd(3n*kd*kd,c0),bT=cd(3n*kt*kt,c0),bV=cd(3n*kv*kv,c0),scale=(x,j)=>mul(I(j),x),hal=x=>div(x,two),H=ints;
  for(const [key,val] of [['d',de],['st',se],['tt',ge],['V',ve],['bd',bD],['bt',bT],['bv',bV]]){maxima[key]=max(maxima[key],val);if(key in integrated)integrated[key]+=mx(hU,val);}
  const left=(free?idx:idx-1)*e,right=left+e;for(let i=0;i<e;i++)for(let j=0;j<e;j++){
   const dif=Math.abs(i-j),sum=i+j,D=hal(add(H[0][dif],H[0][sum])),A=hal(add(H[3][dif],H[3][sum])),
    C=add(A,hal(scale(sub(H[2][dif],H[2][sum]),9*i*j))),
    B=(k,l)=>hal(scale(add(H[1][k+l],scale(H[1][Math.abs(k-l)],Math.sign(l-k))),-3*l)),bij=B(i,j),bji=B(j,i),
    mix=hal(add(bij,bji)),asym=hal(sub(bij,bji)),off=neg(asym),inner=i===j?(i?hal(one):one):zero;
   const apply=(out,errorD,errorT,errorV,sg)=>{
    const kinetic=mul(invh,add(neg(D),mul(inner,point(BigInt(sg)*errorD)))),
     pot=add(neg(C),mul(inner,point(BigInt(sg)*(BigInt(9*i*i)*errorT+errorV)))),diag=div(mul(h,pot),I(3)),cross=div(mul(h,pot),I(6));
    out.put(left+i,left+j,add(add(kinetic,mix),diag));out.put(right+i,right+j,add(sub(kinetic,mix),diag));
    out.put(right+i,left+j,add(add(neg(kinetic),off),cross));
   };
   apply(lo,de+se+bD,ge+se+bT,ve+bV,-1);apply(hi,de+se,ge+se,ve,1);
   if(i===j){const d=mul(inner,invh),v=mul(mul(h,inner),I(1+9*i*i)),diag=div(v,I(3)),cross=div(v,I(6));mass.put(left+i,left+i,add(d,diag));mass.put(right+i,right+i,add(d,diag));mass.put(right+i,left+i,sub(cross,d));}
  }
  return {bubble:max(bD,bT,bV),c0};
 }
 function finish(){if(seen.some(x=>x!==1))throw Error('incomplete cell coverage');return {lo,hi,mass,minH,hmax,n,e,ne,maxima:Object.fromEntries(Object.entries(maxima).map(([k,v])=>[k,upper(v)])),integrated:Object.fromEntries(Object.entries(integrated).map(([k,v])=>[k,upper(v)]))};}
 return {element,finish};
}
export function locationInFixedGrid(grid,l,r){let a=0,b=grid.length-1;while(b-a>1){const m=(a+b)>>1;if(grid[m]<=l)a=m;else b=m;}if(grid[a]>l||grid[a+1]<r)throw Error('trial subpanel crossed finite element');return a;}
export function midpointInertia(physical,mass,shift){
 const {n,w,a}=physical,s=w+1,M=mass.a,L=new Float64Array(a.length),D=new Float64Array(n),err=new Float64Array(n);let minus=0,minPivot=Infinity,maxPivot=0;
 for(let i=0;i<n;i++){const lo=Math.max(0,i-w),off=i*s;
  for(let j=lo;j<=i;j++){let u=a[off+i-j]-shift*M[off+i-j];
   for(let k=lo;k<j;k++)u-=L[off+i-k]*D[k]*L[j*s+j-k];
   if(i===j){D[i]=u;L[off]=1;minPivot=Math.min(minPivot,Math.abs(u));maxPivot=Math.max(maxPivot,Math.abs(u));if(u<0)minus++;if(!Number.isFinite(u)||u===0)throw Error('invalid trial pivot at '+i);}
   else L[off+i-j]=u/D[j];
  }}
 for(let i=0;i<n;i++){const lo=Math.max(0,i-w),off=i*s;
  for(let j=lo;j<=i;j++){const x=a[off+i-j]-shift*M[off+i-j];let r=x,total=Math.abs(a[off+i-j])+Math.abs(shift*M[off+i-j]);
   for(let k=lo;k<=j;k++){const y=L[off+i-k]*D[k]*L[j*s+j-k];r-=y;total+=Math.abs(y);}
   const p=Math.abs(r)+(w+9)*4e-16*total+1e-280;err[i]+=p;if(i!==j)err[j]+=p;
  }}
 let errorUpper=0;for(let i=0;i<n;i++)errorUpper=Math.max(errorUpper,(err[i]+physical.error[i]+Math.abs(shift)*mass.error[i])*(1+1e-12)+1e-28);
 return {minus,minPivot,maxPivot,errorUpper};
}
export function certifyCentralDirichlet(system,gaps=[.003,.001,.0003,.0001,.00003,.00001,0]){
 const out=[];for(const a of gaps){const L=midpointInertia(system.lo,system.mass,2*a),H=midpointInertia(system.hi,system.mass,-2*a),massLower=system.minH*(1-1e-14)/6,valid=a>0&&Math.max(L.errorUpper,H.errorUpper)<a*massLower;
  out.push({a,negativeLowerEnvelope:L.minus,negativeUpperEnvelope:H.minus,roundLower:L.errorUpper,roundUpper:H.errorUpper,lumpedMassLower:massLower,pivots:[L.minPivot,H.minPivot],inertiaRoundPaid:valid,gapCertified:valid&&L.minus===H.minus});if(out.at(-1).gapCertified)break;
 }
 return out;
}
