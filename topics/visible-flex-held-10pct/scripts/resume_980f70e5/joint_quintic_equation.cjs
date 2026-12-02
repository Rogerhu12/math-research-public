"use strict";
const fs=require("node:fs");
const rawKernel=require("./raw100_inward_height.cjs"),{hash,words}=require("./joint_positive_height.cjs");
const common=require("./joint_common_positive_annulus.cjs"),guard=require("./joint_positive_annulus_guard.cjs");
function collocationTrial(v,raw,geo,lib,opt={}){
 const libRad=lib.radial,{hex,lattice}=lib,Nt=opt.angles||256,lat=lattice(Nt),M=v.jets[0][0].length-1,N=v.rat.length-1,r=v.rat.map(([a,b])=>a/b),scale=(r[N]-r[0])/N,scale2=scale*scale;
 const R=hex(raw.R_hex),W=hex(raw.W_hex),co=geo.coefficients_hex.map(hex),wave=Array.from({length:M+1},(_,j)=>2*j);
 let J=v.jets.map(n=>n.map(row=>Float64Array.from(row,x=>-x)));
 const inv=(a,odd)=>{let re=new Float64Array(Nt),im=new Float64Array(Nt);if(!odd)re[0]=Nt*a[0];for(let m=1;m<=M;m++)if(odd){im[m]=-Nt*a[m]/2;im[Nt-m]=-im[m];}else re[m]=re[Nt-m]=Nt*a[m]/2;lat.fft(re,im,true);return re;};
 function jacobi(L,H,h,x){
  const jj=[new Float64Array(M+1),new Float64Array(M+1),new Float64Array(M+1)];
  for(let k=0;k<=M;k++){if(x===0||x===1){const e=x===0?L:H;for(let d=0;d<3;d++)jj[d][k]=e[d][k];continue;}
   const z=L[0][k],s=h*L[1][k],a=h*h*L[2][k]/2,dh=(H[0][k]-z)-s-a,ds=h*H[1][k]-s-2*a,da=h*h*H[2][k]-2*a;
   const c=10*dh-4*ds+da/2,d=-15*dh+7*ds-da,e=6*dh-3*ds+da/2;
   jj[0][k]=z+x*(s+x*(a+x*(c+x*(d+x*e))));jj[1][k]=(s+x*(2*a+x*(3*c+x*(4*d+5*x*e))))/h;jj[2][k]=(2*a+x*(6*c+x*(12*d+20*x*e)))/(h*h);
  }return jj;
 }
 function basis(x,h){
  const h2=h*h,T=[];
  for(let a=0;a<6;a++){
   const t=[0,0,0,0,0,0];t[a]=1;const b=t[0],s=h*t[1]/scale,A=h2*t[2]/(2*scale2),D=t[3]-b-s-A,ds=h*t[4]/scale-s-2*A,da=h2*t[5]/scale2-2*A;
   const c=10*D-4*ds+da/2,d=-15*D+7*ds-da,e=6*D-3*ds+da/2;
   T.push([b+x*(s+x*(A+x*(c+x*(d+x*e)))),(s+x*(2*A+x*(3*c+x*(4*d+5*x*e))))/h,(2*A+x*(6*c+x*(12*d+20*x*e)))/h2]);
  }return T;
 }
 const q1=(1-1/Math.sqrt(3))/2,q2=1-q1,points=[];
 for(let i=0;i<=N;i++){
  const a=i>0?[[i-1,q2]]:[[-1,0]],b=i<N?[[i,0]]:[[N-1,1]],c=i<N?[[i,q1]]:[[-1,0]];
  for(const [cell,x] of [...a,...b,...c]){
   if(cell<0){points.push({i,cell});continue;}
   const h=r[cell+1]-r[cell],rp=r[cell]+h*x,[E,pe]=libRad(rp,R,W,co);
   points.push({i,cell,x,h,r:rp,E,p:pe*E,phi:basis(x,h)});
  }
 }
 function evaluate(U,withAf){
  let max=0,minden=1,rows=[];
  for(const P of points){
   if(P.cell<0){rows.push({rhs:Array(M+1).fill(0)});continue;}
   const [z,sf,af]=jacobi(U[P.cell],U[P.cell+1],P.h,P.x),s=inv(sf),a=inv(af),t=inv(z.map((v,k)=>-wave[k]*v),true),tt=inv(z.map((v,k)=>-(wave[k]**2)*v)),mm=inv(sf.map((v,k)=>-wave[k]*v),true);
   const rp=P.r,r2=rp*rp,r3=r2*rp,r4=r2*r2,E=P.E,p=P.p;
   let bn=0,ds=0,dt=0;const F=new Float64Array(Nt),im=new Float64Array(Nt);
   for(let j=0;j<Nt;j++){const B=(E*tt[j]+rp*s[j])/r2,V=rp*mm[j]-t[j];minden=Math.min(minden,B);const f=B*a[j]-(p*rp*s[j]*tt[j]+E*V*V+p*r2-p*t[j]*t[j])/r4;
    F[j]=f;max=Math.max(max,Math.abs(f));if(withAf){bn+=B;ds+=a[j]/rp-p*tt[j]/r3;dt+=(E*a[j]-p*s[j]/rp)/r2;}
   }
   lat.fft(F,im,false);const rhs=Array.from(F.slice(0,M+1),(v,k)=>-v*(k?2:1)/Nt*scale2);
   rows.push({rhs,B:bn/Nt,S:ds/Nt,H:dt/Nt});
  }return {rows,max,minden};
 } function solveMode(rows,k){
  const cbar=[],dbar=[],kk=wave[k]*wave[k];
  for(let i=0;i<=N;i++){
   const L=Array(9).fill(0),A=Array(9).fill(0),H=Array(9).fill(0),rhs=Array(3);
   for(let e=0;e<3;e++){
    const idx=3*i+e,P=points[idx],row=rows[idx];rhs[e]=row.rhs[k];if(P.cell<0){A[3*e]=1;continue;}
    for(let col=0;col<6;col++){const node=P.cell+(col>=3?1:0),[b,s,a]=P.phi[col],m=col%3,block=node<i?L:node>i?H:A;
     block[3*e+m]+=scale2*(row.B*a+row.S*s-row.H*kk*b);
    }
   }
   if(i){let prev=cbar[i-1],b=dbar[i-1];for(let u=0;u<3;u++)for(let g=0;g<3;g++){const vv=L[3*u+g];rhs[u]-=vv*b[g];for(let j=0;j<3;j++)A[3*u+j]-=vv*prev[3*g+j];}}
   const mat=Array.from({length:3},(_,u)=>[...A.slice(3*u,3*u+3),...H.slice(3*u,3*u+3),rhs[u]]);
   for(let col=0;col<3;col++){let im=col;for(let j=col+1;j<3;j++)if(Math.abs(mat[j][col])>Math.abs(mat[im][col]))im=j;[mat[im],mat[col]]=[mat[col],mat[im]];const v=mat[col][col];if(Math.abs(v)<1e-16)throw Error('Radial preconditioner pivot '+[i,k,col,v]);for(let j=col;j<7;j++)mat[col][j]/=v;
    for(let j=0;j<3;j++)if(j!==col){const cc=mat[j][col];for(let g=col;g<7;g++)mat[j][g]-=cc*mat[col][g];}
   }
   cbar.push(mat.flatMap(o=>o.slice(3,6)));dbar.push(mat.map(o=>o[6]));
  }
  for(let i=N-1;i>=0;i--)for(let j=0;j<3;j++)for(let k=0;k<3;k++)dbar[i][j]-=cbar[i][3*j+k]*dbar[i+1][k];
  return dbar;
 }
 const history=[];
 for(let rep=0;rep<(opt.steps||12);rep++){
  const old=evaluate(J,true);history.push([old.max,old.minden]);if(old.max<1e-11)break;
  const dJ=J.map(n=>n.map(()=>new Float64Array(M+1)));
  for(let k=0;k<=M;k++){const sol=solveMode(old.rows,k);for(let i=0;i<=N;i++){dJ[i][0][k]=i===0||i===N?0:sol[i][0];dJ[i][1][k]=sol[i][1]/scale;dJ[i][2][k]=sol[i][2]/scale2;}}
  let accepted=false;for(let step=1;step>=1/32;step/=2){const next=J.map((n,i)=>n.map((row,d)=>row.map((v,k)=>v+step*dJ[i][d][k]))),val=evaluate(next,false);
    if(val.minden>0&&val.max<old.max){J=next;accepted=true;break;}}
  if(!accepted)break;
 }
 const fin=evaluate(J,false);history.push([fin.max,fin.minden]);return {jets:J.map(n=>n.map(row=>Array.from(row,x=>-x))),history};
}

function refine(w,raw,geo,modeCount,iterations,angles){
 const n=w.jets[0][0].length-1;
 if(!Number.isSafeInteger(modeCount)||modeCount<n||modeCount>=angles/2||!Number.isInteger(Math.log2(angles))||angles<256)throw Error("Angular representation");
 const input=w.jets.map(nodes=>nodes.map(row=>row.concat(Array(modeCount-n).fill(0))));
 const v={rat:w.radial,jets:input},ret=collocationTrial(v,raw,geo,rawKernel,{steps:iterations,angles});
 return {...w,jets:ret.jets,collocation:{input_jet:hash(words(w.jets.flat(2))),cosine_order:modeCount,
  angular_half_period_nodes:angles,maximum_iterations:iterations,history:ret.history}};
}
function verify(w,raw,geo){
 const ids=common.ids,factor=(w.radial.length-1)/313;
 if(w.raw!==ids.raw||w.geometry!==ids.geo||w.canonical!==ids.canonical||w.control!==ids.ctrl||JSON.stringify(w.radial)!==JSON.stringify(common.nested(factor)))throw Error("Different physical problem");
 if(hash(words(w.inner.flat()))!==ids.inner||hash(words([...w.outer.height,...w.outer.radial]))!==ids.outer)throw Error("Different edge words");
 const j=w.jets,m=j[0][0].length-1,L=w.radial.length-1;
 if(!w.collocation||m!==w.collocation.cosine_order||j.length!==L+1||!j.every(n=>n.length===3&&n.every(r=>r.length===m+1&&r.every(Number.isFinite))))throw Error("Invalid physical jet");
 if(j[0][0][0]!==0||j[L][0][0]!==w.outer.height[0]-w.base)throw Error("Mean gauge");
 for(let k=1;k<=m;k++)if(j[0][0][k]!==(w.inner[0][k]||0)||j[L][0][k]!==(w.outer.height[k]||0))throw Error("Nonconstant port");
 const count=2**Math.ceil(Math.log2(1024*m/96));
 const rows=guard.measure(j,w.radial,raw,geo,rawKernel.hex,Array.from({length:L},(_,i)=>i),count,128);
 return {canonical:w.canonical,control:w.control,factor,orders:m,jet:hash(words(j.flat(2))),continuous_rows:hash(words(rows.flat())),maximum_EF:Math.max(...rows.map(v=>v[1])),minimum_B:Math.min(...rows.map(v=>v[2])),
  peak_cells:[...rows].sort((a,b)=>b[1]-a[1]).slice(0,4),collocation:w.collocation};
}
module.exports={refine,verify,collocationTrial};
if(require.main===module){
 const [action,base,geometry,W,out,ms,its,ang]=process.argv.slice(2),read=(p,id)=>{const b=fs.readFileSync(p);if(id&&hash(b)!==id)throw Error("Input SHA "+p);return JSON.parse(b);};
 const w=read(W),raw=read(base,common.ids.raw),geo=read(geometry,common.ids.geo);
 if(action==="refine")fs.writeFileSync(out,JSON.stringify(refine(w,raw,geo,Number(ms),Number(its),Number(ang)))+"\n");
 else if(action==="verify")fs.writeFileSync(out,JSON.stringify(verify(w,raw,geo))+"\n");
 else throw Error("Expected refine or verify");
}
