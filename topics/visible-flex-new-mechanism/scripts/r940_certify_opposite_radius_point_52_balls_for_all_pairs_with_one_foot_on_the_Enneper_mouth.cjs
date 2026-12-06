// The earlier 399-coefficient proof supplies chord identities only.
// Prove the new radius on the annular slab of pair midpoints in squared coordinates.
"use strict";

function run() {
 const D=1000n*(1n<<22n),loShell=37n*D/100n,hiShell=751n*D/1000n;
 const D4=D**4n,coeff=2304n*169n*625n;
 const todo=[[[0n,hiShell],[0n,hiShell],[0n,hiShell],0]];
 let passed=0,discarded=0,seen=0,maxd=0,worst=null;
 while(todo.length){
  const [xx,yy,zz,depth]=todo.pop(),[x,X]=xx,[y,Y]=yy,[z,Z]=zz;
  seen++; let sl=x+y+z,su=X+Y+Z;
  if(sl>hiShell||su<loShell){discarded++;continue}
  if(sl<loShell)sl=loShell;if(su>hiShell)su=hiShell;
  const U=D+x+y,Uhi=D+X+Y;
  const L=(D+sl)**2n-4n*X*Z;
  const Lq=(3n*U-Z)**2n+12n*x*z;
  const M=625n*L*Lq-6084n*D4;
  const T=X*(Uhi-z)**2n+Y*(D+su)**2n;
  const gap=M*M-coeff*Z*T*D4;
  if(L>0n&&M>0n&&gap>0n){
    passed++;if(worst===null||gap<worst)worst=gap;maxd=Math.max(depth,maxd);continue
  }
  if(depth>=60)throw Error('depth '+depth);
  const row=[xx,yy,zz],width=row.map(([a,b])=>b-a);
  const dir=width[0]>=width[1]&&width[0]>=width[2]?0:width[1]>=width[2]?1:2;
  const [l,h]=row[dir],mid=(l+h)/2n;
  if(!(l<mid&&mid<h))throw Error('subdivision limit');
  const lower=row.slice(),upper=row.slice();lower[dir]=[l,mid];upper[dir]=[mid,h];
  todo.push([...lower,depth+1],[...upper,depth+1]);
 }
 if(seen!==2*(passed+discarded)-1)throw Error('bad tree');
 return {seen,passed,discarded,maxd,min_positive_squared_numerator:String(worst),denominator:String(D**8n),lower_radius_squared_mean:"37/100",upper:"751/1000",simultaneous_radius:"13/25"};
}

console.log(JSON.stringify(run(),null,2));
