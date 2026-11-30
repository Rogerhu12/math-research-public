// Periodic physical Gauss-Codazzi evolution across the complete first acceleration.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {createHash} from 'node:crypto';

const length=1/5, v=19/100;
const eta=.05;
function geometry(s){
 const t=Math.max(0,Math.min(1,s/length)),x=Math.min(t,1-t),u=x<=eta?(x**3/eta**2-x**4/(2*eta**3))/(1-eta):(x-eta/2)/(1-eta),p=x<=eta?(x**4/(4*eta**2)-x**5/(10*eta**3))/(1-eta):(x*x/2-eta*x/2+.15*eta**2)/(1-eta);
 const vel=v*(t<=.5?u:1-u),r=1+length*v*(t<=.5?p:t-.5+p),acc=v*(x<=eta?3*(x/eta)**2-2*(x/eta)**3:1)/(length*(1-eta));return [r,vel,-acc/r];}
function initial(coeff,N) {
  const period=2*Math.PI/3,field=new Float64Array(2*N);
  function at(phi) {
    let rho=1,u=phi;
    for(let j=0;j<coeff.length;j++){
      const m=3*(j+1),c=(1-m*m)*coeff[j];
      rho+=c*Math.cos(m*phi);
      u+=c*Math.sin(m*phi)/m;
    }
    return [u,rho];
  }
  for(let i=0;i<N;i++){
    let lo=0,hi=period;
    for(let j=0;j<50;j++){
      const mid=(lo+hi)/2;
      if(at(mid)[0]<i*period/N)lo=mid;else hi=mid;
    }
    field[i]=1/at((lo+hi)/2)[1];
  }
  return field;
}
function evolve(coeff,N,step) {
  const h=2*Math.PI/(3*N), through=length;
  const count=Math.round(through/step),ds=through/count;
  const field=initial(coeff,N);
  const [P,A,B,C,D,T]=Array.from({length:6},()=>new Float64Array(2*N));
  const diff=(u,i,off)=>(u[(i-2+N)%N+off]-8*u[(i-1+N)%N+off]+
    8*u[(i+1)%N+off]-u[(i+2)%N+off])/(12*h);
  function rhs(s,y,out) {
    const [r,vr,K]=geometry(s);
    for(let i=0;i<N;i++){
      if(!(y[i]>0 && Number.isFinite(y[i]+y[N+i])))throw Error('Angular curvature chart lost');
      P[i]=(K+y[N+i]*y[N+i])/y[i];
    }
    for(let i=0;i<N;i++){
      out[i]=(diff(y,i,N)+vr*(P[i]-y[i]))/r;
      out[N+i]=(diff(P,i,0)-2*vr*y[N+i])/r;
    }
  }
  const rows=[];let maxk=0,mink=1/0,peak=null,final=null;
  for(let j=0;j<=count;j++){
    const s=j*ds;
    {
      const [r,vr,K]=geometry(s);let min=Infinity,max=0,kmin=Infinity,mq=0,worst=0;
      for(let i=0;i<N;i++){const k=field[i],q=field[N+i],p=(K+q*q)/k,peak=Math.abs(p+k)/2+Math.hypot((p-k)/2,q);
         if(peak>max){max=peak;worst=i;}
         kmin=Math.min(kmin,k);mq=Math.max(mq,Math.abs(q));min=Math.min(min,p);}
      if(max>maxk){maxk=max;peak={s,index:worst};} mink=Math.min(mink,kmin);if(j===count)final=Array.from(field); if(j%Math.max(1,Math.round(count/20))===0||j===count)rows.push({s,K,kmin,minP:min,curvature:max,qmax:mq,worst});
    }
    if(j===count)break;
    rhs(s,field,A);
    for(let i=0;i<T.length;i++)T[i]=field[i]+ds*A[i]/2;
    rhs(s+ds/2,T,B);
    for(let i=0;i<T.length;i++)T[i]=field[i]+ds*B[i]/2;
    rhs(s+ds/2,T,C);
    for(let i=0;i<T.length;i++)T[i]=field[i]+ds*C[i];
    rhs(s+ds,T,D);
    for(let i=0;i<T.length;i++)field[i]+=ds*(A[i]+2*B[i]+2*C[i]+D[i])/6;
  }
  return {N,step:ds,rows,maxk,mink,peak,final};
}

const coefficients=[7/48,-2/105,1/320,-1/2574,1/40320];
const levels=[];
let previous=null;
for(const [N,h] of [[128,.0002],[256,.0001],[512,.00005],[1024,.000025]]){
  const {final,...row}=evolve(coefficients,N,h);
  row.previous_level_terminal_difference=previous===null?null:
    Math.max(...previous.map((x,i)=>Math.abs(x-final[2*i])));
  previous=final;
  assert(row.mink>0 && Number.isFinite(row.maxk));
  levels.push(row);
}
const data={meridian:{length,terminal_speed:v,eta},core_support_coefficients:coefficients,levels};
const bytes=JSON.stringify(data,null,2)+'\n';
if(process.argv[2])fs.writeFileSync(process.argv[2],bytes,{flag:'wx'});
console.log(createHash('sha256').update(bytes).digest('hex'));
for(const row of levels)console.log(row.N,row.maxk,row.mink,row.rows.at(-1).curvature,row.previous_level_terminal_difference);
