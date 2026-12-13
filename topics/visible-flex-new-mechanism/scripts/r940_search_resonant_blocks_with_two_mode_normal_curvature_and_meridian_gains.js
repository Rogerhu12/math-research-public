// Two-mode profile search. Numerical only. Run with Node.
"use strict";
let {min,max,sqrt,abs,PI,sin,cos,cosh,sinh,log,exp,atan2,round}=Math;
let seed=7182371;
function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296}
function pencil(s,t,r){
  return .5*(abs(s+r)+sqrt((s-r)*(s-r)+4*t*t))
}
function phases(layers,k,idx){
 let u=1,v=0,w=1,z=0;
 for(let [h,t] of layers){
   let c=h>0?cosh(2*t):cos(2*t),s=h>0?sinh(2*t):sin(2*t);
   let C=2*c*c-1,S=2*c*s;
   let U=u*c+v*(s/abs(h)),W=w*C+z*(S/abs(h));
   v=c*v+h*s*u;z=C*z+h*S*w;u=U;w=W;
 }
 let a=atan2(v,k*u),c=atan2(z,k*w);
 let g=((c-a)+6*PI)%PI;
 let t=(g+idx*PI)/2;if(t<.003)return null;
 let q=-k*Math.tan(a-2*t);
 if(q<.05||q>16)return null;
 return [t,q]
}
// All positions, heights, physical variations and both angular jets.
function walk(layers,q,N){
 let f=1,p=0,z=0,y=1,v=0,w=1,h=0,peak=0,L=1,rows=[],cross=[];
 function observe(B){
    let G=1+p*p,A=sqrt(G),n=f/A,k=B*n*n*n;
    let U=y/(3*f),V=p*U-v/6,S=w/(15*f),T=p*S-h/60;
    peak=max(peak,n,abs(k));
    let len=sqrt(z*z+1/(f*f));L=max(L,len);
    rows.push([len,n,k,G*y,G*w,f*f*v,f*f*h,(U/f+z*V)/len,(S/f+z*T)/len,U,V,S,T]);
 }
 for(let [d,t] of layers){
    let B=d*abs(d),x=t/N,c=d>0?cosh(x):cos(x),s=d>0?sinh(x):sin(x);
    let C=2*c*c-1,S=2*c*s,C4=2*C*C-1,S4=2*C*S;
    observe(B);
    for(let i=1;i<=N;i++){
      let F=c*f+s*p/abs(d),Y=C*y+S*v/abs(d),W=C4*w+S4*h/abs(d);
      if(F<.24)return null;
      z+=s/(abs(d)*f*F);p=c*p+d*s*f;v=C*v+d*S*y;h=C4*h+d*S4*w;
      f=F;y=Y;w=W;
      observe(B);
    }
    cross.push([f,p,z,y,v,w,h]);
    if(peak*L>5.)return null;
 }
 if(q*f+p<.04)return null;
 let aa=.5*(f+p/q),bb=f-aa,F=f,P=p,Z=z,Y=y,W=w;
 for(let i=0;i<N;i++){
    let u=1-i/N;
    f=aa/u+bb*u;p=q*(aa/u-bb*u);z=Z+(1.-u*u)/(2*q*F*(aa+bb*u*u));
    y=Y*u*u;w=W*u*u*u*u;v=-q*y;h=-q*w;observe(q*q)
 }
 let top=Z+1/(F*(q*F+P)),gain=q*q*aa*aa*Y;
 rows.push([top,1/q,1/q,gain,0,-gain/q,0,0,0,0,0,0,0]);
 L=max(L,top);peak=max(peak,1/q);
 if(!(L*peak<4.9999))return null;
 return {L,peak,rows,cross}
}
function calc(layers,B,mix,N=6,n=6,idx=0){
 let a=phases(layers,B,idx);
 if(!a)return null;
 let [T,q]=a;layers=layers.concat([[-B,T]]);let W=walk(layers,q,N);
 if(!W)return null;
 let {L,peak,rows,cross}=W;
 let stress=0,ang=0,ds=0,dx=0,am=0,where=-1;
 for(let i=0;i<rows.length;i++){
    let [len,c,k,G,F,v,w,r,u,U,V,A,D]=rows[i];
    let g=2*sqrt(U*U+V*V);am=max(am,g);
    let half=sqrt((U+2*abs(mix)*A)**2+(V+2*abs(mix)*D)**2);
    let alt=sqrt((U-2*abs(mix)*A)**2+(V-2*abs(mix)*D)**2);
    if(max(g,half,alt)>dx){dx=max(g,half,alt);where=i}
    for(let j=0;j<=n;j++){
       let x=cos(PI*j/n),s=sin(PI*j/n),y=(2*x*x-1)*mix,t=2*x*s*mix;
       let t1=G*x+F*y,m=v*s+w*t;
       ang=max(ang,-t1);
       ds=max(ds,r*x+u*y);
       for(let sign of [1,-1]){
         let d1=5/L-sign*k,d2=5/L-sign*c;
         let h1=-sign*k*t1/d1,h2=sign*c*t1/d2;
         stress=max(stress,.5*(h1+h2+sqrt((h1-h2)**2+4*m*m/(d1*d2))))
       }
    }
 }
 let v=1/max(ang/.999,stress);
 let upper=v,lo=0.,diam=2*L;
 for(let h=0;h<10;h++){
    let e=(lo+upper)*.5,active=L;
    for(let [len,c,k,G,F,r1,r2,r,u] of rows){
       let a=abs(r)+u*mix;
       if(mix*u<0&&abs(r)<-4*mix*u)a=max(a,-r*r/(8*mix*u)-u*mix);
       active=max(active,len+e*a);
    }
    let safe=peak*active<5;
    for(let j=0;j<=n&&safe;j++){
       let x=cos(PI*j/n),s=sin(PI*j/n),y=(2*x*x-1)*mix,t=2*x*s*mix;
       for(let a of rows){
          let A=e*(a[3]*x+a[4]*y),m=e*(a[5]*s+a[6]*t);
          if(active*pencil(a[2]*(1-A),m,a[1]*(1+A))>=5){safe=false;break;}
       }
    }
    if(safe){lo=e;diam=2*active}else upper=e;
 }
 v=lo;
 return {score:v*dx/diam,angular:ang*v,stress,am,v,peak,L,diam,q,T,mix,layers,where,cross};
}
function search(signs,it,rand0=0,N=5,n=6){
 let pool=[],hit=0,best=0,cnt=0,length=signs.length*2+2;
 function check(x,k){
    let q=signs.map((sign,j)=>[sign*exp(x[2*j]),x[2*j+1]]);
    let c=calc(q,exp(x[length-2]),x[length-1],N,n);
    if(!c||c.score===0)return;
    hit++;
    let r={x,c,S:c.score};
    if(pool.length<56)pool.push(r);else if(r.S>pool[k].S)pool[k]=r;
 }
 let lo=[],hi=[];
 for(let g of signs){lo.push(log(.057),.002);hi.push(log(5.),g>0?1.3:1.03)}
 lo.push(log(.075),-.6);hi.push(log(3.6),.95);
 for(let x of rand0||[])check(x,0);
 for(let g=0;g<it;g++){
    cnt++;
    let a=pool.length,j=g%max(1,a),r=()=>pool[Math.floor(rand()*a)].x;
    if(a>0&&(a<9||rand()<.163)){
        let u=r(),rad=rand()**3*.13+.0004;
        check(u.map((v,i)=>min(hi[i],max(lo[i],v+rad*(rand()-.5)*(hi[i]-lo[i])))),j);continue;
    }
    if(a===0||rand()<.06){
        check(lo.map((v,i)=>v+rand()*(hi[i]-v)),j);continue
    }
    let x=pool[j].x.slice(),b=rand()<.26?pool.reduce((l,f)=>l.S<f.S?f:l).x:r(),y=r(),z=r(),F=.31+.58*rand(),cr=rand()*.77+.19,l=Math.floor(rand()*x.length),rad=(g%281===0?.04:0);
    for(let k=0;k<length;k++)if(rand()<cr||k===l){
       let w=b[k]+F*(y[k]-z[k])+rad*(rand()-.5);
       if(w<lo[k])w=lo[k]+rand()*(x[k]-lo[k]);
       if(w>hi[k])w=hi[k]-rand()*(hi[k]-x[k]);
       x[k]=w;
    }
    check(x,j)
 }
 pool.sort((a,b)=>b.S-a.S);
 if(!pool.length)return {hit};
 let x=pool[0].x,c=pool[0].c;
 let fit=calc(c.layers.slice(0,-1),-c.layers.at(-1)[0],c.mix,96,88);
 return {x,c,fit,hit}
}
const inputs=[[[1,-1],[0.5877866649021191,0.9,0.47000362924573563,0.275,-0.916071483410856,0.02]],[[-1,-1],[-0.26792938964736024,0.09530419473489747,-1.7713256577355192,0.23188160527823493,0.1719342782812019,0.3542956031218636]],[[-1,1,-1],[-0.2579079979625871,0.3838664017370902,-0.032110378000901996,0.47407144284038805,0.1360685222733391,0.34648884803941477,-1.2110144263812106,-0.07793094054213734]],[[1,-1,1,-1],[-2.2072749131897207,0.002,-0.2579079979625871,0.3838664017370902,-0.032110378000901996,0.47407144284038805,0.1360685222733391,0.34648884803941477,-1.2110144263812106,-0.07793094054213734]],[[1,-1,-1],[0.5877866649021191,0.9,0.47000362924573563,0.13,0.47000362924573563,0.145,-0.916071483410856,0.02]]];
function main(){
 for(let [signs,x] of inputs){
   let r=search(signs,9280,[x]);
   console.log(JSON.stringify({signs,hit:r.hit,c:r.c?.score,x:r.x,fit:r.fit}));
 }
}
main();