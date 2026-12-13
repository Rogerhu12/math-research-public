'use strict';
// Support of the Gauss map on the second turn.
// No input. The small internal path search is not part of the rounding argument.
const pi=3.141592653589793, D=3.25,b=1.004,A=1.605,J=1.95-A,B=D/A,C=D/J;
const R=B+b,lead=.87,H0=1.21,lo=3.65,hi=8.40;
const h0=.155,c0=.675,u0=5.95,p0=5.3,mix=.10;
const pad=1e-9;
function trig(x,t){
 if(!(Math.abs(x)<4))throw Error('angle');
 let w=t?x:1,a=w;
 for(let j=2+t;j<=36;j+=2){w*= -x*x/(j*(j-1));a+=w;}
 return a;
}
const sn=x=>trig(x,1),cs=x=>trig(x,0),abs=Math.abs;
function root(x){
 const a=Math.sqrt(x);
 if(!(x>=0&&x<400&&a>=0&&a<21&&Math.abs(a*a-x)<2e-14*(a*a+1)))throw Error('sqrt');
 return a;
}
function deltaRange(a,q) {
 const u=a-q,l=a+q;
 return {cmin:cs(Math.max(abs(u),abs(l)))-pad,
         cmax:cs(Math.max(0,abs(a)-q))+pad,
         smin:sn(u)-pad,smax:sn(l)+pad,sa:sn(abs(a)+q)+pad};
}
function latitude(a,q){
 const w=1/(cs(abs(a)+q)-pad);
 return {l:sn(a-q)/cs(a-q)-pad,h:sn(a+q)/cs(a+q)+pad,
        w,cmax:cs(Math.max(0,abs(a)-q))+pad};
}
function depth(v,w){
 const V=v+w+.000002,T=v-w-.000002,j=1.003*V;
 const Y=V**3*(1.003**2)/6+pad,Z=V*j/2+pad;
 return {V,Y,Z,T:T-Y,zmin:1-j*j/2,zcos:cs(j)-pad};
}
function maxNormal(d,l,p){
 const w=d.sa*p.Z+Math.max(-l.l,-l.l*p.zmin);
 const w0=w/(w>0?d.cmin:d.cmax);
 return p.Z-Math.max(0,1.003*p.V-w0)**2/(4*1.003);
}


function energy(n=60,f=190,q=98,o=62){
 let I=0,rim=-100,cells=0,bottom=0;
 const step=(hi-lo)/f,ell=.30/n,ra=.609/q,rb=.609/o;
 const az=Array.from({length:q},(_,i)=>deltaRange(ra*(2*i+1)-.609,ra));
 const lat=Array.from({length:o},(_,i)=>latitude(rb*(2*i+1)-.609,rb));
 const table=Array.from({length:q},(_,i)=>Array.from({length:f},(_,j)=>{
   const a=(lo+(j+.5)*step-u0)/R+(ra*(2*i+1)-.609),w=ra+(.5*step+.00125)/R;
   return deltaRange(a,w);
 }));
 for(let j=0;j<f;j++){
  const a=(lo+(j+.5)*step-u0)/R,w=.5*step/R;
  bottom+=step/R*Math.max(0,h0-p0*(1-cs(abs(a)+w))-pad)**2;
 }
 for(let j=0;j<n;j++){
  const p=depth((2*j+1)*ell,ell), H=new Float64Array(f);
  for(let i=0;i<q;i++){
   const d=az[i],row=table[i];
   if(d.cmax<p.zcos)continue;
   for(let k=0;k<o;k++){
    const t=lat[k];
    if(d.cmax*t.cmax<p.zcos)continue;
    const z=maxNormal(d,t,p),l=t.l,r=t.h;
    const a=Math.max(0,l,-r),F=h0-R*(1-d.cmax)+z*(z>=0?d.cmax:d.cmin)+d.sa*p.Y+
             Math.max((p.V-c0)*l,(p.T-c0)*l)-mix*a*a+pad;
    if(F<0)continue;
    const q0=c0-p.V+2*mix*l,q1=c0-p.T+2*mix*r,Ht=Math.max(abs(q0),abs(q1));
    const u=Math.max(abs(2*mix*t.w*t.w+3*Math.max(q0*l,q0*r,q1*l,q1*r)),
                     abs(2*mix+3*Math.min(q0*l,q0*r,q1*l,q1*r)));
    const v=Ht*Ht*t.w*t.w,m=2*t.w**3;
    for(let x=0;x<f;x++){
     const g=row[x],a=F-p0*(1-g.cmax);
     if(x===0||x===f-1)rim=Math.max(rim,a);
     if(a<=0)continue;
     const alpha=(Math.max(abs(p0*g.smin+R*d.smin),abs(p0*g.smax+R*d.smax))
                 +p.Z*d.sa+p.Y)*t.w;
     const W=m*(a+1.003*root((Ht*alpha)**2+(v+a*u)**2+1e-12));
     cells++;
     H[x]=Math.max(H[x],W);
    }
   }
  }
  for(const z of H)I+=2*ell*step*z*z;
 }
 return [cells,Math.ceil(I*1e5),Math.ceil(rim*1e6),Math.floor(bottom*1e8)];
}

function end0(m,d,num=24){
 const S=[],W=[];
 S.push(lead);W.push(0);
 const u=Math.min(A,m/R),w=Math.min(J,Math.max(0,m-R*A)/(C+1.004)),f=Math.max(0,m-R*A-(C+1.004)*J);
 if(u>0)for(let i=0;i<num;++i){S.push(u/num);W.push(B)}
 if(w>0)for(let i=0;i<num;++i){S.push(w/num);W.push(C)}
 if(f>0){S.push(f);W.push(0)}
 m=0;
 let n=S.length,Y=Array.from({length:n+1},(_,i)=>d+(m-d)*i/n),g=Y.map(()=>0),a=g.slice(),b=g.slice(),v=g.slice()
 function cost(h=0,update=false){
  let ltot=0;
  if(update){g.fill(0);a.fill(0);b.fill(0)}
  for(let i=0;i<n;++i){
    let s=S[i],p=W[i],z=Y[i]+h*v[i],q=Y[i+1]+h*v[i+1],r=(z+q)/2,
    ang=Math.min(pi,Math.max(0,(r-H0)/1.004)),f=p===0?s:s*(p+1.004*Math.cos(ang)),v1=q-z,
    l=Math.hypot(f,v1);ltot+=l;
    if(!update)continue;
    let fd=p===0?0:-s*Math.sin(ang)/2,fdd=p===0||ang===0||ang===pi?0:-s*Math.cos(ang)/(4*1.004);
    let l0=(f*fd-v1)/l,l1=(f*fd+v1)/l,t=fd*fd+f*fdd;
    g[i]+=l0;g[i+1]+=l1;a[i]+=(t+1-l0*l0)/l;a[i+1]+=(t+1-l1*l1)/l;b[i]=(t-1-l0*l1)/l;
  }
  return ltot
 }
 let c=.001;
 for(let step=0;step<80;++step){
  let q=cost(0,true),ms=a[1]+c,ok=true;
  for(let i=1;i<n;i++){a[i]+=c;if(i>1){a[i]-=b[i-1]*b[i-1]/a[i-1];g[i]-=g[i-1]*b[i-1]/a[i-1]}if(a[i]<=0){ok=false;break}}
  if(!ok){c*=4;continue}
  for(let i=n-1;i>0;i--)v[i]=(-g[i]-b[i]*v[i+1])/a[i]
  let h=1;while(h>1e-9&&cost(h)>=q)h/=2;
  if(h<=1e-9)break;
  let diff=q-cost(h);
  for(let i=1;i<n;i++)Y[i]+=h*v[i];
  if(diff<1e-13)break;
  c*=.5
 }
 return {Y,S,W}
}
function pathLength(x,d){
 // Use the proposed heights only after rounding to a fixed grid.
 if(x>4.8614&&x<4.866) return pathLength(4.8614,d)+x-4.8614;
 let {Y,S,W}=end0(x,d);
 for(let i=0;i<Y.length;i++){
  Y[i]=Math.round(1e6*Y[i])*1e-6;
  if(!(Y[i]>=0&&Y[i]<4.35))throw Error('path range');
 }
 if(Y[Y.length-1]!==0||abs(Y[0]-d)>1e-12)throw Error('ends');
 let L=root(lead**2+(Y[1]-d)**2+1e-12);
 for(let i=1;i<S.length;i++){
  const z=Y[i],q=Y[i+1],p=W[i],n=32;
  for(let k=0;k<n;k++){
   const r=z+(q-z)*(k+.5)/n,m=p+b*cs(Math.max(0,(r-H0)/b));
   L+=root((S[i]*m)**2+(z-q)**2+1e-12)/n;
  }
  L+=S[i]*abs(z-q)/(4*n);
 }
 return L+1e-7;
}
function pen(z){
 // Only lower bounds for asin(z)-z are needed.
 if(!(z>=0&&z<=1.0001))throw Error('dot');
 const a=Math.min(.997,z);
 // asin(z)=2 atan(z/(1+sqrt(1-z*z)))
 const t=a/(1+root(1-a*a)),v=t/(1+root(1+t*t));
 let m=v,y=v;
 for(let j=3;j<=27;j+=2){m*=-v*v;y+=m/j;}
 return 4*y-a-1e-8;
}
const cut=D+b*J, X0=C+b;
const trial=[];
for(let i=-5;i<=9;i++)for(let j=2;j<=6;j++){
 const z=.06*i,y=-.08*j,x=root(1-z*z-y*y);
 trial.push([x,z,y]);
}
function offers(x){
 const q=J+(x-cut)/R,f=sn(q),g=cs(q);
 const px=lead+(X0-R)*sn(J)+R*f,pz=X0+(R-X0)*cs(J)-R*g-b;
 const data=[3.32,3.57].map(d=>{
  const t=(d-H0)/b,L=pathLength(x,d);
  return {a:-cs(t),e:sn(t),L};
 });
 return trial.map(([X,Z,Y])=>{
  let r=-100;
  for(let t of data){
   const v=px*X+(pz-b*t.a)*Z-(H0+b*t.e)*Y+.998*pen(abs(Z*t.a+Y*t.e))-t.L;
   r=Math.max(r,v);
  }
  return {u:X*f-Z*g,w:X*g+Z*f,y:Y,r};
 });
}


function top(n=1900){
 const p=depth(.6,0);
 let trials=0,cover=0,price=0;
 const step=(hi-lo)/n,dm=step/2+.00125;
 for(let j=0;j<n;j++){
  const x=lo+step*(j+.5),r=(x-u0)/R,pre=offers(x);
  function box(a,f,g,w,count){
   trials++;
   const d=deltaRange(a,f),t=latitude(g,w);
   if(d.cmax*t.cmax<p.zcos)return;
   const z=maxNormal(d,t,p),l=t.l,b=t.h,q=Math.max(0,l,-b);
   const F=h0-p0*(1-cs(Math.max(0,abs(r+a)-f-dm/R)))-R*(1-d.cmax)
        +d.sa*p.Y+Math.max((p.V-c0)*l,(p.T-c0)*l)-mix*q*q+1e-8;
   if(F+z*(z>=0?d.cmax:d.cmin)<-1e-7){cover++;return;}
   let zLow=Math.max(-p.Z,-F/(F>0?d.cmin:d.cmax));
   let zHigh=z;
   const cg=cs(g),sg=sn(g),ca=cs(a),sa=sn(a),toll=root(f*f+w*w+1e-12);
   for(let v of pre){
    const z=(v.u*ca+v.w*sa)*cg+v.y*sg;
    const b=v.r+.998*Math.max(0,pen(abs(z))-toll)-abs(v.w)*p.Y
     -dm*(abs(v.w)+dm/R+(p.Y+p.Z)/R)-step/2-.00006-dm/R;
    if(v.u*zLow+b>.000001&&v.u*zHigh+b>.000001){price++;return;}
   }
   if(count>=30)throw Error('top '+[x,a,f,g,w,F,zLow,zHigh]);
   if(f>=w){box(a-f/2,f/2,g,w,count+1);box(a+f/2,f/2,g,w,count+1);}
   else{box(a,f,g-w/2,w/2,count+1);box(a,f,g+w/2,w/2,count+1);}
  }
  box(0,.609,0,.609,0);
 }
 return [trials,cover,price];
}

console.log(JSON.stringify({energy:energy(),top:top()}));
