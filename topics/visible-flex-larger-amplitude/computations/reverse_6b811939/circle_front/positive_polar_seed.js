'use strict';
const tau=2*Math.PI;
// Disc-Green construction. x measured from the real pole to the marked rim;
// t=tPole-L*x increases from the marked rim towards the real pole.
function response(metric,cut,tip,wb,M=512,J=12,Q=128,symmetry=2){
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  // The projected quadratic products reach three modal frequencies.
  if(Q/gcd(Q,symmetry)<=3*J)throw Error('aliased quadratic Fourier projection');
  const L=tip-cut,avg=wb.reduce((s,w)=>s+w,0)/wb.length,z0=Math.sqrt(2*avg-metric(cut).r**2);
  const at=x=>metric(tip-L*x),D=1/M,geo=new Array(M+1),half=new Array(M);
  const zvel=g=>Math.sqrt(Math.max(0,g.A*g.A-g.rp*g.rp));
  for(let i=1;i<=M;i++)geo[i]=at(i/M);
  for(let i=0;i<M;i++)half[i]=at((i+.5)/M);
  geo[0]={r:0,rp:-1,A:1,logAp:0,K:geo[1].K};
  const z=new Float64Array(M+1);z[M]=z0;
  for(let i=M-1;i>=0;i--)z[i]=z[i+1]+L*D*(zvel(geo[i])+4*zvel(half[i])+zvel(geo[i+1]))/6;
  function field(g,z){
    const p=g.rp/g.A;
    if(!(g.A>0&&g.r>=0&&Number.isFinite(p))||(g.r>0&&!(Math.abs(p)<1)))throw Error('nonregular rotating seed');
    const v=Math.sqrt(Math.max(0,1-p*p)),sig=g.r*v-z*p;
    if(!(g.K>0&&z>0&&sig>0))throw Error('invalid rotating seed');
    return {...g,z,p,v,sig,w:(g.r*g.r+z*z)/2,wt:g.A*(g.r*p+z*v),
      b1:-sig*(v?g.K*g.r/v:Math.sqrt(g.K)),b2:-sig*(g.r?v/g.r:Math.sqrt(g.K)),
      P:z*z*v/(L*g.A*sig*sig),Q:g.r?z*z*g.A*L*g.K/(sig*sig*v):0,
      weight:g.A*g.r*z*L/(sig**3)};
  }
  const G=geo.map((g,i)=>field(g,z[i]));
  const edge=[],c=[],sn=[],n=J+1,scale=(m,j)=>j?2/m:1/m;
  for(let k=0;k<n;k++){
    const K=symmetry*k;
    edge[k]=wb.reduce((s,w,j)=>s+(w-avg)*Math.cos(K*tau*j/wb.length),0)*scale(wb.length,k);
    c[k]=Array.from({length:Q},(_,j)=>Math.cos(K*tau*j/Q));sn[k]=Array.from({length:Q},(_,j)=>Math.sin(K*tau*j/Q));
  }
  const rows=()=>Array.from({length:n},()=>new Float64Array(M+1));
  function derivative(u,i,j){
    const at=i=>u[Math.abs(i)]*(i<0&&(symmetry*j)%2?-1:1);
    if(i<M-1)return [(-at(i+2)+8*at(i+1)-8*at(i-1)+at(i-2))/(12*D),
      (-at(i+2)+16*at(i+1)-30*at(i)+16*at(i-1)-at(i-2))/(12*D*D)];
    const b=i===M?[25,-48,36,-16,3]:[3,10,-18,6,-1],start=i===M?i:i+1;
    const h=i===M?[35,-104,114,-56,11]:[11,-20,6,4,-1];
    return [b.reduce((s,x,k)=>s+x*u[start-k],0)/(12*D),h.reduce((s,x,k)=>s+x*u[start-k],0)/(12*D*D)];
  }
  function audit(v,portion){
    let lowB=Infinity,atLowB=null,lowH=Infinity,max=0,midMax=0,ss=0,Cmax=0,diameter=0,maxShapeError=0,where=null;
    const slopes=new Float64Array(Q);
    for(let i=0;i<=M;i++){
      const g=G[i],d=v.map((u,j)=>derivative(u,i,j));
      for(let j=0;j<Q;j++){
        let w=0,wt=0,wq=0,tt=0,tq=0,qq=0;
        for(let k=0;k<n;k++){const h=symmetry*k,co=c[k][j],si=sn[k][j],z=v[k][i];
          w+=z*co;wt-=d[k][0]*co/L;tt+=d[k][1]*co/(L*L);
          wq-=h*z*si;tq+=h*d[k][0]*si/L;qq-=h*h*z*co;
        }
        let l=(tt-g.logAp*wt)/(g.A*g.A),m,b;
        if(i){m=(tq-g.rp*wq/g.r)/(g.A*g.r);b=qq/(g.r*g.r)+g.rp*wt/(g.A*g.A*g.r);}
        else {
          // At the smooth pole, mode 2 supplies the trace-free Hessian.
          const v0=d[0][1]/(L*L),v2=symmetry===2&&n>1?d[1][1]/(L*L):0;
          l=v0+v2*c[1][j];b=v0-v2*c[1][j];m=v2*sn[1][j];
        }
        const grad=(wt/g.A)**2+(i?(wq/g.r)**2:0),N=l*b-m*m+g.K*grad;
        const H=g.sig*g.sig+2*w-2*g.wt*wt/(g.A*g.A)-grad,
          e=g.b2*l+g.b1*b-2*g.K*(w-g.wt*wt/(g.A*g.A))+N;
        const u=(g.b1+l+g.b2+b)/2,h=Math.hypot((g.b1+l-g.b2-b)/2,m);
        diameter=Math.max(diameter,2*Math.sqrt(2*(g.w+w)));maxShapeError=Math.max(maxShapeError,Math.abs(e)*(2*(g.w+w)/H)**2);lowH=Math.min(lowH,H);if(-u-h<lowB){lowB=-u-h;atLowB=[i/M,tau*j/Q];}
        Cmax=Math.max(Cmax,(Math.abs(u)+h)/Math.sqrt(Math.max(H,.0001)));
        if(Math.abs(e)>max){max=Math.abs(e);where=[i/M,tau*j/Q];}
        if(i>2&&i<M-2)midMax=Math.max(midMax,Math.abs(e));ss+=e*e;
        if(i===M)slopes[j]=g.wt+wt;
      }
    }
    return {slopes,summary:{portion,max,where,midMax,rms:Math.sqrt(ss/((M+1)*Q)),lowH,lowB,atLowB,Cmax,diameter,maxShapeError}};
  }
  return {audit,z0,edge,G,c,sn,L,D,rows,symmetry};
}
module.exports={response};
