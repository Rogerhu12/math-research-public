'use strict';
const {poses} = require('../computations/20261213-two-physical-helicoidal-meridians-in-a-common-directed-initial-placement.json');

function setup(base, choice, N, nlat) {
  if (!base.defined) throw Error('Uncertified original pitch.');
  const {I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root,trig}=base.g;
  const {evaluate,profile,extrema}=base.analytic;
  const R=Q(87,100), p=poses[choice],h=Q(-245,1000),T=sq(h),at=extrema(h);
  const omega=at.omega,Y=sq(omega),peak=at.peak;
  if (N%nlat) throw Error('Incompatible interval grids');
  const turn=scale(pi,4),dt=div(turn,I(N)),step=div(turn,I(nlat));
  const gamma=Q(p.increment*4,4),H=root(add(T,gamma));
  const dy=x=>Q(x,10000000);
  const tn=p.translation.map(dy),coef=p.shear.map(dy),[w,x,y,z]=p.quaternion.map(dy);
  const qq=[w,x,y,z].map(sq).reduce(add),two=div(I(2),qq),tw=v=>mul(two,v);
  const mat=[[sub(one,tw(add(sq(y),sq(z)))),tw(sub(mul(x,y),mul(w,z))),tw(add(mul(x,z),mul(w,y)))],
            [tw(add(mul(x,y),mul(w,z))),sub(one,tw(add(sq(x),sq(z)))),tw(sub(mul(y,z),mul(w,x)))],
            [tw(sub(mul(x,z),mul(w,y))),tw(add(mul(y,z),mul(w,x))),sub(one,tw(add(sq(x),sq(y))))]];
  const transform=v=>mat.map((row,i)=>row.map((a,j)=>mul(a,v[j])).reduce(add,tn[i]));
  const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
  const absolute=a=>Math.max(-a[0],a[1]);
  const shape=(jet,ww,newSheet)=>{
    const J=sq(jet.j),gap=sub(J,T),G=newSheet?add(J,gamma):J,hs=newSheet?H:h,sg=trig(scale(sub(ww,peak),.5),false);
    const d=mul(div(G,gap),mul(jet.K,sub(one,div(profile(jet,T),Y))));
    if(d[1]<0)throw Error('Negative squared transverse velocity.');
    let zp=root([Math.max(0,d[0]),d[1]]);
    if(sg[1]<0)zp=neg(zp);else if(sg[0]<=0)zp=[-zp[1],zp[1]];
    const g=root(gap),r=div(g,omega),rp=div(mul(jet.j,jet.jp),mul(g,omega)),jac=root(mul(G,jet.K));
    return {r,zp,up:neg(div(mul(hs,zp),G)),nr:div(mul(g,zp),jac),nf:div(mul(hs,rp),jac),nz:neg(div(mul(g,rp),jac))};
  };
  function shearValue(jet,ww,newSheet){
    if(!newSheet)return jet.L;
    let L=mul(Q(Math.round(100*p.meanShear),100),jet.L);
    for(let i=0;i<coef.length;i++)L=add(L,mul(coef[i],trig(scale(ww,(1+Math.floor(i/2))/2),i%2===0)));
    return L;
  }
  return {R,p,h,T,omega,dt,step,gamma,H,coef,mat,transform,hull,absolute,shape,shearValue};
}
module.exports={setup,poses};
