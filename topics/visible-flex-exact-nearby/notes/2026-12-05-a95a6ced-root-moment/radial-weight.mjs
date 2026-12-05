import fs from "node:fs";
const profileData=JSON.parse(fs.readFileSync(process.argv[2]));
const nodes=profileData.inner;
function fftMaker(n){
const rev=new Int32Array(n),co=Float64Array.from({length:n/2},(_,i)=>Math.cos(2*Math.PI*i/n)),si=Float64Array.from({length:n/2},(_,i)=>Math.sin(2*Math.PI*i/n));
for(let i=1,t=0;i<n;i++){let d=n>>1;while(d&&(d&t)){t^=d;d>>=1;}t^=d;rev[i]=t;}
function fft(x,y,s){for(let i=0;i<n;i++)if(i<rev[i]){let j=rev[i],z=x[i];x[i]=x[j];x[j]=z;z=y[i];y[i]=y[j];y[j]=z;}
for(let len=2;len<=n;len*=2){let h=len>>1,st=n/len;for(let i=0;i<n;i+=len)for(let j=0;j<h;j++){let l=i+j,r=l+h,k=j*st,c=co[k],d=s*si[k],u=c*x[r]-d*y[r],v=d*x[r]+c*y[r];x[r]=x[l]-u;y[r]=y[l]-v;x[l]+=u;y[l]+=v;}}}
function expand(E,O){let x=new Float64Array(n),y=new Float64Array(n);x[0]=E[0];for(let j=1;j<E.length;j++){x[j]=(E[j]+O[j])/2;x[n-j]=(E[j]-O[j])/2;}fft(x,y,1);return [x,y];}
function twoEven(x,y,m){fft(x,y,-1);return [x,y].map(z=>Array.from({length:m+1},(_,j)=>z[j]*(j?2:1)/n));}
return {fft,expand,twoEven};}
function profile(y){const w=.2225,p=.325,base=6.7*y+4*y*y+90*y**3,bp=6.7+8*y+270*y*y;const smooth=x=>x<=0?0:x>=1?1:x**3*(10+x*(-15+6*x)), ds=x=>x<=0||x>=1?0:30*x*x*(1-x)**2;
let x=(y-.015)/.16,l=(y-p-2.5*w)/(.8*w),G=profileData.amp*Math.exp(-(((y-p)/w)**2)),g=G*(1-smooth(l)),gp=G*(-2*(y-p)/w**2*(1-smooth(l))-ds(l)/(.8*w));return [(1-smooth(x))*base+smooth(x)*(.025+g),(1-smooth(x))*bp+smooth(x)*gp+ds(x)/.16*(.025+g-base)];}

const width=Number(process.env.FLOAT_ANGLES||1024),ft=fftMaker(width);
function quint(u0,u1,p0,p1,s0,s1,h,t){const p=h*p0,s=h*h*s0/2,d=u1-u0-p-s,d1=h*p1-p-2*s,d2=h*h*s1-2*s;
const c3=10*d-4*d1+(d2/2),c4=-15*d+7*d1-d2,c5=6*d-3*d1+d2/2;return [u0+t*(p+t*(s+t*(c3+t*(c4+t*c5)))),(p+t*(2*s+t*(3*c3+t*(4*c4+t*5*c5))))/h,(2*s+t*(6*c3+t*(12*c4+t*20*c5)))/(h*h)];}
function cubic(u0,u1,v0,v1,h,t){const c2=3*(u1-u0)-h*(2*v0+v1),c3=2*(u0-u1)+h*(v0+v1);return [u0+t*(h*v0+t*(c2+t*c3)),v0+t*(2*c2+3*t*c3)/h];}
function metrics(i,t){const u=nodes[i],w=nodes[i+1],h=w.y-u.y,y=u.y+t*h,[a,v]=cubic(u.a,w.a,u.v,w.v,h,t);const [K,Kp]=profile(y);return {a,v,y,K,Kp};}
function state(i,t){const n0=nodes[i],n1=nodes[i+1],h=n1.y-n0.y,{a,v,y,K,Kp}=metrics(i,t);
const [am,amy]=cubic(n0.mean,n1.mean,n0.mean_y,n1.mean_y,h,t);
let m=n0.u.length;while(m>1&&n0.u[m-1]===0&&n1.u[m-1]===0&&n0.uy[m-1]===0&&n1.uy[m-1]===0)m--;
const Aco=[am],Ayco=[amy],Bsi=[0],By=[0],Bt=[0],zero=new Array(m+1).fill(0);
for(let k=0;k<m;k++){const [u,dy,d2]=quint(n0.u[k],n1.u[k],n0.uy[k],n1.uy[k],n0.uyy[k],n1.uyy[k],h,t),n=2*k+2;
Aco.push(2*v*u+a*dy);Ayco.push(-2*a*K*u+3*v*dy+a*d2);Bsi.push(-n*u);By.push(-n*dy);Bt.push(-n*n*u);}
const[A,B]=ft.expand(Aco,Bsi),[Ay,Bys]=ft.expand(Ayco,By),[Bts]=ft.expand(Bt,zero),len=width/2+1;
const l=new Float64Array(len),ly=new Float64Array(len),r=new Float64Array(len);let min=Infinity,maxR=0;
for(let j=0;j<len;j++){const z=A[j],D=K+B[j]**2,Dp=Kp+2*B[j]*Bys[j];l[j]=D/(z*z);ly[j]=Dp/(z*z)-2*D*Ay[j]/z**3;r[j]=(v*z*D+a*z*Dp-a*D*Ay[j]-z*z*(Bts[j]+v*z))/(z*z);min=Math.min(min,z);maxR=Math.max(maxR,Math.abs(r[j]));}
return {y,a,v,l,ly,r,min,maxR};}
const i0=nodes.findLastIndex(n=>n.y<.019),i2=nodes.findLastIndex(n=>n.y<1.499),sub=3;
const final=state(i2-1,1),weights=[[final.y,.000055]],window=[];let Z=final.a*.000055,high=final,largest=0;
for(let i=i2-1;i>=i0;i--)for(let k=sub-1;k>=0;k--){const low=state(i,k/sub),dt=high.y-low.y,b=(high.v/high.a+low.v/low.a)/2;let next=-Infinity;
for(let j=0;j<low.l.length;j++){const l=(high.l[j]+low.l[j])/2,d=(high.ly[j]+low.ly[j])/2+b,den=l-dt*d/2;
 if(den<=0)throw Error("Invalid weight evolution");next=Math.max(next,((l+dt*d/2)*Z+dt*(2.5*Math.max(Math.abs(low.r[j]),Math.abs(high.r[j]))+.000075))/den);}
Z=next;weights.push([low.y,Z/low.a]);largest=Math.max(largest,low.maxR);
if(low.y<.085&&k===0&&i%15===0)window.push([low.y,Z/low.a,low.maxR]);high=low;}
weights.reverse();const used=nodes.slice(i0,i2+1).map(n=>{let m=n.u.length;while(m>1&&n.u[m-1]===0&&n.uy[m-1]===0&&n.uyy[m-1]===0)m--;return {y:n.y,u:n.u.slice(0,m),uy:n.uy.slice(0,m),uyy:n.uyy.slice(0,m),mean:n.mean,mean_y:n.mean_y};});
const out={nodes:used,weights,k:profileData.k,amplitude:profileData.amp,iLeft:i0,iRight:i2};
fs.writeFileSync(process.argv[3],JSON.stringify(out));console.log(JSON.stringify({from:used[0].y,to:used.at(-1).y,nodes:used.length,weights:weights.length,k:out.k,largest,window}));
