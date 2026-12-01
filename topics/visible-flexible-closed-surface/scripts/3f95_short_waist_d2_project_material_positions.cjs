'use strict';
// Rematerialize a fitted chart as a new finite physical Hermite--Fourier table.
const F=require('./3f95_short_waist_d2_prefix_finite.cjs');
const Six=require('./3f95_short_waist_d2_prefix_six.cjs');
const CX=require('./3f95_short_waist_d2_material_chart_diffeomorphism.cjs');
function choose(n,k){if(k<0||k>n)return 0;let y=1;for(let h=1;h<=k;h++)y=y*(n-h+1)/h;return y;}
function radial(n,k,x){return k<0||k>n?0:choose(n,k)*x**k*(1-x)**(n-k);}
function sourceCoordinates(t,end,u,c){
 const x=t/end;
 let xp=x,up=u,tx=1,ux=0,txx=0,uxx=0,j=0;
 for(let i=3;i<=8;i++){
   const b=radial(11,i,x);
   const d=11*(radial(10,i-1,x)-radial(10,i,x));
   const a=110*(radial(9,i-2,x)-2*radial(9,i-1,x)+radial(9,i,x));
   for(let k=0;k<=7;k++){
     const v=Math.cos(k*u)*c[j++];xp+=v*b;tx+=v*d;txx+=v*a/end;
     if(k){const w=Math.sin(k*u)*c[j++];up+=w*b;ux+=w*d/end;uxx+=w*a/(end*end);}
   }
 }
 const raw=xp*end;
 if(raw<0||raw>end||j!==c.length)throw Error('map leaves the actual closed chart');
 return {t:raw,u:up,tx,ux,txx,uxx};
}
function compose(field,j,t,u,c){
 const end=j===3?1:field.body.end,p=sourceCoordinates(t,end,u,c);
 const [P,V,U,A,B,D]=Six.six(F.fieldAt(field,j,p.t),j,p.t,p.u,0,false);
 return [P,V.map((v,h)=>v*p.tx+U[h]*p.ux),A.map((a,h)=>
   a*p.tx*p.tx+2*B[h]*p.tx*p.ux+D[h]*p.ux*p.ux+V[h]*p.txx+U[h]*p.uxx)];
}
function projected(field,controls,scale,N=192){
 if(N<96||N%2)throw Error('angular projection requires an even full circle');
 const charts=field.charts.map(chart=>{
   if(chart.j===4)return chart;
   const c=controls[chart.j].map(x=>scale*x);
   CX.prove(c);
   const table=Array.from({length:N},(_,i)=>{
     const u=2*Math.PI*i/N;
     return {u,cos:Array.from({length:41},(_,k)=>Math.cos(k*u)),
       sin:Array.from({length:41},(_,k)=>Math.sin(k*u))};
   });
   const rows=chart.knots.map((t,i)=>{
     if(i===0||i===chart.knots.length-1)return chart.rows[i];
     const raw=table.map(n=>compose(field,chart.j,t,n.u,c));
     return Array.from({length:3},(_,axis)=>Array.from({length:3},(_,a)=>
       Array.from({length:41},(_,k)=>{
         if(axis===1&&!k)return 0;
         let v=0;for(let l=0;l<N;l++)v+=raw[l][a][axis]*(axis===1?table[l].sin[k]:table[l].cos[k]);
         return v*(k?2:1)/N;
       })));
   });
   return {...chart,rows};
 });
 return {...field,charts};
}
module.exports={sourceCoordinates,compose,projected};
