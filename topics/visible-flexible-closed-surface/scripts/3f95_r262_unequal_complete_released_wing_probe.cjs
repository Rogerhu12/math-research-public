"use strict";
// Numerical continuation of the chord-released, three sign-preserving packet schedule across the full taper.
function released(base,t) {
  const R=.673,c=Math.cos(t),m=base.force(0)[2],k=.5-3/(194*m),mean=-k*c/3;
  const level=Math.sqrt((R*R+Math.sin(t)**2-3*mean*mean)/6);
  const angle=Math.sin(t)**2/4+(1-c)/100,ca=Math.cos(angle),sn=Math.sqrt(3)*Math.sin(angle);
  const w=[level*(ca+sn),level*(ca-sn),-2*level*ca];
  const z=base.k*c,sinc=Math.abs(z)<.002?1-z*z/6+z**4/120:Math.sin(z)/z;
  const first=base.force(c),wanted=first[0]/2-3*c*sinc/194;
  let sigma=1,xi=0,det=0,rv=0,rh=0;
  for(let n=0;n<9;n++){
    const coeff=[c,...w.map(v=>mean+sigma*v+xi)],jets=coeff.slice(1).map(v=>base.force(v));
    rv=wanted+jets.reduce((a,b)=>a+b[0],0);rh=first[1]+jets.reduce((a,b)=>a+b[1],0);
    const vx=jets.reduce((a,b)=>a+b[2],0),vs=jets.reduce((a,b,j)=>a+b[2]*w[j],0);
    const hx=jets.reduce((a,b)=>a+b[3],0),hs=jets.reduce((a,b,j)=>a+b[3]*w[j],0);
    det=vx*hs-vs*hx;
    if(Math.max(Math.abs(rv),Math.abs(rh))<1e-14)return coeff;
    if(Math.abs(det)<.04)throw Error("transverse root singular");
    xi+=(-hs*rv+vs*rh)/det;sigma+=(hx*rv-vx*rh)/det;
  }
  throw Error("uncleared normalized moments "+JSON.stringify([rv,rh,det]));
}
function adapted(src){
  function rep(old,next){if(src.split(old).length!==2)throw Error("source hook "+old);src=src.replace(old,next);}
  rep("const result=old?null:matched(b,c); const pos=old?null:[c,...result.r.cf],neg=old?null:result.l.cf,k=th*a;",
      "const pos=old?null:released(b,t),neg=old?null:pos.map(v=>-v),k=th*a;");
  rep("const origin=[...(old?E[0]:E[ic])];","const origin=[...E[0]];");
  rep("if(!old){const end=edges.length-1,p=(edges[j]-edges[0])/width,q=smooth(p);u-=q*U[end];d-=q*Ua[end];uy-=dsm(p)/width*U[end];}",
      "if(!old&&Math.abs(U.at(-1))>2e-10)throw Error('signed total primitive should vanish');");
  return src;
}
function start(nx,nt,ng){
  const fs=require("fs"),path=require("path"),crypto=require("crypto");
  const parent=fs.readFileSync(path.join(__dirname,"3f95_strong_unequal_packet_split_moment.cjs"),"utf8");
  if(crypto.createHash("sha256").update(parent).digest("hex")!=="99547a8f30b823af061e833d9841346516bc559fbb8c60bcac23fc2edeb0a42e")throw Error("source identity");
  const go=Function("module","require","__dirname","released",adapted(parent)+"\nreturn start;")({},require,__dirname,released);
  return go(nx,nt,ng);
}
if(typeof module!=="undefined")module.exports={released,adapted,start};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(start(...process.argv.slice(2).map(Number))));
