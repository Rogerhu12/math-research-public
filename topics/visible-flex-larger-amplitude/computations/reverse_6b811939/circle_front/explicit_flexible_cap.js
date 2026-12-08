'use strict';
// K0 is the true pole curvature. In principal axes E=diag(a,1/a) and det E=1.
function point(a,x,y,K0=1){
 if(!(a>0&&K0>0))throw Error('positive pole shape required');
 const K=Math.sqrt(K0),e=[a,1/a],t=[a*x,y/a],q=[x,y],d=x*x+y*y,k=1-d,g=t[0]**2+t[1]**2,W=k-g,tr=e[0]+e[1],h=t[0]*x+t[1]*y;
 if(!(W>0))throw Error('point outside regular elliptic patch');
 const s=Math.sqrt(W),F=[0,1].map(i=>2/K*((1-d/3)*q[i]-2*t[i]*h/3));
 F.push(4/(3*K*tr)*Math.expm1(1.5*Math.log1p(-tr*h)));
 const normal=[2*s*t[0]/k,2*s*t[1]/k,1-2*g/k],X=[],N=[];
 for(let j=0;j<2;j++){const dt=[j===0?e[0]:0,j===1?e[1]:0],dk=-2*q[j],dg=2*t[j]*e[j],ds=(dk-dg)/(2*s),D=[0,1].map(i=>2/K*(k*Number(i===j)-2*t[i]*t[j]));
 D.push(-4*s*t[j]/K);X.push(D);N.push([0,1].map(i=>2*((ds*t[i]+s*dt[i])/k-s*t[i]*dk/(k*k))).concat(-2*(dg/k-g*dk/(k*k))));}
 const dot=(a,b)=>a.reduce((s,z,i)=>s+z*b[i],0),g0=4*k*k/K0,b=X.map(v=>N.map(w=>dot(v,w)/g0)),H=(b[0][0]+b[1][1])/2,del=Math.hypot((b[0][0]-b[1][1])/2,(b[0][1]+b[1][0])/2);
 return {F,N:normal,X,dN:N,K:K0/k**4,shape:b,principal:[H-del,H+del],gramError:Math.max(Math.abs(dot(X[0],X[0])/g0-1),Math.abs(dot(X[0],X[1])/g0),Math.abs(dot(X[1],X[1])/g0-1))};
}
function rim(a,y,Q=256,K0=1){const t=2/Math.sqrt(K0)*(y-y**3/3),r=2*y*(1-y*y)/Math.sqrt(K0),p=(1-3*y*y)/(1-y*y),K=K0/(1-y*y)**4,records=[];
 for(let j=0;j<Q;j++){const q=2*Math.PI*j/Q,c=Math.cos(q),s=Math.sin(q),z=point(a,y*c,y*s,K0),h=2*(1-y*y)/Math.sqrt(K0),U=z.X[0].map((v,i)=>(c*v+s*z.X[1][i])/h),T=z.X[0].map((v,i)=>(-s*v+c*z.X[1][i])/h),b=z.shape,l=b[0][0]*c*c+2*b[0][1]*c*s+b[1][1]*s*s,n=b[0][0]*s*s-2*b[0][1]*c*s+b[1][1]*c*c,m=c*s*(b[1][1]-b[0][0])+(c*c-s*s)*b[0][1];records.push({q,X:z.F,U,T,N:z.N,l,m,n,K,jet:{tt:U.map((_,i)=>-l*z.N[i]),tq:T.map((v,i)=>p*v-r*m*z.N[i]),qq:U.map((v,i)=>-r*p*v-r*r*n*z.N[i])}});}
 return {t,r,p,K,records};}
function scan(a,y,nr=96,nq=160){const w=rim(a,y,nq);let gram=0,C=0,d0=0,where=[],maxXY=0;const cloud=[];
 for(let i=0;i<=nr;i++)for(let j=0;j<=nq/4;j++){const t=y*i/nr,q=2*Math.PI*j/nq,v=point(a,t*Math.cos(q),t*Math.sin(q));gram=Math.max(gram,v.gramError);const c=v.principal[1];if(c>C){C=c;where=[t,q];}d0=Math.max(d0,Math.hypot(...v.F));maxXY=Math.max(maxXY,Math.hypot(v.F[0],v.F[1]));cloud.push(v.F);}
 const X=w.records[0].X,Y=w.records[nq/4].X,mark=Math.abs(Y[1]-X[0]),axisLower=Math.max(2*maxXY,d0),targetC=10/(5*mark),cap2Rupper=2*w.t;
 // The three collinear paired marks and a pole allow the R1364 five-mark formula only after its height/axis hypotheses.
 return {a,y,t:w.t,r:w.r,p:w.p,K:w.K,minW:1-y*y*(1+Math.max(a,1/a)**2),Cexact:Math.max(a,1/a)/((1-y*y)**2*Math.sqrt(1-y*y*(1+Math.max(a,1/a)**2))),C,where,gram,X,Y,mark,Dmax:5*mark,DcapLower:axisLower,sampleCentered2R:2*d0,DcapUpper:cap2Rupper,markC:mark*C,capBudgetLower:C*axisLower,targetC};}
function rationalCertificate(){
 const denominator=38151n**4n*8567n,numerator=16n*40000n**5n;
 const checks={
  curvatureAbove95013Over10000:numerator*10000n**2n>95013n**2n*denominator,
  curvatureBelow95014Over10000:95014n**2n*denominator>numerator*10000n**2n,
  curvatureTimesMaterialGapAboveTwo:numerator*81097140n**2n>4n*denominator*384000000n**2n
 };
 if(Object.values(checks).some(v=>!v))throw Error('fixed-word rational inequality failed');
 return {word:{K0:1,a:4,radiusNumerator:43,radiusDenominator:200},checks};
}
module.exports={point,rim,scan,rationalCertificate};
if(require.main===module){const [a=1.8,y=.43,nr=96,nq=160]=process.argv.slice(2).map(Number);console.log(JSON.stringify({...scan(a,y,nr,nq),fixedRational:rationalCertificate()}));}