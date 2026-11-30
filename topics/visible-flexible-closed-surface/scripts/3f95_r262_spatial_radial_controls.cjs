"use strict";
// Exact polynomial variation and the native R144 frame on the entire open held plateau.
function taperProof(q){
 const o=q(1),z=q(0),L=q(309,1000),th=q(203,5000),W=q(97,10000),R=q(673,1000),abs=x=>x.less(z)?z.minus(x):x;
 const T=q(1,25),J=q(2877,12500),b=[z,T,q(23,50),q(27,50),q(24,25),o];
 const acc=[[z,z,q(1875),q(-31250)],[o],[o,z,q(-1875,2),q(15625,2)],[q(-1)],[q(-1),z,q(1875),q(-31250)]];
 const inte=p=>[z,...p.map((v,j)=>v.over(q(j+1)))],ev=(p,x)=>p.reduceRight((a,v)=>v.plus(x.times(a)),z);
 function binary(v){if(v===0)return z;const a=new DataView(new ArrayBuffer(8));a.setFloat64(0,v);const n=a.getBigUint64(0);return q((1n<<52n)+(n&((1n<<52n)-1n)),1n<<BigInt(1075-Number((n>>52n)&2047n)));}
 const ctrl=[0,0,0,0,.027022,.047825,.118370,.177575,.258455,.157497,.140732,0,0,0,0].map(binary),knots=[...Array(8).fill(z),...Array.from({length:7},(_,i)=>q(i+1,8)),...Array(8).fill(o)];
 function jet(s){
  let pr=z,vr=z,aa;for(let j=0;j<5;j++){const av=inte(acc[j]);av[0]=vr;const ap=inte(av);ap[0]=pr;const d=b[j+1].minus(b[j]);
   if(s.less(b[j+1])){const u=s.minus(b[j]);aa=[z.minus(ev(av,u)).over(J.times(L)),z.minus(ev(acc[j],u)).over(J.times(L).times(L))];break;}
   pr=ev(ap,d);vr=ev(av,d);
  }
  let c=ctrl,tt=knots,deg=7;
  for(let k=1;k<=2;k++){c=c.slice(1).map((v,i)=>v.minus(c[i]).times(q(deg)).over(tt[i+deg+1].minus(tt[i+1])));tt=tt.slice(1,-1);deg--;
   const j=tt.findIndex(v=>s.less(v))-1,cp=c.slice(j-deg,j+1);
   for(let t=1;t<=deg;t++)for(let i=deg;i>=t;i--){const j0=j-deg+i,w=s.minus(tt[j0]).over(tt[j0+deg+1-t].minus(tt[j0]));cp[i]=o.minus(w).times(cp[i-1]).plus(w.times(cp[i]));}
   aa[k-1]=aa[k-1].plus(cp[deg].over(k===1?L:L.times(L)));
  }
  return aa;
 }
 function bern(v){
  const d=v.length-1,bin=(n,k)=>{let z=1;for(let i=1;i<=k;i++)z=z*(n-i+1)/i;return z;},pw=(x,i)=>{let a=o;while(i--)a=a.times(x);return a;};
  const mat=v.map((hi,j)=>{const s=q(j+1,d+2);return [...v.map((_,i)=>pw(s,i).times(pw(o.minus(s),d-i)).times(q(bin(d,i)))),hi];});
  for(let i=0;i<=d;i++){let k=mat.findIndex((v,l)=>l>=i&&v[i].n!==0n);if(k<0)throw Error("Bernstein rank");[mat[k],mat[i]]=[mat[i],mat[k]];const pivot=mat[i][i];mat[i]=mat[i].map(v=>v.over(pivot));
   for(let j=0;j<=d;j++)if(j!==i){const x=mat[j][i];mat[j]=mat[j].map((v,l)=>v.minus(x.times(mat[i][l])));}}
  return mat.map(v=>v[d+1]);
 }
 const edges=[0,40,125,250,375,460,500,540,625,750,875,960,1000].map(v=>q(v,1000));
 let variation=z,acceleration=z,nonmonotone=0,zeroCount=0,first,last; const rows=[];let a0=o;
 for(let j=1;j<edges.length;j++){
  const a=edges[j-1],h=edges[j].minus(a),l=h.times(L),get=(m,k)=>bern(Array.from({length:m+1},(_,i)=>jet(a.plus(h.times(q(i+1,m+2))))[k]));
  const v=get(6,0),w=get(5,1),f=[a0];for(let h=0;h<7;h++)f.push(f[h].plus(l.times(v[h]).over(q(7))));a0=f.at(-1);const wd=w.slice(1).map((z,h)=>z.minus(w[h]).times(q(5)).over(l));
 function div2(x){let p=x,left=[p[0]],right=[p.at(-1)];while(p.length>1){p=p.slice(1).map((v,i)=>v.plus(p[i]).over(q(2)));left.push(p[0]);right.push(p.at(-1));}return [left,right.reverse()];}
 function exactBinary(x){if(!x)return z;const a=new DataView(new ArrayBuffer(8));a.setFloat64(0,Math.abs(x));const n=a.getBigUint64(0),e=Number((n>>52n)&2047n),m=(1n<<52n)+(n&((1n<<52n)-1n));if(!e||e>=2047)throw Error("radial endpoint");return e<=1075?q(x<0?-m:m,1n<<BigInt(1075-e)):q((x<0?-m:m)<<BigInt(e-1075));}
 function hull(k){const l=Math.min(...k.map(v=>v.number()))-1e-10,h=Math.max(...k.map(v=>v.number()))+1e-10;const a=exactBinary(l),b=exactBinary(h);if(k.some(v=>v.less(a)||b.less(v)))throw Error("radial hull");return [l,h];}
 function cells(r,d,i){if(d){const c=r.map(div2);for(let h=0;h<2;h++)cells(c.map(k=>k[h]),d-1,i*2+h);return;}rows.push([j-1,i,...r.map(hull)]);}cells([f,v,w,wd],4,0);if(!first)first=v;last=v;zeroCount+=v.filter(x=>x.n===0n).length;
  if(v.some(x=>z.less(x))||v.every(x=>x.n===0n))nonmonotone++;
  variation=variation.plus(l.times(v.reduce((a,x)=>a.plus(abs(x)),z)).over(q(7)));
  acceleration=acceleration.plus(l.times(w.reduce((a,x)=>a.plus(abs(x)),z)).over(q(6)));
 }
if(a0.n!==0n)throw Error("taper closure");return rows;}
module.exports={taperProof};
