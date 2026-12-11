// Byte-exact historical CommonJS source, reconstructed from readable line edits.
'use strict';
{
  const path = require('node:path');
  let root = path.dirname(__filename);
  while (path.basename(root) !== 'visible-flex-larger-amplitude') {
    const parent = path.dirname(root);
    if (parent === root) throw new Error('Topic root absent');
    root = parent;
  }
  const restore = require(path.join(root, 'scripts/restore_legacy_commonjs_sources.js')).restore;
  const source = restore(__filename, ...["computations/reverse_6b811939/ellipse_lp11/ellipse_closed_xyz.js","1782280c6a2ab70f004398d701a56d6df76df0ff16c4efb288e706a947132ee9","9456b3c7afab006023135cf9b37f7572c23416dc66f2ec4160028587a5effde1",[[6,7,["function ellipse(Q,explicit=null) {\n"]],[11,12,["  const q=explicit?explicit[iq]:pi*iq/(2*Q),tar=radius*q;\n"]],[26,28,[" const E=opt.referenceWaist?opt.referenceWaist(Q,opt.pointsQ):ellipse(Q,opt.pointsQ),width=opt.width??.66,amp=opt.amp??.95,height=opt.height??1.0,core=opt.core??.012,end=opt.end??.15,cap=opt.cap??.965;\n"," const S=Array.from({length:N+1},(_,i)=>i/N).concat([...(opt.extraKnots||[]),core,end,.91,cap,.939,.975,.988,.995,.9992]);S.sort((a,b)=>a-b);const s=opt.pointsS||S.filter((v,i)=>v<1&&(i===0||v>S[i-1]+1e-10));\n"]],[51,52,["   const q=opt.pointsQ?opt.pointsQ[iq]:pi*iq/(2*Q),e=[[-sin(q),cos(q)],[-cos(q),-sin(q)],[sin(q),-cos(q)]];\n"]],[83,84,[" let Gmax=0,Cmax=0,D=0,minSupport=Infinity,cost=0,sum=0,weight=0,Ga=[],where=[],rangeK=[1e9,-1e9],ming=1,tar=[];\n"]],[95,96,["   minSupport=Math.min(minSupport,dot(X,n));if(C>Cmax){Cmax=C;where[1]=[s[i],k];}if(2*len>D){D=2*len;where[2]=[s[i],k,X.slice()];}\n"]],[101,102,["  const L=d.length,jj=new Float64Array(7*L),ld=build?new Float64Array(L*L):null;\n"]],[106,107,["   const penalty=(opt.support??0)*Math.min(0,dot(X,n)-(opt.smin??.29));const ev=(er+gr)/2,asym=(er-gr)/2,dis=Math.hypot(asym,fr),useEV=opt.spectral??false;\n","   const res=[useEV?ev+dis:er,useEV?ev-dis:2*fr,useEV?0:gr,k1,k2,cv,penalty],w=rs*wq(k),power=opt.power??2,unit=opt.unit??.07;const multi=res.map(v=>(1+(v/unit)**2)**((power-2)/2));cost+=w*res.reduce((a,v)=>a+2*unit**2/power*((1+(v/unit)**2)**(power/2)-1),0);\n"]],[115,116,["    if(useEV){const e0=jj[t],e1=jj[L+t]/2,e2=jj[2*L+t],mid=(e0+e2)/2,del=dis>1e-16?(asym*(e0-e2)/2+fr*e1)/dis:0;jj[t]=mid+del;jj[L+t]=mid-del;jj[2*L+t]=0;}\n","    jj[3*L+t]=k1?cg*dk(kp):0;jj[4*L+t]=k2?cg*dk(km):0;jj[5*L+t]=cv?dg*X[axis]*z[0]*a[0]/len:0;jj[6*L+t]=penalty?(opt.support??0)*n[axis]*(z[0]*a[0]-dot(X,V)*nv-dot(X,U)*nu):0;\n"]],[117,119,["   for(let a=0;a<7;a++){if(!res[a]&&a>=3)continue;const off=a*L;\n","    for(let t=0;t<L;t++){const v=jj[off+t]*w*multi[a];rhs[d[t].id]-=v*res[a];for(let j=0;j<=t;j++)ld[t*L+j]+=v*jj[off+j];}}\n"]],[122,123,[" return {cost,Gmax,Cmax,D,minSupport,CD:Cmax*D,ratio:(opt.mark??(A-B))/D,GRMS:Math.sqrt(sum/weight),minAreaRatio:ming,where,target:tar,H,rhs};\n"]],[146,147,["if(typeof module!=='undefined')module.exports={plan,audit,run,verify,baseData,ellipse,clean,step,splineBr};\n"]]]]);
  if (require.main === module && process.argv.slice(2).join('\0') === '--restore-original-source') {
    process.stdout.write(source);
  } else {
    module._compile(source, __filename);
  }
}
