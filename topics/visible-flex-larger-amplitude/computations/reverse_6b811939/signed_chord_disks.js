'use strict';
function point(e,t,x,y){
 if(!(e===1||e===-1))throw Error('determinant sign');
 const lam=t+(e<0?2:0),a=Math.sqrt(e*(1+lam)/(1-lam)),b=e/a,sg=a+b,
 p=e>0?2*Math.sqrt(2)/3:0,q=0,d=x*x+y*y,k=1-e*d,h=a*x*x+b*y*y,W=1-sg*h,T=[a*x,b*y];
 if(!(W>0&&k>0&&sg>0))throw Error('chart invalid');
 const A=2*(1-e*d/3),o=[p*(1-lam),q*(1+lam),-4/(3*sg)],R=Math.sqrt(W),
 X=[A*x-4*h*T[0]/3-o[0],A*y-4*h*T[1]/3-o[1],4*W*R/(3*sg)],
 U=[2*k-4*T[0]*T[0],-4*T[0]*T[1],-4*R*T[0]],V=[-4*T[0]*T[1],2*k-4*T[1]*T[1],-4*R*T[1]],
 N=[2*R*T[0]/k,2*R*T[1]/k,1-2*(T[0]*T[0]+T[1]*T[1])/k],dot=(a,b)=>a.reduce((v,u,i)=>v+u*b[i],0),
 AX=2*x+(2*e/3)*(x*x*x-3*x*y*y),AY=2*y+(2*e/3)*(y*y*y-3*x*x*y),AZ=2*(x*x-y*y),
 v0=A*A*d/2-4*d/3+2/(9*e)*(1-lam*lam)-4*lam*(x*x-y*y)/3,
 v=v0-(o[0]*(X[0]+o[0])+o[1]*(X[1]+o[1]))+(o[0]*o[0]+o[1]*o[1])/2;
 return {v:dot(X,X)/2,formula:v,X,U,V,N,support:dot(X,N),duDirection:p*AX-q*AY-2*AZ/3,c:p*p+q*q-4/(9*e),gram:Math.max(Math.abs(dot(U,U)-4*k*k),Math.abs(dot(V,V)-4*k*k),Math.abs(dot(U,V)))};
}
function run(nr=32,nq=64,nt=9){return [1,-1].map(e=>{let gram=0,identity=0,chord=0,lo=Infinity,duError=0;for(let i=0;i<=nr;i++)for(let j=0;j<nq;j++){const x=.01*i/nr*Math.cos(2*Math.PI*j/nq),y=.01*i/nr*Math.sin(2*Math.PI*j/nq),a=point(e,-.25,x,y),b=point(e,.25,x,y),p0=point(e,-.25,0,0),p1=point(e,.25,0,0);
 duError=Math.max(duError,Math.abs((b.v-a.v-p1.v+p0.v)*2-a.duDirection));
 for(let h=0;h<nt;h++){const t=h/(nt-1),p=point(e,-.25+.5*t,x,y);gram=Math.max(gram,p.gram);identity=Math.max(identity,Math.abs(p.v-p.formula));chord=Math.max(chord,Math.abs(p.v-((1-t)*a.v+t*b.v-p.c*.25*t*(1-t)/2)));lo=Math.min(lo,p.support);}}
 return {e,nr,nq,nt,cPerLambda:4/9,cPerNormalizedTime:1/9,gram,identity,chord,duError,minSupport:lo};});}
module.exports={point,run};if(require.main===module)console.log(JSON.stringify(run()));