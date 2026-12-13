'use strict';
// node r940_test_the_seven_transverse_contacts_against_the_continuum_of_midpoint_directions.js
const code=require('fs').readFileSync(require.resolve('./r940_close_the_four_diagonal_strips_with_longer_flat_leads_past_a_direction_reversal.js'),'utf8');
const {sqrt,abs,min,max,pi,ell,A,T,d,u0,C,plus,mul,dot,norm,step,verify,sin,cos,l1,r}=Function('module',code+'\nreturn {sqrt,abs,min,max,pi,ell,A,T,d,u0,C,plus,mul,dot,norm,step,verify,sin,cos,l1,r};')(undefined);

function compress(nSegments=6,limit=.00023,save=false){
 const a=[],bounds=[],M=12288,h=1.37/M,z=ell/9,rr=Array.from({length:M},()=>[]),cuts=[];
 verify(1024,(i,t,u,rho)=>{
  if(!i)a.push(t);a.push(u);let S=h,x=0;
  for(let j=0;j<9;j++){S+=C[j].h*abs(t.k[j]-u.k[j]);x+=z*S*S}
  let Q=(max(t.E,u.E)+((6+pi/t.D.s)*h*h+max(x,S*S))/8+1e-10)/.8;
  for(let j=0;j<9;j++)rr[i].push(Q*max(l1(t.R[j]),l1(u.R[j])))
 });
 function part(i,w){
  let t=a[i],u=a[i+w],b=h*w,S=b,N=0,SE=0,NE=0,J=6+pi/t.D.s,P=J*b*b/8+1e-7,G=(1+2/t.D.s)*b*b/8+1e-8;
  for(let k=0;k<nSegments;k++){
   let d=u.k[k]-t.k[k],m=0;
   for(let j=0;j<w;j++){
    let q=max(abs(a[i+j].k[k]-t.k[k]-d*j/w),abs(a[i+j+1].k[k]-t.k[k]-d*(j+1)/w));
    m=max(m,q+rr[i+j][k])
   }
   S+=C[k].h*abs(d);N+=C[k].h*m;SE+=z*S*S;NE+=z*N
  }
  let dp=P+SE/8+NE,dc=S*S/8+N+1e-8,du=G;
  if((max(dp,dc,du)>limit||S>.012)&&w>1){part(i,w/2);part(i+w/2,w/2);return}
  cuts.push(t);bounds.push([i,w,dp,dc,du,S])
 }
 for(let i=0;i<M;i+=512)part(i,512);
 cuts.push(a[M]);let mm=Array(6).fill(0),ww={};for(let x of bounds){mm=mm.map((q,i)=>max(q,x[i]));ww[x[1]]=(ww[x[1]]||0)+1}
 let out={count:cuts.length,mm,ww};
 
 return {cuts,bounds,out}
}
function frame(cut,pair){
 let [i,f,q]=pair,v=cut.D.v;
 for(let j=0;j<i;j++)v=step(v,j,cut.k[j],j+1===i?f:1);
 let [X,,,N]=v,{β,s,c}=cut.D,w=0;
 q*=pi/2;
 for(let f=0;f<1024;f++)w+=q/1024*sqrt(1-(c*sin(q*(f+.5)/1024))**2);
 let Y=[A+T*s/β+c*(d+cos(q)),0,-w],M=[-sqrt(1-(c*sin(q))**2),0,c*sin(q)];
 return {N,M,v:mul(plus(Y,X,-1),1/r)}
}
const cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]],unit=x=>mul(x,1/norm(x));
function lowerJ(h,b,x,f){
 let p=-b*f,q=asin(x*f),m=(p+q+h)/2,t=max(0,p),D=cos(p),I=0;
 if(p<0)I+=-p*(1+D*D)+2*D*sin(p),D=2-D;
 let W=D-2*cos(m);
 return I+(1+D*D)*(m-t)-2*D*(sin(m)-sin(t))+(1+W*W)*(m-q)+2*W*(sin(m)-sin(q))
}
function orient(frame,f,g=0){
 let {N,M,v}=frame,E=unit(v),Z=plus(N,M),A=unit(plus(Z,E,-dot(E,Z))),B=cross(E,A),V=unit(plus(plus(E,B,f),A,g)),U=unit(plus(A,V,-dot(A,V)));return {V,U}
}
function checkJ(h,b,F,V,U){
 let c=cos(b),A=plus(mul(V,c),U,-sin(b)),d=F.v,x=dot(A,F.N),y=dot(A,F.M);
 let J=z=>max(lowerJ(h,b,z,1),lowerJ(h,b,z,-1));
 return 2*h*(1+c*c)-J(x)-J(y)-2*c*dot(A,d)
}
function opt(h,F){
 let best=100,B;
 for(let i=-4;i<=4;i++)for(let j=-2;j<=2;j++){
  let f=i*.0225,g=j*.02,{V,U}=orient(F,f,g),q=-1;
  for(let t=-3;t<=3;t++)q=max(q,checkJ(h,t*.04,F,V,U));
  if(q<best)best=q,B=[f,g,V,U]
 }
 return {best,B}
}

function asin(x){
 if(abs(x)>.60)throw Error("asin");
 let y=x;
 for(let j=0;j<4;j++)y+=(x-sin(y))/cos(y);
 if(abs(y)>.66||abs(sin(y)-x)>1e-10)throw Error("asin residual");
 return y
}
const pairs=[[4,1,0.5416666666666666],[4,0.95,0.6],[4,0.8333333333333334,0.625],[5,0.25,0.5],[5,0.5,0.375],[5,0.3,0.425],[2,1,0.65]];
function scan(cuts,pair,n=48){
 let W=cuts.map(t=>frame(t,pair)),h=max(...W.map(x=>norm(x.v)/2))+.0002;
 let stats={pair,h,gm:-100,imax:0,N:1,gap:1,z:0,Q:0,M:0};
 for(let i=1;i<W.length;i++){
  let F=W[i-1],G=W[i],{B}=opt(h,F),U=B[3],V=B[2];
  if(!(abs(dot(U,V))<1e-11&&abs(dot(U,U)-1)<1e-11&&abs(dot(V,V)-1)<1e-11))throw Error('frame');
  for(let T of [F,G]){
    for(let Y of [T.M,T.N]){
     stats.N=min(stats.N,dot(Y,U)-cos(h));
     stats.Q=max(stats.Q,abs(dot(Y,V)));
    }
  }
  let old=[];
  for(let j=0;j<=n;j++){
   let b=.24*j/n-.12,c=cos(b),A=plus(mul(V,c),U,-sin(b));
   let rows=[];
   for(let T of [F,G]){
    let row=[2*h*(1+c*c)-2*c*dot(A,T.v)];
    for(let P of [T.N,T.M]){
     let x=dot(P,A);stats.z=max(stats.z,abs(x));
     stats.gap=min(stats.gap,h-abs(asin(x))-abs(b));
     stats.M=max(stats.M,(h+abs(asin(x))+abs(b))/2);
     row.push(lowerJ(h,b,x,1),lowerJ(h,b,x,-1))
    }
    rows.push(row)
   }
   if(j){
    
    let v=10;
    for(let a of [1,2])for(let b of [3,4])v=min(v,max(...[...old,...rows].map(u=>u[0]-u[a]-u[b])));
    if(v>stats.gm)stats.gm=v,stats.imax=i
   }
   old=rows
  }
 }
 return stats
}

const {cuts,out}=compress(6,.000135);
const result=pairs.map(p=>scan(cuts,p));
if(!result.every(t=>t.gm<-.0023&&t.z<.422&&t.N>.073&&t.M<.730&&t.gap>.015&&t.h<.905))throw Error("midpoint");
console.log(JSON.stringify({out,result}));
