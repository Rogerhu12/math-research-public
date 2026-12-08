'use strict';
const {FFT}=require('./r389_receiver_core');
const herm=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]];
function weights(u,span){const b=[[],[],[]];for(let n=0;n<3;n++)for(let i=0;i<6;i++){let v=0;for(let j=5;j>=n;j--)v=v*u+herm[i][j]*(n===0?1:n===1?j:j*(j-1));b[n][i]=v*span**(i%3-n);}return b;}
const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2],cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];
function surface(rows,Q){const step=2*Math.PI/Q,n=rows.length,f=new FFT(Q),pack=new Float64Array(n*Q*27),ij=[[1,0],[0,1],[2,0],[1,1],[0,2]];
 for(let k=0;k<n;k++)for(let a=0;a<3;a++)for(let d=0;d<3;d++){let col=rows[k].w.map(y=>y[a][d]);for(let b=0;b<3;b++){for(let j=0;j<Q;j++)pack[((k*Q+j)*9+3*a+b)*3+d]=col[j];if(b<2)col=f.op(col,1);}}
 const where=s=>{let l=0,h=n-1;while(h-l>1){const m=(l+h)>>1;if(rows[m].s<=s)l=m;else h=m;}return l;};
 return (s,q)=>{const j=where(s),span=rows[j+1].s-rows[j].s,t=(s-rows[j].s)/span,ta=q/step,m=Math.floor(ta),u=ta-m,ws=weights(t,span),wq=weights(u,step),out=Array.from({length:5},()=>[0,0,0]);
  for(let a=0;a<6;a++)for(let b=0;b<6;b++){const ia=j+(a>=3),iq=(m+(b>=3)+Q*1000)%Q,base=((ia*Q+iq)*9+(a%3)*3+b%3)*3;
   for(let l=0;l<5;l++){const [r,c]=ij[l],d=ws[r][a]*wq[c][b],v=out[l];v[0]+=d*pack[base];v[1]+=d*pack[base+1];v[2]+=d*pack[base+2];}}
  return out;};
}
function solve(rows,Q,rays=64,steps=300){const surf=surface(rows,Q),L=rows.at(-1).s,h=L/steps,paths=[],outs=[];let minJ=Infinity,maxTan=0;const field=(s,v,diagnose=false)=>{const [q,d,ell,j,p]=v,[u,w,a,b,c]=surf(s,q),E=dot(u,u),F=dot(u,w),G=dot(w,w),det=E*G-F*F,z=Math.sqrt(E+2*F*d+G*d*d),v2=a.map((v,k)=>v+2*d*b[k]+d*d*c[k]),f1=dot(u,v2),f2=dot(w,v2),gs=(G*f1-F*f2)/det,gq=(E*f2-F*f1)/det,n=cross(u,w),K=(dot(a,n)*dot(c,n)-dot(b,n)**2)/(det**2);
 if(diagnose)return {speed:z,area:Math.sqrt(det),r:Math.sqrt(G),p:dot(w,b)/Math.sqrt(G),sine:(F+d*G)/(z*Math.sqrt(G)),K};
 return [d,d*gs-gq,z,p*z,-K*j*z];};
 const add=(x,d,c)=>x.map((v,k)=>v+c*d[k]);for(let i=0;i<=rays;i++){const qi=i*Math.PI/(3*rays),d=field(0,[qi,0,0,0,0],true),path=[];let x=[qi,0,0,d.r,d.p];
 for(let k=0;k<=steps;k++){if(!Number.isFinite(x[4])||Math.abs(x[1])>60)throw Error('geodesic leaves transverse chart');minJ=Math.min(minJ,x[3]);maxTan=Math.max(maxTan,Math.abs(x[1]));path.push(x.slice());if(k===steps)break;
 const s=k*h,a=field(s,x),b=field(s+h/2,add(x,a,h/2)),c=field(s+h/2,add(x,b,h/2)),d=field(s+h,add(x,c,h));x=x.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);}
 const end=field(L,x,true);paths.push(path);outs.push({q0:qi,q:x[0],d:x[1],ell:x[2],J:x[3],p:x[4],sin:end.sine,rimJ:end.r,rimP:end.p});}
 const smin=Math.min(...outs.map(x=>x.ell)),smax=Math.max(...outs.map(x=>x.ell)),max=(f)=>Math.max(...outs.map(f)),head=Array(paths.length).fill(0);let defect=0,at=0,rms=0;
 for(let k=0;k<=steps;k++){const l=k*smin/steps;let min=Infinity,maxi=-Infinity;paths.forEach((p,i)=>{let z=head[i];while(z<steps-1&&p[z+1][2]<l)z++;head[i]=z;const u=(l-p[z][2])/(p[z+1][2]-p[z][2]),v=(p[z][3]+u*(p[z+1][3]-p[z][3]))**2;min=Math.min(min,v);maxi=Math.max(maxi,v);});const res=(maxi-min)/(maxi+min);rms+=res*res/(steps+1);if(res>defect){defect=res;at=l;}}
 let gridSlope=Infinity,analyticSlope=Infinity,derivativeCrossError=0;const dq0=Math.PI/(3*rays);for(let j=0;j<paths.length;j++)for(let k=0;k<=steps;k++){const y=paths[j][k],d=field(k*h,y,true),expected=y[3]*d.speed/d.area;analyticSlope=Math.min(analyticSlope,expected);if(j){gridSlope=Math.min(gridSlope,(y[0]-paths[j-1][k][0])/dq0);}if(j>0&&j<rays){const fd=(paths[j+1][k][0]-paths[j-1][k][0])/(2*dq0);derivativeCrossError=Math.max(derivativeCrossError,Math.abs(fd-expected));}}return {Q,rays:rays+1,steps,minJ,gridSlope,analyticSlope,derivativeCrossError,maxTan,ellMin:smin,ellMax:smax,angle:max(x=>Math.abs(x.q-x.q0)),incidenceSine:max(x=>Math.abs(x.sin)),rimSpeedMismatch:max(x=>Math.abs(x.J-x.rimJ)),rimDerivativeMismatch:max(x=>Math.abs(x.p-x.rimP)),fermiGram:defect,at,rms:Math.sqrt(rms),meridians:[outs[0],outs.at(-1)],outputs:outs};}
module.exports={surface,solve};
