export function runLow({time,material,caps,mobius,M,sub=1,substep=.6,cuts=[],mid=467,anchor=414}){
 const e=M+1,h=e+2,N=time.length-1,rows=2*e+4,vec=n=>new Float64Array(n),mat=(m,n)=>Array.from({length:m},()=>vec(n)),a=Float64Array.from({length:e},(_,j)=>j?Math.SQRT2:1),d=Float64Array.from({length:e},(_,j)=>(1+9*j*j)**.25),eta=2*e,kw=eta+1,gauge=eta+2,amp=eta+3;
 function weak(f){
  const D=mat(e,e),B=mat(e,e),C=mat(e,e),force=mat(e,2);
  for(let i=0;i<e;i++){for(let j=0;j<e;j++){const z=a[i]*a[j]*.5,k=Math.abs(i-j),l=i+j;D[i][j]=z*(f[0][k]+f[0][l]);B[i][j]=-3*j*z*(f[1][l]+Math.sign(j-i)*f[1][k]);C[i][j]=9*i*j*z*(f[2][k]-f[2][l])+z*(f[3][k]+f[3][l]);}
   force[i][0]=a[i]*f[4][i];force[i][1]=a[i]*f[5][i];}
  return {D,B,C,force};
 }
 function solve(A,Y){const n=A.length,m=Y[0].length;for(let j=0;j<n;j++){let p=j;for(let i=j+1;i<n;i++)if(Math.abs(A[i][j])>Math.abs(A[p][j]))p=i;if(!(Math.abs(A[p][j])>1e-18))throw Error('singular pivot');[A[j],A[p]]=[A[p],A[j]];[Y[j],Y[p]]=[Y[p],Y[j]];for(let i=j+1;i<n;i++){const q=A[i][j]/A[j][j];for(let k=j+1;k<n;k++)A[i][k]-=q*A[j][k];for(let k=0;k<m;k++)Y[i][k]-=q*Y[j][k];}}
  for(let i=n-1;i>=0;i--){for(let j=i+1;j<n;j++){const v=A[i][j];for(let k=0;k<m;k++)Y[i][k]-=v*Y[j][k];}for(let k=0;k<m;k++)Y[i][k]/=A[i][i];}return Y;
 }
 function orth(Z){for(let j=0;j<h;j++){for(let pass=0;pass<2;pass++)for(let k=0;k<j;k++){let s=0;for(let r=0;r<rows;r++)s+=Z[r][j]*Z[r][k];for(let r=0;r<rows;r++)Z[r][j]-=s*Z[r][k];}
  let n=0;for(const r of Z)n+=r[j]*r[j];n=Math.sqrt(n);if(!(n>1e-13))throw Error('lost frame');for(const r of Z)r[j]/=n;}}
 function shift(Z,op,dt){
  const {D,B,C,force}=op,L=mat(e,e),Y=mat(e,h),v=mat(e,h),F=mat(e,h);
  for(let i=0;i<e;i++)for(let k=0;k<h;k++){v[i][k]=Z[i][k]/d[i];F[i][k]=force[i][0]*Z[eta][k]+force[i][1]*Z[kw][k];Y[i][k]=dt*d[i]*Z[e+i][k]+dt*dt*F[i][k]/2;}
  for(let i=0;i<e;i++)for(let j=0;j<e;j++){L[i][j]=D[i][j]+dt/2*(B[i][j]-B[j][i])-dt*dt*C[i][j]/4;const y=-dt*B[i][j]+dt*dt*C[i][j]/2;for(let k=0;k<h;k++)Y[i][k]+=y*v[j][k];}
  solve(L,Y);for(let i=0;i<e;i++)for(let k=0;k<h;k++){Z[i][k]+=d[i]*Y[i][k];let dp=dt*F[i][k];for(let j=0;j<e;j++)dp+=B[j][i]*Y[j][k]+dt*C[i][j]*(v[j][k]+Y[j][k]/2);Z[e+i][k]+=dp/d[i];}
 }
 const capSide=(port,north)=>{
  const {J,v,p,mass,field}=port,op=weak(field),Z=mat(rows,h);Z[gauge][0]=1;Z[eta][e]=1;Z[kw][e+1]=1;
  const vEta=vec(e);for(let i=0;i<e;i++){let z=p[i];for(let j=0;j<e;j++)z-=J[i][j]*v[j];vEta[i]=2*mass*z/a[i];}
  for(let j=0;j<e;j++){Z[j][j]=d[j];for(let i=0;i<e;i++){let flux=op.B[i][j];for(let k=0;k<e;k++)flux+=op.D[i][k]*J[k][j]*a[j]/a[k];Z[e+i][j]=flux/d[i];}}
  for(let i=0;i<e;i++)for(let k=0;k<e;k++)Z[e+i][e]+=op.D[i][k]*vEta[k]/d[i];orth(Z);
  const sg=north?-1:1;let panelCount=0,steps=0;
  for(let idx=north?N-1:0;north?idx>=mid:idx<mid;idx+=sg){
   const span=time[idx+1]-time[idx],L=1/(2-Math.cbrt(2)),weights=[L,1-2*L,L],alpha=[L/2,.5,1-L/2],panel=cuts[idx]||[0,1];
   for(let part=0;part<panel.length-1;part++){const a0=north?panel[panel.length-1-part]:panel[part],a1=north?panel[panel.length-2-part]:panel[part+1];
    const frac=Math.abs(a1-a0),m=Math.max(1,Math.ceil(sub*frac),Math.ceil(frac*span*3*M/substep)),dt=(a1-a0)*span/m;
    for(let k=0;k<m;k++){for(let r=0;r<3;r++){const f=a0+(a1-a0)*(k+alpha[r])/m,op=weak(material(idx,f));shift(Z,op,dt*weights[r]);steps++;}if(k%4===3)orth(Z);}
   }
   if(!north&&idx+1===anchor){for(let k=0;k<h;k++)for(let j=0;j<e;j++)Z[amp][k]+=mobius[1][j]*a[j]*Z[j][k]/d[j];}
   orth(Z);panelCount++;
  }return {Z,panelCount,steps};};
 const S=capSide(caps[0],false),T=capSide(caps[1],true),H=mat(rows,rows);for(let r=0;r<rows;r++)for(let k=0;k<h;k++){H[r][k]=S.Z[r][k];H[r][h+k]=-T.Z[r][k];}
 const inv=solve(H.map(r=>r.slice()),Array.from({length:rows},(_,i)=>Float64Array.from({length:rows},(_,j)=>+(i===j))));
 let frob=0,nInf=0,nOne=0,errInf=0;for(let i=0;i<rows;i++){let si=0,sj=0,se=0;for(let j=0;j<rows;j++){frob+=inv[i][j]**2;si+=Math.abs(inv[i][j]);sj+=Math.abs(inv[j][i]);let b=-(i===j);for(let k=0;k<rows;k++)b+=H[i][k]*inv[k][j];se+=Math.abs(b);}nInf=Math.max(nInf,si);nOne=Math.max(nOne,sj);errInf=Math.max(errInf,se);}
 let x=Float64Array.from({length:rows},(_,j)=>Math.cos(j+1)),norm2=0;for(let pass=0;pass<30;pass++){let y=vec(rows),z=vec(rows);for(let i=0;i<rows;i++)for(let j=0;j<rows;j++)y[i]+=inv[i][j]*x[j];for(let i=0;i<rows;i++)for(let j=0;j<rows;j++)z[i]+=inv[j][i]*y[j];const n=Math.hypot(...z);x=z.map(s=>s/n);norm2=Math.hypot(...y)/Math.hypot(...x);}
 return {M,meshSub:sub,maxHamiltonStep:substep,mid,time:time[mid],rows,steps:[S.steps,T.steps],inverseFrobenius:Math.sqrt(frob),inverseTwo: norm2,inverseInf:nInf,inverseOne:nOne,identityInf:errInf,smallestSingular:1/norm2,H:H.map(r=>Array.from(r)),inv:inv.map(r=>Array.from(r))};
}
export function certifyDyadicSchur(H,P){
 const S=1n<<160n,n=H.length,dv=new DataView(new ArrayBuffer(8)),abs=x=>x<0n?-x:x;
 const floor=(x,y)=>x/y-((x<0n&&x%y)?1n:0n),ceil=(x,y)=>-floor(-x,y);
 function enclose(x){dv.setFloat64(0,x);const bits=dv.getBigUint64(0),e=Number((bits>>52n)&2047n);if(e===2047)throw Error('nonfinite');const m=(bits>>63n?-1n:1n)*((bits&((1n<<52n)-1n))+(e?1n<<52n:0n));const shift=(e||1)-1075+160;if(shift>=0){const a=m<<BigInt(shift);return[a,a];}const d=1n<<BigInt(-shift);return[floor(m,d),ceil(m,d)];}
 const cv=A=>A.map(r=>r.map(enclose)),tr=A=>A[0].map((_,i)=>A.map(r=>r[i]));
 function prod(A,B){const C=tr(B);return A.map(r=>C.map(c=>{let l=0n,h=0n;for(let k=0;k<c.length;k++){const [a,b]=r[k],[d,e]=c[k],z=[a*d,a*e,b*d,b*e];let p=z[0],q=p;for(let j=1;j<4;j++){if(z[j]<p)p=z[j];if(z[j]>q)q=z[j];}l+=p;h+=q;}return[floor(l,S),ceil(h,S)];}));}
 function upperSq(A){let s=0n;for(const r of A)for(const [a,b]of r){const m=abs(a)>abs(b)?abs(a):abs(b);s+=m*m;}return ceil(s,S);}
 function sqrtUp(a){const v=a*S;if(!v)return 0n;let x=1n<<BigInt((v.toString(2).length+1)>>1);for(;;){const z=(x+v/x)>>1n;if(z>=x)return x*x===v?x:x+1n;x=z;}}
 const h=cv(H),p=cv(P),q=prod(h,p);for(let i=0;i<n;i++)q[i][i]=q[i][i].map(x=>x-S);
 const error=sqrtUp(upperSq(q)),G=prod(tr(p),p),G2=prod(G,G),u=sqrtUp(sqrtUp(sqrtUp(upperSq(G2))));
 if(error>=S)throw Error('failed identity');const price=ceil(S*u,S-error),radius=floor(S*S,price);
 function show(x,side){const m=10n**15n,z=side>0?ceil(x*m,S):floor(x*m,S);const s=z.toString().padStart(16,'0');return s.slice(0,-15)+'.'+s.slice(-15);}
 return {rows:n,scaledIntegerBits:160,identityFrobeniusUpper:show(error,1),inverseMatrixNormUpper:show(u,1),exactSchurInverseUpper:show(price,1),additiveMatrixRadiusLower:show(radius,-1)};
}
