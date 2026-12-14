"use strict";
// Shoot a framed geodesic on the inner side of a bent capsule.
// Replay with node. The proof in results/ derives all error bounds.
// The thirteen rows give trial data only. Each row starts with 100q.
// It continues with 12 rapidities and 12 scaled rates in units of 1e-5.
const seeds=[
  [8,-8851,-4839,-594,4761,9019,10033,8207,5733,4146,3350,4106,-4640,300,300,300,300,300,8309,37597,63363,80919,86319,77610,54746],
  [10,-10472,-6098,-942,5450,10613,12283,10663,7814,5560,4124,4127,-5346,300,300,300,300,300,9931,38058,62827,79767,85077,76836,54902],
  [12,-11896,-7229,-1257,6071,12087,14441,13122,9988,7040,4821,3970,-6038,300,300,300,300,300,11933,38631,62176,78356,83553,75885,55109],
  [23,-16521,-10850,-1553,9714,19849,25966,26561,22186,14845,6829,558,-10066,300,300,300,300,6992,23930,40753,55976,67094,71799,68556,56564],
  [28,-16645,-10684,-332,12348,24040,31463,32549,27259,17494,6384,-2441,-12273,300,300,300,2158,14757,27219,39785,51488,60595,65416,64631,57302],
  [36,-13158,-6810,4809,19069,32306,40723,41463,33770,19658,3517,-9254,-16552,300,300,5849,13094,20269,27693,35454,43160,50104,55498,58487,58199],
  [42,-9738,-2436,10661,26118,39636,47108,45826,35526,18640,-111,-15145,-21332,852,4351,9763,15946,22259,28481,34521,40177,45112,49004,51673,53047],
  [46,-9220,-72,15133,31610,44568,50117,46376,34189,16774,-2459,-19061,-27978,515,4160,11010,18923,25966,31546,36138,40374,44129,45795,44718,42967],
  [51,-7410,5000,22220,38357,49497,52429,46050,31897,13658,-6377,-25108,-36932,824,4934,11394,23601,31638,35857,37598,37743,42088,43444,36505,28985],
  [53,-10426,7978,26616,41396,51101,52399,45175,29177,12122,-6971,-26808,-44362,498,6636,4058,31440,35528,38448,41315,30251,42346,48729,32603,17822],
  [58,-3293,16375,35395,47979,54321,52539,43113,25256,6306,-13758,-33239,-51049,292,11395,6828,37178,39999,41229,41990,26253,36890,42050,24084,8975],
  [60,450,20277,39243,50438,55023,51865,41591,23236,3579,-16669,-35998,-53519,297,13323,8866,39509,42040,42320,41762,24750,34292,38717,20510,5575],
  [63,7148,27026,45455,53275,55091,50280,38526,19533,-923,-21204,-40194,-57245,300,16705,12693,43495,45307,43776,41083,22022,29954,33358,14894,300]
];
const {abs,min,max,PI,sqrt}=Math;
const b=1.005,x=5.80,m=12,h=1.395,T=x-3.405+h*PI/2,t=T/m,target=T+PI*b/2, rod=7.305-x;
const mat=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const sum=a=>a.reduce((s,x)=>s+x,0), inf=a=>max(...a.map(abs)),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const snap=x=>Math.round(x*2**34)*2**-34;
function trig(x,hyper=false){
 let y=hyper?x*x:-x*x,c=1,s=1; 
 for(let i=12;i>=1;i--){c=1+y*c/((2*i)*(2*i-1));s=1+y*s/((2*i+1)*(2*i))}
 return [c,x*s]
}

// Taylor through degree 26 in each normalized substep.
const n=27,C=new Float64Array(n),S=new Float64Array(n),D=new Float64Array(n),B=new Float64Array(n)
function shot(p,q,steps=2,record=null){
 const [c,s]=trig(q), X=[x*c,x*s,h], U=[-c,-s,0],W=[-s,c,0],N=[0,0,-1];
 let length=0,d=t/steps;
 if(record)for(let i=8;i>=0;i--){
    let a=x+i*rod/8;record.push([a*c,a*s,h+b,-i*rod/8])
 }
 for(let i=0;i<m;i++){
   const a=p[m+i], l0=i?p[i-1]:0, l1=p[i],dl=(l1-l0)/steps,aa=d*a/b,bb=d*(1+a)/b;
   for(let j=0;j<steps;j++){
     let [c0,s0]=trig(l0+j*dl,true);C[0]=bb*c0;S[0]=bb*s0;
     let len=C[0];
     for(let h=1;h<n;h++){C[h]=S[h-1]*dl/h;S[h]=C[h-1]*dl/h;len+=C[h]/(h+1)}
     length+=b*len;
     for(let k=0;k<3;k++){
       let u=U[k],w=W[k],v=N[k],us=u,ws=w,vs=v,xx=u;D[0]=v;B[0]=w;
       for(let h=1;h<n;h++){
         let dv=aa*u,dw=0;
         for(let f=0;f<h;f++){let rw=S[f];dv+=rw*B[h-1-f];dw+=rw*D[h-1-f]}
         u=aa*v/h;w=dw/h;v=-dv/h;
         B[h]=w;D[h]=v;us+=u;ws+=w;vs+=v;xx+=u/(h+1)
       }
       X[k]+=d*xx;U[k]=us;W[k]=ws;N[k]=vs
     }
     if(record)record.push([X[0]-b*N[0],X[1]-b*N[1],X[2]-b*N[2],length])
   }
 }
 return [X[1],X[2],N[1],N[2],length-target,N[0]]
}

// Uncertified searches only. Checked data are snapped to dyadic numbers.
function solve(M,Y){
 let N=Y.length
 for(let i=0;i<N;i++){
  let k=i;for(let j=i+1;j<N;j++)if(abs(M[j][i])>abs(M[k][i]))k=j
  if(k!=i){let tmp=M[k];M[k]=M[i];M[i]=tmp;let q=Y[i];Y[i]=Y[k];Y[k]=q}
  for(let j=i+1;j<N;j++){let z=M[j][i]/M[i][i];Y[j]-=z*Y[i];for(let k=i;k<N;k++)M[j][k]-=z*M[i][k]}
 }
 for(let i=N-1;i>=0;i--){for(let j=i+1;j<N;j++)Y[i]-=M[i][j]*Y[j];Y[i]/=M[i][i]}
 return Y
}
function inverse(v,q){
 let o=shot(v,q)
 let J=v.map((r,i)=>{let d=v.slice();d[i]+=1e-6;return shot(d,q).slice(0,5).map((z,l)=>(z-o[l])*1e6)})
 let W=v.map((x,i)=>i<m?1:min(1,x*8)**2),A=mat(5,i=>mat(5,j=>J.reduce((s,p,k)=>s+W[k]*p[i]*p[j],0)))
 return mat(5,i=>{let u=solve(A.map(x=>x.slice()),mat(5,j=>+(j===i)));return J.map((row,j)=>snap(W[j]*dot(row,u)))})
}
const addp=(v,P,u)=>v.map((x,j)=>P.reduce((a,row,i)=>a+u[i]*row[j],x))
function lin(v,w,h){return v.map((x,i)=>x+(w[i]-x)*h)}
function correct(v,q,P,maxit=10){
 for(let i=0;i<maxit;i++){let r=shot(v,q).slice(0,5);if(inf(r)<1e-13)break;v=addp(v,P,r.map(x=>-x))}
 return v.map(snap)
}

// Majorants on derivatives with respect to all control parameters.
function classif(v,q=0){
 let A=[],B=[],D=abs(q);
 for(let i=0;i<m;i++){
   let a=abs(v[m+i]),l=max(i?abs(v[i-1]):0,abs(v[i]))
   A.push(a);B.push(l);D+=t*(1.28*a+2.33*l)
 }
 return {A,B,D,Q:abs(q)}
}
function second(r,s){
 let e=0;
 for(let i=0;i<m;i++)e+=1.23*(r.A[i]*s.B[i]+s.A[i]*r.B[i])+1.38*r.B[i]*s.B[i]
 return t*e
}
function bound(r,s){
 return x*r.Q*s.Q+T*(r.D*s.D+second(r,s))
}
function third(r,s){
 let e=0;
 for(let i=0;i<m;i++)e+=1.23*(2*r.A[i]*r.B[i]*s.B[i]+s.A[i]*r.B[i]**2)+2.35*r.B[i]**2*s.B[i]
 return x*r.Q**2*s.Q + T*(r.D**2*s.D+second(r,r)*s.D+2*second(r,s)*r.D+t*e)
}
const mid=(l,r)=>lin(l,r,.5);

// Quadratic interpolation of the controls. The frame at midtime is
// recomputed by shooting. Corrections use linearly interpolated columns.
function est(l,r){
 let p=mid(l.v,r.v),Q=mid([l.q],[r.q])[0],P=l.P.map((v,j)=>mid(v,r.P[j]))
 let v=correct(p,Q,P,6),err=v.map((x,j)=>abs(x-p[j]));
 let d=classif(r.v.map((x,j)=>abs(x-l.v[j])+4*err[j]),r.q-l.q),d2=classif(err.map(x=>8*x)),tot=classif(l.v.map((x,j)=>sum(l.P.map((row,i)=>max(abs(row[j]),abs(r.P[i][j])))))),dp=classif(l.v.map((x,j)=>sum(l.P.map((row,i)=>abs(row[j]-r.P[i][j])))))
 let f=.0081*(third(d,d)+3*bound(d2,d)),gj=(third(d,tot)+bound(d2,tot)+2*bound(d,dp))/8,ww=bound(tot,tot),R=.2/ww,F=f/R,dd=d.D
 return {F,gj,ww,R,dd,err,v,P,d,d2,tot,Q}
}
let totals={passed:0,greatestF:0,greatestG:0,smallestA:1,smallestK:1,largestDL:0,largestL:0,largestA:0,largestD:0,smallestDist:9,rootError:0,maxDepth:0,maxRadius:0,initialD:0};
function demand(x,k="bound"){if(!x)throw Error(k)}

// Check the right inverse by dyadic forward differences.
function knot(q,v,reuse=false){
 if(!reuse)v=correct(v,q,inverse(v,q))
 let P=inverse(v,q),f=shot(v,q),d=2**-19,w=0,fd=0
 demand(inf(f.slice(0,5))<1e-8&&f[5]>.99999,"base at "+q)
 for(let i=0;i<5;i++){
  demand(inf(P[i])<20,"step")
  let direction=classif(P[i]);
  fd+=bound(direction,direction)*d/2;
  let r=shot(v.map((x,k)=>x+d*P[i][k]),q)
  w+=inf(r.slice(0,5).map((z,j)=>(z-f[j])/d-+(i===j)))
 }
 totals.rootError=max(totals.rootError,w)
 demand(w<.0011,"right inverse "+w)
 return {q,v,P,fd}
}

// Check both ends of the concave quadratic in z, for both limits of A.
function curvature(l,r,o){
 let {R,d,tot,v}=o,amin=1,smin=1,amax=0,lmax=0,dlmax=0
 let prev=0,w0=0;
 for(let i=0;i<m;i++){
   let width=.5*(abs(r.v[i]-l.v[i])+4*o.err[i])+R*tot.B[i]+1e-8
   let height=.5*d.A[i]+R*tot.A[i]+1e-8
   let lp=v[i],a=v[m+i],M=max(abs(lp)+width,abs(prev)+w0),D=abs(lp-prev)+width+w0
   let [co,si]=trig(M,true),Z=1-2*(si/co)**2-1e-10,u=b*D/t
   for(let A of [a-height,a+height])
    for(let z of [Z,1]){
      let s=(z-A)*(2-z+3*A)-2*u*u*(1+z)
      smin=min(smin,s,z-A);amin=min(amin,A);amax=max(amax,A)
    }
   lmax=max(lmax,M);dlmax=max(dlmax,D);prev=lp;w0=width
 }
 return {amin,smin,amax,lmax,dlmax}
}

// Cover the actual spine by arclength and spatial neighborhoods.
function geom(v,q,motion,arc,d0=false){
 let pts=[];let r=shot(v,q,6,pts)
 demand(inf(r.slice(0,5))<1e-8&&r[5]>.99999,"midpoint at "+q)
 let md=20,D=0
 let pad=.097+motion+1e-6, cut=2*b*PI-2*(.097+arc+1e-6)
 for(let i=0;i<pts.length;i++){
   let P=pts[i];
   for(let j=i;j<pts.length;j++){
     let Q=pts[j];
     for(let k=0;k<2;k++){
       let ds=k?2*target-P[3]-Q[3]:Q[3]-P[3]
       if(ds<cut&&!d0)continue
       let f=k?-1:1,dist=sqrt((P[0]-Q[0])**2+(P[1]-f*Q[1])**2+(P[2]-f*Q[2])**2)
       if(ds>=cut)md=min(md,dist-2*pad)
       if(d0)D=max(D,dist+2*b+2*pad)
     }
   }
 }
 if(d0)totals.initialD=D;
 return md
}

// Bound the interpolation remainder, the contraction and the reach.
function cover(l,r,depth){
 const o=est(l,r),{F,gj,R,Q,v,d,tot,ww}=o
 const jcost=.015+max(l.fd,r.fd)+gj+.20;
 let z=curvature(l,r,o),{amin,smin,amax,lmax,dlmax}=z
 let arc=.5*d.D+R*tot.D, move=7.31*.5*d.Q+(T+b)*arc
 let cost=F+3e-8/R+jcost
 let ok=cost<.92&&R>2e-6&&R<.0001&&amin>.0001&&smin>.002&&amax<.90&&lmax<.64&&dlmax<.219
 let md=ok?geom(v,Q,move,arc):0
 if(!ok||md<4.025){
  demand(depth<10, "subdivision "+Q)
  let mid=knot(Q,v,true)
  cover(l,mid,depth+1);cover(mid,r,depth+1);return
 }
 totals.passed++
 totals.worst=max(totals.worst||0,cost)
 totals.greatestF=max(totals.greatestF,F)
 totals.greatestG=max(totals.greatestG,gj)
 totals.smallestA=min(totals.smallestA,amin)
 totals.smallestK=min(totals.smallestK,smin)
 totals.largestDL=max(totals.largestDL,dlmax)
 totals.largestL=max(totals.largestL,lmax)
 totals.largestA=max(totals.largestA,amax)
 totals.largestD=max(totals.largestD,move)
 totals.smallestDist=min(totals.smallestDist,md)
 totals.maxDepth=max(totals.maxDepth,depth)
 totals.maxRadius=max(totals.maxRadius,R)
}
let knots=seeds.map(([q,...v])=>knot(q/100,v.map(x=>x/1e5)));
geom(knots[0].v,knots[0].q,.003,0,true)
for(let j=0;j<knots.length-1;j++){
 cover(knots[j],knots[j+1],0)
}
demand(totals.initialD<9.222)
console.log(JSON.stringify(totals,null,2))
