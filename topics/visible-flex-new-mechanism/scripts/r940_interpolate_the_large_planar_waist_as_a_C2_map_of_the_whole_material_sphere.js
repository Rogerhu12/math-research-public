'use strict';
// Requires the adjacent script from the mixed-boundary calculation.
// Fixed input, three resolutions. Numerical diagnostics only.
const source=require('./r940_match_the_positive_ramp_and_pole_and_export_the_fifteen_percent_sphere.js');

function gaugeCheck(r,h,n,d){
 // Material angle in units of one quadrant mesh step. The stored misalignment
 // jets are signed integers on a 2^-42 grid in these units.
 const deg=2*d+1,Z=2**42,U=BigInt(Z),scale=10*(d+1);
 let D=1n;for(let i=0;i<d;i++)D*=BigInt(deg-i);
 let jets=[];
 for(let i=0;i<=n;i++){
   let a=[];
   for(let k=0;k<=d;k++){
     let idx=i*scale+10*k;
     let x=Math.round(r[idx]/h*Z);
     if(!Number.isSafeInteger(x))throw Error('invalid angular coefficient');
     a.push(BigInt(x));r[idx]=x/Z*h;
   }
   a[0]+=BigInt(i)*U;a[1]+=U;jets.push(a);
 }
 let lo=D*U;
 for(let i=0;i<n;i++){
   let b=Array(deg+1);
   for(let side of [0,1])for(let j=0;j<=d;j++){
      let x=0n,A=1n,f=1n;
      for(let k=0;k<=j;k++){
        x+=A*(D/f)*jets[i+side][k]*(side&&k%2?-1n:1n);
        A=A*BigInt(j-k)/BigInt(k+1);f*=BigInt(deg-k);
      }
      b[side?deg-j:j]=x;
   }
   for(let j=0;j<deg;j++){
      let y=BigInt(deg)*(b[j+1]-b[j]);
      if(4n*y<=D*U)throw Error('angular Bernstein lower bound');
      if(y<lo)lo=y;
   }
 }
 return Number(lo)/Number(D*U);
}

function widthBasis(ord){
 // Polynomials for data at the left node on a normalized interval.
 let res=[];
 for(let k=0;k<=ord;k++){
   let a=1;for(let i=1;i<=k;i++)a/=i;
   let p=Array(k).fill(0);
   for(let l=0;l<=ord-k;l++){p.push(a);a*=((ord+l+1)/(l+1))}
   res.push(p);
 }
 return res;
}
function interpolateAt(B,u){
 let ret=[];
 for(let side of [0,1]){
   let x=side?1-u:u;
   for(let k=0;k<B.length;k++){
     let A=B[k],p=0,v=0,a=0;
     for(let j=A.length-1;j>=0;j--){a=a*x+2*v;v=v*x+p;p=p*x+A[j]}
     let q=B.length,r=1-x;
     a=r**q*a-2*q*r**(q-1)*v+q*(q-1)*r**(q-2)*p;
     v=r**q*v-q*r**(q-1)*p;p*=r**q;
     let sign=(side&&k%2)?-1:1;
     ret.push([sign*p,(side?-sign:sign)*v,sign*a]);
   }
 }
 return ret;
}
const arcBasis=widthBasis(2);
function polarJets(data){
 let z=data.at(-1),p=z.samples,n=p.length-1,H=p[0][7],k0=p[0][2],k1=p[n][2];
 return data.map(row=>{
  let r=z.s-row.s,u=Math.min(1,r),w=1-u**5*(126+u*(-420+u*(540+u*(-315+70*u)))),d=-630*u**4*(1-u)**4,a=-2520*u**3*(1-u)**3*(1-2*u);
  return row.samples.map((v,i)=>{
    let q=p[i],c=Math.cos(q[0]),s=Math.sin(q[0]),k=k0*c*c+k1*s*s,U=[v[0],...v.slice(5,11),0,0,0];
    for(let j=0;j<3;j++){
      let b=(j===2?-k:0)+q[2]*q[14+j],g=(j===0?-c:j===1?-s:0)-q[8+j];
      let y=(j===2?H:0)-q[5+j]-r*g+.5*r*r*b,h=-g+r*b;
      U[1+j]+=w*y;U[4+j]-=d*y+w*h;U[7+j]=-v[2]*v[14+j]+a*y+2*d*h+w*b;
    }
    return U;
  });
 });
}
function table(n,d){
 let m=n+1,h=Math.PI/(2*n),D=Array.from({length:4},()=>new Float64Array(d*m*m));
 for(let p=0;p<4;p++)for(let k=(p&1);k<=2*n;k+=2){
   let sin=p<2?(k&1)===0:(k&1)===1;
   if(sin&&(k===0||k===2*n))continue;
   let z=sin?Math.sin:Math.cos,w=(k===0||k===2*n?1:2)/n;
   for(let i=0;i<=n;i++)for(let j=1;j<=d;j++){
     let c=(h*k)**j*w*z(k*i*h+j*Math.PI/2);
     if((i===0||i===n)&&((i===0?sin:(p===0||p===1))?j%2===0:j%2===1))c=0;
     for(let l=0;l<=n;l++)D[p][((j-1)*m+i)*m+l]+=c*z(k*l*h)*(l===0||l===n?.5:1)
   }
 }
 return D;
}
function prepare(data,d=4){
 const grids=polarJets(data),n=grids[0].length-1,m=n+1,h=Math.PI/(2*n),D=table(n,d),B=widthBasis(d),step=10*(d+1);
 let p=data.at(-1).samples,H=p[0][7],k0=p[0][2],k1=p[n][2],L=data.at(-1).s;
 let mind=1;
 const index=[0,1,3,2,1,3,2,1,3,2];
 let nodes=grids.map(row=>{
   let u=new Float64Array(m*step);
   for(let i=0;i<m;i++){
      for(let l=0;l<10;l++){
       let val=row[i][l];
       if(l===0)val-=i*h;
       const p=index[l];
       if(i===0&&(p===0||p===3)||i===n&&(p===0||p===1))val=0;
       u[i*step+l]=val;
      }
   }
   for(let i=0;i<m;i++)for(let j=1;j<=d;j++){
    for(let l=0;l<10;l++){
      let K=D[index[l]],a=0,off=((j-1)*m+i)*m;
      for(let b=0;b<m;b++)a+=K[off+b]*u[b*step+l];
      u[i*step+10*j+l]=a;
    }
   }
   mind=Math.min(mind,gaugeCheck(u,h,n,d));return u;
 });
 function rowAt(i,t){
   let val=new Float64Array(27);
   if(i===nodes.length-1){
     let c=Math.cos(t),s=Math.sin(t);val[2]=H;val[3]=-c;val[4]=-s;val[8]=-k0*c*c-k1*s*s;
     val[12]=s;val[13]=-c;val[17]=2*(k0-k1)*c*s;
     val[21]=c;val[22]=s;val[26]=2*(k0-k1)*(c*c-s*s);
     return val;
   }
   let Q=nodes[i],j=0,k=n;
   while(k-j>1){let l=(k+j)>>1;if(t<l*h+Q[l*step])k=l;else j=l}
   let u=(t-j*h-Q[j*step])/(h+Q[k*step]-Q[j*step]),wt,der,dd;
   for(let it=0;it<10;it++){
     wt=interpolateAt(B,u);let f=(j+u)*h-t;der=h;dd=0;
     for(let r=0;r<wt.length;r++){
       let x=Q[j*step+10*r];f+=wt[r][0]*x;der+=wt[r][1]*x;dd+=wt[r][2]*x;
     }
     if(der<=0)throw Error('grid reversed');
     if(Math.abs(f)<5e-15)break;
     if(it===9)throw Error('angle '+[i,j,t,u,f,der]);
     u-=f/der;
   }
   for(let r=0;r<wt.length;r++){
     let w=wt[r],a=w[1]/der,b=(w[2]-a*dd)/(der*der);
     for(let l=0;l<9;l++){
       let x=Q[j*step+10*r+l+1];val[l]+=x*w[0];val[l+9]+=x*a;val[l+18]+=x*b;
     }
   }
   return val;
 }
 function segment(i,x,lo,hi){
   let F=new Float64Array(18),w=interpolateAt(arcBasis,x),len=data[i+1].s-data[i].s;
   for(let j=0;j<6;j++){
    let q=j<3?lo:hi,b=w[j],idx=3*(j%3),scale=len**(j%3);
    for(let k=0;k<3;k++){
      let y=q[idx+k]*scale,u=q[idx+k+9]*scale,v=q[idx+k+18]*scale;
      F[k]+=b[0]*y;F[3+k]+=b[1]*y/len;F[6+k]+=b[0]*u;
      F[9+k]+=b[2]*y/(len*len);F[12+k]+=b[1]*u/len;F[15+k]+=b[0]*v;
    }
   }
   return F;
 }
 return {nodes,L,mind,rowAt,segment,n,h,step,B};
}

function reference(o,c,panels=2048){
 let {b,q,Lr}=o,beta=c.at(-1),X=beta/b-Lr/2,G=[];
 let s=0;
 function station(R,Rp,K){G.push({s,R,Rp,Q:-K*R})}
 function collect(f,p,B){station(1/f,-p/Math.hypot(1,p),B*f**4/(1+p*p)**2)}
 function speed(f,p){return Math.hypot(1,p)/(f*f)}
 function arc(x){return speed(Math.cos(b*x),-b*Math.sin(b*x))}
 for(let i=0;i<panels;i++){
  let h=X/panels,x=h*i;
  collect(Math.cos(b*x),-b*Math.sin(b*x),-b*b);s+=h*(arc(x)+4*arc(x+h/2)+arc(x+h))/6;
 }
 let f=Math.cos(b*X),p=-b*Math.sin(b*X),B=t=>-b*b+(q*q+b*b)*t*t*(3-2*t);
 for(let i=0;i<panels;i++){
   let h=Lr/panels,BB=B(i/panels),bm=B((i+.5)/panels),br=B((i+1)/panels);
   collect(f,p,BB);
   let k=BB*f,a=f+p*h/2,w=p+k*h/2,l=bm*a,d=f+w*h/2,r=p+l*h/2,m=bm*d,e=f+h*r,t=p+h*m,y=br*e;
   s+=h*(speed(f,p)+2*speed(a,w)+2*speed(d,r)+speed(e,t))/6;
   f+=h*(p+2*w+2*r+t)/6;p+=h*(k+2*l+2*m+y)/6;
 }
 let alpha=(f+p/q)/2,bet=f-alpha;
 function cap(y){return Math.hypot(y,q*(alpha-bet*y*y))/(q*(alpha+bet*y*y)**2)}
 for(let i=0;i<=panels;i++){
   let h=1/panels,y=1-h*i,ff=alpha+bet*y*y,p=q*(alpha-bet*y*y),A=Math.hypot(y,p);
   station(y/ff,-p/A,q*q*(ff/A)**4);
   if(i!==panels)s+=h*(cap(y)+4*cap(y-h/2)+cap(y-h))/6;
 }
 function radius(z){
   if(z>=s)return 0;
   let i=0,j=G.length-1;
   while(j-i>1){let m=(i+j)>>1;if(z<G[m].s)j=m;else i=m}
   let l=G[i],r=G[j],h=r.s-l.s,w=interpolateAt(arcBasis,(z-l.s)/h);
   return w[0][0]*l.R+w[1][0]*h*l.Rp+w[2][0]*h*h*l.Q+w[3][0]*r.R+w[4][0]*h*r.Rp+w[5][0]*h*h*r.Q;
 }
 return {L:s,radius};
}
function assess(data,ref,N=40,M=3,d=4){
 const {rowAt,segment,L,mind}=prepare(data,d),scale=L/ref.L;
 let support=Infinity,worst=0,peak=0,diam=0,where=null,near=null,wx=0,wy=0,Z=0;
 let Rs=data.slice(0,-1).map((x,i)=>Array.from({length:M},(_,k)=>ref.radius((x.s+(data[i+1].s-x.s)*k/M)/scale)));
 for(let j=0;j<=N;j++){
   let t=j*Math.PI/(2*N),lo=rowAt(0,t);
   for(let i=0;i<data.length-1;i++){
      let hi=rowAt(i+1,t);
      for(let k=0;k<M;k++){
        let F=segment(i,k/M,lo,hi),R=Rs[i][k],x=F[3]*scale,y=F[4]*scale,z=F[5]*scale,a=F[6]/R,b=F[7]/R,c=F[8]/R;
        let e=x*x+y*y+z*z,f=x*a+y*b+z*c,g=a*a+b*b+c*c;
        let err=.5*(Math.abs(e+g-2)+Math.hypot(e-g,2*f));
        if(err>worst){worst=err;where=[i,k,j,e-1,f,g-1,R]}
        let X=b*z-c*y,Y=c*x-a*z,Z=a*y-b*x,D=Math.sqrt(e*g-f*f);
        support=Math.min(support,(X*F[0]+Y*F[1]+Z*F[2])/D);
        let dot=p=>-(X*F[p]+Y*F[p+1]+Z*F[p+2])/D;
        let l=dot(9)*scale*scale,m=dot(12)*scale/R,n=dot(15)/(R*R);
        let H=(l*g+n*e-2*m*f)/(2*D*D),K=(l*n-m*m)/(D*D);
        let cap=Math.abs(H)+Math.sqrt(Math.max(0,H*H-K));if(cap>peak){peak=cap;near=[i,k,j,l,m,n]}
        diam=Math.max(diam,2*Math.hypot(F[0],F[1],F[2]));
      }
      lo=hi;
   }
 }
 return {support,mind,worst,where,peak,near,diam,rho:1/(peak*diam),scale}
}

function model(mesh={}){
 let data=source.rows(mesh),ref=reference(source.settings,source.coefficients);
 let {rowAt,segment,L,mind}=prepare(data),scale=L/ref.L;
 function at(s,t,phase=0){
   // phase is an actual shift angle in radians. The six triples are
   // X, X_s, X_theta, X_ss, X_s_theta, X_theta_theta in the fixed metric.
   let z=Math.abs(s)*scale,sz=s<0?-1:1;
   if(Math.abs(s)>ref.L+1e-13)throw Error('meridian coordinate');
   let u=t+phase,X=Math.cos(u),Y=Math.sin(u),sx=X<0?-1:1,sy=Y<0?-1:1;
   let angle=Math.atan2(Math.abs(Y),Math.abs(X)),i=0,j=data.length-1;
   while(j-i>1){let k=(i+j)>>1;if(z<data[k].s)j=k;else i=k}
   let h=(z-data[i].s)/(data[j].s-data[i].s);
   let r=segment(i,Math.min(1,Math.max(0,h)),rowAt(i,angle),rowAt(j,angle));
   let P=[sx,sy,sz],S=[1,sz*scale,sx*sy,scale*scale,sz*scale*sx*sy,1];
   for(let k=0;k<18;k++)r[k]*=P[k%3]*S[Math.floor(k/3)];
   return r;
 }
 return {L:ref.L,radius:s=>ref.radius(Math.abs(s)),at,mind};
}
function diagnostic(mesh={}){
 let data=source.rows(mesh),ref=reference(source.settings,source.coefficients);
 return assess(data,ref,mesh.N||source.settings.N,4);
}
module.exports={model,diagnostic};
if(require.main===module){
 for(let mesh of [{},source.medium,source.fine]){
  console.log(JSON.stringify(diagnostic(mesh)));
 }
}
