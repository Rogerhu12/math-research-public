// Exact-integer check of the two necessary inequalities in the note.
// No dependencies. Angles are in radians.
'use strict';
const unit=1n<<42n, M=1024, U=BigInt(M), last=1609;
const max=(a,b)=>a>b?a:b, min=(a,b)=>a<b?a:b;
const floor=(x,b)=>x>=0n?x/b:-((-x+b-1n)/b);
const ceil=(x,b)=>-floor(-x,b);
const lo=(a,b)=>floor(a*b,unit), hi=(a,b)=>ceil(a*b,unit);
const piLo=floor(31415926n*unit,10000000n);
function node(i){
  // Taylor degree 26, rational at i/M. Remainder below one unit.
  const x=BigInt(i);
  let D=1n,A=0n,B=1n,t=1n;
  for(let j=1;j<=26;j++){
    const v=U*BigInt(j);
    D*=v;A*=v;B*=v;t*=x;
    if(j%2)A+=j%4===1?t:-t;
    else B+=j%4===0?t:-t;
  }
  return [floor(unit*A,D)-1n,ceil(unit*A,D)+1n,
          floor(unit*B,D)-1n,ceil(unit*B,D)+1n];
}
const table=Array.from({length:last+1},(_,i)=>node(i));
function bounds(i,j){
  let low=BigInt(i)*unit/U,high=BigInt(j)*unit/U;
  let sl=i<0?(i===-last?-unit:-table[-i][1]):max(0n,table[i][0]);
  let sh=j<0?-table[-j][0]:j===last?unit:table[j][1];
  let cl=max(0n,min(table[Math.abs(i)][2],table[Math.abs(j)][2]));
  let ch=i<=0&&j>=0?unit:max(table[Math.abs(i)][3],table[Math.abs(j)][3]);
  return {low,high,sl,sh,cl,ch};
}
function check(H,J,cross){
  // H and J in hundredths. 2h is the requested height difference.
  const h=floor(unit*BigInt(H),100n),j=floor(unit*BigInt(J),100n),f=4n*unit;
  let leaves=0,depth=0,needed=0,minDiff=null;
  function process(a,b,c,d,l){
    depth=Math.max(depth,l);leaves++;
    const u=bounds(a,b),q=bounds(c,d);
    if(u.high+q.high<0n)return;
    const T=max(0n,u.low+q.low),Tmax=u.high+q.high;
    const loss=lo(T,u.sl);
    const A=cross?f-u.cl:f+u.ch-loss;
    if(A<0n||hi(A,u.sh)<lo(j,u.cl))return;
    const R=f-h-u.sl-2n*q.sl;
    if(R<0n)return;
    if(u.cl>0n&&u.sh>0n){
      const amin=floor(j*u.cl,u.sh),
            V=h+u.sl+2n*q.sl,
            Y=amin+u.cl-2n*q.ch-ceil(R*u.sh,u.cl);
      if(V>=0n&&Y>=0n&&Y*Y+2n*V*V>2n*f*f)return;
    }
    if(q.cl>0n||d<=0){
      const M=d<=0?unit:ceil((unit+q.sh)*unit,q.cl);
      const C=cross?f+2n*Tmax-piLo-2n*q.cl+hi(M,R):
          f+2n*u.ch-loss+q.high-u.low-2n*q.cl+hi(M,R);
      const D=cross?2n*unit+h+u.sl:
          max(0n,f+h-u.sh-hi(Tmax,u.ch));
      const B=max(C,0n);
      const diff=f*f+D*D-B*B;
      if(diff>0n){
        needed++;minDiff=minDiff===null?diff:min(minDiff,diff);return;
      }
    }
    leaves--;
    if(b-a>=d-c&&b-a>1){
      let e=(a+b)>>1;
      process(a,e,c,d,l+1);process(e,b,c,d,l+1)
    }else if(d-c>1){
      let e=(c+d)>>1;
      process(a,b,c,e,l+1);process(a,b,e,d,l+1)
    }else throw Error('unresolved '+[a,b,c,d,cross]);
  }
  for(let i=0;i<last;i++){
    const u=bounds(i,i+1);
    if(h+u.sl>2n*unit)continue;
    const A=cross?f-u.cl:f+u.ch-lo(u.low+floor(piLo,2n),u.sl);
    if(A>=0n&&hi(A,u.sh)>=lo(j,u.cl)){
      const amin=floor(j*u.cl,u.sh),V=h+u.sl+2n*unit,Y=amin+u.cl-ceil((f-V)*u.sh,u.cl);
      if(V<0n||Y<0n||Y*Y+2n*V*V<=2n*f*f)throw Error("second meridian "+i);
    }
  }
  process(0,last,-last,last,0);
  return {H,J,cross,leaves,depth,needed,minDiff:String(minDiff)};
}
for(let [H,J] of [[135,270],[150,220]])for(let cross of [false,true])console.log(check(H,J,cross));
