'use strict';

// A box of four independent variables is (turn, outgoing straight length,
// shoulder angle, signed waist height). Angles are in radians.
const pad = 1e-12;
const scalar = x => [x-pad,x+pad];
const add = (a,b) => [a[0]+b[0]-pad,a[1]+b[1]+pad];
const sub = (a,b) => [a[0]-b[1]-pad,a[1]-b[0]+pad];
function mul(a,b) {
  const v = [a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
  return [Math.min(...v)-pad,Math.max(...v)+pad];
}
const scale = (x,a) => mul(scalar(x),a);
const abs = a => [Math.max(0,a[0],-a[1]), Math.max(-a[0],a[1])+pad];
const sq = a => mul(abs(a),abs(a));
function root(a) {
  const lo=Math.max(0,Math.sqrt(Math.max(0,a[0]))-4*pad);
  const hi=Math.sqrt(Math.max(0,a[1]))+4*pad;
  if ((lo>0 && lo*lo+1e-15>=a[0]) || hi*hi-1e-15<=a[1]) {
    // Verify small values by their exact unsigned-product relative error.
    if ((lo>0 && lo*lo*(1+1e-14)>=a[0]) || hi*hi*(1-1e-14)<=a[1]) throw Error('sqrt bracket');
  }
  return [lo,hi];
}
const hyp = (a,b) => root(add(sq(a),sq(b)));
function trigPoint(x,odd) {
  // The discarded term is < 4^42/42!. Absolute sum of all terms is < exp(4);
  // the roundoff bound 2e-11 includes the at most 90 operations.
  let term=odd?x:1,total=term;
  for(let k=(odd?3:2); k<=41;k+=2) {
    term *= -x*x/((k-1)*k);
    total += term;
  }
  return total;
}
function trig(a,odd) {
  const m=(a[0]+a[1])/2, b=(a[1]-a[0])/2+2e-11;
  if(Math.abs(m)>4)throw Error('trig range');
  const v=trigPoint(m,odd);
  return [Math.max(-1,v-b),Math.min(1,v+b)];
}
const sin=a=>trig(a,true),cos=a=>trig(a,false);
const mid=a=>(a[0]+a[1])/2;
const r=.318, a=.55, shoulder=.32, halfHeight=.55;
const chis=Array.from({length:48},(_,i)=>{
  const ch=scalar((i+1)/32);
  return {ch,s:sin(ch),c:cos(ch)};
});
function overhang(chi,A) {
  // H_ch(A) decreases in A. The tiny clipping at a comparison-boundary
  // includes both the value zero and the continuation from the other side.
  if(A>=chi.ch[1])return 0;
  const aa=scalar(Math.max(0,Math.min(A,chi.ch[0])));
  return Math.max(0,sub(sub(chi.s,sin(aa)),mul(chi.c,sub(chi.ch,aa)))[1]);
}
function check(box,corridor) {
  const [th,l,v,zq]=box,c=cos(th),s=sin(th),cv=cos(v),sv=sin(v);
  const delta=scale(shoulder,sub(scalar(1),cv)), pp=sub(scalar(a),delta);
  const Z=sub(add(scalar(halfHeight),scale(shoulder,sv)),zq);
  const hx=add(sub(pp,scale(a,c)),mul(l,s)), hy=add(scale(a,s),mul(l,c));
  const d=hyp(hyp(hx,hy),Z);
  const along=add(scale(a,th),l);
  const totalM=corridor ? hyp(along,sub(add(scalar(halfHeight),scale(shoulder,v)),zq))
                        : hyp(hyp(along,delta),Z);
  const na=abs(add(mul(cv,hx),mul(sv,Z))), nb=sub(scalar(a),mul(pp,c));
  const sa=Math.max(0,Math.min(1,na[0]/d[1]-pad));
  const sb=Math.max(0,Math.min(1,nb[0]/d[1]-pad));
  const ua=Math.min(1,Math.max(0,na[1]/Math.max(pad,d[0])+pad));
  const ub=Math.min(1,Math.max(0,nb[1]/Math.max(pad,d[0])+pad));
  const ca=root(sub(scalar(1),sq(scalar(ua))))[0];
  const cb=root(sub(scalar(1),sq(scalar(ub))))[0];
  // Lower bound on (B+2r)^2, sufficient to exclude every B<2r.
  const radial=add(sq(add(d,scale(r,add(scalar(sa),scalar(sb))))),
                   sq(scale(r,add(scalar(ca),scalar(cb)))));
  if(radial[0]>16*r*r+1e-5)return 1;
  // A supporting line for each of the three chord advances yields a lower
  // bound for the total intrinsic upper-certificate length.
  for(const chi of chis) {
    const h0=sub(chi.s,mul(chi.c,chi.ch))[1];
    const upper=chi.c[1]*totalM[1]+r*(2*h0+overhang(chi,sa)+overhang(chi,sb))+1e-11;
    if(d[0]>upper+1e-5)return 2;
  }
  return 0;
}
function verify(corridor=false) {
  let stack=[[[0,3.38],[0,2.051],[0,1.571],[-.0251,.0251]]];
  let visits=0,escapes=0,prices=0;
  while(stack.length) {
    const box=stack.pop(),mode=check(box,corridor);visits++;
    if(mode===1){escapes++;continue}
    if(mode===2){prices++;continue}
    const weights=[.65,1,.55,1];
    const w=box.map((iv,i)=>(iv[1]-iv[0])*weights[i]);
    const k=w.indexOf(Math.max(...w)),m=mid(box[k]);
    if(w[k]<1e-6)throw Error('Unresolved box '+JSON.stringify(box));
    const low=box.slice(),up=box.slice();
    low[k]=[box[k][0],m];up[k]=[m,box[k][1]];
    stack.push(low,up);
  }
  return {visits,escapes,prices};
}
function design() {
  const q=[1.460818664,1.460818666],pi=[3.14159265358979,3.14159265358980];
  const b=.325,L=2.05,c=(a-b)/L;
  if(cos(scalar(q[0]))[0]<=c+pad||cos(scalar(q[1]))[1]>=c-pad)throw Error('angle bracket');
  const t=scale(L,sin(q)),ba=scale(b,q),big=scale(2*a,sub(pi,q));
  const length=add(scale(2,add(t,ba)),big),shift=scale(15/72,length);
  function point(j){
    let u=scale(j/72,length);
    if(u[1]<ba[0])return[add(scalar(L),scale(b,cos(scale(1/b,u)))),scale(b,sin(scale(1/b,u)))];
    u=sub(u,ba);if(u[0]<=0)throw Error('corner');
    if(u[1]<t[0])return[sub(scalar(L+b*c),mul(u,sin(q))),add(scale(b,sin(q)),scale(c,u))];
    u=sub(u,t);if(u[0]<=0)throw Error('corner');
    if(u[1]<big[0]){
      // The large circle can exceed four radians; use the angle from pi.
      const ang=sub(add(q,scale(1/a,u)),pi);
      return[scale(-a,cos(ang)),scale(-a,sin(ang))];
    }
    u=sub(u,big);if(u[0]<=0)throw Error('corner');
    if(u[1]<t[0])return[add(scalar(a*c),mul(u,sin(q))),add(scale(-a,sin(q)),scale(c,u))];
    u=sub(u,t);if(u[0]<=0)throw Error('corner');
    const ang=add(scale(-1,q),scale(1/b,u));
    return[add(scalar(L),scale(b,cos(ang))),scale(b,sin(ang))];
  }
  const chord=(i,j)=>{const p=point(i),q=point(j);return hyp(sub(p[0],q[0]),sub(p[1],q[1]))};
  const first=chord(18,56),last=chord(33,71);
  return {length,shift,window:sub(big,shift),first,last,halfGain:scale(.5,sub(last,first)),
          diameter:add(scalar(.6406),hyp(scalar(L+a+b-.640),scalar(1.10)))};
}
if (typeof require!=='undefined'&&require.main===module) console.log(JSON.stringify({design:design(),all:verify(process.argv.includes('--corridor'))}));
if (typeof module!=='undefined')module.exports={design,verify};