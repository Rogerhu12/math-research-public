"use strict";
// Native R407 metric and Gaussian curvature from all 48 position jets. The
// amplitude interpolation and Gauss quadrature in this diagnostic are numerical.
// Full matrix comparisons use the material coordinates of those same positions.
const fs=require("fs"),path=require("path"),crypto=require("crypto");
function checked(name,sha){
 const p=path.join(__dirname,name),bytes=fs.readFileSync(p);
 if(crypto.createHash("sha256").update(bytes).digest("hex")!==sha)throw Error("changed diagnostic input "+name);
 return require(p);
}
const core=checked("3f95_strong_unequal_packet_cooriented_first_moment.cjs","4973f98798a7c269d8697cd0e30d32a3aa7915dfbf43205a737113eb65fcd2c2");
const base=checked("3f95_strong_unequal_packet_cooriented_polynomial.cjs","1483a7b2c312b24854e846fbcf36cbf5b2d9f8644370487901ae381a0ed9f0ff");
const thicker=checked("3f95_strong_unequal_packet_cooriented_curvature_margin.cjs","5d3c696247ed78ed0383ff218e519a93a953ea78a9b4a6cb86cde927c95a6edc");
const ajet4=base.ajet4;
function nativePhase(S,t,ys,N=4,order=5){
 const w=.0097,T=.0406,theta=T*T,c=Math.cos(t),d=N+1,jmin=-4*w,jmax=4*w;
 const bnodes=Array.from({length:d},(_,i)=>(1-Math.cos(i*Math.PI/N))/2);
 function inverse(nodes){
 const aa=nodes.map((v,i)=>[...nodes.map((q,j)=>v**j),...nodes.map((q,j)=>+(j===i))]);for(let k=0;k<d;k++){let ix=k;for(let i=k+1;i<d;i++)if(Math.abs(aa[i][k])>Math.abs(aa[ix][k]))ix=i;[aa[k],aa[ix]]=[aa[ix],aa[k]];let v=aa[k][k];aa[k]=aa[k].map(u=>u/v);for(let i=0;i<d;i++)if(i!==k){let p=aa[i][k];for(let j=0;j<2*d;j++)aa[i][j]-=p*aa[k][j];}}return aa.map(row=>row.slice(d));}
 const mat=inverse(bnodes),pulses=[0,.00714,.46886,.476,.524,.53114,.99286,1],ph=[c,Math.sin(t),-.673*Math.sin(t),-.673*c];
 const sw=x=>Math.abs(x)<1e-6?1-x*x/6:Math.sin(x)/x,ga=S.P.gauss(12),tn=[];
 for(let j=0;j<pulses.length-1;j++){const h=pulses[j+1]-pulses[j];for(let n=0;n<ga[0].length;n++){const p=S.P.packet(pulses[j]+h*(1+ga[0][n])/2,.048,.015)[0];tn.push([p,4*p*(1-p),h*ga[1][n]/2]);}}
 const baseB=bnodes.map(b=>{let n=0,d=0;for(const [p,q,wt] of tn)for(const ci of ph){const v=T*p*ci,k=Math.sqrt(b)*v;n+=wt*.5*v*v*sw(k/2)**2;d+=wt*q*Math.cos(k);}return n/d;});
 const key=y=>Math.round(y*1e14),cuts=[...new Set([...ys,jmin,jmax,3.55*w,...Array.from({length:8},(_,j)=>pulses.map(u=>(j-4+u)*w)).flat()].map(key))].sort((a,b)=>a-b).map(v=>v/1e14);
 if(cuts[0]<jmin-1e-12||cuts.at(-1)>jmax+1e-12)throw Error("latitude beyond the material patch");
 const [n,weight]=S.P.gauss(order),node=n.map(v=>(v+1)/2),weights=weight.map(v=>v/2),pMul=(a,b)=>{const r=Array(a.length+b.length-1).fill(0);a.forEach((v,i)=>b.forEach((u,j)=>r[i+j]+=u*v));return r;};
 const IW=node.map(v=>node.map((u,i)=>{let a=[1];node.forEach((b,j)=>{if(i!==j)a=pMul(a,[-b/(u-b),1/(u-b)]);});return a.reduce((r,b,j)=>r+b*v**(j+1)/(j+1),0);}));
 function raw(y){
 const z=Math.min(3.999999999999999,Math.abs(y/w)),j=Math.floor(z),u=z-j,[p,dp]=S.P.packet(u,.048,.015),q=4*p*(1-p),dpy=dp*Math.sign(y)/w,dqy=4*(1-2*p)*dpy,chi=Math.sign(y)*p*T*ph[j],chiy=T*ph[j]*dp/w,cols=[];
 for(let i=0;i<d;i++){const b=bnodes[i],bh=baseB[i],la=1+b*bh*q,v=Math.sqrt(b)*chi,co=Math.cos(v),sd=sw(v);
 cols.push([bh*q*co-.5*chi*chi*sw(v/2)**2,la*chi*sd,bh*dqy*co-la*chi*chiy*sd,b*bh*dqy*chi*sd+la*chiy*co]);}
 return Array.from({length:4},(_,q)=>mat.map(rr=>rr.reduce((a,b,i)=>a+b*cols[i][q],0)));}
 const zero=()=>Array(d).fill(0),zz=()=>[zero(),zero()],up=(z,h,rows,wt)=>z.map((v,j)=>v.map((u,k)=>u+h*rows.reduce((s,row,i)=>s+wt[i]*row[j][k],0)));
 const E=[zz()],cells=cuts.slice(0,-1).map((v,i)=>{let h=cuts[i+1]-v;const rows=node.map(u=>raw(v+h*u));E.push(up(E[i],h,rows,weights));return rows;});
 function smooth(y,a,b){const h=b-a,u=(y-a)/h;if(u<=0)return [0,0,0];if(u>=1)return [1,0,0];return [u**3*(10+u*(-15+6*u)),30*u*u*(1-u)**2/h,60*u*(1-u)*(1-2*u)/h**2];}
 const rim=E.at(-1);
 function repair(y,p,m){const s=smooth(y,3.55*w,jmax);const sub=(z,r,c)=>z.map((v,i)=>v-c*rim[r][i]);return [p.map((v,j)=>sub(v,j,s[0])),m.map((v,j)=>sub(v,j%2,s[j<2?1:2]))];}
 function du(p,m,which=0){const u=Array(2*d+1).fill(0);for(let i=0;i<d;i++){const c0=(2*i+2)*(which?m[0][i]:p[0][i]),c1=(2*i+1)*(which?m[1][i]:p[1][i]);u[i]+=c0;
 for(let j=0;j<d;j++){u[i+j+1]+=c0*m[0][j];u[i+j]+=c1*m[1][j];if(which){u[i+j+1]+=(2*i+2)*p[0][i]*m[2][j];u[i+j]+=(2*i+1)*p[1][i]*m[3][j];}}}return u;}
 let Uint=Array(2*d+1).fill(0);const keep=new Set(ys.map(key)),out=new Map();
 for(let i=0;i<cuts.length;i++){const a=cuts[i];if(keep.has(key(a))){const [p,m]=repair(a,E[i],raw(a));out.set(key(a),{y:a,p,m,U:Uint.slice(),Uy:du(p,m),Uyy:du(p,m,1)});}
 if(i>=cells.length)break;const h=cuts[i+1]-a,rows=cells[i];for(let q=0;q<node.length;q++){const [p,m]=repair(a+h*node[q],up(E[i],h,rows,IW[q]),rows[q]),b=du(p,m);for(let j=0;j<Uint.length;j++)Uint[j]+=h*weights[q]*b[j];}}
 for(const r of out.values()){const s=smooth(r.y,jmin,jmax);[r.U,r.Uy,r.Uyy].forEach((p,i)=>p.forEach((v,j)=>p[j]-=s[i]*Uint[j]));}
 function ev(c,a,degree){let v=0,d1=0,d2=0;for(let i=0;i<c.length;i++){const k=degree+2*i;v+=c[i]*a**k;if(k>0)d1+=c[i]*k*a**(k-1);if(k>1)d2+=c[i]*k*(k-1)*a**(k-2);}return [v,d1,d2];}
 function sample(x){const [a,p,d,d3]=ajet4(x);return ys.map(y=>{const r=out.get(key(y)),u=ev(r.U,a,1),v=ev(r.Uy,a,1),vv=ev(r.Uyy,a,1),A=ev(r.p[0],a,2),B=ev(r.p[1],a,1),C=ev(r.m[0],a,2),D=ev(r.m[1],a,1),E=ev(r.m[2],a,2),F=ev(r.m[3],a,1);
 return [[x-p*u[0],y+A[0],B[0]],[1-d*u[0]-p*p*u[1],p*A[1],p*B[1]],[-p*v[0],1+C[0],D[0]],
 [-d3*u[0]-3*p*d*u[1]-p**3*u[2],d*A[1]+p*p*A[2],d*B[1]+p*p*B[2]],[-d*v[0]-p*p*v[1],p*C[1],p*D[1]],[-p*vv[0],E[0],F[0]]];});}
 return {sample,t,rawRim:rim,rawLongitudinal:Uint};}
function intrinsic(S,native,x,y,degree=4,order=5){
 let R=new Float64Array(11*x.length*y.length),pk=Array(3).fill(0);
 const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2];
 for(let i=0;i<48;i++){let p=native(S,i*Math.PI/48,y,degree,order);for(let j=0;j<x.length;j++){let a=p.sample(x[j]);for(let k=0;k<y.length;k++){const [,v,w,h,b,c]=a[k],off=(j*y.length+k)*11;
 const z=[dot(v,v),dot(v,w),dot(w,w),dot(h,c),dot(b,b),dot(h,v),dot(h,w),dot(b,v),dot(b,w),dot(c,v),dot(c,w)];for(let l=0;l<11;l++)R[off+l]+=z[l]/48;}}}
 const v=new Float64Array(4*x.length*y.length);
 for(let j=0;j<x.length*y.length;j++){const k=j*11,e=R[k],f=R[k+1],g=R[k+2],det=e*g-f*f,d=(a,b,c,h)=>(g*a*c-f*(a*h+b*c)+e*b*h)/det,K=(R[k+3]-R[k+4]-d(R[k+5],R[k+6],R[k+9],R[k+10])+d(R[k+7],R[k+8],R[k+7],R[k+8]))/det;
 v.set([e,f,g,K],4*j);}
 return v;
}
function highGrid(g,xN,yN){const w=.0097,cut=[0,.04,.46,.54,.96,1,...Array.from({length:9},(_,i)=>i/8)],x=Array.from({length:xN},(_,i)=>.111+.309*((i+.37)/xN)).concat(cut.map(u=>.111+.309*u),[.252,.111000001,.419999999]).sort((a,b)=>a-b);
 const yy=Array.from({length:8},(_,j)=>Array.from(new Set([0,.00714,.46886,.476,.493,.5,.524,.53114,.99286,1,...Array.from({length:yN},(_,i)=>(i+.413)/yN)])).map(v=>(j-4+v)*w)).flat().concat([.009594,.0096,.00465,.00505]);
 return [Array.from(new Set(x)),Array.from(new Set(yy)).sort((a,b)=>a-b)];}
function branchPrice(S,F,phase,xg,ys,table,nt=17){
 const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2],cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];
 let posMax=null,reqMax=null,mismatch=null,data={},bands={},bad=0,pos=0,flat0=[];
 for(let it=0;it<nt;it++){const t=Math.PI*it/(nt-1),pp=phase(S,F,t,ys,4,5);for(let i=0;i<xg.length;i++){const s=xg[i],rr=pp.sample(s);rr.forEach(([,v,w,A,B,C],j)=>{const N=cross(v,w),q=Math.hypot(...N),e=dot(v,v),f=dot(v,w),g=dot(w,w),l0=dot(A,N)/q,m=dot(B,N)/q,n=dot(C,N)/q,kg=table[(i*ys.length+j)*4+3],h=e-f*f/g,ell=(l0-2*f*m/g+f*f*n/(g*g))/h,b=(m-f*n/g)/Math.sqrt(g*h),r=n/g,K=ell*r-b*b;
 if(s===.252&&Math.abs(ys[j]-.00485)<1e-10&&[0,nt-1,(nt-1)/2].includes(it))flat0.push({s,y:ys[j],t,kg,K,ell,b,r});
 if(kg<=1e-9)return;pos++;const E=(kg+b*b)/r,H=.5*(E+r),span=Math.hypot((E-r)/2,b),vmax=Math.abs(H)+span,site=[s,ys[j],t,kg,r,b,ell,E,vmax];if(!posMax||Math.abs(kg-K)>posMax[0])posMax=[Math.abs(kg-K),site];if(!reqMax||vmax>reqMax[0])reqMax=[vmax,site];if(vmax>1/.1107)bad++;if(!mismatch||Math.abs(ell-E)>mismatch[0])mismatch=[Math.abs(ell-E),site];
 const sd=ys[j]>.00485?1:0,z=F.XX[sd],ix=z.at(Math.abs(ys[j]/.0097-.5)).i,key=sd+"/"+F.mask.ids[sd][ix];if(!bands[key]||Math.abs(E)>bands[key][0])bands[key]=[Math.abs(E),...site.slice(0,3)];});}}
 return {pos,bad,posMax,reqMax,mismatch,bands,flat0};}
function sweptStats(ss,F,phase,ref,atlas,nt=13,opt={}){
 const norm=(x)=>Math.hypot(...x),dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 const top=[0,0,0,0],w=.0097,gmin=[1,1,1],geoMax=[0,0,0,0,0],aMin={},aMax={},sites={},H=[],vol=[],count={};let wrong=0,good=0,unprotected=0;
 const ys=ref.edges,yyh=[w/2,.005];let allY=[...new Set([...ys,...yyh])],xx=ref.xg;
 const d=opt.degree??4,ord=opt.order??5;
 for(let it=0;it<nt;it++){const t=it*Math.PI/(nt-1),f=phase(ss,F,t,allY,d,ord),fi=f.sample(0);
 H.push([t,...yyh.map(y=>fi[allY.indexOf(y)].slice(0,3))]);for(let j=0;j<xx.length;j++){const x=xx[j],rr=f.sample(x),g=ref.xyz[x];
 for(let i=0;i<ys.length;i++){const y=ys[i],[p,v,u,A,B,C]=rr[i],N=cross(v,u),den=norm(N),E=dot(v,v),Z=dot(v,u),G=dot(u,u),e=dot(N,A)/den,z=dot(N,B)/den,h=dot(N,C)/den,det=E*G-Z*Z;
 const hu=(e*G-2*z*Z+h*E)/(2*det),kk=hu*hu-(e*h-z*z)/det,K=Math.abs(hu)+Math.sqrt(Math.max(0,kk)),support=(p[0]*N[0]+p[1]*N[1]+(p[2]+.11394034610710)*N[2])/den;
 for(const [n,q] of [K,Math.abs(N[0]/N[2]),Math.abs(N[1]/N[2]),Math.abs(p[2]),Math.abs(p[0]-x)].entries())if(q>geoMax[n]){geoMax[n]=q;sites["geo"+n]=[x,y,t];}
 for(const [n,q] of [support,N[2],den].entries())if(q<gmin[n]){gmin[n]=q;sites["mingeo"+n]=[x,y,t];}
 const e0=g[i][0],f0=g[i][1],g0=g[i][2],r=f0/e0,S=g0-f0*r,ee=(E-e0)/e0,ff=(Z-f0-r*(E-e0))/Math.sqrt(e0*S),gg=(G-g0-2*r*(Z-f0)+r*r*(E-e0))/S,pk=(Math.abs(ee+gg)+Math.hypot(ee-gg,2*ff))/2;
 for(const [n,q] of [pk,Math.abs(ee),Math.abs(ff),Math.abs(gg)].entries())if(q>top[n]){top[n]=q;sites["gram"+n]=[x,y,t];}
 const kg=atlas[j*ys.length+i][2];if(kg<=1e-9)continue;const side=y>w/2?1:0,zz=F.XX[side],ix=zz.at(Math.abs(y/w-.5)).i,zone=F.mask.ids[side][ix],sg=(((F.mask.masks[side]>>zone)&1)?1:-1)*zz.dir;if(zone<0){unprotected++;continue;}
 const key=side+"/"+zone,hg=h/G*sg;count[key]=(count[key]||0)+1;
 aMin[key]=Math.min(aMin[key]??100,hg);aMax[key]=Math.max(aMax[key]??-100,hg);if(hg>0)good++;else wrong++;
 }}}
 return {nt,xy:[xx.length,ys.length],top,geoMax,gmin,sites,aMin,aMax,count,good,wrong,unprotected,Hends:[H[0],H.at(-1)]};}
function run(nx=79,ny=96,nt=17,high=true,nd=4,nq=5){
 if(!(nx>0&&ny>0&&nt>=3&&nd>=2&&nq>=3))throw Error("grid dimension");
 const S=core.source(),mask=core.materialGrid(),F=core.smoothWingFactory(S.P,mask,core.angularWing,{order:5,floor:high?.008:.0025});F.mask=mask;
 const [x,y]=highGrid(mask,nx,ny),a=intrinsic(S,nativePhase,x,y,nd,nq),xyz={},atlas=[];
 x.forEach((xx,i)=>{xyz[xx]=y.map((_,j)=>{const k=(i*y.length+j)*4;atlas.push([xx,y[j],a[k+3]]);return [a[k],a[k+1],a[k+2]];});});
 const make=(high?thicker:base).create(5),p=(_s,_f,t,ys,d,q)=>make(t,ys,d,q);
 const shape=sweptStats(S,F,p,{edges:y,xg:x,xyz},atlas,nt),gauss=branchPrice(S,F,p,x,y,a,nt);
 return {scope:"finite point evaluations on the full taper and all packet latitudes",initial_target:"original 48 material phases of 69d46e4e",slope_floor:high?.008:.0025,actual_degree:4,actual_gauss:5,native_degree:nd,native_gauss:nq,shape,gauss};}
if(require.main===module){const [nx,ny,nt,mode,nd,nq]=process.argv.slice(2);console.log(JSON.stringify(run(+(nx||79),+(ny||96),+(nt||17),mode!=="base",+(nd||4),+(nq||5))));}
module.exports={run,nativePhase,intrinsic,highGrid};
