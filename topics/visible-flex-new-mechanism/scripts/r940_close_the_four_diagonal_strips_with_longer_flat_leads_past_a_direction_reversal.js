'use strict';
const {sqrt,abs,min,max}=Math,pi=3.141592653589793;
const ell=4.3564245, u0=0.5410781, A=.46, d=1.62, T=1.4;
const directions=[[0.0890211,-1.2730842],[0.210634,-1.0128763],[0.8060331,0.0374591],[0.8359394,0.207787],[0.7004812,0.27093],[1.257932,1.1695048],[1.856701,1.7511679],[1.2697293,1.0914986],[0.631498,0.4390398]];
const guide=[
[0.9647816,0.9736899,0.9709562,0.9839402,0.9840377,0.9373296,0.1257148,0.3292118,0.2402106],
[0.9592516,0.9608005,0.9471351,0.9314186,0.9344658,0.8899997,0.1768925,0.3544239,0.2511899],
[0.9490312,0.9398685,0.9114791,0.879595,0.8844627,0.8562235,0.2217395,0.3751146,0.261342],
[0.9358371,0.9142683,0.8704992,0.8240399,0.8328664,0.822218,0.2657783,0.3975493,0.2750873],
[0.9213382,0.8861434,0.8237635,0.7642837,0.7798554,0.7873024,0.3089337,0.4222444,0.2929665],
[0.9065344,0.8568177,0.7714076,0.7002524,0.725375,0.7511211,0.3513476,0.4494228,0.314997],
[0.8920155,0.8271123,0.7138618,0.6320855,0.6692618,0.7135196,0.3932955,0.4791381,0.3408941],
[0.8780943,0.7975035,0.6516898,0.5600348,0.6113195,0.6744825,0.4351287,0.5113345,0.3701911],
[0.8648881,0.7682195,0.5854858,0.4844011,0.5513651,0.6340953,0.4772319,0.545881,0.402318],
[0.8523711,0.7393003,0.5158108,0.4054938,0.4892509,0.5925182,0.5199906,0.582595,0.4366581],
[0.8404038,0.7106322,0.4431585,0.3236065,0.4248644,0.5499659,0.5637672,0.6212553,0.4725953],
[0.8287387,0.6819557,0.3679464,0.239002,0.3581067,0.5066967,0.6088829,0.6616053,0.5095598],
[0.8170029,0.6528488,0.2905283,0.1519048,0.2888375,0.4630145,0.6556071,0.7033369,0.5470877],
[0.8252985,0.6897794,0.3194031,0.0564385,0.0826141,0.4473042,0.713837,0.7644339,0.5979532],
[0.8476653,0.7455705,0.3504555,-0.0393899,-0.1213514,0.4375852,0.784453,0.8248697,0.6324346],
[0.8886224,0.824118,0.3795467,-0.1339422,-0.3133659,0.4290343,0.8673103,0.8895216,0.6427748],
[0.9493605,0.9232126,0.3994273,-0.2252645,-0.4804019,0.4127025,0.9589006,0.9661756,0.6220782],
[0.9417693,0.6915949,0.1337922,-0.3772197,-0.311716,0.3734014,0.9383896,0.9705806,0.6591285],
[0.2659771,-0.143349,-0.6974175,-0.4145505,-0.1706422,0.5980526,0.4310429,0.8939816,0.9842552],
[0.4253289,-0.0365326,-0.7086407,-0.5148166,-0.355208,0.7083463,0.5112292,0.8868067,0.984801],
[0.556654,0.0296873,-0.7375468,-0.6128779,-0.5019635,0.7625129,0.6092477,0.8897927,0.9846282],
[0.668961,0.0666747,-0.7807324,-0.7098075,-0.6260947,0.7865777,0.7147213,0.8972018,0.9843318],
[0.768248,0.0835992,-0.8338747,-0.8068459,-0.7372088,0.7962656,0.8198251,0.9093068,0.9807608],
[0.8654007,0.0967824,-0.8906926,-0.9044179,-0.8391649,0.7978969,0.9139746,0.9410511,0.9586729],
[0.943873,0.0749399,-0.9837168,-0.9839306,-0.9522099,0.8295273,0.9839882,0.9578677,0.949133]];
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
 let v=[[A+T*s/β+c*u0,0.6,-w-s*(d-u0)],[c,0,s],[0,1,0],[-s,0,c]];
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
function verify(m,visit){
 let M=12*m,h=1.37/M,a=anchor(0),stats={M,rho:0,L:0,k:0,kmin:1,S:0,DS:0,H:0,XR:0,n0:0};
 Object.assign(stats,{n0:0,z0:0,y:1,D:10,H0:10,x0:10}) ;let x=a.D.v;for(let i=0;i<9;i++){x=step(x,i,a.k[i]);stats.n0=max(stats.n0,norm(x[0]));stats.z0=max(stats.z0,abs(x[0][2]));}
 for(let i=0;i<M;i++){
  let b=anchor((i+1)/M),S=h+1e-11,R=1e-11,r=0;
  for(let j=0;j<9;j++){
   S+=(abs(a.k[j]-b.k[j])+1e-13)*C[j].h;
   let w=max(l1(a.R[j]),l1(b.R[j]));R+=C[j].h*w;r=max(r,w)
  }
  let H=max(a.E,b.E)+(335*h*h+4.4*S*S)/8,L0=.001+2.2*S*R;
  let rho=2.2*H,L=L0+4.4*R*R*rho,K=max(bound(a.k),bound(b.k))+rho*r;
  if(!(L<.54&&K<1.02))throw Error('step '+JSON.stringify({i,H,L,S,R,rho,K}));
  stats.L=max(stats.L,L);stats.k=max(stats.k,K);stats.kmin=min(stats.kmin,K);stats.rho=max(stats.rho,rho);
  stats.S=max(stats.S,S);stats.DS=max(stats.DS,R*rho);stats.H=max(stats.H,H);stats.XR=max(stats.XR,r);
  let v=a.D.v;
  for(let j=0;j<9;j++){
   let prev=v;v=step(prev,j,a.k[j]);
   for(let [X,U,E] of [prev,v]){
    let α=directions[j][0],V=plus(mul(U,cos(α)),E,sin(α));
    stats.y=min(stats.y,V[1]);stats.x0=min(stats.x0,X[0]);
    if(j===8)stats.D=min(stats.D,V[1]-V[0]);
    else stats.H0=min(stats.H0,X[0]-X[1])
   }
  }
  if(visit)visit(i,a,b,rho);a=b
 }
 return stats
}
const r=.944,eps=.0045,fine=32;
let visits=0,tests=0,depth=0,items=0;
function distance(p,q){return (p[0]-q[0])**2+(p[1]-q[1])**2+(p[2]-q[2])**2}
function rot([x,y,z],i){if(i>3)[x,y,z]=[y,x,-z];switch(i&3){case 1:return [-y,x,z];case 2:return [-x,-y,z];case 3:return[y,-x,z]}return [x,y,z]}
function curve(a){
 let {β,c,s,w}=a.D,x=A+T*s/β,z=-w-d*s,y=z-T*(1-c)/β,G=[],W=[],v=a.D.v;
 function piece(l,k,fn){
  let V=[];for(let i=0;i<=fine;i++){let [p,n]=fn(i/fine,i);V.push([plus(p,n,-r),plus(p,n,r)])}
  V.t=k*l*l;G.push(V)
 }
 piece(0.6,0,f=>[[v[0][0],0.6*f,v[0][2]],v[3]]);
 for(let i=0;i<9;i++){
  piece(ell/9,.25,f=>{let [x,,,n]=step(v,i,a.k[i],f);return [x,n]});
  v=step(v,i,a.k[i]);
 }
 piece(T,.25,f=>{let q=f*β;return [[A+T*sin(q)/β,0,y+T*(1-cos(q))/β],[-sin(q),0,cos(q)]]});
 piece(d,0,f=>[[x+c*d*f,0,z+s*d*f],[-s,0,c]]);
 let z0=0;
 piece(pi/2,.5,(f,i)=>{
  let q=pi/2*f,g=c*sin(q),ret=[[x+c*(d+cos(q)),0,-z0],[-sqrt(1-g*g),0,g]];
  if(i<fine)for(let j=0;j<16;j++)z0+=pi/(32*fine)*sqrt(1-(c*sin(q+(j+.5)*pi/(32*fine)))**2);
  return ret
 })
 return G
}
function checkPair(a,b,α,β,i=0,h=fine,j=0,g=fine){
 visits++;
 let x=a[i][α],X=a[i+h][α],y=b[j][β],Y=b[j+g][β],dx=distance(x,X),dy=distance(y,Y);
 let s=h*h*a.t/(fine*fine),t=g*g*b.t/(fine*fine),d2=min(distance(x,y),distance(X,Y),distance(X,y),distance(x,Y));
 if(d2>(2*r+eps+.00002+s+t)**2+.25*(dx+dy))return;
 if(h===1&&g===1)throw Error('pair '+JSON.stringify({i,h,j,g,d2,dx,dy,s,t,x,y}));
 if(h>1&&(dx+4*s>=dy+4*t||g===1)){
  h>>=1;checkPair(a,b,α,β,i,h,j,g);checkPair(a,b,α,β,i+h,h,j,g)
 }else{g>>=1;checkPair(a,b,α,β,i,h,j,g);checkPair(a,b,α,β,i,h,j+g,g)}
}
function disk(V,y,α,i=0,h=fine){
 function score(v){let x=max(0,sqrt(v[0]**2+v[1]**2)-A);return x*x+(abs(v[2])-y)**2}
 let x=V[i][α],X=V[i+h][α],s=h*h*V.t/(fine*fine);
 if(min(score(x),score(X))>(2*r+eps+.00002+s)**2+.25*distance(x,X))return;
 if(h===1)throw Error('disk');
 h>>=1;disk(V,y,α,i,h);disk(V,y,α,i+h,h)
}
function inspect(a){
 let G=curve(a),Z=a.D.w+d*a.D.s+T*(1-a.D.c)/a.D.β;
 for(let i=0;i<10;i++)for(let α=0;α<=1;α++)disk(G[i],Z+(α?1:-1)*r,α);
 for(let t=0;t<8;t++){
  let V=t?G.map(C=>{let X=C.map(q=>[rot(q[0],t),rot(q[1],t)]);X.t=C.t;return X}):G;
  for(let i=0;i<10;i++)for(let j=0;j<G.length;j++){
   if(t===0&&(j<=i+1&&j<10||i===0&&j>=10))continue;
   if(t===4&&i===9&&j===9)continue;
   if(j<10&&(t===3||t>=4&&j<i||t===2&&i>j))continue;
   for(let α=0;α<=1;α++)try{tests++;checkPair(G[i],V[j],α,1-α)}catch(e){throw Error(JSON.stringify({i,j,t,α,β:a.D.β})+' '+e.message)}
  }
 }items++
}

function crosscheck(a,a1){
 let B=[0];
 for(let i=0;i<9;i++){
 let D=C[i],F=C[min(i+1,8)],d=D.F*F.F+D.G*F.G,e=D.F*F.G-D.G*F.F;
 let g=ell/9,b=D.b/g,y=F.b/g,Z=50;
 function rng(j,D,σ){let δ=.0002,lo=min(0,σ*a.k[j]-δ,σ*a1.k[j]-δ),hi=max(0,σ*a.k[j]+δ,σ*a1.k[j]+δ),m=max(-lo,hi),p=D.h/g;
  return [[p*(1-r*hi),p*(1-r*lo)],[cos(m*D.h),1],sin(m*D.h)]
 }
 for(let σ of [-1,1]){
 let [p,x,t]=rng(i,D,σ),[q,z,v]=rng(min(i+1,8),F,-σ);
 for(let P of p)for(let Q of q)for(let X of x)for(let Y of z){
 let val=(P*Q*X*Y+b*y)*d+(b*Q*Y-P*X*y)*e-P*Q*t*v;
 Z=min(Z,val)
 }}
 B.push(Z)
 }return B
}
function roll(){
 let turn=1,span=Array(10).fill(1),last,stats=verify(1024,(i,a,b)=>{inspect(a);span=crosscheck(a,b).map((x,i)=>min(x,span[i]));turn=min(turn,...span.slice(1));last=b});
 inspect(last);
 if(!(turn>-.103&&stats.k<1.004&&stats.S<.005&&stats.DS<.00060&&stats.XR*stats.rho<.001))throw Error(JSON.stringify({turn,stats}));
 return {items,tests,visits,turn,span,stats}
}
if(typeof module!=='undefined'&&require.main===module) console.log(JSON.stringify(roll()));
