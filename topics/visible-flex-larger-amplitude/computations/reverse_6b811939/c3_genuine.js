'use strict';
const J=require('./c3_oblate_world'),P=require('./threefold_receiver_north');
const plus=(a,b,k)=>a.map((x,i)=>x+k*b[i]);
function ramp(z){if(z<=0)return [0,0,0];if(z>=1)return [1,0,0];return [z**5*(126+z*(-420+z*(540-315*z+70*z*z))),630*z**4*(1-z)**4,2520*z**3*(1-z)**3*(1-2*z)];}
function capStream(C,b,lambda,Q,reverse,H){
 const A=P.setup(C,b),scalar=A.start.slice(),qs=Array.from({length:Q},(_,j)=>2*Math.PI*j/(3*Q)),Y=qs.map(q=>[0,0,0,1,0,0,0,1,0,0,0,1]);let s=0,sc=scalar;
 function frame(y,t,q){let [l,m]=A.coeff(t,q),d=[];for(let j=0;j<3;j++){d[j]=y[3+j];d[3+j]=l*y[9+j];d[6+j]=m*y[9+j];d[9+j]=-l*y[3+j]-m*y[6+j];}return d;}
 function one(h){const a=A.derivative(sc),b=plus(sc,a,h/2),c=plus(sc,A.derivative(b),h/2),d=plus(sc,A.derivative(c),h);
 const end=[a,A.derivative(b),A.derivative(c),A.derivative(d)];for(let j=0;j<Q;j++){const y=Y[j],q=qs[j],aa=frame(y,A.geom(sc),q),bb=frame(plus(y,aa,h/2),A.geom(b),q),cc=frame(plus(y,bb,h/2),A.geom(c),q),dd=frame(plus(y,cc,h),A.geom(d),q);Y[j]=y.map((v,k)=>v+h*(aa[k]+2*bb[k]+2*cc[k]+dd[k])/6);}
 sc=sc.map((v,k)=>v+h*(end[0][k]+2*end[1][k]+2*end[2][k]+end[3][k])/6);}
 return (pos)=>{if(pos<s-1e-11)throw Error('decreasing polar arc');const dl=(pos-s)/lambda,n=Math.max(1,Math.ceil(dl/.0008));for(let i=0;i<n;i++)one(dl/n);s=pos;
 const t=A.geom(sc),sign=reverse?-1:1,reflect=(V,k)=>[k*V[0],k*V[1],sign*k*V[2]];return Y.map((y,j)=>{const U=y.slice(3,6),T=y.slice(6,9),N=y.slice(9,12),[l,m,n]=A.coeff(t,qs[j]);
 let F=reflect(y.slice(0,3),lambda);if(reverse)F[2]+=H;
 return [F,reflect(U,sign),reflect(T,lambda*t.r),reflect(N,l/lambda),reflect(plus(T.map(v=>t.p*v),N,t.r*m),sign),reflect(plus(U.map(v=>-t.p*v),N,t.r*n),lambda*t.r)];});};}
function insert(stations,ft,L,last,o={}){const w=J.word({N:o.N||240}),H=w.z+w.north.z+last,north=capStream(w.north.C,o.e??.15,1,ft.n,false,H),south=capStream(w.Cs,w.mu*(o.e??.15),w.lambda,ft.n,true,H);const bounds=o.bounds||[[.12,.27],[.065,.145]];
 for(let j=0;j<2;j++){const [a,b]=bounds[j],list=j?[...stations].reverse():stations,at=j?south:north;for(let row of list){const d=j?L-row.s:row.s;if(d>b)break;const Y=at(d),[w0,w1,w2]=ramp((d-a)/(b-a)),ds=w1*(j?-1:1)/(b-a),dss=w2/(b-a)**2;
 row.Y.forEach((world,k)=>{const delta=world.map((v,i)=>v.map((x,n)=>x-Y[k][i][n]));let Z=world.map((v,i)=>v.map((x,n)=>Y[k][i][n]+w0*delta[i][n]));
 Z[1]=plus(Z[1],delta[0],ds);Z[3]=plus(plus(Z[3],delta[1],2*ds),delta[0],dss);Z[4]=plus(Z[4],delta[2],ds);row.Y[k]=Z;});}}
 return {bounds,H,L};}
module.exports={insert,capStream};
