"use strict";
// Numerically integrate the analytically differentiated finite-amplitude position.
// The degree, integrator order and template source identify this new parent.
const F=require("./3f95_strong_unequal_packet_cooriented_first_moment.cjs");
function ajet4(x){
 const ax=Math.abs(x),FL=.111,L=.309;
 if(ax<=FL)return [1,0,0,0];if(ax>=FL+L)return [0,0,0,0];
 const s=(ax-FL)/L,kn=[0,.04,.46,.54,.96,1],A=[[0,0,1875,-31250],[1],[1,0,-937.5,7812.5],[-1],[-1,0,1875,-31250]],J=.23016;
 const integ=(u,k)=>[k,...u.map((v,i)=>v/(i+1))],ev=(p,x)=>p.reduceRight((v,k)=>v*x+k,0);
 let vel=0,pos=0,out;
 for(let j=0;j<5;j++){let a=A[j],v=integ(a,vel),p=integ(v,pos),z=Math.min(s-kn[j],kn[j+1]-kn[j]);vel=ev(v,z);pos=ev(p,z);if(s<=kn[j+1]){out=[1-pos/J,-vel/(J*L),-ev(a,z)/(J*L*L),-ev(a.slice(1).map((u,i)=>u*(i+1)),z)/(J*L**3)];break;}}
 let knots=[...Array(8).fill(0),...Array.from({length:7},(_,j)=>(j+1)/8),...Array(8).fill(1)],cp=[0,0,0,0,.027022,.047825,.118370,.177575,.258455,.157497,.140732,0,0,0,0];
 for(let d=0;d<=3;d++){const k=7-d,i=knots.findIndex(v=>v>s)-1,p=cp.slice(i-k,i+1);for(let r=1;r<=k;r++)for(let j=k;j>=r;j--){const h=i-k+j,b=(s-knots[h])/(knots[h+k+1-r]-knots[h]);p[j]=(1-b)*p[j-1]+b*p[j];}out[d]+=p[k]/L**d;
 cp=cp.slice(1).map((v,j)=>k*(v-cp[j])/(knots[j+k+1]-knots[j+1]));knots=knots.slice(1,-1);}
 if(x<0){out[1]=-out[1];out[3]=-out[3];}return out;
}

function polyPhase(S,F,t,ys,N=4,order=5){
 const w=.0097,T=.0406,theta=T*T,c=Math.cos(t),temp=F.templates(c),d=N+1,jmin=-4*w,jmax=4*w;
 const bnodes=Array.from({length:d},(_,i)=>(1-Math.cos(i*Math.PI/N))/2);
 function inverse(nodes){
 const aa=nodes.map((v,i)=>[...nodes.map((q,j)=>v**j),...nodes.map((q,j)=>+(j===i))]);for(let k=0;k<d;k++){let ix=k;for(let i=k+1;i<d;i++)if(Math.abs(aa[i][k])>Math.abs(aa[ix][k]))ix=i;[aa[k],aa[ix]]=[aa[ix],aa[k]];let v=aa[k][k];aa[k]=aa[k].map(u=>u/v);for(let i=0;i<d;i++)if(i!==k){let p=aa[i][k];for(let j=0;j<2*d;j++)aa[i][j]-=p*aa[k][j];}}return aa.map(row=>row.slice(d));}
 const mat=inverse(bnodes),bas=bnodes.map(b=>S.B.baseline(Math.sqrt(b))),all=bas.map((base,i)=>F.solve(base,Math.sqrt(bnodes[i]),c,temp));
 const mum=bas.map(z=>{const p1=.5,p2=.25,q=.75,a=z.tube(p1),b=z.tube(p2),h1=a[1]*(a[0]+1),h2=b[1]*(b[0]+1)/q;const b2=(h1-h2)/(1-q);return [h1-b2,b2];});
 const key=y=>Math.round(y*1e14),cuts=[...new Set([...ys,jmin,jmax,3.55*w,...F.XX.flatMap(z=>z.force.flat().map(v=>w*(.5+z.dir*v)))].map(key))].sort((a,b)=>a-b).map(v=>v/1e14);
 if(cuts[0]<jmin-1e-12||cuts.at(-1)>jmax+1e-12)throw Error("latitude beyond the material patch");
 const [n,weight]=S.P.gauss(order),node=n.map(v=>(v+1)/2),weights=weight.map(v=>v/2),pMul=(a,b)=>{const r=Array(a.length+b.length-1).fill(0);a.forEach((v,i)=>b.forEach((u,j)=>r[i+j]+=u*v));return r;};
 const IW=node.map(v=>node.map((u,i)=>{let a=[1];node.forEach((b,j)=>{if(i!==j)a=pMul(a,[-b/(u-b),1/(u-b)]);});return a.reduce((r,b,j)=>r+b*v**(j+1)/(j+1),0);}));
 function raw(y){
 const side=y>w/2?1:0,z=F.XX[side],s=Math.abs(y/w-.5),v=z.at(s),[j,off,pp]=z.parts(s),slope=S.P.packet(off,.048,.015)[1]*Math.sign(y)/w,qy=4*(1-2*pp)*slope,bv=2*(off-.5),bumpY=j===3&&off>.5?64*bv*(1-bv)*(1-2*bv)*Math.sign(y)/w:0, cols=[];
 for(let i=0;i<d;i++){const sh=all[i],b=bnodes[i],C=sh.coeff[side],u=C[v.i+1]-C[v.i],f=sh.sigma*(C[v.i]+u*v.H+.0025*v.bias)+sh.corr[side]*v.bump,fy=sh.sigma*(u*v.d+.0025*v.biasD)*z.dir/w+sh.corr[side]*bumpY;
 const [la,ex]=bas[i].tube(pp),ca=Math.sqrt(1-b*theta*f*f),drL=theta*(.5*mum[i][0]+mum[i][1]*v.q)*qy/la;
 cols.push([theta*(ex-la*f*f/(1+ca)),T*la*f,drL*ca-theta*la*f*fy/ca,T*(b*drL*f+la*fy)]);}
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
function create(order=5){const S=F.source(),g=F.materialGrid(),ff=F.smoothWingFactory(S.P,g,F.angularWing,{order});ff.mask=g;
 return (t,y,degree=4,quadrature=order)=>polyPhase(S,ff,t,y,degree,quadrature);}
function batch(config){const {x,y,t}=config,degree=config.degree??4,order=config.order??5;
 const p=create(order);return {source:"3f95_strong_unequal_packet_cooriented_polynomial.cjs",degree,order,axes:["t","x","y","P/Px/Py/Pxx/Pxy/Pyy","cartesian component"],rows:t.map(tt=>{const f=p(tt,y,degree,order);return x.map(v=>f.sample(v));})};}
function fixture(){const y=[-.0388,-.01951,-.004547942,.0048,.009594,.0096,.0388],x=[.111,.123,.252,.381,.42],t=2.63,p=create(5),A=p(t,y,4,5),B=p(t,y,6,7),max=Array(6).fill(0);
 for(const v of x){const a=A.sample(v),b=B.sample(v);a.forEach((r,i)=>r.forEach((row,j)=>row.forEach((u,k)=>max[j]=Math.max(max[j],Math.abs(u-b[i][j][k])))));}
 const i=y.indexOf(.0096),h=2e-6,d=A.sample(.252)[i],l=A.sample(.252-h)[i],r=A.sample(.252+h)[i],maxfd=Math.max(...d[3].map((v,j)=>Math.abs(v-(r[1][j]-l[1][j])/(2*h))));
 if(Math.max(...max)>2e-8||maxfd>1e-6)throw Error("six jet evaluation");
 return {degree4_vs_degree6_all_six:max,position_xx_vs_finite_difference_of_x:maxfd};}
if(require.main===module){const fs=require("fs"),args=process.argv.slice(2);if(args[0]==="--fixture")console.log(JSON.stringify(fixture()));else if(args[0]==="--batch"){const d=JSON.parse(fs.readFileSync(args[1],"utf8"));if(args[3]==="--binary"){
 const buf=new Float64Array(d.x.length*d.y.length*18),p=create(d.order||5),fd=fs.openSync(args[2],"w");
 try{for(const t of d.t){const f=p(t,d.y,d.degree??4,d.order??5);let k=0;for(const x of d.x)for(const z of f.sample(x))for(const row of z)for(const u of row)buf[k++]=u;fs.writeSync(fd,Buffer.from(buf.buffer));}}finally{fs.closeSync(fd);}
 }else fs.writeFileSync(args[2],JSON.stringify(batch(d)));}else throw Error("use --fixture or --batch input.json output [--binary]");}
module.exports={create,batch,fixture,ajet4};
