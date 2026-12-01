'use strict';

// Six jets use world Cartesian coordinates and the same material chart.
// The first two spatial derivatives occupy columns 1 = x and 2 = u.
const I = require('./3f95_r262_binary_interval.cjs');
const ZERO = I.rat(0);
const HALF = I.rat(1,2);
const PAIRS = [[1,1],[1,2],[2,2]];
const DX = {1:3,2:4};
const DU = {1:4,2:5};

function intersect(a,b) {
  const l=a[0]>b[0]?a[0]:b[0];
  const h=a[1]<b[1]?a[1]:b[1];
  if(l>h)throw Error('independent enclosures disagree');
  return [l,h];
}

function differenceOfDots(a,b,c,d) {
  const direct=I.sub(I.dot(a,b),I.dot(c,d));
  const polarized=I.mul(HALF,I.add(I.dot(I.minus(a,c),I.plus(b,d)),
                                     I.dot(I.plus(a,c),I.minus(b,d))));
  return intersect(direct,polarized);
}

function GramOnBox(data,derivatives=false) {
  const {nativeLater:n,nativeZero:m,changeLater:p,changeZero:q}=data;
  if(!n||!m||!p||!q)throw Error('supply both actual native and both correction jets');
  const common=n===m;
  function fixed(i,j) {
    const a=I.plus(m[i],q[i]),b=I.plus(m[j],q[j]);
    return i===j?I.norm(a):I.dot(a,b);
  }
  function error(i,j) {
    const a=I.plus(n[i],p[i]),b=I.plus(n[j],p[j]);
    const c=I.plus(m[i],q[i]),d=I.plus(m[j],q[j]);
    const direct=differenceOfDots(a,b,c,d);
    let contrast=ZERO;
    if(common){
      // This shortcut requires an identical native derivative function,
      // signalled by reusing the very same enclosure object at both phases.
      contrast=I.add(I.dot(n[i],I.minus(p[j],q[j])),I.dot(I.minus(p[i],q[i]),n[j]));
    }else{
      contrast=I.add(differenceOfDots(n[i],n[j],m[i],m[j]),
               I.add(differenceOfDots(n[i],p[j],m[i],q[j]),
                     differenceOfDots(p[i],n[j],q[i],m[j])));
    }
    return intersect(direct,I.add(contrast,differenceOfDots(p[i],p[j],q[i],q[j])));
  }
  function entries(fn) {
    const value=PAIRS.map(([i,j])=>fn(i,j));
    const deriv=t=>PAIRS.map(([i,j])=>I.add(fn(t[i],j),fn(i,t[j])));
    return derivatives?{value,x:deriv(DX),u:deriv(DU)}:{value};
  }
  return {target:entries(fixed),difference:entries(error)};
}

function centeredGram(box,center,dx,du) {
  const outer=GramOnBox(box,true),mid=GramOnBox(center);
  for(const key of ['target','difference']){
    outer[key].value=outer[key].value.map((a,i)=>intersect(a,
      I.add(mid[key].value[i],I.add(I.mul(dx,outer[key].x[i]),I.mul(du,outer[key].u[i])))));
  }
  return outer;
}

function congruence(g,columns) {
  function bilinear(x,y) {
    return I.add(I.mul(g[0],I.mul(x[0],y[0])),
           I.add(I.mul(g[1],I.add(I.mul(x[0],y[1]),I.mul(x[1],y[0]))),
                 I.mul(g[2],I.mul(x[1],y[1]))));
  }
  return [bilinear(columns[0],columns[0]),bilinear(columns[0],columns[1]),
          bilinear(columns[1],columns[1])];
}

function positive(g) {
  return g[0][0]>0n && g[2][0]>0n && I.sub(I.mul(g[0],g[2]),I.sq(g[1]))[0]>0n;
}

function bothSigns(gram,eta,columns) {
  if(eta[0]<0n)throw Error('negative relative error threshold');
  const target=gram.target.value,err=gram.difference.value;
  if(columns){
    const det=I.sub(I.mul(columns[0][0],columns[1][1]),I.mul(columns[0][1],columns[1][0]));
    if(det[0]<=0n&&det[1]>=0n)throw Error('singular material congruence');
  }
  const change=g=>columns?congruence(g,columns):g;
  if(!positive(change(target)))return false;
  const ok=sign=>positive(change(target.map((v,i)=>I.add(I.mul(eta,v),sign<0?I.neg(err[i]):err[i]))));
  return ok(-1)&&ok(1);
}

function upperNumerator(gram,denominator,columns) {
  const den=BigInt(denominator);
  if(den<=0n)throw Error('positive output denominator required');
  let lo=0n,hi=1n;
  while(!bothSigns(gram,I.rat(hi,den),columns)){
    hi*=2n;
    if(hi>den*16n)throw Error('box did not establish a finite error below the search limit; subdivide');
  }
  // The returned rational always passes the directed double Sylvester check.
  // A failed interval verdict at a smaller rational does not prove a lower bound.
  while(hi-lo>1n){
    const m=(hi+lo)/2n;
    if(bothSigns(gram,I.rat(m,den),columns))hi=m;
    else lo=m;
  }
  return hi;
}

module.exports={GramOnBox,centeredGram,congruence,bothSigns,upperNumerator};
