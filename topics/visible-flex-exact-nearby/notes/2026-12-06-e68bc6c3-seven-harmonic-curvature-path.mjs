/* R449. Whole seven-harmonic boundary path and same-cell boundary trace comparison.
   The half-amplitude residual is computed at 7936 leaves. */
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
const dir="./2026-12-06-e68bc6c3-";
function pin(name,hash){
 const buf=readFileSync(new URL(dir+name,import.meta.url)),h=hash.length===64?createHash("sha256"):createHash("sha1").update("blob "+buf.length+"\0");
 if(h.update(buf).digest("hex")!==hash)throw Error(name);
 return buf.toString("utf8");
}
const old=pin("positive-dirichlet-rim-certificate.mjs","8065e1205767aa17b8082305be74bfe9fb474b47bfbc3ba8ea291dfea750e02e");
const base=pin("amplitude-exact-annulus.mjs","632ac4030ed6600fdee62ded283645cfce44d82d"),polar=pin("amplitude-fourmode-polar.mjs","c2aba72637e2c165b1cc67b115645439464cf628");
const endpoint=JSON.parse(pin("seven-harmonic-positive-rim-receipt.json","6ee8349d41da13003d52031f48ae125e3de5d8053f1d153cb14f0e677e09f35a"));
const nums=[0,-86230918345,0,1955863717,-9100418932,-3683991708,-805238726,-52984050,...Array(8).fill(0)];
function trial(name,hash,scale){
 const {N,start,m,c0,data}=JSON.parse(pin(name,hash)),buf=Buffer.from(data,"base64");let at=0;
 if(N!==128||start!==4||m!==16||buf.length!==125*16*3*8)throw Error("layout");
 const vals=Array.from({length:125},()=>Array.from({length:m},()=>Array.from({length:3},()=>{let v=buf.readDoubleLE(at);at+=8;if(!Number.isFinite(v))throw Error("dyadic jet");return v})));
 for(let j=0;j<m;j++)if(vals[0][j][0]!== (j?0:c0)||vals[0][j][1]!==0||vals[0][j][2]!==0||vals[124][j][0]!==scale*nums[j]/1e15)throw Error("boundary jets");
 return {N,start,m,c0,vals};
}
const full=trial("seven-harmonic-positive-rim-nodes.json","c75df7badf2de489d99c29c6cea58a5e6e9fb2cb8bed7ef08c1ed77d172ad6fe",1),half=trial("seven-harmonic-half-positive-rim-nodes.json","0979fda34d6e61eebefe321b340e943157463b3a1ea8c5fd282e53293e7a375c",.5);
const launch=old.slice(old.indexOf("const arithmetic="),old.indexOf("const eps=")).replace("i>256","i>32");
const [field,ms]=new Function("base","polar",launch+"return [polarField,polarModels()];")(base,polar);
let core=old.slice(old.indexOf("const eps="),old.indexOf("const nodes=readTrial();")).replace(
 "if(i===vals.length-2&&j===5)v=d(pt(-1),pt(100000));","if(i===vals.length-2)v=d(pt(nums[j]),pt(1e15));");
const halfRes=new Function("nums",core+"return rowsOn;")(nums.map(v=>v/2))(ms,half,field,8);
const math=core.slice(0,core.indexOf("function kern("));
let budget=core.slice(0,core.indexOf("    const row=Array.from"))+
 "const cmin=down(down(z.c0[0]-mag(z.c1))-dn);return {cmin,hess,grad,z};}\n";
budget=budget.replace(".map(pt),[v,dv,v2]=vals[i+1][j].map(pt)",".map(x=>Array.isArray(x)?x:pt(x)),[v,dv,v2]=vals[i+1][j].map(x=>Array.isArray(x)?x:pt(x))");
const path=String.raw`function obs(ms,full,half,f){
 const ps=bern(full),wNodes={...full,vals:full.vals.map((row,i)=>row.map((v,j)=>v.map((x,k)=>sub(c(pt(x),2),c(pt(half.vals[i][j][k]),4)))))},nums0=nums.slice(); nums.fill(0);const ws=bern(wNodes);for(let j=0;j<nums.length;j++)nums[j]=nums0[j];
 const out=ps.map(()=>({h:0,g:0,cross:0,qq:0,kv:0})),N=full.N,count=full.m;
 for(let j=0;j<ms.length;j++){ const top=1-j/1024,idx=Math.floor((1023-j)/(1024/N))-full.start,r0=(idx+full.start)/N;
  for(let k=0;k<4;k++){const hi=top-k/4096,lo=hi-1/4096,width=hi-lo,rr=[lo,hi],dx=[lo-top,hi-top],mid=(.5*(hi+lo)-r0)*N;
   const y=ms[j].map(z=>a(z[0],m(dx,a(z[1],m(dx,a(z[2],m(dx,z[3])))))));
   const v=residualCell(rr,y,f,ps[idx],mid,width,count),w=residualCell(rr,y,f,ws[idx],mid,width,count);
   const K=v.z.K[1],o=out[idx];o.h=Math.max(o.h,w.hess);o.g=Math.max(o.g,w.grad);
   o.cross=Math.max(o.cross,up(up(2*w.hess*v.hess)+up(2*K*up(w.grad*v.grad))));
   o.qq=Math.max(o.qq,up(up(w.hess*w.hess)+up(K*up(w.grad*w.grad))));
  }
 }return out;
}
return obs;`;
const estimates=new Function("nums",budget+path)(nums.slice())(ms,full,half,field);
const get=new Function("v","h","nw",math+`let B=0,maxBeta=0,minC=1,maxH=0,maxG=0;
 for(let j=0;j<v.groups.length;j++){const q=v.groups[j],r=h.groups[j],w=nw[j],
 c=down(q.minc-up(.25*w.h)),e=up(up(q.max+r.max)+up(.049*up(w.cross+up(.5*w.qq)))),beta=up(e/c);
 B=up(B+up(q.amount*beta));maxBeta=Math.max(maxBeta,beta);minC=Math.min(minC,c);maxH=Math.max(maxH,w.h);maxG=Math.max(maxG,w.g);}
 return {B,maxBeta,minC,maxH,maxG};`);
const uniform=get(endpoint,halfRes,estimates);
const angles=String.raw`function gradAngle(nums,v,half){
 const E=d(pt(17),pt(5)),uu=d(one,rt(E)),aa=[1.57351792812273,1.57351792812274],B=d(pt(121),pt(1000)),F=d(pt(22),pt(1000)),K=[.48848,.48850];
 const clip=x=>[Math.max(x[0],-1),Math.min(x[1],1)];
 let upper=0,minC=10,largest=0,locus,curv=0;
 for(let k=0;k<512;k++){let x=[-1+k/256,-1+(k+1)/256];
  const x2=m(x,x),sin2=sub(one,x2),sqlo=Math.max(0,sin2[0]),sqhi=Math.min(1,sin2[1]);
  const low=sqlo===0?0:rt(pt(sqlo))[0],hi=sqhi===1?1:rt(pt(sqhi))[1],sn=[low,hi];
  const co=[one,x],si=[zero,sn];for(let j=2;j<16;j++){co.push(clip(sub(c(m(x,co[j-1]),2),co[j-2])));si.push(clip(sub(c(m(x,si[j-1]),2),si[j-2])))}
  for(let i=0;i<16;i++){let lm=[i/16,(i+1)/16],quad=m(lm,sub(lm,one)),q=c(m(F,si[1]),-4),qp=c(m(F,co[1]),-16),U=a(aa,m(B,co[1])),Ut=c(m(B,si[1]),-4),Utt=c(m(B,co[1]),-16);
   for(let j=0;j<16;j++){const a0=m(lm,d(pt(nums[j]),pt(1e15))),m0=4*j,d0=a(m(lm,pt(v[j])),m(quad,sub(c(pt(v[j]),2),c(pt(half[j]),4))));
    q=sub(q,c(m(a0,si[j]),m0));qp=sub(qp,c(m(a0,co[j]),m0*m0));U=a(U,m(d0,co[j]));Ut=sub(Ut,c(m(d0,si[j]),m0));Utt=sub(Utt,c(m(d0,co[j]),m0*m0));
   }
   curv=Math.max(curv,mag(m(uu,Utt)));U=widen(m(uu,U),.0000007335);Ut=widen(m(uu,Ut),.121);
   const n=rt(sub(sub(one,m(q,q)),m(U,U))),C=d(a(qp,m(uu,U)),n),M=d(sub(Ut,m(uu,q)),n);
   const sum=a(C,d(a(K,m(M,M)),C));if(sum[1]>upper){upper=sum[1];locus=[k,i]}minC=Math.min(minC,C[0]);largest=Math.max(largest,mag(M));
  }
 }
 return {upper,minC,largest,locus,trialSecondAngle:curv};
}`;
const boundary=new Function(math+angles+"return gradAngle;")()(nums,full.vals.at(-1).map(z=>z[1]),half.vals.at(-1).map(z=>z[1]));
if(!(halfRes.mesh[0]===992&&halfRes.mesh[1]===8&&halfRes.integratedResidualOverC<1.999e-7&&uniform.B<7.191e-7&&uniform.minC>.14039&&uniform.maxBeta<2.222e-5&&
 uniform.maxH<.000418&&uniform.maxG<.00000625&&boundary.upper<2.216&&boundary.trialSecondAngle<1.07))throw Error("whole path criterion");
console.log(JSON.stringify({verified:true,halfMesh:halfRes.mesh,halfB:halfRes.integratedResidualOverC,uniform,boundary}));
