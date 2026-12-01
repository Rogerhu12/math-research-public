'use strict';
const I=require('./3f95_strong_waist_paired_wing_volume_intervals.cjs');
const {p,q,a,s,m,k,d,n,pi,pow,sq,rt,jmul,jpow}=I;
const vec=fn=>[fn(0),fn(1),fn(2)],zero=p(0),one=p(1);
function frequencies(u,nmax){
 const out=[[one,zero]];for(let i=1;i<=nmax;i++){const [c,b]=I.trig(k(i,u));out.push([c,k(-i,b)],[b,k(i,c)]);}return out;
}
function slot(c,offset,stride,dg,t){
 let v=p(c[offset]);for(let h=1;h<=dg;h++)v=a(v,k(t&&h%2?-1:1,p(c[offset+h*stride])));return v;
}
function donor(raw,t){
 const stride=33*9*55;if(raw.length!==9*stride)throw Error('unexpected Chebyshev donor');
 return Array.from({length:stride},(_,i)=>slot(raw,i,stride,8,t));
}
function angular(data,fo){
 return Array.from({length:33},(_,i)=>Array.from({length:3},(_,l)=>[0,1].map(der=>vec(j=>{
  let z=zero;for(let w=0;w<55;w++)z=a(z,m(fo[w][der],data[((3*i+l)*3+j)*55+w]));return z;
 }))));
}
function weights(field,t,fo){
 const stride=135*3;if(field.length!==4*stride)throw Error('unexpected world tensor');
 return Array.from({length:9},(_,i)=>[0,1].map(der=>vec(j=>{
  let z=zero;for(let f=0;f<15;f++)z=a(z,m(fo[f][der],slot(field,3*(i*15+f)+j,stride,3,t)));return z;
 })));
}
function nativeChart(j,x,early,beta){const b=I.profile(j,x,beta,early);
 b.speed=rt(a(sq(b.r[1]),sq(b.z[1])));
 b.acc=d(a(m(b.r[1],b.r[2]),m(b.z[1],b.z[2])),b.speed);return b;
}
function radial(g,cap){
 const rr=g.r.map(y=>d(y,cap.r[0]));return [jpow(rr,3.5),jmul(g.z,rr)];
}
function anchor(rows,world,u,beta,components=null){
 const [c,b]=I.trig(u),er=components?components.er:[[c,b,zero],[n(b),c,zero]],Z=components?components.Z:[[zero,zero,one],[zero,zero,zero]];
 const cap=nativeChart(0,q(9,25),false,beta),ends=rows.map(r=>r[32]),u0=ends[0][0],u1=ends[1][0];
 const A=[0,1].map(o=>vec(j=>s(k(.5,a(u0[o][j],u1[o][j])),m(er[o][j],cap.r[0]))));
 const B=[0,1].map(o=>vec(j=>s(d(s(u0[o][j],u1[o][j]),k(2,cap.z[0])),Z[o][j])));
 const base=(g,r,o,j,ab)=>a(a(m(er[o][j],g.r[r]),m(Z[o][j],g.z[r])),a(m(A[o][j],ab[0][r]),m(B[o][j],ab[1][r])));
 const gap=[0,1].map(i=>{
 const sign=i?1:-1,edge=nativeChart(i?5:0,i?q(16,25):q(9,25),false,beta),bw=radial(edge,cap);
 return [0,1].map(o=>vec(j=>{const del=[0,1,2].map(l=>s(ends[i][l][o][j],k(sign**l,base(edge,l,o,j,bw)))),
  v=d(del[1],edge.speed),a2=d(s(del[2],m(v,k(sign,edge.acc))),sq(edge.speed));
  return [del[0],v,a2];}));});
 return {rows,world,er,Z,A,B,cap,base,gap};
}
function hermite(rows,cell,x,der,o,j){
 const hh=q(-9,800),hh2=sq(hh),a0=rows[cell],a1=rows[cell+1],
 P=a0[0][o][j],Q=a1[0][o][j],v=m(hh,a0[1][o][j]),w=m(hh,a1[1][o][j]),
 aa=m(hh2,a0[2][o][j]),bb=m(hh2,a1[2][o][j]),z=s(Q,P);
 const co=[P,v,k(.5,aa),a(s(k(10,z),a(k(6,v),k(4,w))),k(.5,s(bb,k(3,aa)))),
  a(a(k(-15,z),a(k(8,v),k(7,w))),k(.5,s(k(3,aa),k(2,bb)))),
  a(s(k(6,z),k(3,a(v,w))),k(.5,s(bb,aa)))];
 let out=zero;for(let l=5;l>=der;l--)out=a(m(out,x),k(der?l:1,co[l]));return der?d(out,hh):out;
}
function addWorld(body,wave,wx,term){
 for(const [id,rad,ang] of [[0,0,0],[1,1,0],[2,0,1]])for(let j=0;j<3;j++){
 let v=zero;for(let i=0;i<9;i++)v=a(v,m(wave[i][rad],body.world[i][ang][j]));term[id][j]=a(term[id][j],rad?m(v,wx):v);}
 return term;
}
module.exports={vec,frequencies,donor,angular,weights,nativeChart,radial,anchor,hermite,addWorld};