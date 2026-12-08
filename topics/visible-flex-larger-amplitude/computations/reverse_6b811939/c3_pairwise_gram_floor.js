'use strict';
// Generalized eigenvalue on each pair of actual Gram tensors in the common material chart.
// The threefold physical period is 2*pi/3. Any pair of period representatives can be
// reached from one material angle by shifts in a single interval of width pi/3.
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
function inspect(M,z){
 const n=M.rows[0].e.length,d=M.model.d,ang=Array.from({length:n},(_,i)=>M.model.angular(2*Math.PI*i/n));let worst=null;
 for(const row of M.rows){const forms=row.e.map((t,j)=>{const u=t.base[0].slice(),v=t.base[1].slice(),a=ang[j];
 for(const [st,f,g] of row.rad)for(let i=0;i<d-2;i++){const x=z[st+i],y=a[i];for(let k=0;k<3;k++){u[k]+=x*g*y[k];v[k]+=x*f*y[3+k];}}
 for(let k=0;k<3;k++)u[k]-=t.ds*v[k];const E=dot(u,u),F=t.dq*dot(u,v),G=t.dq*t.dq*dot(v,v);return [E,F,G,E*G-F*F];});
 for(let i=0;i<n;i++){const a=forms[i];for(let j=0;j<i;j++){const b=forms[j],T=a[0]*b[2]+a[2]*b[0]-2*a[1]*b[1],D=Math.sqrt(Math.max(0,T*T-4*a[3]*b[3])),rev=a[3]>b[3],lam=(T+D)/(2*(rev?b[3]:a[3])),v=(lam-1)/(lam+1);
 if(!worst||v>worst.floor)worst={s:row.s,Q:n,from:rev?j:i,to:rev?i:j,forms:rev?[b,a]:[a,b],lam,floor:v};}}
 }return worst;
}module.exports={inspect};