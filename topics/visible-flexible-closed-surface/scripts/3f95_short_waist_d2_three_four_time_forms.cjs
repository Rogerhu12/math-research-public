'use strict';
// All time fractions below are in units of pi/2. The three-node and
// four-node splines have independent quintic transition parameters.
const I=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
const times=[[0,1],[1,3],[1,2],[2,3],[1,1]];
const C=(n,k)=>{let p=1;for(let i=1;i<=k;i++)p=p*(n-i+1)/i;return p;};
function normalized([p,q],count,j){
  const n=p*(count-1)-j*q;
  if(n<0||n>q||!Number.isSafeInteger(n))throw Error('outside one source time piece');
  return n===0?I.zero:n===q?I.one:I.div(I.c(n),q);
}
function mix(x,y,t){return I.add(I.mul(I.sub(I.one,t),x),I.mul(t,y));}
// Blossoming [0,0,0,1,1,1] at a^(5-i) b^i gives each restricted control.
function controls(a,b) {
  const out=[];
  for(let i=0;i<=5;i++){
    let row=[I.zero,I.zero,I.zero,I.one,I.one,I.one];
    for(let j=0;j<5;j++){const t=j<5-i?a:b;row=row.slice(1).map((v,k)=>mix(row[k],v,t));}
    out.push(row[0]);
  }
  return out;
}
function segment(s) {
  if(!Number.isInteger(s)||s<0||s>=4)throw Error('one of four common pieces is required');
  const low=times[s],high=times[s+1];
  return [3,4].map(count=>{
    const j=Math.floor(low[0]*(count-1)/low[1]);
    return {count,j,w:controls(normalized(low,count,j),normalized(high,count,j))};
  });
}
function product(a,b,bilinear,weightedSum) {
  const m=a.length-1,n=b.length-1,out=[];
  if(m<0||n<0||m+n>20)throw Error('unsupported time degree');
  for(let k=0;k<=m+n;k++){
    const den=C(m+n,k),terms=[];
    for(let j=Math.max(0,k-n);j<=Math.min(m,k);j++){
      const num=C(m,j)*C(n,k-j),v=bilinear(a[j],b[k-j]);
      terms.push([I.div(I.c(num),den),v]);
    }
    out.push(weightedSum(terms));
  }
  return out;
}
function scalar(terms){return terms.reduce((s,[w,x])=>I.add(s,I.mul(w,x)),I.zero);}
function vector(terms){return [0,1,2].map(i=>scalar(terms.map(([w,x])=>[w,x[i]])));}
const dot=(a,b)=>a.reduce((s,x,i)=>I.add(s,I.mul(x,b[i])),I.zero);
const cross=(a,b)=>a.map((_,i)=>I.sub(I.mul(a[(i+1)%3],b[(i+2)%3]),I.mul(a[(i+2)%3],b[(i+1)%3])));
function rawForms(jets) {
  if(jets.length!==6)throw Error('six joint position controls required');
  const v=jets.map(x=>x[1]),u=jets.map(x=>x[2]);
  const first=[[v,v],[v,u],[u,u]].map(([a,b])=>product(a,b,dot,scalar));
  const N=product(v,u,cross,vector);
  const second=[3,4,5].map(k=>product(N,jets.map(x=>x[k]),dot,scalar));
  return {first,N,second};
}
function joint(base,three,four,s) {
  const [a,b]=segment(s);
  return Array.from({length:6},(_,k)=>base.map((v,j)=>v.map((x,i)=>I.add(x,
    I.add(mix(three[a.j][j][i],three[a.j+1][j][i],a.w[k]),
          mix(four[b.j][j][i],four[b.j+1][j][i],b.w[k]))))));
}
function midpoint(a){return (a[0]+a[1])/2;}
function evaluate(c,t){let row=c.slice();while(row.length>1)row=row.slice(1).map((v,i)=>mix(row[i],v,I.c(t)));return row[0];}
function fixture(){
  const jets=k=>Array.from({length:6},(_,j)=>Array.from({length:3},(_,i)=>I.c(Math.sin((i+1)*(j+1)*.31+k))));
  const base=jets(.85),three=[jets(.121),jets(.45),jets(-.39)],four=[jets(.2),jets(.633),jets(.103),jets(-.718)];
  let count=0,maxWidth=0,maximumMiss=0;
  for(let s=0;s<4;s++){
    const j=joint(base,three,four,s),forms=rawForms(j),lo=times[s][0]/times[s][1],hi=times[s+1][0]/times[s+1][1];
    for(let k=0;k<=64;k++){
      const t=k/64,h=lo+t*(hi-lo);
      const at=(nodes,p,a)=>{const z=h*(nodes.length-1),i=Math.min(nodes.length-2,Math.floor(z)),v=z-i,w=v*v*v*(10+v*(-15+6*v));
        return (1-w)*midpoint(nodes[i][p][a])+w*midpoint(nodes[i+1][p][a]);};
      const pos=base.map((d,p)=>d.map((y,a)=>midpoint(y)+at(three,p,a)+at(four,p,a)));
      const nv=pos[1].map((_,i)=>pos[1][(i+1)%3]*pos[2][(i+2)%3]-pos[1][(i+2)%3]*pos[2][(i+1)%3]);
      const d=(a,b)=>a.reduce((q,v,i)=>q+v*b[i],0);
      const real=[d(pos[1],pos[1]),d(pos[1],pos[2]),d(pos[2],pos[2]),...pos.slice(3).map(v=>d(nv,v))];
      for(let i=0;i<6;i++){const z=evaluate([...forms.first,...forms.second][i],t);count++;
        maxWidth=Math.max(maxWidth,z[1]-z[0]);maximumMiss=Math.max(maximumMiss,z[0]-real[i],real[i]-z[1]);}
    }
  }
  if(maximumMiss>2e-13)throw Error('independent 3+4 nodal evaluations differ');
  return {count,maxWidth,maximumMiss};
}
module.exports={times,segment,product,scalar,vector,joint,rawForms,fixture};
