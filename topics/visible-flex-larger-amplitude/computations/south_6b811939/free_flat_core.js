'use strict';
/* A true Euclidean-material polar cap in D2, parameterized by its two convex
 * height functions on the opposed x and y strips. The primitive profile is
 * explicitly polynomial on every cut piece. No elliptic or Hu solve inside.
 */
function choose(n,k){let a=1;for(let i=1;i<=k;i++)a*=((n-i+1)/i);return a;}
function integralRoll(x,rho,cut,j,d){
 const b=rho*(1-cut),t=(Math.abs(x)-rho*cut)/b;if(t<=0)return [0,0,0];
 const y=Math.min(t,1),coef=choose(d,j),cc=y*y*coef*y**j*(1-y)**(d-j);
 let v=0,w=0;for(let i=0;i<=d-j;i++){let a=coef*choose(d-j,i)*(i%2?-1:1),p=2+i+j;
   v+=a*y**(p+1)/(p+1);w+=a*y**(p+2)/((p+1)*(p+2));}
 let u=t-y;return [b*b*(w+u*v+cc*u*u/2),Math.sign(x)*b*(v+cc*u),cc];}
function rollBasisJet(r,q,input,axis,j,d){
 const c=Math.cos(q),s=Math.sin(q),dx=axis==='x'?c:s,dq=axis==='x'?-s:c,cut=axis==='x'?input.a:Math.sqrt(1-input.a**2);
 let [V,S,G]=integralRoll(r*dx,input.rho,cut,j,d);
 return [V,S*dx,r*S*dq,G*dx*dx,S*dq+r*G*dx*dq,r*r*G*dq*dq-r*S*dx];}


function sumProfile(x,rho,cut,v){
 let ret=[0,0,0];for(let j=0;j<v.length;j++){
   let a=integralRoll(x,rho,cut,j,v.length-1);for(let k=0;k<3;k++)ret[k]+=v[j]*a[k];}
 return ret;
}
function primitive(f,lo,hi,N=4){
 const x=[.09501250983763744,.2816035507792589,.4580167776572274,.6178762444026437,
 .755404408355003,.8656312023878318,.9445750230732326,.9894009349916499],
 w=[.1894506104550685,.1826034150449236,.16915651939500254,.14959598881657673,
 .12462897125553387,.09515851168249278,.06225352393864789,.027152459411754095];
 let s=0;for(let i=0;i<N;i++){let h=(hi-lo)/(2*N),c=lo+(2*i+1)*h;for(let j=0;j<8;j++)s+=h*w[j]*(f(c-h*x[j])+f(c+h*x[j]));}return s;
}
function disk(rho,cut,controlX,controlY=[],N=4){
 if(!(rho>0&&cut>0&&cut<1&&N>=1))throw Error('disk/cut/precision');
 let cutY=Math.sqrt(1-cut*cut);
 for(let [a,v] of [[cut,controlX],[cutY,controlY]]){
   if(v.some(c=>!Number.isFinite(c)||c<0))throw Error('nonconvex physical profile');
   if(v.length&&rho*(1-a)*Math.max(...v)/3>=1)throw Error('cannot certify upward immersion');}
 function curve(x,a,v){
   const [F,p,pp]=sumProfile(x,rho,a,v),k=pp/Math.sqrt(1-p*p),e=a*rho,ab=Math.abs(x);
   let X=ab<=e?x:Math.sign(x)*(e+primitive(y=>{let Y=sumProfile(y,rho,a,v)[1];return Math.sqrt(1-Y*Y);},e,ab,N));
   return {F,p,pp,X,k,c:Math.sqrt(1-p*p)};}
 function world(r,q){
   if(r<0||r>rho*(1+1e-14))throw Error('outside material disk');
   const c=Math.cos(q),s=Math.sin(q),x=curve(r*c,cut,controlX),y=curve(r*s,cutY,controlY);
   const X=[x.X,y.X,x.F+y.F],A=[x.c,0,x.p],B=[0,y.c,y.p];
   const sum=(a,b,u,v)=>a.map((x,i)=>u*x+v*b[i]),
     T=sum(A,B,c,s),L=sum(A,B,-s,c),norm=[-x.p*y.c,-x.c*y.p,x.c*y.c],
     ll=x.k*c*c+y.k*s*s,mm=(y.k-x.k)*c*s,nn=x.k*s*s+y.k*c*c;
   const scale=(a,t)=>a.map(v=>v*t);
   return {X,T,L,norm,II:[ll,mm,nn],Xr:T,Xq:scale(L,r),Xrr:scale(norm,ll),
    Xrq:sum(L,norm,1,r*mm),Xqq:sum(T,norm,-r,r*r*nn)};
 }
 return {rho,cut,cutY,radiusFlat:rho*Math.min(controlX.length?cut:1,controlY.length?cutY:1),
   curvatureUpper:Math.max(0,...[[cut,controlX],[cutY,controlY]].map(([a,v])=>{
    let k=Math.max(0,...v);return k/Math.sqrt(1-(rho*(1-a)*k/3)**2);})),world};
}
module.exports={disk,integralRoll,rollBasisJet,sumProfile};
