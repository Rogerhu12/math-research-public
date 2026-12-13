// Trial recurrence through anchor() frozen to the revised strip at 3bb5f2d73f8b.
'use strict';
const {sqrt,abs,min,max}=Math,pi=3.141592653589793;
const ell=4.3374829, u0=0.5659393, A=.46, d=1.62, T=1.4;
const directions=[[0.0987923,-1.1944897],[0.3946844,-0.9117284],[0.7684773,-0.0972484],[0.7857561,0.2086877],[0.6799581,0.2550677],[1.1650283,0.9260312],[1.569638,1.5199337],[1.2630695,1.1150625],[0.9002157,0.7449662]];
const guide=[
[0.9896573,0.9747593,0.8954917,0.9767821,0.9859969,0.9823001,0.3507431,0.1648072,0.2286252],
[0.9840546,0.9607118,0.8958415,0.9283331,0.940303,0.8723525,0.3992269,0.2303443,0.2411078],
[0.9798668,0.9465031,0.8715347,0.8775483,0.8849031,0.8212843,0.4332136,0.2736185,0.2460314],
[0.9747891,0.9255536,0.8324745,0.8195694,0.8399265,0.7788091,0.4663842,0.3113605,0.2495522],
[0.9704091,0.9098833,0.7751054,0.7542242,0.7908527,0.7689308,0.4865777,0.339362,0.2539913],
[0.9669005,0.8847401,0.7136759,0.6827067,0.7543619,0.7379833,0.5107691,0.3761135,0.2616739],
[0.9630863,0.8685488,0.6499224,0.6086212,0.7015007,0.7179978,0.5263546,0.4122717,0.278933],
[0.9629253,0.8443293,0.5852166,0.5297188,0.6548855,0.6809357,0.5462252,0.4535993,0.3014663],
[0.960392,0.8307895,0.5242306,0.4506274,0.5907163,0.6453486,0.5617488,0.4992559,0.3316924],
[0.963012,0.810246,0.4695328,0.3705109,0.5228774,0.5926857,0.5851923,0.5470154,0.3696193],
[0.9608998,0.8017447,0.4272135,0.2939595,0.4344397,0.5302018,0.6124081,0.6021933,0.4133165],
[0.9694632,0.7825498,0.3682708,0.2087525,0.3618949,0.4772621,0.6394801,0.6516996,0.4516051],
[0.97306,0.7739211,0.3028141,0.1190418,0.2910746,0.4280049,0.6635734,0.7079893,0.4836559],
[0.9835104,0.7614033,0.2294276,0.0161414,0.2281482,0.39393,0.6840415,0.7599111,0.5118683],
[0.9847018,0.7643934,0.1553724,-0.0923408,0.1651143,0.3593391,0.7037035,0.8207378,0.5336957],
[0.9853282,0.7532593,0.0648442,-0.2045425,0.1226742,0.3150482,0.7206769,0.8897503,0.5487176],
[0.9858077,0.7543163,-0.0166003,-0.3204164,0.064932,0.2777403,0.7405273,0.9596236,0.5622178],
[0.8970247,0.5630776,-0.2170251,-0.4566399,0.1247463,0.2144884,0.6864574,0.9932067,0.6405061],
[0.6950695,0.3776987,-0.2975029,-0.5396295,-0.0797942,0.2099658,0.6265023,0.9511425,0.844776],
[0.7618676,0.4043612,-0.3490827,-0.614828,-0.2796608,0.2505601,0.7056475,0.9279403,0.8985992],
[0.8365481,0.4378575,-0.44129,-0.7073234,-0.4113358,0.2821252,0.7718585,0.940903,0.9093328],
[0.8764696,0.4318874,-0.5196487,-0.7993482,-0.5552213,0.2921773,0.8401566,0.9535993,0.9343805],
[0.9235462,0.4381983,-0.6432013,-0.8839066,-0.6763074,0.3175508,0.8946137,0.9733227,0.9420652],
[0.9555717,0.4328771,-0.7760009,-0.9519741,-0.8201236,0.348662,0.9518271,0.979448,0.9604586],
[0.9870112,0.4462019,-0.9825948,-0.9734313,-0.9803623,0.4176111,0.9847343,0.9745321,0.9811845]];
function sin(a){if(Math.abs(a)>3.2)throw Error('sine domain');let x=-a*a;return a*(1+x*(1/6+x*(1/120+x*(1/5040+x*(1/362880+x*(1/39916800+x*(1/6227020800+x*(1/1307674368000+x*(1/355687428096000+x*(1/121645100408832000+x*(1/51090942171709440000+x*(1/25852016738884976640000+x/15511210043330985984000000))))))))))))}
function cos(a){if(Math.abs(a)>3.2)throw Error('cosine domain');let x=-a*a;return 1+x*(1/2+x*(1/24+x*(1/720+x*(1/40320+x*(1/3628800+x*(1/479001600+x*(1/87178291200+x*(1/20922789888000+x*(1/6402373705728000+x*(1/2432902008176640000+x*(1/1124000727777607680000+x*(1/620448401733239439360000+x/403291461126605635584000000))))))))))))}

const plus=(v,w,l=1)=>[v[0]+l*w[0],v[1]+l*w[1],v[2]+l*w[2]],mul=(v,l)=>[v[0]*l,v[1]*l,v[2]*l],dot=(v,w)=>v[0]*w[0]+v[1]*w[1]+v[2]*w[2];
const C=directions.map(([a,p])=>({a,p,F:cos(p),G:sin(p),b:ell/9*sin(a-p),h:ell/9*cos(a-p)}));
const dd=v=>dot(v,v), norm=v=>sqrt(dd(v));
function sinc(a){const x=-a*a;return 1+x*(1/6+x*(1/120+x*(1/5040+x*(1/362880+x*(1/39916800+x/6227020800)))))}
function cosc(a){const x=-a*a;return a*(1/2+x*(1/24+x*(1/720+x*(1/40320+x*(1/3628800+x*(1/479001600+x/87178291200))))))}
function step([X,U,E,N],i,k,f=1){
 let {F,G,b,h}=C[i];h*=f;
 let p=plus(mul(U,F),E,G),q=plus(mul(E,F),U,-G),a=h*k,z=sin(a),c=cos(a),p1=plus(mul(p,c-1),N,z);
 return [plus(plus(plus(X,p,h*sinc(a)),q,b*f),N,h*cosc(a)),plus(U,p1,F),plus(E,p1,G),plus(mul(N,c),p,-z)]
}
const nq=4096,cos2=Array.from({length:nq},(_,i)=>cos(pi/2*(i+.5)/nq)**2);
function data(β){let c=cos(β),s=sin(β),w=0;for(let i=0;i<nq;i++)w+=sqrt(1-c*c*cos2[i]);w*=pi/(2*nq);
 let v=[[A+T*s/β+c*u0,.47,-w-s*(d-u0)],[c,0,s],[0,1,0],[-s,0,c]];
 return {β,c,s,w,v}
}
function res(D,k,check=false){
 let v=D.v;
 for(let i=0;i<9;i++)v=step(v,i,k[i]);
 let [X,,,N]=v;
 if(check&&N[0]+N[1]>-1.4)throw Error('axis');
 return [(X[0]-X[1])/sqrt(2),X[2],(N[0]-N[1])/sqrt(2),N[2]]
}
function jac(D,k){const δ=.001;
 return k.map((t,i)=>{let a=k.slice(),b=k.slice();a[i]+=δ;b[i]-=δ;let y=res(D,b);return res(D,a).map((q,j)=>(q-y[j])/(2*δ))})
}
function solve(A,b){let n=b.length;for(let i=0;i<n;i++){let v=A[i],z=b[i];for(let j=i+1;j<n;j++){let w=A[j],m=w[i]/v[i];if(!m)continue;for(let k=i+1;k<n;k++)w[k]-=m*v[k];b[j]-=m*z}}for(let i=n-1;i>=0;i--){let v=A[i];for(let j=i+1;j<n;j++)b[i]-=v[j]*b[j];b[i]/=v[i]}return b}

function invGram(J){
 let g=J[0].map((_,i)=>J[0].map((_,t)=>J.reduce((a,v)=>a+v[i]*v[t],0))),h=g.map((v,j)=>solve(g.map(q=>q.slice()),g.map((_,u)=>+(u===j))));
 return J.map(v=>h.map(w=>v.reduce((a,q,i)=>a+q*w[i],0)))
}
const bound=a=>max(...a.map(abs)),l1=a=>a.reduce((s,t)=>s+abs(t),0);
function anchor(f){
 let D=data(.01+1.37*f),i=min(23,Math.floor(24*f)),x=24*f-i;
 let k=guide[i].map((v,h)=>v+x*(guide[i+1][h]-v));
 for(let it=0;it<4;it++){
  let q=res(D,k),R=invGram(jac(D,k));
  k=k.map((v,h)=>v-R[h].reduce((s,z,j)=>s+z*q[j],0))
 }
 let J=jac(D,k),R=invGram(J);
 let E=bound(res(D,k,true))+5e-8,B=0;
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)B=max(B,abs(J.reduce((s,v,h)=>s+v[i]*R[h][j],0)-(i===j?1:0)));
 if(!(B<1e-8&&bound(k)<1.015&&R.every(v=>l1(v)<200)&&E<6e-8))throw Error('anchor '+JSON.stringify({f,k,E,B}));
 return {D,k,R,E};
}

function mark(t){
  const {D,k,R}=anchor(t),{β,c,s,w}=D;
  let V=D.v,F;
  for(let i=0;i<9;i++){
    if(i===4)F=step(V,i,k[i],.5);
    V=step(V,i,k[i])
  }
  let a=5*pi/16,m=4096,b=0;
  for(let i=0;i<m;i++)b+=sqrt(1-(c*cos(a*(i+.5)/m))**2);
  let q=[A+T*s/β+c*(d+sin(a)),0,-w+b*a/m];
  let y=c*cos(a),M=[-sqrt(1-y*y),0,y];
  let z=plus(q,F[0],-1);
  return [norm(z),dot(z,F[3])/norm(z),dot(z,M)/norm(z),dot(F[3],M),norm([V[0][0],V[0][1],0]),max(...R.map(l1)),C.reduce((a,r,i)=>a+r.h*l1(R[i]),0)];
}

function tentBound(b,a,r,h){
  // start -b with b>=0, end in [a-r,a+r]
  let lo=max(a-r,-.68),hi=min(.68,a+r)
  if(lo>hi)return 10
  let p=0,J=0,v=b
  function leg(w,sign){
     let H=sign*(w-v),q=p+sign*cos(v)
     J+=(1+q*q)*H-2*q*(sin(w)-sin(v));p=q-sign*cos(w);v=w
  }
  // negative excursion: use most negative end, append largest positive tail
  leg((h+b-lo)*.5,1);leg(max(0,-lo),-1);
  if(hi>0){v=0;leg(hi,1)}
  let value=J
  if(hi>0){
     p=0;J=0;v=b
     leg(0,-1);leg((h-b+hi)*.5,1);leg(hi,-1)
     value=max(value,J)
  }
  return value
}
function asine(x){
   if(abs(x)>.75)throw Error("angle domain");
   let r=x;
   for(let j=55;j>=1;j--)r=x+r*x*x*(2*j-1)**2/(2*j*(2*j+1))
   return r;
}
function search(h=.8749,l=1.66841){
 const p=.00106713,q=.121574605,r=.899598934,X=sqrt(1-p*p),Y=(r-p*q)/X,Z=sqrt(1-q*q-Y*Y);
 let visit=0,leaves=0,mind=10,far=0,fail=null,depths={}
 const betas=[0,.04,-.04,.08,-.08,.12,-.12];
 function box(x,y,t,u,v,w,j){
    if(fail)return
    visit++;
    let a=sin(x),b=cos(x),c=sin(y),d=cos(y),m=cos(t),n=sin(t)
    let A=b*d,B=a*d,C=c,D=-a*m-b*c*n,E=b*m-a*c*n,F=d*n
    if(A+sqrt(max(0,1-A*A)+1.e-10)*(u+v)<.91999){far++;return}
    if(min(p*D+X*E,q*D+Y*E+Z*F)+u+v+w<.549){far++;return}
    for(let k of betas){
       let g=cos(k),s=sin(k),e=g*A-s*D,T=g*B-s*E,U=g*C-s*F;
       let wc=u+v+abs(s)*w,rad=wc+.00035;
       let alpha=asine(p*e+X*T),mu=asine(q*e+Y*T+Z*U);
       if(k<0){alpha=-alpha;mu=-mu}
       let a1=tentBound(abs(k),alpha,rad,h),a2=tentBound(abs(k),mu,rad,h);
       let pt=2*h*g+(2*h*s*s-a1-a2)/(2*g)-l*min(1,e+sqrt(max(0,1-e*e)+1.e-10)*wc);
       if(pt>.00001){leaves++;mind=min(mind,pt);depths[j]=(depths[j]||0)+1;return}
    }
    if(j>=42||visit>4000000){fail=[x,y,t,u,v,w,j];return}
    if(w*.064>max(u,v)){
      box(x,y,t-w/2,u,v,w/2,j+1);box(x,y,t+w/2,u,v,w/2,j+1)
    }else if(u>=v){
      box(x-u/2,y,t,u/2,v,w,j+1);box(x+u/2,y,t,u/2,v,w,j+1)
    }else{
      box(x,y-v/2,t,u,v/2,w,j+1);box(x,y+v/2,t,u,v/2,w,j+1)
    }
 }
 box(0,0,0,.41,.41,1.58,0)
 return {visit,leaves,mind,far,fail,depths}
}
function run(){
  const initial=mark(0),late=mark(17/24);
  const z=[.00106713,.121574605,.899598934];
  if(!(initial[0]>1.624 && initial[4]>4.6384 && late[0]<1.54653 &&
     initial[6]<11 && late[6]<29 && z.every((x,j)=>abs(x-late[j+1])<1.e-7)))
     throw Error('inputs')
  const result=search();
  if(result.fail||2*(result.far+result.leaves)-1!==result.visit)throw Error(JSON.stringify(result))
  return {initial,late,result}
}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(run()));
