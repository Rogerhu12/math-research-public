'use strict';
const I=require('./3f95_strong_waist_paired_wing_volume_intervals.cjs'),A=require('./3f95_strong_waist_paired_wing_volume_angular.cjs');
const {p,q,a,s,m,k,d,n,pi,sq,rt,pow}=I,zero=p(0),one=p(1),width=q(14,25);
function smoothRange(co,x,order=0){
 const mid=(x[0]+x[1])/2,dx=s(x,p(mid));
 let out=zero,fac=1;
 const terms=[];
 for(let j=0;j+order<co.length;j++){
  if(j)fac*=j;let b=zero;
  for(let l=co.length-1;l>=order+j;l--){let v=co[l];for(let n=0;n<order+j;n++)v*=l-n;b=a(m(b,p(mid)),p(v));}
  terms.push(d(b,p(fac)));
 }
 for(let i=terms.length-1;i>=0;i--)out=a(terms[i],m(out,dx));return out;
}
function mesh(N,beta){
 if(N%800)throw Error('radial subdivision must split every physical donor and transition knot');
 let length=zero;const rows=[],at=Array.from({length:6},()=>[]);
 for(let j=0;j<6;j++)for(let i=0;i<N;i++){
  at[j][i]=length;const x=[q(i,N)[0],q(i+1,N)[1]],v=j===0||j===3?s(one,x):x,ic=j===0||j===3?N-1-i:i;
  const early=ic<9*N/200,g=A.nativeChart(j,x,early,beta),center=A.nativeChart(j,q(2*i+1,2*N),early,beta);
  // Pair the two halves around the exact midpoint. A shared constant
  // derivative cancels, leaving h^2 * diameter(speed') / 8.
  const radius=I.d(I.s(p(g.acc[1]),p(g.acc[0])),p(8*N*N))[1];
  const next=a(length,a(d(center.speed,p(N)),[-radius,radius]));
  const c={j,i,v,x,g,range:[length[0],next[1]],donor:(j===0||j===5)&&ic>=16*N/25};
  if(c.donor){c.side=j===5?1:0;c.sign=c.side?1:-1;c.cell=Math.floor((N-1-ic)/(9*N/800));
   c.local=d(s(v,s(one,q(9*c.cell,800))),q(-9,800));}
  rows.push(c);length=next;
 }
 const left=at[0][9*N/25],right=at[5][16*N/25];
 for(const c of rows){
  c.wave=A.frequencies(d(m(k(2,pi),c.range),length),4);c.wx=d(m(k(2,pi),c.g.speed),length);
  if(c.donor)continue;
  c.radial=A.radial(c.g,A.nativeChart(5,q(16,25),false,beta));
  c.add=[];
  for(const side of [0,1]){const dist=side?s(right,c.range):s(c.range,left),raw=s(one,d(dist,width));
   if(raw[1]<=0)continue;const xi=[Math.max(0,raw[0]),Math.max(0,raw[1])],sg=side?1:-1;
   const val=[],dx=[];for(let j=0;j<3;j++){const w=pow(width,j);val[j]=m(w,smoothRange(I.smooth[j],xi));
    dx[j]=m(m(k(sg,c.g.speed),d(w,width)),smoothRange(I.smooth[j],xi,1));}
   c.add.push({side,val,dx});
  }
 }
 return rows;
}
function physical(body,c){
 const term=[];
 for(const [r,o] of [[0,0],[1,0],[0,1]])term.push(A.vec(j=>{
  if(c.donor)return k(r?c.sign:1,A.hermite(body.rows[c.side],c.cell,c.local,r,o,j));
  let v=body.base(c.g,r,o,j,c.radial);
  for(const wk of c.add){const gap=body.gap[wk.side][o][j],wt=r?wk.dx:wk.val;
   for(let l=0;l<3;l++)v=a(v,m(gap[l],wt[l]));}return v;
 }));
 return A.addWorld(body,c.wave,c.wx,term);
}
function det(x){const [a0,b,c]=x;
 return a(a(m(a0[0],s(m(b[1],c[2]),m(b[2],c[1]))),m(a0[1],s(m(b[2],c[0]),m(b[0],c[2])))),
 m(a0[2],s(m(b[0],c[1]),m(b[1],c[0]))));}
function volume(field,donors,beta,N=800,lo=0,hi=83){
 if(!(Number.isInteger(lo)&&Number.isInteger(hi)&&0<=lo&&lo<hi&&hi<=83))throw Error('angular slice');
 const cells=mesh(N,p(beta)),res=[],per=[];
 for(let t=0;t<=1;t++){
  const data=donors.map(o=>A.donor(o,t)),parts=Array.from({length:6},()=>zero);
  for(let i=lo;i<hi;i++){
   const u=m(k(2,pi),q(i,83)),fo=A.frequencies(u,27),rows=data.map(z=>A.angular(z,fo));
   // The common equator takes its position and first two derivatives
   // from the negative side, converted separately to positive-side v.
   for(let o=0;o<2;o++)for(let j=0;j<3;j++){
    rows[1][0][0][o][j]=rows[0][0][0][o][j];rows[1][0][1][o][j]=n(rows[0][0][1][o][j]);
    rows[1][0][2][o][j]=a(rows[0][0][2][o][j],m(q(800,391),rows[1][0][1][o][j]));
   }
   const body=A.anchor(rows,A.weights(field,t,fo),u,p(beta));
   for(const c of cells)parts[c.j]=a(parts[c.j],det(physical(body,c)));
  }
  const factor=d(k(2,pi),p(3*N*83)),row=parts.map(z=>m(z,factor));per.push(row);res.push(row.reduce(a,zero));
 }
 return {N,nu:83,angular_slice:[lo,hi],charts:per,partial_volumes:res};
}
module.exports={volume,mesh,physical,det};