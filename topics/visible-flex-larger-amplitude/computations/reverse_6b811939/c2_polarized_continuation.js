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
  const source = restore(__filename, ...["computations/reverse_6b811939/c2_polarized_cubic_fit.js","ae483ea1480a207776f7e16bb3200ff61182e0ae2dc305902c51968bd14d3457","2032bddee17bd19720c4e359eca8d1ac63306846225f3b70a5211bf8600e45d7",[[4,5,["const memo=new Map();\n","function frozen(w,b,nr) {\n"," const count=w.freezeN||240;if(count%nr)throw Error('grid must divide frozen radial grid');const key=JSON.stringify([w.P,w.br,b,count]);if(!memo.has(key))memo.set(key,M.mesh(w.P,w.br,count,b));const z=memo.get(key),step=count/nr;return {...z,s:z.s.filter((_,i)=>i%step===0)};\n","}\n"]],[6,8,["  const src=M.basis(n,j).filter(z=>!even||(z.k?z.m:z.m-1)%4===0),N=src.length,mesh=frozen(w,b,nr),rows=mesh.s,sMark=rows[nr+nr/2],at=M.harmonic(n,pi*sMark.s/mesh.L),vdir=[-4*b*sMark.B,sMark.dir*2*b*sMark.f],amp=Math.hypot(...vdir),axis=src.map(z=>at.Y[Math.abs(z.m)][z.l]*(1-Math.cos((z.k?z.m:z.m-1)*pi/2))*(z.k?vdir[1]:vdir[0])/amp);\n"]],[9,10,["  for(let h=1;h<rows.length-1;h++){const z=rows[h],{p,r,w:v,K,dir}=z,theta=rate*z.s,ds=(rows[h+1].s-rows[h-1].s)/2,has=M.harmonic(n,theta),\n","    Y=src.map(z=>has.Y[Math.abs(z.m)][z.l]),Yp=src.map(z=>has.Yp[Math.abs(z.m)][z.l]*rate),\n","    Ypp=src.map((z,i)=>-rate*Math.cos(theta)/Math.sin(theta)*Yp[i]-(z.l*(z.l+1)-z.m*z.m/Math.sin(theta)**2)*rate*rate*Y[i]);\n"]],[14,15,["      const ex=uu.map(x=>ie*x),ey=vv.map((x,i)=>id*(x-F/E*uu[i])),dx=Array.from({length:6},()=>new Float64Array(N));\n"]],[17,18,["      for(let i=0;i<N;i++){const z=src[i],m=z.m,k=z.k,phi=(k?m:m-1)*q,co=Math.cos(phi),sn=Math.sin(phi),y=Y[i],yp=Yp[i],ypp=Ypp[i],\n"]],[22,23,["      const sample={ex,ey,dx,wt:r*Math.sqrt(D)*ds/nq,s:z.s,q};\n"]],[31,33,[" for(let {ex,ey,dx,wt} of samples){\n","  const X=ex.map((v,i)=>v+dot(dx[i],x)),Y=ey.map((v,i)=>v+dot(dx[i+3],x)),rs=[dot(X,X)-1,dot(X,Y),dot(Y,Y)-1];\n"]],[34,36,["  if(der){const [A,B,C]=dr;for(let i=0;i<n;i++){let ax=0,bb=0,cc=0;for(let z=0;z<3;z++){ax+=2*X[z]*dx[z][i];bb+=X[z]*dx[z+3][i]+Y[z]*dx[z][i];cc+=2*Y[z]*dx[z+3][i];}A[i]=ax;B[i]=bb;C[i]=cc;g[i]+=wt*(a*ax+2*c*bb+b*cc);}\n","   for(let i=0;i<n;i++){let a=wt*A[i],b=2*wt*B[i],c=wt*C[i],hi=H[i];for(let j=0;j<=i;j++)hi[j]+=a*A[j]+b*B[j]+c*C[j];}}\n"]],[55,56,["function audit(w,L,J,nr,nq,u,x,D0,opts={}) {\n"]],[57,60,[" const o=opts.z??1.75,Q=opts.Q||[1.15+.8*u,1.15-.8*u,1],tau=D0/10;\n"," const d=data(w,w.b,L,J,nr,nq,u,u===0,false,({dx,ex,ey,wt,s,q},e)=>{\n","  const tx=ex.map((v,i)=>v+dot(dx[i],x)),ty=ey.map((v,i)=>v+dot(dx[i+3],x)),a=dot(tx,tx)-1,b=dot(tx,ty),c=dot(ty,ty)-1,g=Math.abs((a+c)/2)+Math.hypot((a-c)/2,b);\n"]],[61,62,["  let jets=[e.x,e.U,e.V,e.L,e.T,e.Q];for(let i=0;i<x.length;i++)if(x[i])for(let j=0;j<6;j++)for(let k=0;k<3;k++)jets[j][k]+=x[i]*e.basis[i][j][k];\n"]]]]);
  if (require.main === module && process.argv.slice(2).join('\0') === '--restore-original-source') {
    process.stdout.write(source);
  } else {
    module._compile(source, __filename);
  }
}
