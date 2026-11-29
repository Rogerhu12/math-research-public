#!/usr/bin/env node
'use strict';
// Independent evaluation at the physical background parameter of the R21 stage-seven locator.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const vm = require('node:vm');
const notes = path.join(__dirname, '..', 'notes');
function pinned(file, expected) {
  const source = fs.readFileSync(file);
  if (crypto.createHash('sha256').update(source).digest('hex') !== expected) {
    throw new Error('Different input ' + file);
  }
  return source.toString('utf8');
}
const interval = pinned(path.join(__dirname,'2ecf-adjacent-low-ports-directed-geometry.cjs'),
  '045e7d5425d926a5ab8db3862def35bcf60fa73020f8a2becb5e3b92912a031e');
pinned(process.argv[2] || path.join(notes,'2026-11-09-db6f-tail-inc-flat17-m12-critical-r01-s64-q512-manifest.json'),
  'cc23977e25a09c34db91723dd784cab4b18b89e325fc2ca2fb8dd7ee6866a104');
pinned(process.argv[3] || path.join(notes,'2026-11-09-db6f-tail-tight-alpha.json'),
  '04aae85c19f78fd82808ac32b104537dbb584c39cac8a648107722c855685c62');
// slog uses log(m)=2*(z+z^3/3+...), z=(m-1)/(m+1); the first omitted
// term has degree 47. For |z|<=.334 its entire tail is below 1e-20.
// ex uses |x/64|<=1/8; the exp tail after degree 15 is below 1e-24.
const calculation = `{
 const a=point,tot=(...v)=>v.reduce(plus,zero),prod=(...v)=>v.reduce(mul,one);
 function slog(m){let z=div(sub(m,one),plus(m,one));if(z[0]<-1e-8||z[1]>.334)throw Error("log range");let zz=sq(z),term=z,y=zero;for(let i=0;i<23;i++){y=plus(y,div(term,a(2*i+1)));term=mul(term,zz)}return plus(mul(a(2),y),[-1e-20,1e-20]);}
 const l2=slog(a(2));
 function logbin(x,shift){let h=x*2**shift;if(h<1||h>2)throw Error("bad scale");return sub(slog(a(h)),mul(a(shift),l2));}
 function ex(x){let v=div(x,a(64));if(val(v)>.125)throw Error("bad exp");let term=one,y=one;for(let i=1;i<=15;i++){term=div(mul(term,v),a(i));y=plus(y,term)}y=plus(y,[-1e-24,1e-24]);for(let i=0;i<6;i++)y=sq(y);return y}
 const d=a(.006),e=mul(d,a(.05)),q=div(one,mul(a(2),root(a(2)))),k12=root(a(12));
 const x=a(99/1024),S=prod(x,x,x,plus(a(10),mul(x,plus(a(-15),mul(a(6),x))))),Sd=prod(a(30),sq(x),sq(sub(one,x)));
 const all=plus(mul(a(6),d),div(mul(a(6),e),sub(one,q))),aft=plus(mul(a(3),d),div(prod(a(6),e,q),sub(one,q)));
 const dist=tot(aft,mul(a(4),e),mul(a(3),d),mul(x,e)),ld=logbin(.006,8),ell=plus(ld,mul(a(2.75),l2));
 const raw=tot(neg(l2),neg(mul(a(2.75),l2)),neg(ld),div(mul(a(7),sub(all,dist)),k12),mul(S,ell));
 const rawd=plus(neg(div(mul(a(7),e),k12)),mul(Sd,ell)),lc=logbin(.02,6),t=div(plus(sub(raw,lc),a(2)),a(4));
 if(t[0]<1)throw Error("not high cap branch");let w=ex(plus(mul(S,raw),mul(sub(one,S),lc)));
 const wd=mul(w,plus(mul(Sd,sub(raw,lc)),mul(S,rawd))),E=plus(one,sq(w)),rx=div(prod(a(.14999999999999997),ex(div(dist,k12)),e),k12);
 const om=ex(mul(sub(one,S),logbin(.05,5))),A=div(wd,prod(a(6),E,root(E))),B=div(mul(rx,om),E),alpha=[97.64534740775791,97.64534740780157];
 if(wd[0]<0)throw Error("positive wd guard");const vx=plus(A,mul(alpha,B)),kr=div(wd,prod(vx,E,root(E)));
 ({w,wd,vx,kr,t});
}`;
const bounds = vm.runInNewContext(interval+'\n'+calculation,Object.create(null));
console.log(JSON.stringify({scope:'R21 weighted rotational source raw 0/segment 7 at x=99/1024',...bounds}));
