function evaluateDevelopment(r,E,d,terms,axisAnchor,axisY,edge,port,srr,lattice,N){
 const h=2*Math.PI/N,nq=N/4,xx=t=>t.reduce((s,x)=>s+x*x,0),arr=n=>new Float64Array(n);
 const H=edge[0],S=edge[1],gap=port.signed,jo=Array.from({length:N},()=>Array(9).fill(0));
 for(let j=0;j<N;j++){
  let a=h*j,z=0,zth=0,ztt=0,s=0,st=0,s2=0;for(let k=0;k<Math.max(H.length,S.length,gap.length,srr.length);k++){
  const f=2*k,c=Math.cos(f*a),sn=Math.sin(f*a),v=H[k]||0,w=(S[k]||0)+(gap[k]||0);z+=v*c;zth-=f*v*sn;ztt-=f*f*v*c;s+=w*c;st-=f*w*sn;s2+=(srr[k]||0)*c;}
  const tau=zth/r,qt=ztt/r,ed=E*(1-tau*tau)-s*s,L=Math.sqrt(ed);const omegaMinusOne=(s*s+E*tau*tau-(E-1))/(L*(1+L))+s*qt/((1-tau*tau)*L);
  jo[j]=[z,zth,ztt,s,st,s2,tau,L,omegaMinusOne];
 }
 let sum=0,comp=0;for(const q of jo){let y=q[8]-comp,t=sum+y;comp=(t-sum)-y;sum=t;}
 const mean=sum/N,prim=lattice(N).antiderivative(Float64Array.from(jo,q=>q[8]-mean));const F=[],RR=[],eliminatedRR=[],bd={original_row_max:0,second_radial_change:0};
 for(let j=0;j<=nq;j++){
  const [z,zt,ztt,s,st,s2,tau,L]=jo[j],th=j*h,phi=(1+mean)*th+prim[j],e=[Math.cos(phi),Math.sin(phi)],t=[-e[1],e[0]],h0=Math.sqrt(1-tau*tau),D=L*L/E;
  const Yr=e.map((v,k)=>(L*v-s*tau*t[k])/h0),Yt=t.map(v=>r*h0*v),Xr=[...Yr,s],Xt=[...Yt,zt];
  const B=[...Yr.map((v,k)=>-(s*v/E+zt*Yt[k]/(r*r))/D),1];
  const aa=s2-d/E*s,bb=st-zt/r,cc=ztt+r*s/E;
  const Rr=Xr.map((v,k)=>d*v/E+aa*B[k]),Rt=Xt.map((v,k)=>v/r+bb*B[k]),Tt=Xr.map((v,k)=>-r*v/E+cc*B[k]);
  const q=r*d/E;const Aalt=(bb*bb+q*D)/cc;const ferr=aa*cc-bb*bb-q*D;bd.original_row_max=Math.max(bd.original_row_max,Math.abs(ferr));bd.second_radial_change=Math.max(bd.second_radial_change,Math.abs(Aalt-aa));eliminatedRR.push(Xr.map((v,k)=>d*v/E+Aalt*B[k]));F.push([[0,0,z],Xr,Xt,Rr,Rt,Tt]);RR.push(terms(th));
 }
 const X=[axisAnchor,0];F[0][0][0]=X[0];
 for(let j=0;j<nq;j+=2){for(let k=0;k<2;k++){const a=F[j][2][k],b=F[j+1][2][k],c=F[j+2][2][k];F[j+1][0][k]=X[k]+h*(5*a+8*b-c)/12;X[k]+=h*(a+4*b+c)/3;F[j+2][0][k]=X[k];}}
 const max=Array(6).fill(0),where=Array(6).fill(0),parts=Array.from({length:6},()=>[0,0,0]);
 for(let j=0;j<=nq;j++)for(let k=0;k<6;k++){const dq=F[j][k].map((v,l)=>v-RR[j][k][l]),v=Math.sqrt(xx(dq));if(v>max[k]){max[k]=v;where[k]=j*h;}for(let l=0;l<3;l++)parts[k][l]=Math.max(parts[k][l],Math.abs(dq[l]));}
 bd.eliminated_rr_gap=Math.max(...eliminatedRR.map((row,j)=>Math.hypot(...row.map((x,k)=>x-RR[j][3][k]))));return {max,where,components:parts,boundary:bd,turn:mean,quarterAngleError:mean*Math.PI/2+prim[nq],quarterEndX:X[0],quarterEndYminusAxis:X[1]-axisY,range_axisX:axisAnchor,range_axisY:axisY,ref_axisX:RR[0][0][0],ref_axisY:RR[nq][0][1]};
}
function polynomialTrace(terms,r,t){const x=Math.cos(t),y=Math.sin(t),g=Array.from({length:6},()=>[0,0,0]);for(let l=0;l<3;l++)for(const [a,b,c]of terms[l]){let n=a+b,v=c*r**n,left=(a,b)=>a<0||b<0?0:x**a*y**b,base=left(a,b),th=b*left(a+1,b-1)-a*left(a-1,b+1),tt=b*(b-1)*left(a+2,b-2)+a*(a-1)*left(a-2,b+2)-(2*a*b+a+b)*base;
 for(const [j,f] of [base,n*base/r,th,n*(n-1)*base/(r*r),n*th/r,tt].entries())g[j][l]+=v*f;}return g;}
function fourierTrace(q,t){const g=Array.from({length:6},()=>[0,0,0]);for(const z of q){const l=z.axis;for(const [i,f]of z.ks.entries()){const c=Math.cos(f*t),s=Math.sin(f*t),a=l===1?s:c,b=f*(l===1?c:-s);
 const [v,r,rr]=z.data.map(row=>row[i]);for(const [j,h]of [v*a,r*a,v*b,rr*a,r*b,-v*f*f*a].entries())g[j][l]+=h;}}return g;}

function capTerms(scales){
 const path=require.resolve("./keep_extended_taylor_port.cjs"),whole=require("node:fs").readFileSync(path,"utf8"),crypto=require("node:crypto");
 // Appended certificate functions do not enter the original Taylor-map component.
 // Reconstruct and compile only the complete, byte-identified original module.
 const boundary="// Exact Cartesian trace of all three physical jets from the same six polar words.",end=whole.indexOf(boundary);
 const p=end<0?whole:whole.slice(0,end)+'if(typeof module!=="undefined")module.exports={inner};\n';
 if(crypto.createHash("sha256").update(p).digest("hex")!=="a722715e43cefb428a058791a9861d93a58cef76573e0cfb6b721a2723836e48")throw Error("Changed original exact Taylor polynomial");
 const marker="if(proof){const v=delta",start=p.indexOf(marker);if(start<0)throw Error("No exact Taylor map");
 const t=p.slice(0,start)+'if(proof==="terms")return X.map((p,j)=>Array.from(p,([k,c])=>[...two(k),c.num()]).concat(j===2?[[0,0,1.2312483391024878+dz.num()]]:[]));\n '+p.slice(start);
 return new Function("require","module",t+"\nreturn inner;")(require,{})(scales,"terms");
}
function radialData(field,geom,curve){
 const {radial,hex}=require("./raw100_inward_height.cjs"),r=field.radial,nt=field.theta.length,nr=r.length-1,z=field.relative_height,co=geom.coefficients_hex.map(hex),R=hex(curve.R_hex),W=hex(curve.W_hex);
 if(nr%2)throw Error("Simpson radial quadrature needs even radial count");
 function weights(j,d){const st=Math.max(0,Math.min(nr-4,j-2)),u=r.slice(st,st+5),x=r[j];return [st,u.map((a,k)=>{let c=[1];
   for(let m=0;m<5;m++)if(k!==m){const den=a-u[m],next=Array(c.length+1).fill(0);for(let h=0;h<c.length;h++){next[h]+=c[h]*(x-u[m])/den;next[h+1]+=c[h]/den;}c=next;}
   return c[d]*(d===2?2:1);
 })];}
 const atlasAxis=[0,0],second={};for(let j=0;j<=nr;j++){
  const [st,w]=weights(j,1),E=radial(r[j],R,W,co)[0];
  for(let l=0;l<2;l++){const slope=w.reduce((a,v,k)=>a+v*z[(st+k)*nt+l*nt/2],0),d=E-1-slope*slope;atlasAxis[l]+=(j===0||j===nr?1:j%2?4:2)*d/(1+Math.sqrt(1+d));}
  if(j===0||j===nr){const [st,w]=weights(j,2),v=Array.from({length:nt},(_,l)=>w.reduce((a,t,k)=>a+t*z[(st+k)*nt+l],0));
   second[j?"outer":"inner"]=Array.from({length:nt/2},(_,k)=>v.reduce((a,x,l)=>a+x*Math.cos(2*k*l*Math.PI/nt),0)*(k?2:1)/nt);
  }
 }return {axis:atlasAxis.map(x=>x*(r[nr]-r[0])/(3*nr)),second};
}
function calculate(curve,geo,c,nr,nt,fineTheta=4096,options={}){
 const {hex,radial,lattice,solve}=require("./raw100_inward_height.cjs"),{inner}=require("./keep_extended_taylor_port.cjs"),{dirichlet}=require("./keep_positive_cap_dirichlet.cjs"),XYZ=require("./common_cap_cartesian_cauchy.cjs").solve;
 const co=geo.coefficients_hex.map(hex),R=hex(curve.R_hex),W=hex(curve.W_hex),scales=c.polar_delta_hex.map(hex),a=.018,b=.2566,terms=capTerms(scales),A=inner(scales);
 const opts={nodes:1024,modes:224,step:.000035,stop:b,orders:224},ed=options.edgeProvider ? options.edgeProvider(curve,geo,opts) : solve(curve,geo,opts).records.at(-1),faces=[0,1,2].map(axis=>options.cartesianProvider ? options.cartesianProvider(curve,geo,{...opts,axis}) : XYZ(curve,geo,{...opts,axis}).records.at(-1));
 const v=(options.dirichletProvider||dirichlet)(curve,geo,A,ed,{nr,nt,field:true,maxOuter:192}),s=radialData(v.material,geo,curve);delete v.material;
 const ax=polynomialTrace(terms,a,0)[0][0],ay=polynomialTrace(terms,a,Math.PI/2)[0][1],out={};
 for(const [side,r,target,edge,x,y]of [["inner",a,t=>polynomialTrace(terms,a,t),A,ax,ay],["outer",b,t=>fourierTrace(faces,t),[ed.height.slice(0,97),ed.radial.slice(0,97)],ax+b-a+s.axis[0],ay+b-a+s.axis[1]]]){
  const [E,,d]=radial(r,R,W,co);out[side]=evaluateDevelopment(r,E,d,target,x,y,edge,v[side],s.second[side],lattice,fineTheta);
 }
 return {original_residual:v.original_residual,axis_length_extra:s.axis,nr,nt,fineTheta,results:out};
}
if(require.main===module){
 const f=require("node:fs"),path=require("node:path"),cr=require("node:crypto"),sha=p=>cr.createHash("sha256").update(f.readFileSync(p)).digest("hex"),read=p=>JSON.parse(f.readFileSync(p)),[r,g,p,o,n="576",t="512",q="4096"]=process.argv.slice(2),c=read(p),sf=path.resolve(path.dirname(p),c.shared_definition.file);
 if(sha(r)!==c.base_raw||sha(r)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(g)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5"||sha(sf)!==c.shared_definition.sha256)throw Error("Wrong physical inputs");
 const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs"),curve=install(read(r),c,read(sf)),id=cr.createHash("sha256").update(JSON.stringify(canonical(curve))+"\n").digest("hex");
 if(id!==c.complete_cartesian_words_sha256||![288,576,1152].includes(+n)||![256,512].includes(+t)||![2048,4096,8192].includes(+q))throw Error("Unidentified curve or grid");
 const data=calculate(curve,read(g),c,+n,+t,+q);Object.assign(data,{canonical_curve:id,source:sha(__filename),component_source:sha(require.resolve("./common_cap_cartesian_cauchy.cjs")),controls:sha(p)});f.writeFileSync(o,JSON.stringify(data)+"\n");
}
module.exports={evaluateDevelopment,polynomialTrace,fourierTrace,radialData,capTerms,calculate};
