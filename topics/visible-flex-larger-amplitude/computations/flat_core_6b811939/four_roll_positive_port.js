'use strict';
/* Height jets of either nearly umbilic it2 positive disk at the full r=2rho
 * circle. The frame starts at the actual pole, with N up and s increasing
 * toward the edge. All derivatives returned use circumferential r (not s).
 */
const {INPUT,oldPolar}=require('./four_roll_receiver');
const {capMetric,fit}=require('../south_6b811939/south_two_peak');
const {makeSpin}=require('../reverse_6b811939/r389_inner_m_disk');
const {solvePole}=require('../south_6b811939/south_pole_port'); // module exporting solvePole
const north={ n:[0,0,.3875714094438504,-.16582630050327474,.09134534641605724,
  -.0426991338132219,.023973188957832802,-.0011820270782868293],
 m:[0,-.18181159128552904,.002705119605785607,-.004885235438276413,
  -.013735851268654498,.004728764712777666,-.010191854323742663]};
function positiveCap(chart='m',J=7,nr=16,target=0){
 const g=capMetric(INPUT.R,INPUT.p,INPUT.K,{weights:INPUT.weights});
 if(target==='ordinary'){
   const a=(chart==='n'?north.n.slice(1):north.m.slice()).slice(0,J);
   while(a.length<J)a.push(0);a[0]=chart==='n'?-.6962148056666755:-.3125410074187707;
   return {cap:fit(makeSpin(g,J,nr,chart),a,null),rows:[]};
 }
 return solvePole(north,g,J,nr,chart,makeSpin,fit,target);
}
/* Differentiate the physical Gauss-Weingarten ray ODE twice in the
 * material longitude; angular height derivatives are of the developed map.
 * all=true also returns the actual three Cartesian components for welding.
 */
function wrap(cap,r,steps=48,all=false){
 const polar=oldPolar();let lo=0,hi=.64;
 for(let i=0;i<58;i++){let x=(lo+hi)/2;if(polar(x).r<r)lo=x;else hi=x;}
 const xm=(lo+hi)/2,h=xm/steps,tab=[];
 for(let j=0;j<=2*steps;j++){const x=h*j/2;tab.push([cap.metric(x),cap.coeff(x)]);}
 const geo=polar(xm),p=geo.p,pr=-geo.K*r/p;
 return q=>{
  const cs=tab[0][1].map((_,j)=>Math.cos(2*j*q)),sn=tab[0][1].map((_,j)=>Math.sin(2*j*q));
  function fields(i){
   const c=tab[i][1],L=tab[i][0],f=new Float64Array(7);f[0]=L;
   for(let j=0;j<c.length;j++){const n=2*j,lc=c[j][0]*cs[j],ms=c[j][1]*sn[j];
    f[1]+=lc;f[2]+=ms;f[3]-=n*c[j][0]*sn[j];f[4]+=n*c[j][1]*cs[j];
    f[5]-=n*n*lc;f[6]-=n*n*ms;
   }return f;
  }
  const dims=all?3:1,len=12*dims,y=new Float64Array(len),tmp=new Float64Array(len),
    k1=new Float64Array(len),k2=new Float64Array(len),k3=new Float64Array(len),k4=new Float64Array(len);
  const co=Math.cos(q),si=Math.sin(q);
  if(all){
   y.set([0,co,-si,0,0,-si,-co,0,0,-co,si,0],0);
   y.set([0,si,co,0,0,co,-si,0,0,-si,-co,0],12);
  }
  y[(dims-1)*12+3]=1;
  function deriv(x,f,k){
   const [L,l,m,lq,mq,lqq,mqq]=f;
   for(let j=0;j<len;j+=12){
    for(let a=0;a<=8;a+=4){let i=j+a;k[i]=L*x[i+1];k[i+1]=L*l*x[i+3];
     k[i+2]=L*m*x[i+3];k[i+3]=-L*(l*x[i+1]+m*x[i+2]);}
    k[j+5]+=L*lq*x[j+3];k[j+6]+=L*mq*x[j+3];k[j+7]-=L*(lq*x[j+1]+mq*x[j+2]);
    k[j+9]+=L*(2*lq*x[j+7]+lqq*x[j+3]);k[j+10]+=L*(2*mq*x[j+7]+mqq*x[j+3]);
    k[j+11]-=L*(2*lq*x[j+5]+2*mq*x[j+6]+lqq*x[j+1]+mqq*x[j+2]);
   }
  }
  let a=fields(0);
  for(let i=0;i<steps;i++){
   const b=fields(2*i+1),c=fields(2*i+2);deriv(y,a,k1);
   for(let j=0;j<len;j++)tmp[j]=y[j]+h*.5*k1[j];deriv(tmp,b,k2);
   for(let j=0;j<len;j++)tmp[j]=y[j]+h*.5*k2[j];deriv(tmp,b,k3);
   for(let j=0;j<len;j++)tmp[j]=y[j]+h*k3[j];deriv(tmp,c,k4);
   for(let j=0;j<len;j++)y[j]+=h*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6;a=c;
  }
  function jet(i){return [y[i],y[i+1]/p,y[i+4],(a[1]*y[i+3]-y[i+1]*pr)/(p*p),y[i+5]/p,y[i+8]];}
  const j=(dims-1)*12,z=jet(j);
  const R={q,r,z:z[0],zr:z[1],zq:z[2],zrr:z[3],zrq:z[4],zqq:z[5],Nz:y[j+3],l:a[1],m:a[2]};
  if(all){R.cart=[jet(0),jet(12),z];R.frame=[1,2,3].map(k=>[y[k],y[12+k],y[24+k]]);}
  return R;
 };
}
if(typeof module!=='undefined')module.exports={north,positiveCap,wrap};
