"use strict";
/*
 * Curvature-controlled continuation from an exact regular cap. The trial
 * intrinsic K is n(s,0) times the chosen meridional curvature at the same
 * material ray. Integrate r' and r'' together with all angular equations.
 * All fixed-tip Fourier coefficients of the disk are retained analytically.
 * The endpoint constraints are r'=0, N2=0, M4=0 and N6=0. During design
 * selection the controls and intrinsic radius may change. Cartesian errors
 * and the metric discrepancy are independently sampled on both raw halves.
 *
 * node larger_exact_cap_three_mode.js
 */
const {exactEnd,trueCap,worldExit}=require("./larger_exact_cap_exit.js");
function controlled(j,port,v,N=48,Q=22,track=false){
  let n=2*j+1,[w,...kn]=v;
  if(!(w>.22&&w<5.4)||kn.some(u=>Math.abs(u)>8))return null;
  let ls=[port.u**2*(port.n0-port.a),...kn,0],J=ls.length-1,T=Array.from({
    length:Q
  },(_,q)=>Array.from({
    length:j+1
  },(_,i)=>[Math.cos(2*Math.PI*q*i/Q),Math.sin(2*Math.PI*q*i/Q)]));
  function command(t){
    let pos=t*J,i=Math.min(J-1,Math.floor(pos)),f=pos-i,S=f*f*(3-2*f);
    return (1-S)*ls[i]+S*ls[i+1];
  }
  let y=Array(n+2).fill(0);
  y[0]=port.r;
  y[1]=port.p;
  y[2]=port.n0;
  y[3]=port.a;
  y[3+j]=port.u*port.a;
  let C=0,small=1e3,bank=track?[y.slice()]:null;
  function F(t,Y){
    let [r,p]=Y;
    if(r<.24||r>8||Math.abs(p)>4)return null;
    let yf=Y.slice(2),tip=yf.slice(0,j+1).reduce((a,b)=>a+b),K=command(t)*tip,ell=Array(j+1).fill(0);
    for(let q=0;q<Q;q++){
      let z=T[q],nq=yf[0],vq=0;
      for(let m=1;m<=j;m++){
        nq+=yf[m]*z[m][0];
        vq+=yf[j+m]*z[m][1];
      }
      if(!(nq<-.012))return null;
      let lq=(K+vq*vq)/nq;
      C=Math.max(C,Math.abs(nq+lq)/2+Math.hypot((nq-lq)/2,vq));
      if(C>12)return null;
      small=Math.min(small,-nq);
      for(let m=0;m<=j;m++)ell[m]+=(m?2:1)*lq*z[m][0]/Q;
    }
    let f=[w*p,-w*r*K];
    for(let m=0;m<=j;m++){
      f[2+m]=w*(-(m?2*m*yf[j+m]:0)+p*(ell[m]-yf[m]))/r;
      if(m)f[2+j+m]=w*(2*m*ell[m]-2*p*yf[j+m])/r;
    }
    return f;
  }
  const add=(y,f,k)=>y.map((v,i)=>v+f[i]*k/N);
  for(let i=0;i<N;i++){
    let t=i/N,A=F(t,y);
    if(!A)return null;
    let B=F(t+.5/N,add(y,A,.5));
    if(!B)return null;
    let D=F(t+.5/N,add(y,B,.5));
    if(!D)return null;
    let E=F(t+1/N,add(y,D,1));
    if(!E)return null;
    y=y.map((x,l)=>x+(A[l]+2*B[l]+2*D[l]+E[l])/(6*N));
    if(track)bank.push(y.slice());
  }
  let res=[y[1],...Array.from({
    length:j
  },(_,i)=>y[2+(i%2?j+i+1:i+1)]/port.a**(i+1))];
  return {
    y,v,res,C,small,bank,cmd:track?ls:undefined
  };
}
function minNormSolve(port,initial,j,N=70,Q=32,opts={
}){
  let v=initial.slice(),free=opts.free||v.map((_,i)=>i),tol=opts.tol||2e-9;
  const fun=v=>controlled(j,port,v,N,Q),cost=x=>x?x.res.reduce((a,b)=>a+b*b,0):Infinity;
  for(let it=0;it<21;it++){
    let a=fun(v);
    if(!a)throw Error('invalid tip control');
    if(Math.max(...a.res.map(Math.abs))<tol)return {
      ...a,it
    };
    let h=4e-6,dr=free.map(k=>{
      let x=v.slice(),z=v.slice();
      x[k]+=h;
      z[k]-=h;
      let p=fun(x),m=fun(z);
      if(!p||!m)throw Error('control boundary differentiation');
      return p.res.map((s,i)=>(s-m.res[i])/(2*h));
    });
    let d=j+1,G=Array.from({
      length:d
    },(_,i)=>Array.from({
      length:d
    },(_,l)=>dr.reduce((sum,q)=>sum+q[i]*q[l],0))),sc=G.map((row,i)=>Math.sqrt(Math.max(1e-18,row[i]))),M=G.map((row,i)=>[...row.map((u,q)=>u/(sc[i]*sc[q])),-a.res[i]/sc[i]]);
    for(let i=0;i<d;i++){
      let ind=i;
      for(let g=i+1;g<d;g++)if(Math.abs(M[g][i])>Math.abs(M[ind][i]))ind=g;
      [M[i],M[ind]]=[M[ind],M[i]];
      if(Math.abs(M[i][i])<1e-9)throw Error('rank deficient endpoint differential');
      for(let g=i+1;g<d;g++){
        let f=M[g][i]/M[i][i];
        for(let l=i+1;l<=d;l++)M[g][l]-=f*M[i][l];
      }
    }
    let root=Array(d);
    for(let i=d-1;i>=0;i--){
      let z=M[i][d];
      for(let h=i+1;h<d;h++)z-=M[i][h]*root[h];
      root[i]=z/M[i][i];
    }
    root=root.map((a,i)=>a/sc[i]);
    let delta=dr.map(q=>q.reduce((s,x,i)=>s+x*root[i],0)),ok=false;
    for(let t=Math.min(1,.7/Math.max(...delta.map(Math.abs)));t>1/4096;t/=2){
      let vv=v.slice();
      free.forEach((k,i)=>vv[k]+=t*delta[i]);
      let f=fun(vv);
      if(cost(f)<cost(a)){
        v=vv;
        ok=true;
        break;
      }
    }
    if(!ok)throw Error('underdetermined Newton stalled');
  }
  throw Error('underdetermined Newton limit');
}
function run(cells=192,rays=48) {
  if(!Number.isInteger(cells)||cells<64||cells>1500||!Number.isInteger(rays)||rays<24||rays%4)
    throw Error("invalid resolution");
  const a0=.035, C=.05, cut=1.35, j=3;
  const port=exactEnd(a0,C,cut,2*cells);
  const seed=[3.0915204379456003,0.8097251565523224,0.4748837626862394,1.0607311166930808,-0.27201575367546044,-2.015198765929174,0.44976619160967324];
  const matched=minNormSolve(port,seed,j,cells,rays,{tol:4e-10});
  const cap=trueCap(a0,C,cut,2*cells,2*rays);
  const physical=worldExit(j,cap,matched.v,cells,true);
  return {cap:port,angularModes:j,shoulderCells:cells,projectionAnglesPerHalfPeriod:rays,
    worldAngles:2*rays,controls:matched.v,
    normalizedSlopeAndParityResidual:matched.res,capGram:cap.gram,physical};
}
if(require.main===module){
 const [cells="192",rays="48"]=process.argv.slice(2);
 console.log(JSON.stringify(run(Number(cells),Number(rays))));
}
module.exports={run,controlled,minNormSolve};
