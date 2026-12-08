'use strict';
// Finite off-equation Newton diagnostic. Line search guards support only;
// the independent lowB audit must also be positive for the convex branch.
// A projected zero alone is neither a whole Gauss zero nor a true cap return.
const {response}=require('./positive_polar_seed');
const T=2*Math.PI;
function solve(metric,cut,tip,wb,M,J,Q,targets,symmetry=2,initial=null){
  const disk=response(metric,cut,tip,wb,M,J,Q,symmetry),{G,L,D,rows,c,sn}=disk,n=J+1;
  const n2=n*n, block=()=>new Float64Array(n2), vector=()=>new Float64Array(n);
  const co=Array.from({length:Q},(_,q)=>c.map(z=>z[q])),si=Array.from({length:Q},(_,q)=>sn.map(z=>z[q]));
  const functionC=Array.from({length:Q},(_,q)=>Array.from({length:2*J+1},(_,j)=>Math.cos(T*symmetry*j*q/Q)));
  const functionS=Array.from({length:Q},(_,q)=>Array.from({length:2*J+1},(_,j)=>Math.sin(T*symmetry*j*q/Q)));
  function lin(v,target,matrix){
    const rhs=[],diag=[],left=[],right=[];let max=0,maxInterior=0,ss=0,lowH=Infinity,pole=0;
    const d2=D*D,l2=L*L,invQ=1/Q,hv=2/(d2*l2);
    const m0=hv*(v[0][1]-v[0][0]),h2=symmetry===2?hv*v[1][1]:0,g0=G[0];
    const gmean=g0.b1+m0,e0=2*g0.b1*m0+m0*m0-h2*h2-2*g0.K*v[0][0];
    rhs[0]=vector();rhs[0][0]=-e0;max=Math.abs(e0);pole=e0;ss=e0*e0;
    lowH=g0.sig*g0.sig+2*v[0][0];
    if(matrix){
      diag[0]=block();left[0]=block();right[0]=block();
      diag[0][0]=-2*gmean*hv-2*g0.K;right[0][0]=2*gmean*hv;
      if(symmetry===2)right[0][1]=-2*h2*hv;
      for(let j=1;j<n;j++){diag[0][j*n+j]=1;rhs[0][j]=-v[j][0];}
    }
    for(let i=1;i<M;i++){
      const g=G[i],A2=g.A*g.A,r2=g.r*g.r;
      const d=vector(),dd=vector();for(let j=0;j<n;j++){d[j]=(v[j][i+1]-v[j][i-1])/(2*D);dd[j]=(v[j][i+1]-2*v[j][i]+v[j][i-1])/d2;}
      if(matrix){diag[i]=block();left[i]=block();right[i]=block();}
      const out=vector();rhs[i]=out;const spec=matrix?Array.from({length:5},()=>new Float64Array(2*J+1)):null;
      for(let q=0;q<Q;q++){
        const C=co[q],S=si[q];let w=0,wt=0,wq=0,tt=0,qq=0,tq=0;
        for(let j=0;j<n;j++){const k=symmetry*j,t=v[j][i];w+=t*C[j];wt-=d[j]*C[j]/L;
          wq-=k*t*S[j];tt+=dd[j]*C[j]/l2;qq-=k*k*t*C[j];tq+=k*d[j]*S[j]/L;}
        const dl=(tt-g.logAp*wt)/A2,db=qq/r2+g.rp*wt/(A2*g.r),m=(tq-g.rp*wq/g.r)/(g.A*g.r);
        const grad=wt*wt/A2+wq*wq/r2,e=g.b2*dl+g.b1*db+dl*db-m*m-2*g.K*(w-g.wt*wt/A2)+g.K*grad;
        lowH=Math.min(lowH,g.sig*g.sig+2*w-2*g.wt*wt/A2-grad);max=Math.max(max,Math.abs(e));ss+=e*e;
        const B1=g.b1+dl,B2=g.b2+db;
        const b=B2/(A2*l2*d2),a=(B2*g.logAp-B1*g.rp/g.r-2*g.K*(g.wt+wt))/(2*D*A2*L);
        for(let y=0;y<n;y++)out[y]-=e*C[y]*(y?2:1)*invQ;
        if(matrix){const u=-m/(D*g.A*g.r*L),v=-B1/r2,w=-2*(m*g.rp/(g.A*r2)+g.K*wq/r2);
          for(let j=0;j<=2*J;j++){const cv=functionC[q][j],sv=functionS[q][j];
            spec[0][j]+=cv*b;spec[1][j]+=cv*a;spec[2][j]+=sv*u;spec[3][j]+=cv*v;spec[4][j]+=sv*w;}
        }
      }
      if(matrix)for(let y=0;y<n;y++)for(let j=0;j<n;j++){
        const d=Math.abs(y-j),sum=y+j,k=j*symmetry,scale=(y?1:.5)*invQ,sig=Math.sign(j-y),id=y*n+j;
        const cv=c=>scale*(spec[c][d]+spec[c][sum]),sv=c=>scale*(spec[c][sum]+sig*spec[c][d]);
        const f=cv(0),f1=cv(1)+k*sv(2),f0=k*k*cv(3)+k*sv(4)-(j===y?2*g.K:0);
        left[i][id]=f-f1;right[i][id]=f+f1;diag[i][id]=f0-2*f;
      }
      maxInterior=Math.max(maxInterior,...out.map(Math.abs));
    }
    left[M]=block();diag[M]=block();right[M]=block();rhs[M]=vector();let rim=0;
    for(let j=0;j<n;j++){diag[M][j*n+j]=1;rhs[M][j]=target*disk.edge[j]-v[j][M];rim=Math.max(rim,Math.abs(rhs[M][j]));}
    return {left,diag,right,rhs,maxInterior,max,rim,ss:Math.sqrt(ss/((M-1)*Q+1)),lowH,pole};
  }
  // Block tridiagonal Thomas sweep with partial pivoting in each dense block.
  function direction(z){
    const {left,diag,right,rhs}=z;
    for(let i=0;i<=M;i++){
      const A=diag[i],R=right[i],b=rhs[i];
      if(i)for(let y=0;y<n;y++)for(let k=0;k<n;k++){
        const l=left[i][y*n+k];if(!l)continue;b[y]-=l*rhs[i-1][k];
        for(let j=0;j<n;j++)A[y*n+j]-=l*right[i-1][k*n+j];
      }
      for(let y=0;y<n;y++){
        let u=y;for(let k=y+1;k<n;k++)if(Math.abs(A[k*n+y])>Math.abs(A[u*n+y]))u=k;
        if(Math.abs(A[u*n+y])<1e-16)throw Error('singular modal block');
        if(u!==y){for(let j=0;j<n;j++){
          let s=A[y*n+j];A[y*n+j]=A[u*n+j];A[u*n+j]=s;
          s=R[y*n+j];R[y*n+j]=R[u*n+j];R[u*n+j]=s;
        }let s=b[y];b[y]=b[u];b[u]=s;}
        const inv=1/A[y*n+y];b[y]*=inv;for(let j=0;j<n;j++){A[y*n+j]*=inv;R[y*n+j]*=inv;}
        for(let k=0;k<n;k++)if(k!==y){
          const f=A[k*n+y];if(!f)continue;b[k]-=f*b[y];
          for(let j=0;j<n;j++){A[k*n+j]-=f*A[y*n+j];R[k*n+j]-=f*R[y*n+j];}
        }
      }
    }
    const out=rows();for(let i=M;i>=0;i--)for(let j=0;j<n;j++){
      let a=rhs[i][j];if(i<M)for(let k=0;k<n;k++)a-=right[i][j*n+k]*out[k][i+1];out[j][i]=a;
    }return out;
  }
  let v=initial?initial.map(z=>Float64Array.from(z)):rows(),portion=0;const hist=[],slopes=[];
  for(const target of targets){
    let z=lin(v,target,false),steps=0,stalled=false;
    for(;steps<13;steps++){
      const err=Math.max(Math.abs(z.pole),z.maxInterior,z.rim);
      if(err<2e-9)break;
      const dir=direction(lin(v,target,true));let accepted=false;
      for(let ntry=0;ntry<=12;ntry++){
        const t=2**(-ntry),u=v.map((col,j)=>col.map((e,i)=>e+t*dir[j][i]));
        const a=lin(u,target,false);
        if(a.lowH>.00001&&Math.max(Math.abs(a.pole),a.maxInterior,a.rim)<err*(1-0.01*t)){
          v=u;z=a;accepted=true;break;
        }
      }if(!accepted){stalled=true;break;}
    }
    const a=disk.audit(v,target);
    hist.push({target,steps,stalled,projected:Math.max(Math.abs(z.pole),z.maxInterior,z.rim),
      raw:z.max,rms:z.ss,...a.summary});slopes.push(Array.from(a.slopes));
    if(stalled||steps>=13)break;portion=target;
  }return {hist,slopes,portion,z0:disk.z0,field:v};
}
module.exports={solve};