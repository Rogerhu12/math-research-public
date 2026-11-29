'use strict';

// A single physical material half-sector covers the six D3 copies. All frame
// entries are cylindrical components at the fixed material angle. The two
// scalar unknowns here are II(U,U) and II(V,U) in the outward upper normal.
function r327Meridian(N,adjust=[.480,-.221,.135],uref=.79,rise=.304){
 const H=Math.PI/3,low=.617,cs=[.09999976505231697,.00017340635052370438,-.000020726030862500148,2.732239542665825e-9,1.364904959536114e-9,-6.697024595314116e-10,2.5420195020236015e-11,2.7693941053364423e-11,2.279645039764186e-11,7.050341026639808e-10,5.749608505622311e-11,2.4233142751359304e-10],B=cs.map((z,j)=>(1-9*(j+1)**2)*(j%2?1:-1)*z);
 const nn=N/6,Q=nn*32,W=H-uref,h=H/Q,gate=new Float64Array(2*Q+1),K=new Float64Array(2*Q+1),aa=new Float64Array(Q+1),xy=new Float64Array(2*(Q+1));
 function val(u){if(u<=uref)return [0,low];const t=(u-uref)/W,v=Math.min(1,t/rise),S=v**3*(10+v*(-15+6*v));let a=u,l=0,r=H,k=1;
  for(let it=0;it<40;it++){let p=a;k=1;for(let j=0;j<B.length;j++){const f=3*(j+1);p+=B[j]*Math.sin(f*a)/f;k+=B[j]*Math.cos(f*a);}if(Math.abs(p-u)<3e-15)break;
   if(p<u)l=a;else r=a;const nx=a-(p-u)/k;a=nx>l&&nx<r?nx:(l+r)/2;}
  let d=1/k-low;for(let j=0;j<adjust.length;j++)d+=adjust[j]*Math.cos((j+1)*Math.PI*t);return [S,low+S*d];
 }
 for(let i=0;i<=2*Q;i++){const [s,k]=val(i*h/2);gate[i]=s;K[i]=k;}
 let cum=0,den=0;for(let i=0;i<=2*Q;i++){const w=i===0||i===2*Q?1:i%2?4:2;cum+=w*K[i];den+=w*gate[i];}
 const bias=(H-cum*h/6)/(den*h/6);
 for(let i=0;i<=2*Q;i++)K[i]+=bias*gate[i];
 for(let i=0;i<Q;i++){const a=aa[i],b=a+h*(5*K[2*i]+8*K[2*i+1]-K[2*i+2])/24,
  c=a+h*(K[2*i]+4*K[2*i+1]+K[2*i+2])/6;aa[i+1]=c;
  xy[2*i+2]=xy[2*i]+h*(Math.cos(a)+4*Math.cos(b)+Math.cos(c))/6;
  xy[2*i+3]=xy[2*i+1]+h*(Math.sin(a)+4*Math.sin(b)+Math.sin(c))/6;}
 const A=xy[2*Q+1]+xy[2*Q]/Math.tan(H),st=new Float64Array((nn+1)*14);
 for(let j=0;j<=nn;j++){const i=(nn-j)*32,q=i*h,cr=Math.cos(q),si=Math.sin(q),ar=A-xy[2*i+1],ai=-xy[2*i],beta=q-aa[i],co=Math.cos(beta),sn=Math.sin(beta);
 st.set([-K[2*i],0,ar*cr-ai*si,ar*si+ai*cr,.35,0,0,1,-sn,co,0,co,sn,0],14*j);}
 return {N,state:st,coeff:[],A,bias,maxK:Math.max(...K)};
}

function evolve(initial,N,Y,steps,f0,p0,mu2,M){
 if(!Number.isInteger(N/6)||initial.N!==N||initial.state.length!==(N/6+1)*14)throw Error('Material state has the wrong half sector');
 if(!Number.isInteger(M)||M<0||M>=N/6)throw Error('Invalid retained material modes');
 const nu=N/6,du=Math.PI/(3*nu),h=Y/steps,w=14,idx=(nu+1)*w,y=new Float64Array(idx+2);
 y.set(initial.state);y[idx]=f0;y[idx+1]=p0;
 const [a,b,c,d,tmp]=Array.from({length:5},()=>new Float64Array(y.length)),ell=new Float64Array(nu+1),mm=new Float64Array(nu+1);
 function gh(arr,j,odd){if(j<0)return (odd?-1:1)*arr[-j];if(j>nu)return (odd?-1:1)*arr[2*nu-j];return arr[j];}
 function drv(arr,i,odd){return (gh(arr,i-2,odd)-8*gh(arr,i-1,odd)+8*gh(arr,i+1,odd)-gh(arr,i+2,odd))/(12*du);}
 function flow(st,t,out){const f=st[idx],p=st[idx+1],kk=mu2(t),ar=p/f;out[idx]=p;out[idx+1]=kk*f;
 for(let j=0;j<=nu;j++){const i=j*w;ell[j]=(st[i+1]**2-kk)/st[i];mm[j]=st[i+1];}
 for(let j=0;j<=nu;j++){const i=j*w,l=ell[j],n=st[i],m=st[i+1];out[i]=drv(mm,j,true)/f+ar*(l-n);out[i+1]=drv(ell,j,false)/f-2*ar*m;
 for(let k=0;k<3;k++){let V=st[i+5+k],U=st[i+8+k],NN=st[i+11+k];out[i+2+k]=V;out[i+5+k]=l*NN;out[i+8+k]=m*NN;out[i+11+k]=-l*V-m*U;}}}
 let maxK=0,minQ=100,minW=100;
 for(let i=0;i<steps;i++){const t=i/steps,mid=(i+.5)/steps,end=(i+1)/steps;flow(y,t,a);
 for(let j=0;j<y.length;j++)tmp[j]=y[j]+h*a[j]/2;flow(tmp,mid,b);
 for(let j=0;j<y.length;j++)tmp[j]=y[j]+h*b[j]/2;flow(tmp,mid,c);
 for(let j=0;j<y.length;j++)tmp[j]=y[j]+h*c[j];flow(tmp,end,d);
 for(let j=0;j<y.length;j++)y[j]+=h*(a[j]+2*b[j]+2*c[j]+d[j])/6;
 for(let j=0;j<=nu;j++){const k=j*w,n=y[k],m=y[k+1],l=(m*m-mu2(end))/n,ab=Math.abs(n+l)/2+Math.hypot((n-l)/2,m);maxK=Math.max(maxK,ab);minQ=Math.min(minQ,-1/n);minW=Math.min(minW,y[k+2]*y[k+11]+y[k+3]*y[k+12]);}}
 const coeff=[];const kk=mu2(1);
 for(let m=0;m<=M;m++)for(let c=0;c<3;c++){if(!m&&c===1)continue;const v=[0,0,0];for(let j=0;j<=nu;j++){const i=j*w,ang=m*j*Math.PI/nu,fac=(m?2:1)*(j===0||j===nu?.5:1)/nu*(c===1?Math.sin(ang):Math.cos(ang)),l=(y[i+1]**2-kk)/y[i];v[0]+=fac*y[i+2+c];v[1]+=fac*y[i+5+c];v[2]+=fac*l*y[i+11+c];}coeff.push({f:3*m,comp:c,c:v});}
 return {coeff,state:y.slice(0,idx),N,f:y[idx],p:y[idx+1],mu2:kk,maxK,minQ,minW};
}

function quarticIntegrate(initial,N,Y,steps){
 return evolve(initial,N,Y,steps,1,0,t=>{const x=t*Y;return 120*x*x/(1+10*x**4);},0);
}
function coastControl(initial,N,p,M=18){
 const Y=p[0],du=2*Math.PI/N,steps=Math.ceil(Y/Math.min(.0014,du*.48));
 function mu2(t){
  const s=Math.min(1,Math.max(0,t)),gate=s*s*(3-2*s);let a=0;
  for(let j=1;j<p.length;j++)a+=p[j]*Math.cos((j-1)*Math.PI*s);
  return 120*.11**2/(1+10*.11**4)*Math.exp(gate*a);
 }
 return evolve(initial,N,Y,steps,1+10*.11**4,40*.11**3,mu2,M);
}
function anchoredJoin(N,params){
 const base=[.48,-.221,.135,...Array(8).fill(0)],target=.9027109043003549;
 for(let j=0;j<params.length;j++)base[j+1]+=params[j];
 let x=.48;for(let i=0;i<5;i++){base[0]=x;const g=r327Meridian(N,base),e=g.A-target;if(Math.abs(e)<3e-14)break;
  base[0]=x+.0005;const v=r327Meridian(N,base),dv=(v.A-g.A)/.0005;
  if(!Number.isFinite(dv)||Math.abs(dv)<1e-5)throw Error('constant-shoulder moment derivative vanished');x-=e/dv;
 }
 base[0]=x;const core=r327Meridian(N,base);if(Math.abs(core.A-target)>5e-11)throw Error('failed fixed shoulder centre');
 const join=quarticIntegrate(core,N,.11,Math.max(56,N/8));return {join,adjust:base,A:core.A,km:core.maxK,curvatureMin:-Math.max(...Array.from({length:N/6+1},(_,i)=>core.state[14*i]))};
}

module.exports={r327Meridian,quarticIntegrate,coastControl,anchoredJoin};
