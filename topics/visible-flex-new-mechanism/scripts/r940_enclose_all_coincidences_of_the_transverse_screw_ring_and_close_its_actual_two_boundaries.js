'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
function certifyEmbeddedScrew(g,N=1024,H=48,i0=0,i1=H){
 const {I,one,zero,Q,pi,neg,add,sub,mul,div,root,sq,scale}=g,pi2=div(pi,I(2)),dt=div(scale(pi,4),I(N));
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
 const B=Q(8,5),P=Q(7,20),r0=Q(12,5),half=N/2,span=scale(P,2),grid=[];
 const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])],abs=a=>Math.max(a[0],-a[1]),loabs=a=>Math.max(0,a[0],-a[1]);
 function rootAt(j){
   if(j===0)return {x:zero,om:one};
   const d=2n**40n,J=BigInt(j),H0=BigInt(H);
   function s(x){const B=d*d+x*x,Bd=2n*x*d,P=12n*B-10n*x*d,Pd=12n*Bd-10n*d*d,z=d*d-x*x,zd=-2n*x*d,M=25n*z*z+64n*x*x*B,Md=50n*z*zd+64n*(2n*x*d*B+x*x*Bd),D=16n*P*P*H0*H0-625n*J*J*B*B,Dd=32n*P*Pd*H0*H0-1250n*J*J*B*Bd;return (2n*Pd*z+2n*zd*P)*D*M-P*z*(Dd*M+D*Md);}
   let a=0n,b=d*2n/5n+1n;while(b-a>1n){const x=(a+b)/2n;if(s(x)>0n)a=x;else b=x;}
   const x=[Q(Number(a),Number(d))[0],Q(Number(b),Number(d))[1]],den=add(one,sq(x)),co=div(sub(one,sq(x)),den),rr=sub(r0,div(scale(x,2),den)),K=add(sq(co),div(mul(sq(B),sq(x)),den)),pitch=Q(5*j,4*H),om=root(div(mul(sq(rr),sq(co)),mul(sub(sq(rr),sq(pitch)),K)));return{x,om};
 }
 for(let j=0;j<half;j++){const w=[scale(dt,j)[0],scale(dt,j+1)[1]],c=trig(w,true),s=trig(w,false),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),rr=add(r0,s),E=sq(rr),K=add(sq(c),mul(sq(B),sq(sh)));grid.push({c,s,sh,ch,rr,E,K});}
 const budget={maxTurns:0,minSeparation:Infinity,unresolved:0,first:[],angles:0,xCells:0,strict:0,local:0,N,H};
 for(let jh=i0;jh<i1;jh++){const h=hull(Q(5*jh,4*H),Q(5*(jh+1),4*H)),a=rootAt(jh),b=rootAt(jh+1),om=hull(a.om,b.om),xx=hull(a.x,b.x),S=[];let U=zero,Z=zero;
   for(let i=0;i<half;i++){const {c,s,sh,ch,rr,E,K}=grid[i],gap=sub(E,sq(h)),dr=div(mul(rr,c),mul(om,root(gap))),dd=sub(K,sq(dr)),slope=root(mul(div(E,gap),I(Math.max(0,dd[0]),Math.max(0,dd[1])))),flag=add(sh,mul(xx,ch)),v=flag[0]>=0?slope:flag[1]<=0?neg(slope):[-slope[1],slope[1]],u=sub(mul(P,ch),div(mul(h,v),E)),un=add(U,mul(u,dt)),zn=add(Z,mul(v,dt));
     S.push([add(U,mul(I(0,dt[1]),u)),add(Z,mul(I(0,dt[1]),v)),flag[0]>=0?1:flag[1]<=0?-1:0]);U=un;Z=zn;
   }
   for(let i=0;i<half;i++)S.push([sub(U,S[i][0]),sub(Z,S[i][1]),-S[i][2]]);
   let ur=[Math.min(...S.map(a=>a[0][0])),Math.max(...S.map(a=>a[0][1]))],turns=div(mul(om,add(span,sub(I(ur[1]),I(ur[0])))),scale(pi,2))[1];budget.maxTurns=Math.max(budget.maxTurns,turns);if(turns>=1)budget.angles++;
   for(let i=0;i<N;i++){for(const [k,reflection] of [[(i+half)%N,false],[(N+N/4-i-1)%N,true],[(2*N-N/4-i-1)%N,true]]){
      let gap=Math.min(Math.abs(k-i),N-Math.abs(k-i));if((S[i][2]!==0&&S[i][2]===S[k][2])||(reflection&&gap+1<=N/32)){budget.local++;continue;}
      const du=sub(S[k][0],S[i][0]),dz=sub(S[k][1],S[i][1]),m=Math.max(sub(I(loabs(du)),span)[0],loabs(dz));
      budget.minSeparation=Math.min(m,budget.minSeparation);budget.xCells++;if(m>0)budget.strict++;else{budget.unresolved++;if(budget.first.length<9)budget.first.push([jh,i,k]);}
   }}
 }return budget;
}
if(require.main===module){const r=certifyEmbeddedScrew(geometry(100,0,true));if(r.angles||r.unresolved||r.strict!==r.xCells)throw Error(JSON.stringify(r));console.log(JSON.stringify(r,null,2));}
module.exports=certifyEmbeddedScrew;
