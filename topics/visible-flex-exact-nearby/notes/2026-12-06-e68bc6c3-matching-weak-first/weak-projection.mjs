export function weakProxy(v,L,tab,fix,profileFour,records,W=1024,R=24){
const ax=L.buildTrig(W/2),nw=W/2+1,Q=2**82,pi=3.141592653589794,lower=.08,upper=.5,ell=upper-lower,y1=.04000786875623167;
function ff(a,m,im){const x=new Float64Array(W),y=new Float64Array(W);
 for(let j=-m;j<=m;j++)x[(j+W)%W]=Number(a[j+m])/Q;
 for(let i=1,t=0;i<W;i++){let h=W>>1;while(t&h){t^=h;h>>=1;}t^=h;if(i<t){const z=x[i];x[i]=x[t];x[t]=z;}}
 for(let l=2;l<=W;l*=2){let h=l/2,step=W/l;for(let j=0;j<W;j+=l)for(let k=0;k<h;k++){const a=j+k,b=a+h,n=k*step,c=ax.co[n],s=ax.si[n],p=c*x[b]-s*y[b],q=c*y[b]+s*x[b];x[b]=x[a]-p;y[b]=y[a]-q;x[a]+=p;y[a]+=q;}}
 return (im?y:x).slice(0,nw);}

const fI=fix.interval,vec=x=>x.map(BigInt),co=(p,u)=>p.reduceRight((z,y)=>z*u+y,0),J=(a,b,c)=>[a,b,c],plus=(a,b)=>a.map((v,i)=>v+b[i]),times=(a,b)=>a.map((_,k)=>a.slice(0,k+1).reduce((z,v,i)=>z+v*b[k-i],0)),scale=(a,x)=>a.map(v=>v*x),inv=(a,lo)=>[1/lo,a[1]/lo**2,a[2]/lo**2+a[1]**2/lo**3],qfine=v=>Number(v)/Q;
function norm(p,k=0,dr=0,h=1){let n=0n;for(let i=dr;i<p.r.length;i++)for(let j=-p.m;j<=p.m;j++){const v=L.ab(p.r[i][j+p.m]);n+=v*BigInt(Math.abs(j))**BigInt(k)*(dr?BigInt(i):1n);}
return ((Number(n)/Q+p.err*p.m**k*(dr?p.r.length:1))*(dr?2/h:1)+1e-14)*(1+1e-12);}
function scalar(p){return p.r.map(z=>Number(z[0])/Q);}
function trigs(z){const k=Math.max(0,Math.min(W,Math.round(z*W))),x=2*pi*(z-k/W),x2=x*x,s=x*(1-x2/6+x2*x2/120),c=1-x2/2+x2*x2/24;return [ax.co[k]*c-ax.si[k]*s,ax.si[k]*c+ax.co[k]*s];}
const results=[];for(const z of records){const {j,l,r}=z,dy=r-l,i=Math.floor(j/5),q=v.nodes[i],qq=v.nodes[i+1],m=Math.max(q.u.length,qq.u.length),pad=n=>({...n,...Object.fromEntries(['u','uy','uyy'].map(k=>[k,Array.from({length:m},(_,i)=>n[k][i]||0)]))}),seg=L.onSegment(pad(q),pad(qq),null),f=L.section(seg,L.fi(l),L.fi(r)),mt=L.metricLocal(tab,L.fi(l),L.fi(r)),a=scalar(mt.a),vv=scalar(mt.v),K=scalar(mt.K),mean=scalar(f.mean),u1=f.U.r.map(row=>Number(row[f.U.m+1])/Q),f0=[f.U,f.Uy,f.IB],bands=f0.map((p,k)=>p.r.map(a=>ff(a,p.m,k===2)));
const [ba,bv,bk,bp]=['a','v','K','Kp'].map(k=>norm(mt[k])),yr=[L.fi(l)[0],L.fi(r)[1]],pro=profileFour(yr,fI(1),fI(0)),amp=[fI('3.513769631')[0],fI('3.513769640')[1]],bk2=Number(fix.absMax(fix.add(pro[0][2],fix.mul(amp,pro[1][2]))))/1e30*(1+1e-12)+1e-12;
const aj=J(ba,bv,ba*bk/2),vj=J(bv,ba*bk,(ba*bp+bv*bk)/2),kj=J(bk,bp,bk2/2),uj=J(norm(f.U),norm(f.Uy),norm(f.Uyy)/2),uyj=J(uj[1],2*uj[2],norm(f.Uyy,0,1,dy)/2),bj=J(norm(f.IB),norm(f.IBy),norm(f.Uyy,1)),mj=J(norm(f.mean),norm(f.mean_y),norm(f.mean_y,0,1,dy)/2),Aj=plus(mj,plus(scale(times(vj,uj),2),times(aj,uyj))),dj=plus(kj,times(bj,bj)),wg=plus(times(vj,vj),times(times(aj,aj),kj)),on=l>=lower;
const hj=on?J(2/ell,2*pi/ell**2,2*pi*pi/ell**3):J(0,0,0),Hj=on?J(1,2/ell,pi/ell**2):J(1,0,0),rad=plus(times(Hj,plus(J(4,0,0),wg)),times(hj,times(aj,vj)));
let app=times(rad,uj),M4=0,ce=0;const minA=z.minA||1;
if(on){const cj=times(dj,inv(Aj,minA));app=plus(app,times(hj,times(aj,cj)));
 const DN=[],AN=[],CN=[],choose=[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]];
 for(let p=0;p<=4;p++){AN[p]=(p===0?norm(f.mean):0)+2*bv*norm(f.U,p)+ba*norm(f.Uy,p);DN[p]=(p===0?bk:0)+choose[p].reduce((s,c,j)=>s+c*norm(f.IB,j)*norm(f.IB,p-j),0);CN[p]=(DN[p]+choose[p].slice(1).reduce((s,c,j)=>s+c*AN[j+1]*CN[p-j-1],0))/minA;}
 M4=choose[4].reduce((s,c,j)=>s+c*CN[j],0);
 const er=p=>p.err+3e-11*(1+p.norm)*(p.r.length+1),eA=er(f.mean)+2*(bv*er(f.U)+uj[0]*er(mt.v)+er(mt.v)*er(f.U))+ba*er(f.Uy)+uyj[0]*er(mt.a)+er(mt.a)*er(f.Uy),eD=er(mt.K)+2*bj[0]*er(f.IB)+er(f.IB)**2;
 ce=(eD+(CN[0]+1)*eA)/minA+2e-10*(1+CN[0])*(1+1/minA);}
const ea=mt.a.err+2e-11*(1+ba),ev=mt.v.err+2e-11*(1+bv),ek=mt.K.err+2e-11*(1+bk),eu=f.U.err+2e-11*(1+uj[0]),eh=8e-12,eH=4e-12,eW=2*bv*ev+ev**2+(2*ba*ea+ea**2)*(bk+ek)+ba**2*ek,eva=ba*ev+bv*ea+ea*ev,eT=eH*(4+wg[0])+(1+eH)*eW+eh*ba*bv+(hj[0]+eh)*eva,cabs=on?dj[0]/minA:0;
 const errGeom=(uj[0]*eT+eu*(rad[0]+eT)+cabs*(eh*(ba+ea)+hj[0]*ea)+2e-10*(1+rad[0]+hj[0]*ba*cabs))*(1+1e-12);let total=0;
for(let k=0;k<R;k++){const rr=(k+.5)/R,x=2*rr-1,y=l+rr*dy,aa=co(a,x),v0=co(vv,x),kv=co(K,x),mm=co(mean,x),u=co(u1,x),Wg=v0*v0+aa*aa*kv;
 let h=0,H=1,cv=0;if(on){const zz=(y-lower)/ell,[cs,sn]=trigs(zz);h=(1-cs)/ell;H=1-zz+sn/(2*pi);
 let su=0;for(let j=0;j<nw;j++){let u0=0,v1=0,bb=0;for(let k=bands[0].length-1;k>=0;k--)u0=x*u0+bands[0][k][j];for(let k=bands[1].length-1;k>=0;k--)v1=x*v1+bands[1][k][j];for(let k=bands[2].length-1;k>=0;k--)bb=x*bb+bands[2][k][j];const A=mm+2*v0*u0+aa*v1;su+=(j===0||j===nw-1?.5:1)*ax.co[j]*(kv+bb*bb)/A;}cv=2/W*su;}
 total+=h*aa*cv+(H*(4-Wg)-h*v0*aa)*u;}
 const Qang=on?2.17*M4/W**4:0,err=dy*(app[2]*(dy/R)**2/12+hj[0]*ba*(Qang+ce)+errGeom)*(1+1e-10)+2e-15;
 results.push({j,l,r,center:dy*total/R,error:err,radial:dy*app[2]*(dy/R)**2/12,angle:dy*hj[0]*ba*Qang,model:dy*(hj[0]*ba*ce+errGeom),M4});}
return results;}
