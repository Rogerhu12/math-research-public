import fs from "node:fs";
const field=JSON.parse(fs.readFileSync(process.argv[2]));
const {sam,U,V}=field.sim,m=U[0].length-1;
let width=1;while(width<4*m+4)width*=2;
function fftMaker(n){
const rev=new Int32Array(n),co=Float64Array.from({length:n/2},(_,i)=>Math.cos(2*Math.PI*i/n)),si=Float64Array.from({length:n/2},(_,i)=>Math.sin(2*Math.PI*i/n));
for(let i=1,t=0;i<n;i++){let d=n>>1;while(d&&(d&t)){t^=d;d>>=1;}t^=d;rev[i]=t;}
function fft(x,y,s){for(let i=0;i<n;i++)if(i<rev[i]){let j=rev[i],z=x[i];x[i]=x[j];x[j]=z;z=y[i];y[i]=y[j];y[j]=z;}
for(let len=2;len<=n;len*=2){let h=len>>1,st=n/len;for(let i=0;i<n;i+=len)for(let j=0;j<h;j++){let l=i+j,r=l+h,k=j*st,c=co[k],d=s*si[k],u=c*x[r]-d*y[r],v=d*x[r]+c*y[r];x[r]=x[l]-u;y[r]=y[l]-v;x[l]+=u;y[l]+=v;}}}
function expand(E,O){let x=new Float64Array(n),y=new Float64Array(n);x[0]=E[0];for(let j=1;j<E.length;j++){x[j]=(E[j]+O[j])/2;x[n-j]=(E[j]-O[j])/2;}fft(x,y,1);return [x,y];}
function twoEven(x,y,m){fft(x,y,-1);return [x,y].map(z=>Array.from({length:m+1},(_,j)=>z[j]*(j?2:1)/n));}
return {fft,expand,twoEven};}
const tool=fftMaker(width);
function profile(y){const w=.2225,p=.325,base=6.7*y+4*y*y+90*y**3,bp=6.7+8*y+270*y*y;const smooth=x=>x<=0?0:x>=1?1:x**3*(10+x*(-15+6*x)), ds=x=>x<=0||x>=1?0:30*x*x*(1-x)**2;
let x=(y-.015)/.16,l=(y-p-2.5*w)/(.8*w),G=field.amp*Math.exp(-(((y-p)/w)**2)),g=G*(1-smooth(l)),gp=G*(-2*(y-p)/w**2*(1-smooth(l))-ds(l)/(.8*w));return [(1-smooth(x))*base+smooth(x)*(.025+g),(1-smooth(x))*bp+smooth(x)*gp+ds(x)/.16*(.025+g-base)];}
const rr=[],means=[],inner=[];
for(let i=0;i<sam.length;i++){
 const s=sam[i],{a,v,y}=s,[K,Kp]=profile(y),b=v/a,C0=V[i].slice(),uu=U[i];C0[0]+=s.d0;
 const [C,B]=tool.expand(C0,uu.map((x,j)=>-2*j*x)),[Bt,Ct]=tool.expand(uu.map((x,j)=>-4*j*j*x),C0.map((x,j)=>-2*j*x));
 const A=new Float64Array(width),Ay=new Float64Array(width);for(let t=0;t<width;t++){A[t]=(K+B[t]**2)/C[t];const At=(2*B[t]*Bt[t]-A[t]*Ct[t])/C[t],By=At/a-2*b*B[t],Cy=Bt[t]/a+b*(A[t]-C[t]);Ay[t]=(Kp+2*B[t]*By-A[t]*Cy)/C[t];}
 const [ac,ay]=tool.twoEven(A,Ay,m);
 if(y<=.16||i>0&&sam[i-1].y<=.16){
 const P=C0.map(c=>a*c),Py=ac.map((v0,j)=>v*v0-4*j*j*uu[j]),q=uu.map(x=>x*a*a),qy=ac.map(z=>a*z);
 rr.push({s,P,Py,q,qy});means.push({y,mean:ac[0],mean_y:ay[0]});}
 const mt=y<.10?m:y<.17?144:y<.28?96:64,keep=j=>j<=mt;
 const u=uu.slice(1).map((z,j)=>keep(j+1)?z:0),uy=u.map((z,j)=>keep(j+1)?(ac[j+1]-2*v*z)/a:0),
 uyy=u.map((z,j)=>keep(j+1)?(ay[j+1]+2*a*K*z-3*v*uy[j])/a:0);
 inner.push({y,u,uy,uyy,mean:ac[0],mean_y:ay[0],a,v});
}
const rootData={root:rr,rootMean:means};fs.writeFileSync(process.argv[3],JSON.stringify(rootData));
fs.writeFileSync(process.argv[4],JSON.stringify({inner,amp:field.amp,k:(sam.at(-1).d0+field.eV[0]+field.eV[1])*Math.sqrt(40)}));
