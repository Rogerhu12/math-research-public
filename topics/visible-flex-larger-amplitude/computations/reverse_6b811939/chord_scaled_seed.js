'use strict';
function create(scale){const root3=Math.sqrt(3),rt=Math.sqrt(8/9),mu=Math.sqrt(2),v=(41-9*scale)/(41+9*scale),co=(v+1/v)/2,si=(v-1/v)/2;
const p0=[0,root3],p1=[root3*si,root3*co];
const A0=[.18*Math.sqrt(2/3),.36*Math.sqrt(2/3)],B0=[-.5/root3,.5/root3],A1=[.09*root3*si,.09*root3*co],B1=[-.55*root3*co,-.55*root3*si];
const pnode=[p0,[-.06,1.90],[-.425,2.04],[-.59,1.895],p1],vnode=[A0.map((x,j)=>x+B0[j]),[-.75,.8],[-1.20,-.04],[-.65,-.42],B1.map((x,j)=>x-A1[j])],anode=[A0,[.145,.37],[.025,.34],[-.05,.19],A1];
const KH=[[Math.sqrt(2)*.18**2,Math.sqrt(2)*.25**2],[4.5*mu*.06**2,2*mu*.55**2/3]];
for(let i=0;i<5;i++){
 if(i>0&&i<4){pnode[i][0]*=scale;pnode[i][1]=root3+(pnode[i][1]-root3)*scale;}
 vnode[i]=vnode[i].map(x=>x*scale);anode[i]=anode[i].map(x=>x*scale);
 }for(let j=0;j<2;j++)for(let v=0;v<2;v++)KH[j][v]*=scale**2;
 function fields(s){
 const j=Math.min(3,Math.floor(s*4)),u=4*s-j,pu=[],p=[],A=[];
 for(let l=0;l<2;l++){
 const c0=pnode[j][l],c1=vnode[j][l]/4,c2=3*(pnode[j+1][l]-c0)-2*c1-vnode[j+1][l]/4,c3=2*(c0-pnode[j+1][l])+c1+vnode[j+1][l]/4;
 p[l]=c0+u*(c1+u*(c2+u*c3));pu[l]=4*(c1+u*(2*c2+3*c3*u));A[l]=anode[j][l]+u*(anode[j+1][l]-anode[j][l]);
 }
 const alpha=j===0?1:j===3?-1:2-4*s,B=pu.map((x,i)=>x-alpha*A[i]),P=p[1]**2-p[0]**2-1,D=A[0]*B[1]-A[1]*B[0],R=Math.sqrt(P),V=A.map((x,j)=>(alpha*x-B[j])/R),
 h1=[B[1]/D,B[0]/D],h2=[A[1]/D,A[0]/D];
 return {p,A,B,P,D,R,V,h1,h2};
}
const init=[-Math.sqrt(32/27),Math.sqrt(2/27),2/3,-.5-Math.sqrt(2)/3],end=[Math.sqrt(2/27)*si,Math.sqrt(2/27)*co,2/3,init[3]];
function plan(n=192){
 const grid=Array.from({length:n*2+1},(_,j)=>{const s=j/(2*n),f=fields(s),g=Math.min(11,Math.floor(s*12)),u=12*s-g,
  on=j=>Math.max(0,1-Math.abs(s*12-j)),w0=on(0),w1=on(12),f0=KH[0].map((x,j)=>w0*x+w1*KH[1][j]);
 f.src=[f0,...Array.from({length:11},(_,j)=>[on(j+1),0]),...Array.from({length:11},(_,j)=>[0,on(j+1)])].map(c=>[c[0]*f.h1[0]+c[1]*f.h2[0],c[0]*f.h1[1]+c[1]*f.h2[1]]);return f;});
 const cols=Array.from({length:23},(_,j)=>j?[0,0,0,0]:init.slice()),rows=[],add=(a,b,h)=>a.map((x,j)=>x+b[j]*h);
 function rate(y,f,i){const v=f.V,dx=f.src[i];return [dx[0]-y[2]*v[0],dx[1]-y[2]*v[1],v[0]*y[0]-v[1]*y[1],dx[0]*f.p[0]-dx[1]*f.p[1]];}
 for(let i=0;i<=n;i++){const f=grid[i*2];
 if(i%3===0)for(const sign of [1,-1])rows.push(cols.map((y,j)=>sign*(f.p[0]*y[0]-f.p[1]*y[1]-y[3])+f.R*y[2]-(j?0:sign===1?1:0)));
 if(i===n)break;const m=grid[i*2+1],r=grid[i*2+2];
 for(let j=0;j<cols.length;j++){const y=cols[j],a=rate(y,f,j),b=rate(add(y,a,1/(2*n)),m,j),c=rate(add(y,b,1/(2*n)),m,j),d=rate(add(y,c,1/n),r,j);cols[j]=y.map((x,k)=>x+(a[k]+2*b[k]+2*c[k]+d[k])/(6*n));}
 }
 return {rows,end:end.map((x,j)=>cols.map((y,k)=>y[j]-(k?0:x))),minab:Math.min(...grid.map(t=>t.D)),minP:Math.min(...grid.map(t=>t.P))};
}
return {fields,plan,init,end,KH};}module.exports={create};