'use strict';
function generate(Q=256,steps=240,cut=.20){
 if(Q<24||Q%4||steps<1)throw Error('use at least 24 longitudes divisible by four and a positive RK count');
 const c=.658,K=-c*c,twoPi=2*Math.PI,hq=twoPi/Q,ds=cut/steps,d1=1/(840*hq),d2=1/(5040*hq*hq),cols=14;
 const sinPhi=q=>{const phi=q+.57*Math.sin(2*q)+.114*Math.sin(4*q)+(.076/6)*Math.sin(6*q);return [-Math.sin(phi),Math.cos(phi)];};
 const kappa=q=>1+1.14*Math.cos(2*q)+.456*Math.cos(4*q)+.076*Math.cos(6*q);
 const prefix=new Float64Array((Q+1)*2),idx=(j,n=0)=>(j<0?j+Q:j>=Q?j-Q:j)*cols+n;
 const gx=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],
 gw=[.362683783378362,.31370664587788727,.22238103445337448,.10122853629037626];
 for(let j=0;j<Q;j++){const q=(j+.5)*hq,v=[0,0];
 for(let m=0;m<4;m++){const a=sinPhi(q-.5*hq*gx[m]),b=sinPhi(q+.5*hq*gx[m]);
 for(let k=0;k<2;k++)v[k]+=gw[m]*(a[k]+b[k]);}
 for(let k=0;k<2;k++)prefix[2*j+2+k]=prefix[2*j+k]+hq*v[k]/2;}
 const F=new Float64Array(cols*Q);for(let i=0;i<Q;i++){const j=cols*i,q=i*hq,T=sinPhi(q);
 F[j]=kappa(q);F[j+2]=-prefix[Q/2]+prefix[2*i];F[j+3]=prefix[2*i+1];F[j+7]=1;F[j+8]=T[0];F[j+9]=T[1];F[j+11]=-T[1];F[j+12]=T[0];}
 const off=[-3,32,-168,672], sec=[-9,128,-1008,8064], ell=new Float64Array(Q);
 function rhs(s,Y,D){const R=Math.cosh(c*s),p=c*Math.sinh(c*s);
 for(let i=0;i<Q;i++){const j=i*cols,n=Y[j],m=Y[j+1];ell[i]=(K+m*m)/n;}
 for(let i=0;i<Q;i++){const j=i*cols,n=Y[j],m=Y[j+1],l=ell[i];let mq=0,lq=0;
 for(let d=1;d<=4;d++){const a=(Q+i-d)%Q,b=(i+d)%Q;mq+=off[4-d]*(Y[b*cols+1]-Y[a*cols+1]);lq+=off[4-d]*(ell[b]-ell[a]);}
 D[j]=(mq*d1+p*(l-n))/R;D[j+1]=(lq*d1-2*p*m)/R;
 for(let k=0;k<3;k++){const u=Y[j+5+k],t=Y[j+8+k],v=Y[j+11+k];
 D[j+2+k]=u;D[j+5+k]=l*v;D[j+8+k]=m*v;D[j+11+k]=-l*u-m*t;}}
 }
 const tmp=F.slice(),stages=Array.from({length:4},()=>new Float64Array(F.length)),Rtime=Math.cosh(c*cut),p=c*Math.sinh(c*cut);
 for(let s=0;s<steps;s++){
 for(let h=0;h<4;h++){const a=h===0?0:h===3?ds:ds/2;if(h)for(let j=0;j<F.length;j++)tmp[j]=F[j]+a*stages[h-1][j];rhs(s*ds+a,h?tmp:F,stages[h]);}
 for(let j=0;j<F.length;j++)F[j]+=ds*(stages[0][j]+2*stages[1][j]+2*stages[2][j]+stages[3][j])/6;}
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],get=(j,k)=>Array.from(F.slice(j+k,j+k+3));
 let gram=0,track=0,cWorld=0,minSupport=1e8,maxRad=0,minN=1e8;const axes=[];
 for(let i=0;i<Q;i++){const j=i*cols,n=F[j],m=F[j+1],l=(K+m*m)/n,X=get(j,2),U=get(j,5),T=get(j,8),N=get(j,11),V=[],Uq=[],Xqq=[];
 for(let k=0;k<3;k++){let v=0,w=0,h=-14350*F[j+2+k];for(let d=1;d<=4;d++){const a=idx(i-d),b=idx(i+d);v+=off[4-d]*(F[b+2+k]-F[a+2+k]);w+=off[4-d]*(F[b+5+k]-F[a+5+k]);h+=sec[4-d]*(F[b+2+k]+F[a+2+k]);}V[k]=v*d1/Rtime;Uq[k]=w*d1/Rtime;Xqq[k]=h*d2/(Rtime*Rtime);}
 const ca=cross(U,V),det=dot(ca,ca),nu=ca.map(k=>k/Math.sqrt(det)),e=dot(U,U),f=dot(U,V),g=dot(V,V),a=l*dot(nu,N),b=dot(Uq,nu),d=dot(Xqq,nu);
 const mean=(a*g+e*d-2*b*f)/(2*det),gauss=(a*d-b*b)/det;
 cWorld=Math.max(cWorld,Math.abs(mean)+Math.sqrt(Math.max(0,mean*mean-gauss)));gram=Math.max(gram,(Math.abs(e+g-2)+Math.hypot(e-g,2*f))/2);track=Math.max(track,Math.hypot(...T.map((x,k)=>x-V[k])));minSupport=Math.min(minSupport,-dot(X,nu));maxRad=Math.max(maxRad,Math.sqrt(dot(X,X)));minN=Math.min(minN,n);
 if(i===0||i===Q/4)axes.push({q:i*hq,X,U,n,m,l});}
 return{F,R:Rtime,p,K,term:{Q,steps,cut,r:Rtime,p,K,gram,track,cWorld,minSupport,maxRad,minN,axes}};}
module.exports={generate};
if(require.main===module){for(const [Q,steps]of [[192,600],[384,1200],[768,2400]])console.log(JSON.stringify(generate(Q,steps,.95).term));}
