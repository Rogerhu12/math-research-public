'use strict';
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs');
const R=require('./3f95_strong_waist_spatial_equator_return.cjs');
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const TAU=2*Math.PI,metric='b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db';
const layers=[
 {end:.82,cells:36,N:128,M:42,degree:53,sub:8,times:9,rad:87,angles:256,offs:13},
 {end:.82,cells:48,N:256,M:82,degree:103,sub:12,times:13,rad:119,angles:512,offs:19},
 {end:.82,cells:60,N:512,M:140,degree:182,sub:14,times:17,rad:149,angles:512,offs:25}
];
function fftReverse(re,im){const n=re.length;for(let i=1,j=0;i<n;i++){let k=n>>1;for(;j&k;k>>=1)j^=k;j^=k;if(i<j){let a=re[i];re[i]=re[j];re[j]=a;a=im[i];im[i]=im[j];im[j]=a;}}
 for(let l=2;l<=n;l*=2){const c=Math.cos(TAU/l),s=Math.sin(TAU/l);for(let i=0;i<n;i+=l){let a=1,b=0;for(let j=i;j<i+l/2;j++){const k=j+l/2,x=a*re[k]-b*im[k],y=a*im[k]+b*re[k];re[k]=re[j]-x;im[k]=im[j]-y;re[j]+=x;im[j]+=y;const aa=a*c-b*s;b=a*s+b*c;a=aa;}}}}
function angular(c,d,n,offset){if(c.length>n||(n&(n-1)))throw Error('FFT observation alias');const re=new Float64Array(n),im=new Float64Array(n);if(!d)re[0]=c[0];
 for(let k=1;2*k<c.length;k++){const ph=TAU*k*offset/n+d*Math.PI/2,cs=Math.cos(ph),sn=Math.sin(ph),w=k**d/2,a=c[2*k-1],b=c[2*k];re[k]=re[n-k]=w*(a*cs+b*sn);im[k]=w*(a*sn-b*cs);im[n-k]=-im[k];}fftReverse(re,im);return re;}
function nodes(n){return Array.from({length:n},(_,i)=>(1-Math.cos(Math.PI*i/(n-1)))/2);}
function weights(ts,t){const m=ts.length-1,a=ts.map((s,j)=>(j%2?-1:1)*(j===0||j===m?.5:1)/(t-s)),k=ts.indexOf(t);if(k>=0)return ts.map((s,i)=>i===k?1:0);let z=a.reduce((x,y)=>x+y,0);return a.map(v=>v/z);}
function timeField(fields,t){const f=fields[0],w=weights(fields.map(k=>k.t),t),j=w.findIndex(v=>v===1);if(j>=0&&w.every((v,i)=>i===j||v===0))return fields[j];
 const rows=f.rows.map((r,i)=>({v:r.v,row:r.row.map((axes,d)=>axes.map((c,a)=>{const z=new Float64Array(c.length);for(let m=0;m<w.length;m++){const cc=fields[m].rows[i].row[d][a];for(let k=0;k<z.length;k++)z[k]+=w[m]*cc[k];}return z;}))}));return {...f,t,rows};}
function observe(f,rad,n,offset=.317){
 let x=1,Y=[0,f.model.bar],peak=0,Kmax=0,mindet=Infinity,where=null,kw=null,fdifference=0;
 for(let i=0;i<=rad;i++){const v=i===0?1:i===rad?f.end:1+(f.end-1)*(i-.137)/rad;Y=R.advance(f.model,x,Y,v);x=v;const g=C.radial(v,f.model.beta,...Y),r=C.evaluateRows(f,v);
 const p=[[1,0],[0,1],[2,0],[1,1],[0,2]].map(([d,b])=>r[d].map(c=>angular(c,b,n,offset)));const [V,U,A,B,D]=p;
 if(i===Math.floor(rad/3)){const exact=C.six(r,TAU*(13+offset)/n);for(let h=0;h<5;h++)for(let k=0;k<3;k++)fdifference=Math.max(fdifference,Math.abs(exact[h+1][k]-p[h][k][13]));}
 for(let j=0;j<n;j++){const dot=(a,b)=>a[0][j]*b[0][j]+a[1][j]*b[1][j]+a[2][j]*b[2][j],E=dot(V,V),F=dot(V,U),G=dot(U,U),det=E*G-F*F,area=Math.sqrt(det);
 if(!(area>0))throw Error('degenerate physical position');const nx=(V[1][j]*U[2][j]-V[2][j]*U[1][j])/area,ny=(V[2][j]*U[0][j]-V[0][j]*U[2][j])/area,nz=(V[0][j]*U[1][j]-V[1][j]*U[0][j])/area;
 const normal=a=>nx*a[0][j]+ny*a[1][j]+nz*a[2][j],L=normal(A),M=normal(B),N=normal(D),tr=(G*L-2*F*M+E*N)/det,gauss=(L*N-M*M)/det;
 const K=(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*gauss)))/2,e=E/g.e**2-1,h=G/g.f**2-1,err=(Math.abs(e+h)+Math.hypot(e-h,2*F/(g.e*g.f)))/2;
 if(err>peak){peak=err;where=[v,TAU*(j+offset)/n,f.t];}if(K>Kmax){Kmax=K;kw=[v,TAU*(j+offset)/n,f.t];}mindet=Math.min(mindet,det);
 }}
 if(fdifference>2e-9)throw Error('independent position Fourier derivative discrepancy '+fdifference);
 return {peak,Kmax,mindet,where,kw,fdifference};}
function agg(){return{peak:-1,Kmax:-1,mindet:Infinity,fdifference:0,scored:0};}
function update(a,b){if(b.peak>a.peak){a.peak=b.peak;a.where=b.where;}if(b.Kmax>a.Kmax){a.Kmax=b.Kmax;a.kw=b.kw;}a.mindet=Math.min(a.mindet,b.mindet);a.fdifference=Math.max(a.fdifference,b.fdifference);a.scored++;}
function sourceHash(p){return crypto.createHash('sha256').update(fs.readFileSync(path.join(__dirname,p))).digest('hex');}
function layer(model,opt,idx,dir){const ts=nodes(opt.times),pnode=agg(),poff=agg(),hash=crypto.createHash('sha256'),t0=Date.now();let seam=null;
 hash.update(JSON.stringify({metric,model,opt,Ts:ts,order:'side,ascending time,descending native radial,derivative,world component,cos-sin coefficients; Float64LE'}));
 if(require('node:os').endianness()!=='LE')throw Error('hash encoding requires little endian');
 for(const side of [-1,1]){let fields=[];for(const t of ts){const f=C.produce(model,t,side,opt);fields.push(f);for(const r of f.rows)for(const a of r.row)for(const c of a)hash.update(Buffer.from(c.buffer,c.byteOffset,c.byteLength));
 update(pnode,observe(f,opt.rad,opt.angles));}const os=Array.from({length:opt.offs},(_,i)=>(i+.381)/opt.offs);
 for(const t of os)update(poff,observe(timeField(fields,t),opt.rad,opt.angles,.693));
 const ends=fields.map(f=>f.rows[0].row.map((r,i)=>r.map(c=>Array.from(c,(z,k)=>i===1?side*z/model.equatorSpeed:z))));
 if(side<0){seam=ends;}else{
 let c0=0,c1=0,c2=0;for(let m=0;m<ends.length;m++)for(let ax=0;ax<3;ax++)for(let k=0;k<ends[m][0][ax].length;k++){
 const left=seam[m],right=ends[m];c0=Math.max(c0,Math.abs(left[0][ax][k]-right[0][ax][k]));c1=Math.max(c1,Math.abs(left[1][ax][k]-right[1][ax][k]));
 const plus=(right[2][ax][k]-model.equatorSpeedDerivative*right[1][ax][k])/model.equatorSpeed**2,
 minus=(left[2][ax][k]+model.equatorSpeedDerivative*left[1][ax][k])/model.equatorSpeed**2;c2=Math.max(c2,Math.abs(plus-minus));}
 seam={c0,c1,c2};if(Math.max(c0,c1,c2)>1e-9)throw Error('true signed seam '+JSON.stringify(seam));}
 console.log(JSON.stringify({stage:'completed-side',idx,side,nodePeak:pnode.peak,offPeak:poff.peak,seconds:(Date.now()-t0)/1000}));
 }
 const out={stage:'finite-moving-equator-spacetime-layer',idx,opt,metric,source:sourceHash('3f95_strong_waist_moving_equator_physical_cauchy.cjs'),runner:sourceHash('3f95_strong_waist_moving_equator_hosted_refinements.cjs'),model,coefficient_sha256:hash.digest('hex'),node:pnode,off:poff,seam,seconds:(Date.now()-t0)/1000};
 fs.writeFileSync(path.join(dir,'layer-'+idx+'.json'),JSON.stringify(out,null,2)+'\n');console.log(JSON.stringify(out));return out;
}
function run(dir,selection=[0,1,2]){const model=C.shooting(),g=C.radial(1,model.beta,0,model.bar);model.equatorSpeed=g.e;model.equatorSpeedDerivative=g.ev;fs.mkdirSync(dir,{recursive:true});const out=[];
 for(const idx of selection){if(!layers[idx])throw Error('unknown layer');out.push(layer(model,layers[idx],idx,dir));fs.writeFileSync(path.join(dir,'summary.json'),JSON.stringify({metric,completed:out},null,2)+'\n');}return out;}
module.exports={layers,angular,weights,timeField,observe,layer,run};
if(require.main===module){if(!process.argv[2])throw Error('supply output directory then optional layer indices');run(process.argv[2],process.argv.length>3?process.argv.slice(3).map(Number):[0,1,2]);}
