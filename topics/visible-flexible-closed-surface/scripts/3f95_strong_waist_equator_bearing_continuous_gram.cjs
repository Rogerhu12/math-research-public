'use strict';
// Everywhere bounds for literal Fourier / quintic / Chebyshev physical positions.
// Output is a calculation on the full closed parameter box of an open annulus.
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs');
const H=require('./3f95_strong_waist_equator_bearing_physical.cjs');
const T=require('./3f95_strong_waist_outer_metric_panel_taylor.cjs');
const B=require('./3f95_short_waist_r433_opening_volterra.cjs').fixedPoint;
const {frac:F,add,sub,mul,div,sqrt,sqr,scale:S}=B;
function convert(z){const y=Number((z[0]+z[1])/2n)/2**112;
 if(!Number.isFinite(y)||Math.max(Math.abs(Number(z[0])/2**112-y),Math.abs(Number(z[1])/2**112-y))>5e-17)throw Error('trig enclosure too wide');
 // Conversion of each endpoint integer to a binary64 unit magnitude adds at most 2^-53.
 return y;
}
function roots(n){if(n<4||n>16384||(n&(n-1)))throw Error('power of two expected');let c=F(0),s=F(1);
 for(let a=4;a<n;a*=2){s=sqrt(div(sub(F(1),c),F(2)));c=sqrt(div(add(F(1),c),F(2)));}
 const re=[],im=[];for(let q=0;q<4;q++){let a=[F(1),F(0),F(-1),F(0)][q],b=[F(0),F(1),F(0),F(-1)][q];
 for(let i=0;i<n/4;i++){re.push(convert(a));im.push(convert(b));const aa=sub(mul(a,c),mul(b,s));b=add(mul(b,c),mul(a,s));a=aa;}}return {re,im};}
function grid(nr,nu,nt,degree,td,order){const rad=roots(2*nr),az=roots(nu),time=roots(2*nt),r=[];
 if(degree>256||td>32||nu<=2*degree)throw Error('degree or alias gate');const pi=355/113,dr=Math.max(10,order-1);const pieces=[1-(dr*pi/(2*nr))**2/2,1-(2*degree*pi/nu)**2/2,1-(2*td*pi/(2*nt))**2/2];if(Math.min(...pieces)<=0)throw Error('insufficient norming grid');
 function choose(n,k){let p=1;for(let j=1;j<=k;j++)p=p*(n-j+1)/j;return p;}
 for(let j=0;j<=nr;j++){const x=(1-rad.re[j])/2;r.push({x,b4:Array.from({length:5},(_,k)=>choose(4,k)*(1-x)**(4-k)*x**k),b5:Array.from({length:6},(_,k)=>choose(5,k)*(1-x)**(5-k)*x**k)});}
 const clock=Array.from({length:td?nt+1:1},(_,j)=>Array.from({length:td+1},(_,l)=>time.re[(l*j)%(2*nt)]));return {r,az,clock,nu,factor:(1+3e-14)/pieces.reduce((x,y)=>x*y,1)};
}
function synth(c,az){const n=az.re.length,re=new Float64Array(n),im=new Float64Array(n);re[0]=c[0];
 for(let k=1;2*k<c.length;k++){re[k]=re[n-k]=c[2*k-1]/2;im[k]=-c[2*k]/2;im[n-k]=-im[k];}
 for(let i=1,j=0;i<n;i++){let bit=n>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;if(i<j){let x=re[i];re[i]=re[j];re[j]=x;x=im[i];im[i]=im[j];im[j]=x;}}
 for(let width=2;width<=n;width*=2){let jump=n/width;for(let a=0;a<n;a+=width)for(let i=0;i<width/2;i++){const j=a+i,k=j+width/2,cr=az.re[i*jump],ci=az.im[i*jump],ar=re[k]*cr-im[k]*ci,ai=re[k]*ci+im[k]*cr;re[k]=re[j]-ar;im[k]=im[j]-ai;re[j]+=ar;im[j]+=ai;}}
 return re;
}
function timeTrace(fields){const td=fields.length-1,f=fields[0];if(!td)return f.rows.map(st=>[st.row]);if(td>32)throw Error('time order');
 const out=f.rows.map((st,i)=>Array.from({length:td+1},(_,l)=>st.row.map((axes,d)=>axes.map((c,a)=>{const z=new Float64Array(c.length);for(let j=0;j<=td;j++){
 const w=(2/td)*(j===0||j===td?.5:1)*(l===0||l===td?.5:1)*Math.cos(Math.PI*l*j/td),q=fields[j].rows[i].row[d][a];for(let k=0;k<z.length;k++)z[k]+=w*q[k];}return z;}))));
 return out;}
function controls(A,Z,invh){const h=1/invh,td=A.length-1,n=A[0][0][0].length;
 const arr=m=>Array.from({length:td+1},()=>Array.from({length:m},()=>Array.from({length:3},()=>new Float64Array(n))));
 const V=arr(5),U=arr(6);let mv=0,mu=0;
 for(let ax=0;ax<3;ax++){let sv=0,su=0;
 for(let l=0;l<=td;l++)for(let k=0;k<n;k++){
 const p=A[l][0][ax][k],q=Z[l][0][ax][k],a=A[l][2][ax][k],b=Z[l][2][ax][k],v=A[l][1][ax][k],w=Z[l][1][ax][k];
 const d=[v,v+h*a/4,5*invh*(q-p)-2*(v+w)+h*(b-a)/4,w-h*b/4,w],
 x=[p,p+h*v/5,p+2*h*v/5+h*h*a/20,q-2*h*w/5+h*h*b/20,q-h*w/5,q];
 for(let i=0;i<5;i++)V[l][i][ax][k]=d[i];const freq=(k+1)>>1;
 if(k){const slot=k%2?k+1:k-1,fac=k%2?-freq:freq;for(let i=0;i<6;i++)U[l][i][ax][slot]=fac*x[i];}
 sv+=Math.max(Math.abs(v)+h*Math.abs(a)/4,Math.abs(w)+h*Math.abs(b)/4,5*invh*Math.abs(q-p)+2*(Math.abs(v)+Math.abs(w))+h*(Math.abs(a)+Math.abs(b))/4);
 su+=freq*Math.max(Math.abs(p)+2*h*Math.abs(v)/5+h*h*Math.abs(a)/20,Math.abs(q)+2*h*Math.abs(w)/5+h*h*Math.abs(b)/20);
 }mv=Math.max(mv,sv);mu=Math.max(mu,su);}
 return {V,U,mv:mv*(1+1e-10),mu:mu*(1+1e-10)};
}
function synthesisClock(C,w,az){return C[0].map((axes,i)=>axes.map((z,j)=>{const a=new Float64Array(z.length);for(let l=0;l<w.length;l++){const b=C[l][i][j];for(let k=0;k<z.length;k++)a[k]+=w[l]*b[k];}return synth(a,az);}));}
function target(t){const S400=2**400,vals=[],lod=[],hid=[],er=[];
 for(const q of t){const n=q.length-1,cf=q.slice(0,n).map(p=>Number((p[0]+p[1])/2n)/S400);
 let lo=q[0][0],hi=q[0][1],rad=0n;
 for(let k=0;k<n;k++)rad+=q[k][1]-q[k][0];
 rad+=q[n][1]>-q[n][0]?q[n][1]:-q[n][0];
 for(let k=1;k<=n;k++){if(q[k][0]<0n)lo+=q[k][0];if(q[k][1]>0n)hi+=q[k][1];}
 vals.push(cf);lod.push(Number(lo)/S400*(1-1e-14));hid.push(Number(hi)/S400*(1+1e-14));
 er.push(Number(rad)/S400+5e-14*cf.reduce((v,x)=>v+Math.abs(x),0));}
 if(Math.min(...lod)<=0)throw Error('target norm floor');return {vals,lod,hid,er};}
function one(c,t,g){const {mv,mu,V,U}=c,{vals,lod,hid,er}=target(t),[e0,g0]=lod,den=Math.sqrt(e0*g0);
 if(!(mv<1000&&mu<1000&&mv>0&&mu>0))throw Error('finite control-scale gate');
 // At most 33 time terms, 6 Bernstein terms and 14 radix-two stages.
 // Correctly rounded arithmetic and fixed twiddles within 2e-16 give
 // each Cartesian partial absolute error <1e-12 times its control cap.
 // The two Euclidean norm errors cost at most sqrt(3) times this;
 // a signed Rayleigh form is bounded by its two diagonal majorants.
 const major=4e-11*(mv**2/e0+mu**2/g0+Math.max(hid[0]/e0,hid[1]/g0));
 let local=0,loc;
 for(let j=0;j<g.clock.length;j++){const w=g.clock[j],v=synthesisClock(V,w,g.az),u=synthesisClock(U,w,g.az);
 for(let i=0;i<g.r.length;i++){const {x,b4,b5}=g.r[i],tar=vals.map(c=>{let y=0;for(let k=c.length-1;k>=0;k--)y=y*x+c[k];return y;});
 const tmp=Array.from({length:6},()=>new Float64Array(g.nu));for(let ax=0;ax<3;ax++){for(let t=0;t<5;t++){let z=tmp[ax],p=v[t][ax],b=b4[t];for(let k=0;k<g.nu;k++)z[k]+=p[k]*b;}
 for(let t=0;t<6;t++){let z=tmp[ax+3],p=u[t][ax],b=b5[t];for(let k=0;k<g.nu;k++)z[k]+=p[k]*b;}}
 const [X,Y,Z,A,B,D]=tmp;for(let k=0;k<g.nu;k++){let x=X[k],y=Y[k],z=Z[k],a=A[k],b=B[k],d=D[k];
 const e=(x*x+y*y+z*z-tar[0])/e0,ee=(a*a+b*b+d*d-tar[1])/g0,f=(x*a+y*b+z*d)/den;
 const val=(Math.abs(e+ee)+Math.sqrt((e-ee)**2+4*f*f))/2;if(val>local){local=val;loc=[i,k,j];}}
 }}
 const rem=Math.max(er[0]/e0,er[1]/g0),factor=g.factor,upper=(factor*(local+major)+rem)*(1+1e-14);
 const point=Math.max(0,(local-major-rem)/Math.max(hid[0]/e0,hid[1]/g0))*(1-1e-14);return {local,loc,major,rem,upper,point};}
function cover(side,opts,fields,tab,g,progress=()=>{}){const trace=timeTrace(fields),TD=fields.length-1,invh=opts.cells*opts.startDen/(opts.startDen-opts.startNum);
 let upper=-1,point=-1,local=-1,su,sl,maxround=0,maxrem=0,mv=0,mu=0;
 for(let i=0;i<opts.cells;i++){let j=opts.cells-i;const c=controls(trace[j],trace[j-1],invh),v=one(c,tab.polynomials[i],g);if(v.upper>upper){upper=v.upper;su=[i,...v.loc];}if(v.point>point){point=v.point;sl=[i,...v.loc];}
 local=Math.max(local,v.local);maxround=Math.max(maxround,v.major);maxrem=Math.max(maxrem,v.rem);mv=Math.max(mv,c.mv);mu=Math.max(mu,c.mu);
 if((i+1)%8===0)progress({stage:'equatorial-bearing-cell-cover',side,through:i,upper,point});}
 return {stage:'equatorial-bearing-complete-cover',side,temporal_degree:TD,cells:opts.cells,opts,upper,point,local,su,sl,maxround,maxrem,mv,mu,factor:g.factor};}
function main(args){const [td=8,N=256,M=80,degree=103,cells=65,nr=32,nu=1024,nt=32]=args.map(Number);const opts={end:.64,startNum:16,startDen:25,N,M,degree,cells,sub:12,b4:.015,b8:0,six:0};
 const ac=T.arithmetic(),tab=T.tableWith(ac,opts.startNum,opts.startDen,cells,10,1024),g=grid(nr,nu,nt,degree,td,10),model=C.shooting();
 for(const side of [-1,1]){const fields=Array.from({length:td+1},(_,j)=>H.produce(model,td?(1-Math.cos(Math.PI*j/td))/2:1,side,opts));console.log(JSON.stringify(cover(side,opts,fields,tab,g,z=>console.log(JSON.stringify(z)))));}}
module.exports={roots,grid,synth,timeTrace,controls,target,one,cover};if(require.main===module)main(process.argv.slice(2));
