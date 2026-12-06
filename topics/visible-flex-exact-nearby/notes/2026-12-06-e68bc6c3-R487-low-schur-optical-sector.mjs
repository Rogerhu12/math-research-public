export function physicalOpticalGrid(P,outCoef,N=512,sub=3){
 const L=2*Math.PI/3,a=P.state.warp,X=(1+a*a)/(1-a*a),Y=2*a/(1-a*a),t0=P.times[P.mid??467],metric=P.metric;let l=t0,r=metric.northJoin;
 for(let j=0;j<65;j++){const t=(l+r)/2;if(metric.at(t).k<0)l=t;else r=t;}const turn=(l+r)/2;
 function H(t){let s=t;for(let j=1;j<=outCoef.length;j++)s+=outCoef[j-1]*Math.sin(3*j*t);return s;}
 function invH(x){let a=x-.15,b=x+.15;for(let j=0;j<42;j++){let t=(a+b)/2;if(H(t)<x)a=t;else b=t;}return (a+b)/2;}
 function field(t){let i=0,b=P.times.length-1;while(b-i>1){const m=(i+b)>>1;if(t>=P.times[m])i=m;else b=m;}const f=(t-P.times[i])/(P.times[i+1]-P.times[i]),cf=P.trial.coefficients(i,f),m=metric.at(t),w2=m.w*m.w;
  return theta=>{const c=Math.cos(3*theta),s=Math.sin(3*theta),z=1+a*a-2*a*c,cy=((1+a*a)*c-2*a)/z,sy=((1-a*a)*s)/z,J=3*(X+Y*cy),JJ=-3*Y*sy*J;
   let C=1,S=0,v=0,p=0,vy=0,vyy=0,py=0;for(let j=0;j<cf.length;j++){const x=cf[j][0],y=cf[j][1];v+=x*C;p+=y*C;vy-=j*x*S;vyy-=j*j*x*C;py-=j*y*S;const c1=C*cy-S*sy,s1=C*sy+S*cy;C=c1;S=s1;}
   const va=J*vy,btt=(J*J*vyy+JJ*vy+m.u*p)/w2-1,bst=(J*py-m.u*va)/w2,W=2*v-(p*p+va*va)/w2,K=m.k/w2;
   return {speed:(-bst-Math.sqrt(Math.max(0,-K*W)))/btt,h:Math.sqrt(Math.max(0,-K))/W};};
 }
 const gs=Array.from({length:N},(_,i)=>i*L/N),seeds=gs.map(invH),T=t=>1-Math.sqrt(Math.max(0,(turn-t)/(turn-t0))),tt=x=>turn-(turn-t0)*(1-x)**2;
 const cuts=Array.from(new Set([t0,turn,...P.times,...P.metric.pieceBreaks.map(x=>x+P.metric.southJoin)].filter(t=>t>=t0&&t<=turn))).sort((a,b)=>a-b),gr=[0];
 for(let k=0;k<cuts.length-1;k++){const x=T(cuts[k]),y=T(cuts[k+1]),m=Math.max(1,Math.ceil((y-x)*128*sub));for(let j=1;j<=m;j++)gr.push(x+(y-x)*j/m);}
 const dat=new Map();function sheet(x){if(!dat.has(x)){const f=field(tt(x)),q=2*(turn-t0)*(1-x);dat.set(x,theta=>q*f(theta).speed);}return dat.get(x);}
 function flow(seed,sg){let v=seed.slice();for(let i=sg>0?0:gr.length-1;sg>0?i<gr.length-1:i>0;i+=sg){const x=gr[i],y=gr[i+sg],d=y-x,f=sheet(x),g=sheet((x+y)/2),h=sheet(y);for(let j=0;j<N;j++){const t=v[j],k=f(t),b=g(t+d*k/2),c=g(t+d*b/2),a=h(t+d*c);v[j]=t+d*(k+2*b+2*c+a)/6;}}return v;}
 const alpha=flow(gs,1).map(H),theta=flow(seeds,-1),fm=field(t0);return {N,sub,turn,mid:t0,panels:gr.length-1,alpha,theta,hTheta:gs.map(t=>fm(t).h),hAlpha:theta.map(t=>fm(t).h)};
}
export function orthogonalOpticalHead(M,k,g){
 const e=M+1,n=2*e+4,b=2*k+6,U=Array.from({length:n},()=>Array(b).fill(0)),N=g.N,L=2*Math.PI/3,ds=j=>(1+9*j*j)**.25,co=(j,x)=>j?Math.SQRT2*Math.cos(3*j*x):1,si=(j,x)=>Math.SQRT2*Math.sin(3*j*x);
 U[0][0]=1;for(let i=0;i<4;i++)U[n-4+i][b-4+i]=1;
 for(let l=0;l<N;l++){const x=l*L/N,t=g.theta[l],h=Math.sqrt(g.hAlpha[l]);
  for(let i=1;i<b-4;i++){const j=i>>1,f=i===1?co:i%2?si:co,v=ds(j)*f(j,x)/(Math.SQRT2*N);
   for(let p=0;p<e;p++){U[e+p][i]+=2*v*h*co(p,t)/ds(p);if(p)U[p][i]-=2*v*ds(p)*si(p,t)/(3*p*h);}}}
 for(let j=0;j<b;j++){for(let pass=0;pass<2;pass++)for(let k=0;k<j;k++){const s=U.reduce((x,r)=>x+r[j]*r[k],0);for(const r of U)r[j]-=s*r[k];}const z=Math.sqrt(U.reduce((x,r)=>x+r[j]**2,0));for(const r of U)r[j]/=z;}return U;
}
export function squareInverse(A){const n=A.length,B=A.map((r,i)=>Array.from(r).concat(Array.from({length:n},(_,j)=>+(j===i))));for(let j=0;j<n;j++){let k=j;for(let i=j+1;i<n;i++)if(Math.abs(B[i][j])>Math.abs(B[k][j]))k=i;[B[k],B[j]]=[B[j],B[k]];let d=B[j][j];if(!(Math.abs(d)>1e-12))throw Error('small pivot');for(let k=0;k<2*n;k++)B[j][k]/=d;for(let i=0;i<n;i++)if(i!==j){d=B[i][j];for(let k=0;k<2*n;k++)B[i][k]-=d*B[j][k];}}return B.map(r=>r.slice(n));}
export const transpose=A=>Array.from({length:A[0].length},(_,j)=>A.map(r=>r[j]));
export function multiply(A,B){const T=transpose(B);return A.map(r=>T.map(c=>c.reduce((s,x,j)=>s+x*r[j],0)));}
export function effectiveTrial(H,P,U){const h=H.length/2,C=multiply(H.map(r=>r.slice(0,h)),P.slice(0,h)),L=C.map((r,i)=>r.map((v,j)=>v+C[j][i]-(i===j?1:0)));return multiply(multiply(transpose(U),L),U);}
