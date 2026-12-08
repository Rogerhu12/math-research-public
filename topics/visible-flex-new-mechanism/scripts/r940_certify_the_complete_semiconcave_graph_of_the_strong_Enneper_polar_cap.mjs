// Directed interval calculation on polar parameter boxes. No transcendental evaluation is used.
const down=x=>x-(Math.abs(x)*3e-16+1e-300),up=x=>x+(Math.abs(x)*3e-16+1e-300);
const box=(a,b=a)=>[down(a),up(b)],exact=a=>[a,a];
const add=(a,b)=>box(a[0]+b[0],a[1]+b[1]),neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
function mul(a,b){const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return box(Math.min(...v),Math.max(...v))}
const div=(a,b)=>{if(b[0]<=0&&b[1]>=0)throw Error('interval reciprocal');return mul(a,box(1/b[1],1/b[0]))};
const c=(a,f)=>mul(a,box(f)),sq=a=>a[0]<=0&&a[1]>=0?box(0,Math.max(a[0]*a[0],a[1]*a[1])):mul(a,a);
const zero=exact(0),one=exact(1);
const C=v=>[box(v),zero,zero,zero,zero,zero];
const plus=(x,y)=>x.map((z,i)=>add(z,y[i])),minus=(x,y)=>x.map((z,i)=>sub(z,y[i])),S=(x,a)=>x.map(z=>c(z,a));
const inds=[[1,1,3],[1,2,4],[2,2,5]];
function M(x,y){let p=[mul(x[0],y[0])];for(let k=1;k<6;k++)p[k]=add(mul(x[k],y[0]),mul(x[0],y[k]));for(let [i,j,k] of inds)p[k]=add(p[k],add(mul(x[i],y[j]),mul(x[j],y[i])));return p}
function inv(x){let v=div(one,x[0]),dv=neg(sq(v)),dd=c(mul(sq(v),v),2),o=[v];for(let k=1;k<6;k++)o[k]=mul(dv,x[k]);for(let [i,j,k] of inds)o[k]=add(o[k],mul(dd,mul(x[i],x[j])));return o}
const D=(x,y)=>M(x,inv(y));
const sat=t=>Math.min(1,Math.max(0,t));
function kjet(r){
 const b=box(.08),w=box(.015),u=div(sub(r,b),w),t=[sat(u[0]),sat(u[1])];
 const ip=x=>{let t=box(sat(x));return add(mul(sq(sq(t)),add(box(2.5),mul(t,sub(t,box(3))))),box(Math.max(0,x-1)))};
 const sp=x=>{let t=box(x);return mul(mul(sq(t),t),add(box(10),mul(t,sub(c(t,6),box(15)))))};
 let prim=[ip(u[0])[0],ip(u[1])[1]],s0=[sp(t[0])[0],sp(t[1])[1]];
 let sp1=c(mul(sq(t),sq(sub(one,t))),30);
 if(u[0]>=1)return [box(.0875),zero,zero,zero,zero,zero];
 return [sub(r,mul(w,prim)),sub(one,s0),zero,neg(div(sp1,w)),zero,zero]
}
function fields(r,z){
 const t2=sq(z),den=add(one,t2),cx=div(sub(one,t2),den),sz=div(c(z,2),den);
 const cs=[cx,zero,neg(sz),zero,zero,neg(cx)],sn=[sz,zero,cx,zero,zero,neg(sz)];
 const rr=[r,one,zero,zero,zero,zero],k=kjet(r),kk=M(k,k);
 function horizontal(xr){
   let x=M(xr,cs),y=M(xr,sn),x2=M(x,x),y2=M(y,y),gain=D(C(.2256),plus(C(1),S(M(xr,xr),.0144)));
   return [M(x,minus(plus(C(1),gain),S(minus(x2,S(y2,3)),.0048))),
       M(y,plus(minus(C(1),gain),S(minus(S(x2,3),y2),.0048)))]
 }
 const X=horizontal(rr),p=horizontal(k),dx=minus(X[0],p[0]),dy=minus(X[1],p[1]);
 const h=plus(C(-.003),plus(S(M(kk,minus(M(cs,cs),M(sn,sn))),.12),
   D(S(kk,.027072),plus(C(1),S(kk,.0144)))));
 const dot=D(S(M(k,minus(M(cs,dx),M(sn,dy))),.24),minus(C(1),S(kk,.0144)));
 return [X,plus(h,plus(dot,S(plus(M(dx,dx),M(dy,dy)),.16)))]
}
function pass(r,z){
 let [X,b]=fields(r,z);if(b[0][0]>=.00012000000001)return true;
 let x=X[0],y=X[1],det=sub(mul(x[1],y[2]),mul(x[2],y[1]));if(det[0]<=0)return false;
 let fx=div(sub(mul(b[1],y[2]),mul(b[2],y[1])),det),fy=div(sub(mul(x[1],b[2]),mul(x[2],b[1])),det);
 const e=(i,j,k)=>sub(c(add(mul(x[i],x[j]),mul(y[i],y[j])),.52),sub(b[k],add(mul(fx,x[k]),mul(fy,y[k]))));
 let a=e(1,1,3),c1=e(2,2,5),d=e(1,2,4);
 return a[0]>0&&c1[0]>0&&sub(mul(a,c1),sq(d))[0]>0
}
let leaves=0,nodes=0,depth=0,maxAt=0;
function walk(a,b,c0,d,n){nodes++;depth=Math.max(depth,n);if(pass(box(a,b),box(c0,d))){leaves++;return}if(n>35)throw Error(JSON.stringify({a,b,c0,d,n}));if((b-a)/.15>(d-c0)){let m=(a+b)/2;walk(a,m,c0,d,n+1);walk(m,b,c0,d,n+1)}else{let m=(c0+d)/2;walk(a,b,c0,m,n+1);walk(a,b,m,d,n+1)}}
for(let [a,b] of [[.08,.095],[.095,.46]])walk(down(a),up(b),0,1,0);
console.log(JSON.stringify({leaves,nodes,depth,quadrants:4,semiconcave_upper:.52,source_radius:.08,alpha:.12}));
