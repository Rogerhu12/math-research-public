function curvePoleExperiment(N){
 const pi=Math.PI,rho=.4;
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]];
 const sc=(a,k)=>[a[0]*k,a[1]*k],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
 function div(a,b){const t=b[0]*b[0]+b[1]*b[1];return [(a[0]*b[0]+a[1]*b[1])/t,(a[1]*b[0]-a[0]*b[1])/t];}
 const abs=a=>Math.hypot(...a);
 function metric(q) {
   const h=.01*Math.cos(2*q),hp=-.02*Math.sin(2*q),J=Math.hypot(1,h);
   const A=1/J**2,B=hp/J**3,P=.5*Math.asin(.01*Math.sin(2*q)/Math.sqrt(1.0001));
   const k=Math.hypot(A,B),theta=P+Math.atan2(B,A),lam=Math.acosh(1/(rho*k));
   return {k,theta,J,base:[theta,-lam]};
 }
 function evalF(q,p){
   const {k,theta,J}=metric(q),x=p[0]-theta,y=p[1],K=[k*Math.cos(x)*Math.cosh(y),-k*Math.sin(x)*Math.sinh(y)];
   const Kv=[-k*Math.sin(x)*Math.cosh(y),-k*Math.cos(x)*Math.sinh(y)];
   return {f:mul(K,sub([1/rho,0],K)),fp:mul(Kv,sub([1/rho,0],sc(K,2))),J};
 }
 const q=Array.from({length:N},(_,i)=>pi*i/N),D=q.map((_,i)=>q.map((_,j)=>i===j?0:(-1)**(i-j)/Math.tan(pi*(i-j)/N)));
 function deriv(vals){return D.map(row=>row.reduce((v,c,j)=>add(v,sc(vals[j],c)),[0,0]));}
 function residual(vals) {
   const pq=deriv(vals);
   return vals.map((v,i)=>{const {f,fp,J}=evalF(q[i],v),ps=sc(pq[i],1/J);
      return {r:sub(mul(ps,ps),f),fp,coeff:sc(ps,2/J)};});
 }
 function solve(matrix,rhs) {
   const n=rhs.length;
   for(let j=0;j<n;j++){
     let idx=j;for(let a=j+1;a<n;a++)if(abs(matrix[a][j])>abs(matrix[idx][j]))idx=a;
     [matrix[j],matrix[idx]]=[matrix[idx],matrix[j]];[rhs[j],rhs[idx]]=[rhs[idx],rhs[j]];
     if(abs(matrix[j][j])<1e-13)throw Error("singular linearization");
     for(let i=j+1;i<n;i++){const v=div(matrix[i][j],matrix[j][j]);
       for(let t=j+1;t<n;t++)matrix[i][t]=sub(matrix[i][t],mul(v,matrix[j][t]));
       rhs[i]=sub(rhs[i],mul(v,rhs[j]));}
   }
   for(let j=n-1;j>=0;j--){let x=rhs[j];for(let k=j+1;k<n;k++)x=sub(x,mul(matrix[j][k],rhs[k]));rhs[j]=div(x,matrix[j][j]);}
   return rhs;
 }
 function interpolate(vals,x) {
   let val=[0,0],slope=[0,0];
   for(let j=0;j<N;j++){
     const t=2*(x-q[j]),m=N/2;let c=1+Math.cos(m*t),d=-m*Math.sin(m*t);
     for(let l=1;l<m;l++){c+=2*Math.cos(l*t);d-=2*l*Math.sin(l*t);}
     val=add(val,sc(vals[j],c/N));slope=add(slope,sc(vals[j],2*d/N));
   }
   return {val,slope};
 }
 let vals=q.map(t=>metric(t).base), history=[];
 for(let iter=0;iter<8;iter++){
   const e=residual(vals),initial=Math.max(...e.map(x=>abs(x.r)));
   const matrix=e.map((x,i)=>D[i].map((d,j)=>sub(sc(x.coeff,d),j===i?x.fp:[0,0])));
   const correction=solve(matrix,e.map(x=>sc(x.r,-1)));
   let accepted=false;
   for(let back=0;back<7;back++){
     const factor=2**(-back),trial=vals.map((x,i)=>add(x,sc(correction[i],factor)));
     const next=Math.max(...residual(trial).map(x=>abs(x.r)));
     if(next<initial){vals=trial;accepted=true;break;}
   }
   history.push({initial,accepted});
 }
 let audit=0,maxDiff=0,maxPoleRadius=0,minPoleRadius=1,minSlope=Infinity;
 for(let j=0;j<4*N+3;j++){
   const x=pi*(j+.37)/(4*N+3),{val,slope}=interpolate(vals,x),{f,fp,J}=evalF(x,val);
   const ps=sc(slope,1/J),r=sub(mul(ps,ps),f);
   audit=Math.max(audit,abs(r));maxDiff=Math.max(maxDiff,abs(sub(val,metric(x).base)));
   const rad=Math.exp(val[1]);maxPoleRadius=Math.max(maxPoleRadius,rad);minPoleRadius=Math.min(minPoleRadius,rad);
   minSlope=Math.min(minSlope,abs(fp));
 }
 return {N,history,audit,maxDiff,maxPoleRadius,minPoleRadius,minSlope,values:vals};
}
const result=[24,48,96].map(curvePoleExperiment);
process.stdout.write(JSON.stringify(result.map(({values,...a})=>a))+"\n");
if(process.argv[2])require("node:fs").writeFileSync(process.argv[2],JSON.stringify(result.map(x=>x.values)));
