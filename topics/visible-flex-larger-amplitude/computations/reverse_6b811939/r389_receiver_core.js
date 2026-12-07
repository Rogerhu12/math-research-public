'use strict';
class FFT {
 constructor(n){this.n=n;this.rev=new Int32Array(n);this.cs=new Float64Array(n);this.sn=new Float64Array(n);for(let i=0;i<n;i++){this.rev[i]=(this.rev[i>>1]>>1)|((i&1)*(n>>1));this.cs[i]=Math.cos(2*Math.PI*i/n);this.sn[i]=Math.sin(2*Math.PI*i/n);}this.re=new Float64Array(n);this.im=new Float64Array(n);}
 run(re,im,rev){const n=this.n;for(let i=0;i<n;i++)if(this.rev[i]>i){let j=this.rev[i],v=re[i];re[i]=re[j];re[j]=v;v=im[i];im[i]=im[j];im[j]=v;}for(let h=1;h<n;h*=2){const w=n/(2*h);for(let i=0;i<n;i+=2*h)for(let k=0;k<h;k++){let j=i+k,g=j+h,co=this.cs[k*w],si=(rev?1:-1)*this.sn[k*w],u=re[g]*co-im[g]*si,v=re[g]*si+im[g]*co;re[g]=re[j]-u;im[g]=im[j]-v;re[j]+=u;im[j]+=v;}}if(rev)for(let i=0;i<n;i++){re[i]/=n;im[i]/=n;}}
 op(a,order,cut=false){const re=this.re,im=this.im,n=this.n;re.set(a);im.fill(0);this.run(re,im,false);for(let k=0;k<n;k++){const f=k<n/2?k:k-n;if(cut&&Math.abs(f)>n/3){re[k]=im[k]=0;continue;}if(order===1){let w=re[k];re[k]=-f*im[k];im[k]=f*w;}if(order===-1){if(!f){re[k]=im[k]=0;}else{let w=re[k];re[k]=im[k]/f;im[k]=-w/f;}}}this.run(re,im,true);return re.slice();}
}
function spectra(v,q,j,sin){const a=Array(j+1).fill(0);for(let m=0;m<=j;m++){for(let i=0;i<q.length;i++)a[m]+=v[i]*(sin?Math.sin(2*m*q[i]):Math.cos(2*m*q[i]));a[m]*=(m?2:1)/q.length;}return a;}
function bernsteinMetric(R,p,K,ctrl){
 if(!ctrl||!ctrl.weights)throw Error("positive Bernstein density weights required");
 const vals=ctrl.weights,d=vals.length,end=K*R*R/2,tot=(d+1)*(1-p)-end;if(!(tot>0&&vals.every(v=>v>0)))throw Error('Bernstein density range');const ww=vals.map(v=>v*tot/vals.reduce((a,b)=>a+b)).concat(end),co=Array(d+1).fill(0);
 function bin(n,k){let u=1;for(let i=1;i<=k;i++)u*=((n-i+1)/i);return u;}
 for(let k=0;k<=d;k++)for(let j=0;j<=d-k;j++)co[k+j]+=ww[k]*bin(d,k)*bin(d-k,j)*(j%2?-1:1);
 return t=>{let z=0,dz=0,int=0,w=0;for(let i=0;i<=d;i++){const ti=t**i;z+=co[i]*ti/(i+1);if(i>0)dz+=i*co[i]*t**(i-1)/(i+1);w+=co[i]*ti;int+=co[i]*(1-ti*t)/(i+1)**2;}
 const lam=R*Math.exp(int/2),sp=1-t*z,kk=2*w/lam**2,root=Math.sqrt(z*(2-t*z));if(!(root>0&&kk>0))throw Error('Bernstein positive guard');
 return [lam,sp,-z,kk,(kk/(root/lam)+root/lam)/2,(2*dz+z*z)/(2*lam*root)];};
}


function solveLinear(A,b){let n=b.length,G=A.map((r,i)=>[...r,b[i]]);for(let j=0;j<n;j++){let k=j;for(let i=j+1;i<n;i++)if(Math.abs(G[i][j])>Math.abs(G[k][j]))k=i;if(Math.abs(G[k][j])<1e-13)throw Error('singular');[G[j],G[k]]=[G[k],G[j]];for(let i=j+1;i<n;i++){let f=G[i][j]/G[j][j];for(let l=j+1;l<=n;l++)G[i][l]-=f*G[j][l];}}let v=Array(n).fill(0);for(let i=n-1;i>=0;i--){let t=G[i][n];for(let j=i+1;j<n;j++)t-=G[i][j]*v[j];v[i]=t/G[i][i];}return v;}

module.exports={FFT,spectra,capMetric:bernsteinMetric,solveLinear};
