'use strict';
// node r940_bound_all_oppositely_signed_centers_on_four_oblique_nine_bend_strips_and_their_meridians.js
const code=require('fs').readFileSync(require.resolve('./r940_close_four_diagonal_strips_through_the_entire_opening_of_the_two_pole_meridians.js'),'utf8');
const {sqrt,abs,min,max,pi,ell,A,T,d,u0,C,plus,step,verify,sin,cos}=Function('module',code+'\nreturn {sqrt,abs,min,max,pi,ell,A,T,d,u0,C,plus,step,verify,sin,cos};')(undefined);

const r=.944,eps=.0045,fine=32;
let visits=0,tests=0,items=0;
function distance(p,q){return (p[0]-q[0])**2+(p[1]-q[1])**2+(p[2]-q[2])**2}
function rot([x,y,z],i){if(i>3)[x,y,z]=[y,x,-z];switch(i&3){case 1:return [-y,x,z];case 2:return [-x,-y,z];case 3:return[y,-x,z]}return [x,y,z]}
function curve(a){
 let {β,c,s,w}=a.D,x=A+T*s/β,z=-w-d*s,y=z-T*(1-c)/β,G=[],W=[],v=a.D.v;
 function piece(l,k,fn){
  let V=[];for(let i=0;i<=fine;i++){let [p,n]=fn(i/fine,i);V.push([plus(p,n,-r),plus(p,n,r)])}
  V.t=k*l*l;G.push(V)
 }
 piece(.47,0,f=>[[v[0][0],.47*f,v[0][2]],v[3]]);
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
 let turn=1,last,stats=verify(512,(i,a,b)=>{inspect(a);turn=min(turn,...crosscheck(a,b).slice(1));last=b});
 inspect(last);
 if(!(turn>.01&&stats.k<.99&&stats.S<.00109&&stats.DS<.00030&&stats.XR*stats.rho<.0002))throw Error(JSON.stringify({turn,stats}));
 return {items,tests,visits,turn}
}
console.log(JSON.stringify(roll()));
