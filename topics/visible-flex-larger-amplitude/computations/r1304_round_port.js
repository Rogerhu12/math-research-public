/* Reconstruct a fixed-metric R1304 negative-curvature annulus.
   Run with Node: node r1304_round_port.js [quarterNodes=97] [lambda=0]
   Diagnostics differentiate the reconstructed Cartesian positions in angle.
   The two caps and the remaining shoulders are outside this computation. */
'use strict';
const PI=Math.PI,R0=.8590125446526646,C=191/50,S=2527/20000;
function binomial(n,j){
  let c=1;for(let k=0;k<j;k++)c=c*(n-k)/(k+1);return c;
}
function waist(q,lambda){
  let phi=q,d=1;
  for(const [p,weight] of [[16,1-lambda],[14,lambda]]){
    for(let j=1;j<=p/2;j++){
      const b=weight*binomial(p,p/2-j)/binomial(p,p/2);
      phi+=b*Math.sin(2*j*q)/(2*j);
      d+=b*Math.cos(2*j*q);
    }
  }
  return [phi,d];
}
function profile(s){
  const c=Math.cos(C*s),r=R0+(1-c)/(2*C);
  return [r,Math.sin(C*s)/2,-C*c/(2*r)];
}
// Rows of Y are n,m, followed by Cartesian X,T,E,N.
function initial(n,lambda){
  const y=new Float64Array(14*n),dq=PI/(2*(n-1));let yy=0,zz=0;
  for(let i=0;i<n;i++){
    const j=14*i,[angle,d]=waist(i*dq,lambda);
    if(i){
      const h=dq/8;
      for(let k=0;k<8;k++){
        const q=(i-1)*dq+k*h;
        for(const [b,w] of [[0,1],[.5,4],[1,1]]){
          const a=waist(q+h*b,lambda)[0];
          yy-=R0*h*w*Math.cos(a)/6;zz-=R0*h*w*Math.sin(a)/6;
        }
      }
    }
    y.set([d/R0,0,0,yy,zz,1,0,0,0,-Math.cos(angle),-Math.sin(angle),0,Math.sin(angle),-Math.cos(angle)],j);
  }
  for(let i=0;i<n;i++)y[14*i+4]-=zz;
  return y;
}
function rhs(s,y,n){
  const [r,rs,K]=profile(s),dq=PI/(2*(n-1)),dy=new Float64Array(y.length);
  const m=new Float64Array(n),l=new Float64Array(n);
  for(let i=0;i<n;i++){m[i]=y[14*i+1];l[i]=(K+m[i]**2)/y[14*i];}
  function read(a,i,sg){
    if(i<0)return sg*a[-i];if(i>=n)return sg*a[2*n-2-i];return a[i];
  }
  function diff(a,i,sg){
    return (-read(a,i-3,sg)+9*read(a,i-2,sg)-45*read(a,i-1,sg)
      +45*read(a,i+1,sg)-9*read(a,i+2,sg)+read(a,i+3,sg))/(60*dq);
  }
  for(let i=0;i<n;i++){
    const j=i*14;
    dy[j]=(diff(m,i,-1)+rs*(l[i]-y[j]))/r;
    dy[j+1]=(diff(l,i,1)-2*rs*m[i])/r;
    for(let k=0;k<3;k++){
      const [t,e,b]=[y[j+5+k],y[j+8+k],y[j+11+k]];
      dy[j+2+k]=t;dy[j+5+k]=l[i]*b;dy[j+8+k]=m[i]*b;
      dy[j+11+k]=-l[i]*t-m[i]*e;
    }
  }
  return dy;
}
function march(n,lambda,samples=32,sub=20){
  if(n<7||!(lambda>=0&&lambda<=1)||!Number.isInteger(n))throw Error('bad input');
  let y=initial(n,lambda);const rows=[[0,y.slice()]],h=S/(samples*sub);
  for(let j=0;j<samples*sub;j++){
    const s=j*h,a=rhs(s,y,n),b=rhs(s+h/2,y.map((x,i)=>x+h*a[i]/2),n);
    const c=rhs(s+h/2,y.map((x,i)=>x+h*b[i]/2),n),d=rhs(s+h,y.map((x,i)=>x+h*c[i]),n);
    for(let i=0;i<y.length;i++)y[i]+=h*(a[i]+2*b[i]+2*c[i]+d[i])/6;
    if((j+1)%sub===0)rows.push([h*(j+1),y.slice()]);
  }
  return rows;
}
function interpolate(z,axis,der,qt){
  const n=z.length-1,odd=axis===1,coeff=[];
  for(let j=0;j<(axis===0?n+1:n);j++){
    const w=axis===0?2*j:2*j+1;let sum=0;
    for(let i=0;i<=n;i++){
      const a=w*PI*i/(2*n);
      sum+=(i===0||i===n?.5:1)*z[i]*(odd?Math.sin(a):Math.cos(a));
    }
    const fac=axis===0&&(j===0||j===n)?1:2;
    coeff.push([w,fac/n*sum*w**der]);
  }
  return qt.map(q=>{
    let u=0;for(const [w,c] of coeff){
      const a=w*q+der*PI/2;u+=c*(odd?Math.sin(a):Math.cos(a));
    }
    return u;
  });
}
function dot(a,b){return a.reduce((s,v,j)=>s+v*b[j],0);}
function cross(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];}
function normSym2(a,b,c){return Math.abs((a+c)/2)+Math.hypot((a-c)/2,b);}
function audit(rows,n){
  const qt=Array.from({length:2*n-1},(_,j)=>PI*j/(4*(n-1)));let peak=0,curvature=0,frame=0;
  for(const [s,y] of rows){
    const [r,rs,K]=profile(s);
    const V=Array.from({length:3},(_,axis)=>{
      let x=[],t=[],tt=[];
      for(let j=0;j<n;j++){
        const i=14*j,l=(K+y[i+1]**2)/y[i];
        x.push(y[i+2+axis]);t.push(y[i+5+axis]);tt.push(l*y[i+11+axis]);
      }
      return [interpolate(t,axis,0,qt),interpolate(x,axis,1,qt),
        interpolate(tt,axis,0,qt),interpolate(t,axis,1,qt),interpolate(x,axis,2,qt)];
    });
    for(let j=0;j<qt.length;j++){
      const [t,q,tt,tq,qq]=Array.from({length:5},(_,d)=>V.map(z=>z[d][j]));
      const E=dot(t,t),F=dot(t,q),G=dot(q,q),N=cross(t,q),len=Math.hypot(...N);
      const a=dot(N,tt)/len,b=dot(N,tq)/len,c=dot(N,qq)/len,det=E*G-F*F;
      const mean=(a*G-2*b*F+c*E)/(2*det);
      peak=Math.max(peak,normSym2(E-1,F/r,G/(r*r)-1));
      curvature=Math.max(curvature,Math.abs(mean)+Math.sqrt(Math.max(0,mean*mean-(a*c-b*b)/det)));
      if(j%2===0)for(let k=0;k<3;k++)frame=Math.max(frame,Math.abs(q[k]/r-y[7*j+8+k]));
    }
  }
  return {peak,curvature,frame,count:rows.length*qt.length};
}
function run(n,lambda,sub=24){
  const data=march(n,lambda,32,sub);
  return {quarter_nodes:n,lambda,half_width:S,metric:profile(S),...audit(data,n)};
}
function writeMesh(path,data,n,phase){
  const fs=require('node:fs'),m=4*(n-1),out=['# Open R1304 annulus; phase in radians'];
  const all=[...data.slice(1).reverse().map(([s,y])=>[-s,y]),...data],qstep=2*PI/m;
  for(const [s,y] of all){
    const fold=Array.from({length:m},(_,i)=>{
      const q=((i*qstep+phase)%(2*PI)+2*PI)%(2*PI);
      return [Math.atan2(Math.abs(Math.sin(q)),Math.abs(Math.cos(q))),
        Math.sign(Math.sin(q))||1,Math.sign(Math.cos(q))||1];
    });
    const X=Array.from({length:3},(_,axis)=>{
      const z=Array.from({length:n},(_,j)=>y[14*j+2+axis]);
      return interpolate(z,axis,0,fold.map(a=>a[0]));
    });
    for(let i=0;i<m;i++)out.push('v '+[X[0][i]*(s<0?-1:1),X[1][i]*fold[i][1],X[2][i]*fold[i][2]].join(' '));
  }
  for(let j=0;j<all.length-1;j++)for(let i=0;i<m;i++){
    const a=1+j*m+i,b=1+j*m+(i+1)%m;
    out.push('f '+[a,a+m,b+m].join(' '),'f '+[a,b+m,b].join(' '));
  }
  fs.writeFileSync(path,out.join('\n')+'\n');
}
if(typeof module!=='undefined')module.exports={waist,profile,initial,march,interpolate,audit,run};
if(typeof require!=='undefined' && require.main===module){
  const n=Number(process.argv[2]||97),lambda=Number(process.argv[3]||0),sub=Number(process.argv[4]||24);
  const rows=march(n,lambda,32,sub);
  console.log(JSON.stringify({quarter_nodes:n,lambda,half_width:S,metric:profile(S),...audit(rows,n)}));
  if(process.argv[5])writeMesh(process.argv[5],rows,n,Number(process.argv[6]||0));
}
