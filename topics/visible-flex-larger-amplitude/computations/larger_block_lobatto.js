
/* Fourth-order Lobatto BVP Newton solve with block Householder elimination.
   All three arguments are material-coordinate data. No forward transfer
   matrices are multiplied. left has n rows, right has k rows. */
function matrix(r,c){return Array.from({length:r},()=>new Float64Array(c));}
function numJac(fn,z,out){
 const m=out.length,n=z.length,J=matrix(m,n),u=new Float64Array(z);
 for(let j=0;j<n;j++){const eps=2e-6*(1+Math.abs(z[j]));u[j]=z[j]+eps;const a=fn(u);u[j]=z[j]-eps;const b=fn(u);u[j]=z[j];for(let i=0;i<m;i++)J[i][j]=(a[i]-b[i])/(2*eps);}
 return J;
}
function qrColumns(A,count){
 const m=A.length,w=A[0].length;
 for(let j=0;j<count;j++){
  let norm=0;for(let i=j;i<m;i++)norm=Math.hypot(norm,A[i][j]);
  if(!(norm>0&&Number.isFinite(norm)))throw Error('singular QR column');
  const alpha=A[j][j]>=0?-norm:norm,v=new Float64Array(m-j);
  for(let i=j;i<m;i++)v[i-j]=A[i][j];v[0]-=alpha;
  let vv=0;for(const x of v)vv+=x*x;const beta=2/vv;
  for(let c=j;c<w;c++){let dot=0;for(let i=j;i<m;i++)dot+=v[i-j]*A[i][c];dot*=beta;for(let i=j;i<m;i++)A[i][c]-=v[i-j]*dot;}
  A[j][j]=alpha;for(let i=j+1;i<m;i++)A[i][j]=0;
 }
}
function backUpper(A,rhs,n){
 const x=new Float64Array(n);
 for(let i=n-1;i>=0;i--){let z=rhs[i];for(let j=i+1;j<n;j++)z-=A[i][j]*x[j];x[i]=z/A[i][i];}
 return x;
}
function fieldData(cfg,x,y,p,jac){
 const f=cfg.field(x,y,p);
 if(!Array.from(f).every(Number.isFinite))throw Error('nonfinite field');
 if(!jac)return {f};
 const dy=cfg.fieldJac?cfg.fieldJac(x,y,p):numJac(z=>cfg.field(x,z,p),y,f);
 const dp=cfg.paramJac?cfg.paramJac(x,y,p):numJac(z=>cfg.field(x,y,z),p,f);
 return {f,dy,dp};
}
function assembleCell(cfg,x0,x1,y0,y1,p,f0,f1,jac){
 const n=y0.length,k=p.length,h=x1-x0,ym=new Float64Array(n);
 for(let i=0;i<n;i++)ym[i]=(y0[i]+y1[i])/2-h*(f1.f[i]-f0.f[i])/8;
 const fm=fieldData(cfg,(x0+x1)/2,ym,p,jac),res=new Float64Array(n);
 for(let i=0;i<n;i++)res[i]=y1[i]-y0[i]-h*(f0.f[i]+4*fm.f[i]+f1.f[i])/6;
 if(!jac)return {res};
 const A=matrix(n,n),B=matrix(n,n),P=matrix(n,k);
 for(let i=0;i<n;i++){
  for(let j=0;j<n;j++){
   let u=0,v=0;for(let a=0;a<n;a++){u+=fm.dy[i][a]*f0.dy[a][j];v+=fm.dy[i][a]*f1.dy[a][j];}
   A[i][j]=-(i===j?1:0)-h*f0.dy[i][j]/6-h*fm.dy[i][j]/3-h*h*u/12;
   B[i][j]=(i===j?1:0)-h*f1.dy[i][j]/6-h*fm.dy[i][j]/3+h*h*v/12;
  }
  for(let j=0;j<k;j++){
   let u=0;for(let a=0;a<n;a++)u+=fm.dy[i][a]*(f1.dp[a][j]-f0.dp[a][j]);
   P[i][j]=-h*(f0.dp[i][j]+4*fm.dp[i][j]+f1.dp[i][j])/6+h*h*u/12;
  }
 }
 return {A,B,P,res};
}
function bvpMerit(cfg,x,Y,p){
 const n=Y[0].length;let merit=0,max=0;
 const left=cfg.left(Y[0],p),right=cfg.right(Y[Y.length-1],p);
 for(const r of [...left,...right]){merit+=r*r;max=Math.max(max,Math.abs(r));}
 let prior=fieldData(cfg,x[0],Y[0],p,false);
 for(let i=0;i<x.length-1;i++){
  const next=fieldData(cfg,x[i+1],Y[i+1],p,false),z=assembleCell(cfg,x[i],x[i+1],Y[i],Y[i+1],p,prior,next,false),h=x[i+1]-x[i];
  for(let a=0;a<n;a++){const v=z.res[a]/h;merit+=h*v*v;max=Math.max(max,Math.abs(v));}prior=next;
 }
 if(!Number.isFinite(merit))throw Error('nonfinite merit');return {merit,max};
}
function bvpStep(cfg,x,Y,p){
 const n=Y[0].length,k=p.length,last=Y.length-1,lr=cfg.left(Y[0],p),rr=cfg.right(Y[last],p);
 if(lr.length!==n||rr.length!==k)throw Error('separated boundary row count');
 let carry=matrix(n,n+k+1),Jy=numJac(v=>cfg.left(v,p),Y[0],lr),Jp=numJac(v=>cfg.left(Y[0],v),p,lr);
 for(let i=0;i<n;i++){carry[i].set(Jy[i]);carry[i].set(Jp[i],n);carry[i][n+k]=-lr[i];}
 const saved=[];let f0=fieldData(cfg,x[0],Y[0],p,true);
 for(let s=0;s<last;s++){
  const f1=fieldData(cfg,x[s+1],Y[s+1],p,true),cell=assembleCell(cfg,x[s],x[s+1],Y[s],Y[s+1],p,f0,f1,true);
  const H=matrix(2*n,2*n+k+1);
  for(let i=0;i<n;i++){
   H[i].set(carry[i].subarray(0,n));H[i].set(carry[i].subarray(n),2*n);
   H[n+i].set(cell.A[i]);H[n+i].set(cell.B[i],n);H[n+i].set(cell.P[i],2*n);H[n+i][2*n+k]=-cell.res[i];
  }
  qrColumns(H,n);saved.push(H.slice(0,n));
  carry=H.slice(n).map(row=>row.slice(n));f0=f1;
 }
 Jy=numJac(v=>cfg.right(v,p),Y[last],rr);Jp=numJac(v=>cfg.right(Y[last],v),p,rr);
 const end=matrix(n+k,n+k+1);
 for(let i=0;i<n;i++)end[i].set(carry[i]);
 for(let i=0;i<k;i++){end[n+i].set(Jy[i]);end[n+i].set(Jp[i],n);end[n+i][n+k]=-rr[i];}
 qrColumns(end,n+k);
 const tail=backUpper(end,end.map(r=>r[n+k]),n+k),dp=tail.slice(n),dY=Array(Y.length);dY[last]=tail.slice(0,n);
 for(let s=last-1;s>=0;s--){
  const H=saved[s],rhs=new Float64Array(n);
  for(let i=0;i<n;i++){
   let v=H[i][2*n+k];for(let j=0;j<n;j++)v-=H[i][n+j]*dY[s+1][j];for(let j=0;j<k;j++)v-=H[i][2*n+j]*dp[j];rhs[i]=v;
  }
  dY[s]=backUpper(H,rhs,n);
 }
 return {dY,dp};
}
function solveBvp(cfg,x,Y,p,opts={}){
 Y=Y.map(r=>new Float64Array(r));p=new Float64Array(p);const tolerance=opts.tolerance||1e-10,iterations=opts.iterations||15;
 let score=bvpMerit(cfg,x,Y,p);const history=[score];
 for(let it=0;it<iterations&&score.max>tolerance;it++){
  const step=bvpStep(cfg,x,Y,p);let accepted=false;
  for(let back=0;back<18;back++){
   const alpha=2**(-back),pp=p.map((v,j)=>v+alpha*step.dp[j]),YY=Y.map((r,i)=>r.map((v,j)=>v+alpha*step.dY[i][j]));
   try{const s=bvpMerit(cfg,x,YY,pp);if(s.merit<score.merit||s.max<tolerance){Y=YY;p=pp;score=s;accepted=true;history.push({...s,alpha});break;}}catch(e){}
  }
  if(!accepted)throw Error('Newton line search stalled: '+JSON.stringify(score));
 }
 return {x,Y,p,score,history};
}

if (typeof module !== 'undefined') module.exports={solveBvp,bvpStep,bvpMerit};
