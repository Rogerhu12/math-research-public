/* All-material-angle certificate for the R454 controlled negative shoulder. */
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const read=n=>readFileSync(new URL(n,import.meta.url),'utf8'),hash=v=>createHash('sha256').update(v).digest('hex');
const primary=read('./2026-12-06-e68bc6c3-amplitude-fourmode-riemann-certificate.mjs'),receipt=read('./2026-12-06-e68bc6c3-strong-seven-harmonic-positive-rim-receipt.json');
if(hash(primary)!=='29f7c335ec50a300da286536a0dc2b182ed90e146d117cedc24d90d603018add'||hash(receipt)!=='3ff2ba124948a5184dfddaa8ebd96bc1d1a13ca096efc86b8fab8ceb6f587c1e')throw Error('source changed');
const {rutil}=new Function(primary.slice(0,primary.indexOf('function need(c,m)'))+';return {rutil};')();
const roots=new Function(rutil+';return function(i){const x=roots(i);return [x[0].map(num),x[1].map(num)]};')()(65536);
const donor={a:1.573517928122735054622103629335035769640541295276263230090942645,h:[-86230918345,0,1955863717,-9100418932,-3683991708,-805238726,-52984050].map(v=>v/1e15),dr:JSON.parse(receipt).rim.dr};
function makeInput(D,rootC,rootS,count=2048,fine=32768,kap=.18){
 const dt=3.14159265358980/fine,F=2**40,u=1/Math.sqrt(3.4),h=D.h,dr=D.dr,T=rootC.length;if(T!==2*fine)throw Error('twiddles');
 const wid=(x,m)=>[x-m-2e-12,x+m+2e-12],mul=(a,b)=>[Math.min(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])-2e-12,Math.max(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])+2e-12],inv=a=>[1/a[1]-2e-12,1/a[0]+2e-12],plus=(a,b)=>[a[0]+b[0]-2e-12,a[1]+b[1]+2e-12],minus=(a,b)=>plus(a,[-b[1],-b[0]]),hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
 const mag=a=>Math.max(-a[0],a[1]),sq=a=>[Math.max(0,a[0],-a[1])**2-2e-12,mag(a)**2+2e-12],widen=(a,x)=>[a[0]-x,a[1]+x];
 let dU=dt*u*(.121+dr.reduce((s,v,j)=>s+Math.abs(v)*j,0))+3e-11,dUt=dt*u*4*(.121+dr.reduce((s,v,j)=>s+Math.abs(v)*j*j,0))+3e-10,dV=dt*4*(.022+h.reduce((s,v,j)=>s+Math.abs(v)*(j+1)**2,0))+3e-11,dVt=dt*16*(.022+h.reduce((s,v,j)=>s+Math.abs(v)*(j+1)**3,0))+3e-10;
 let A=[],B=[],values=[],cm=[0],Qbox=[];for(let i=0;i<fine;i++){let id=2*i+1,uc=D.a+.121*rootC[id],utc=-.484*rootS[id],vc=-.088*rootS[id],vtc=-.352*rootC[id];for(let j=0;j<dr.length;j++){let k=j*id%T;uc+=dr[j]*rootC[k];utc-=4*j*dr[j]*rootS[k];}for(let j=1;j<=h.length;j++){let k=j*id%T;vc-=4*j*h[j-1]*rootS[k];vtc-=(4*j)**2*h[j-1]*rootC[k];}let U=wid(u*uc,dU),Ut=wid(u*utc,dUt),V=wid(vc,dV),Vt=wid(vtc,dVt),n2=minus(minus([1,1],sq(U)),sq(V)),nz=[Math.sqrt(n2[0])-1e-10,Math.sqrt(n2[1])+1e-10];if(!(nz[0]>0&&nz[0]*nz[0]+1e-12<n2[0]&&nz[1]*nz[1]-1e-12>n2[1]))throw Error('sqrt');let Q=widen(mul(plus(Vt,mul(wid(u,1e-12),U)),inv(nz)),5e-13),P=widen(mul(minus(Ut,mul(wid(u,1e-12),V)),inv(nz)),.00002551);if(Q[0]<=.3)throw Error('input Q');
 let a=mul(plus(P,wid(kap,1e-12)),inv(Q)),b=mul(minus(P,wid(kap,1e-12)),inv(Q));A.push(a);B.push(b);Qbox.push(Q);cm.push(cm[i]+(Q[0]+Q[1])/2);values.push([U,V,nz]);}
 const nodes=[0];for(let i=1;i<count;i++){let x=cm[fine]*i/count,l=nodes[i-1],r=fine;while(l+1<r){let k=(r+l)>>1;if(cm[k]<x)l=k;else r=k;}nodes.push(r);}nodes.push(fine);
 let s=count+' '+fine+'\n';for(let i=0;i<count;i++){let j0=nodes[i],j1=nodes[i+1];if(j1<=j0)throw Error('duplicate');let a=A[j0],b=B[j0];for(let j=j0+1;j<j1;j++){a=hull(a,A[j]);b=hull(b,B[j]);}s+=[j0,j1,Math.floor(a[0]*F)-1,Math.ceil(a[1]*F)+1,Math.floor(b[0]*F)-1,Math.ceil(b[1]*F)+1].join(' ')+'\n';}
 let frame=[];for(let i=0;i<1024;i++){let v=values[i*fine/1024].map(k=>k.slice());for(let j=-fine/2048;j<fine/2048;j++){let d=values[(i*fine/1024+j+fine)%fine];v=v.map((k,l)=>hull(k,d[l]));}frame.push(v.map(k=>[Math.floor(k[0]*F)-1,Math.ceil(k[1]*F)+1]));}let psi=[0,0],dx=[0,0],dy=[0,0],dh=wid(3.141592653589793/(2*fine),1e-19);
 const root=a=>{let v=[Math.sqrt(a[0])-1e-10,Math.sqrt(a[1])+1e-10];if(!(v[0]>0&&v[0]*v[0]+1e-12<a[0]&&v[1]*v[1]-1e-12>a[1]))throw Error('positive root');return v;};
 function sc(z){if(Math.abs(z)>.81)throw Error('quarter-turn angle box');let a=z*z;return [z*(1+a*(-1/6+a*(1/120+a*(-1/5040+a*(1/362880+a*(-1/39916800+a/6227020800)))))),1+a*(-1/2+a*(1/24+a*(-1/720+a*(1/40320+a*(-1/3628800+a*(1/479001600-a/87178291200))))))];}
 for(let i=0;i<fine/2;i++){let [uz,vz,nz]=values[i],den=minus([1,1],sq(vz)),Y=mul(plus(mul(wid(u,1e-12),nz),mul(Qbox[i],uz)),inv(den)),past=psi;psi=plus(psi,mul(dh,Y));let box=hull(psi,past),a=sc(box[0]),b=sc(box[1]),sn=widen([a[0],b[0]],2e-11),cs=widen([Math.min(a[1],b[1]),Math.max(a[1],b[1],box[0]<=0&&box[1]>=0?1:-2)],2e-11),len=mul(dh,root(den));dx=minus(dx,mul(len,sn));dy=plus(dy,mul(len,cs));}
 let R=[minus(dy,dx),mul(wid(Math.SQRT2,2e-12),dy)],starts=R.map((r,k)=>{let sg=k?-1:1,z=.022*sg,uz=D.a+.121*sg;for(let j=0;j<dr.length;j++)uz+=dr[j]*(k&&j%2?-1:1);for(let j=1;j<=h.length;j++)z+=h[j-1]*(k&&j%2?-1:1);let s=wid(uz*u,3e-11);return {r,z:wid(z,2e-12),s,c:root(minus([1,1],sq(s)))};});
 return [s,frame,starts];}
function compute(allRows,oldFrame,decimation=4,report=()=>{}) {
 const EPS=2**-38,one=[1,1],unit=[-1,1],zero=[0,0],M=32768,D=2**40;
 function out(l,h){if(l< -4096||h>4096||!(l<=h))throw Error('arithmetic range');return [l-EPS,h+EPS]}
 const add=(a,b)=>out(a[0]+b[0],a[1]+b[1]),neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b)),times=(n,a)=>n>0?out(n*a[0],n*a[1]):out(n*a[1],n*a[0]),abs=a=>Math.max(-a[0],a[1]);
 function mul(a,b){let A=a[0]*b[0],B=a[0]*b[1],C=a[1]*b[0],E=a[1]*b[1];return out(Math.min(A,B,C,E),Math.max(A,B,C,E))}
 function sq(a){return out(Math.max(0,a[0],-a[1])*Math.max(0,a[0],-a[1]),abs(a)*abs(a))}
 function inv(a){if(a[0]<=0)throw Error('inv');return out(1/a[1],1/a[0])}
 const div=(a,b)=>mul(a,inv(b)),hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
 function bar(a,b){let p=[Math.max(a[0],b[0]),Math.min(a[1],b[1])];if(p[0]>p[1])throw Error('intersection '+a+' '+b);return p}
 const rat=(a,b)=>out(a/b,a/b);
 function root(a){let p=out(Math.sqrt(a[0]),Math.sqrt(a[1]));if(!(p[0]>0&&mul([p[0],p[0]],[p[0],p[0]])[1]<=a[0]&&mul([p[1],p[1]],[p[1],p[1]])[0]>=a[1])){p=out(p[0]-1e-8,p[1]+1e-8);if(!(p[0]>0&&sq([p[0],p[0]])[1]<=a[0]&&sq([p[1],p[1]])[0]>=a[1]))throw Error('sqrt bounds')}return p}
 const cap=rat(18,100),U=inv(root(rat(17,5))),qr=root(sub(one,sq(U))),C0=div(cap,qr),X0=div(U,qr),Y0=div(C0,qr);
 function point(a){if(abs(a)>.3)throw Error('Taylor domain');let v=sq(a);
 let co=add(one,mul(v,add(rat(-1,2),mul(v,add(rat(1,24),mul(v,add(rat(-1,720),mul(v,rat(1,40320)))))))));
 let sn=mul(a,add(one,mul(v,add(rat(-1,6),mul(v,add(rat(1,120),mul(v,rat(-1,5040))))))));
 co=add(co,[-2.4e-10,2.4e-10]);sn=add(sn,[-2.4e-10,2.4e-10]);let x=add(mul(X0,co),mul(Y0,sn)),y=sub(mul(Y0,co),mul(X0,sn));return [x,y,div(mul(x,y),add(one,sq(x)))];}
 function fields(y){let [a,c,l,b,d,r,chi]=y,[x,w,g]=point(chi),cd=add(mul(c,d),mul(a,b)),plus=add(mul(a,d),mul(c,b)),ca2=sub(times(2,sq(c)),one),cb2=sub(times(2,sq(d)),one),rg=mul(r,g),vg=mul(l,g),rv=mul(l,rg);
 let da=mul(mul(rg,b),ca2),db=mul(mul(vg,a),cb2),base=times(2,mul(cd,plus));return [mul(da,c),neg(mul(da,a)),mul(rv,add(mul(b,base),mul(d,cb2))),mul(db,d),neg(mul(db,b)),mul(rv,add(mul(a,base),mul(c,ca2))),mul(r,d),mul(l,c)];}
 function cell(A,B,hx,hy,diag){const initial=[A[0],A[1],A[2],B[0],B[1],B[2],A[3]],dhx=[0,hx[1]],dhy=[0,hy[1]];let y=initial.slice(),f;
 for(let k=0;;k++){f=fields(y);let ok=true,q=[];for(let i=0;i<7;i++){let dt=i<3||i===6?dhx:dhy;q[i]=add(initial[i],mul(dt,f[i]));if(i===0||i===1||i===3||i===4)q[i]=bar(q[i],unit);if(q[i][0]<y[i][0]||q[i][1]>y[i][1])ok=false}
 if(ok)break;if(k>=12)throw Error('rough');for(let i=0;i<7;i++){let m=abs(mul(i<3||i===6?dhx:dhy,f[i]))*.2+2e-10;y[i]=add(hull(q[i],y[i]),[-m,m]);if(i===0||i===1||i===3||i===4)y[i]=bar(y[i],unit);}}
 y[6]=bar(y[6],add(B[3],mul(dhy,f[7])));f=fields(y);let dx=diag?dhx:hx,dy=diag?dhy:hy,ae=[],be=[];for(let i=0;i<3;i++){ae[i]=add(A[i],mul(dx,f[i]));be[i]=add(B[i],mul(dy,f[i+3]));if(i<2){ae[i]=bar(ae[i],unit);be[i]=bar(be[i],unit)}}ae[3]=bar(y[6],add(A[3],mul(dx,f[6])));be[3]=bar(y[6],add(B[3],mul(dy,f[7])));return [ae,be,y]}
 const spin=(a,p)=>[add(mul(a[0],p[1]),mul(a[1],p[2])),add(neg(mul(a[0],p[0])),mul(a[2],p[2])),neg(add(mul(a[1],p[0]),mul(a[2],p[1])))];
 const shift=(p,ht,v)=>p.map((c,i)=>bar(add(c,mul(ht,v[i])),unit)),common=(p,q)=>p.map((x,i)=>bar(x,q[i]));
 let rows=allRows.trim().split('\n').slice(1).map(x=>x.split(' ').map(Number)),N=rows.length/decimation,h=[],R=[],F=[],frame=oldFrame.map(v=>v.map(x=>x.map(y=>y/D)));if(!Number.isInteger(N))throw Error('N');
 for(let i=0;i<N;i++){let list=rows.slice(i*decimation,(i+1)*decimation),j0=list[0][0],j1=list.at(-1)[1],A=[Math.min(...list.map(v=>v[2]))/D,Math.max(...list.map(v=>v[3]))/D],B=[Math.min(...list.map(v=>v[4]))/D,Math.max(...list.map(v=>v[5]))/D];
 let da=root(add(sq(A),sq(C0))),db=root(add(sq(B),sq(C0))),delta=sub(A,B);R.push([[div(A,da),div(C0,da),div(da,delta),zero],[div(B,db),div(C0,db),div(db,delta),zero]]);
 h.push(times((j1-j0)/(2*M),[3.14159265358979,3.14159265358980]));let first=Math.floor(j0*1024/M+.5),last=Math.floor(j1*1024/M+.5),w=frame[first%1024];for(let j=first+1;j<=last;j++)w=w.map((v,k)=>hull(v,frame[j%1024][k]));F.push([w,w]);}
 const physical=rows.map(row=>row[0]);physical.push(M);const binCount=160,axis=Array.from({length:2},()=>Array.from({length:binCount},()=>[1e5,-1e5]));function node(k){return Math.floor(k/N)*M+physical[(k%N)*decimation];}
 let loU=1,loN=1,hiV=0,minQ=100,maxQ=0,shape=0,minGap=1;
 for(let level=0;level<Math.ceil(N*.55);level++){let nR=[],nF=[],low=1e3;for(let j=0;j<N;j++){let k=(j+1)%N,jj=level?k:j,diag=level===0,hx=h[(j+level)%N],hy=h[j],tx=[0,hx[1]],ty=[0,hy[1]],[ae,be,y]=cell(R[j][0],R[jj][1],hx,hy,diag);nR.push([ae,be]);
 let [x,w,g]=point(y[6]),qrad=inv(root(add(one,sq(x)))),u=mul(x,qrad),kap=mul(w,sq(qrad)),rb=mul(y[5],y[3]),va=mul(y[2],y[0]),
 a=[neg(mul(rb,u)),mul(rb,kap),mul(mul(y[5],qrad),y[4])],b=[neg(mul(va,u)),neg(mul(va,kap)),neg(mul(mul(y[2],qrad),y[1]))],a0=F[j][0],b0=F[jj][1],all=[unit,unit,unit];
 for(let c=0;c<3;c++)all=common(common(all,shift(a0,tx,spin(a,all))),shift(b0,ty,spin(b,all)));
 nF.push([common(all,shift(a0,diag?tx:hx,spin(a,all))),common(all,shift(b0,diag?ty:hy,spin(b,all)))]);
 low=Math.min(low,ae[3][0],be[3][0]);if(y[6][0]<=.154400000001){const sd=sub(mul(y[0],y[4]),mul(y[1],y[3]));if(sd[0]<=0)throw Error("zero separation "+level+" "+j);const ww=div(Y0,w),cc=mul(w,qrad),QQ=mul(times(2,div(qrad,sd)),mul(y[1],y[4])),SS=mul(times(2,div(qrad,sd)),mul(sq(cc),mul(y[0],y[3]))),tr=abs(add(QQ,SS)),kk=mul(cc,qrad),rad=div(add([tr,tr],root(add([tr*tr-1e-11,tr*tr+1e-11],times(4,sq(kk))))),times(2,ww));let aLo=node(j)+node(j+level),aHi=node(j+1)+node(j+level+1),binL=Math.max(0,Math.floor(y[6][0]/.1544*binCount)-1),binH=Math.min(binCount-1,Math.floor(y[6][1]/.1544*binCount)+1);for(let u=Math.ceil(aLo/M);u*M<=aHi;u++){let aD=axis[u%2];for(let bb=binL;bb<=binH;bb++){aD[bb][0]=Math.min(aD[bb][0],QQ[0]);aD[bb][1]=Math.max(aD[bb][1],QQ[1]);}}minQ=Math.min(minQ,QQ[0]);maxQ=Math.max(maxQ,QQ[1]);shape=Math.max(shape,rad[1]);minGap=Math.min(minGap,sd[0]);loU=Math.min(loU,all[0][0]);hiV=Math.max(hiV,abs(all[1]));loN=Math.min(loN,all[2][0]);}}
 R=nR;F=nF;if(level%32===0)report({level,N,low,loU,hiV,loN});if(low>.154400000001)return {N,level,low,loU,hiV,loN,minQ,maxQ,shape,minGap,axis};}
 throw Error('coverage');
}
function axisProof(rows,starts){
 const ep=2e-12,wr=(a,e)=>[a-e,a+e],plus=(a,b)=>[a[0]+b[0]-ep,a[1]+b[1]+ep],neg=a=>[-a[1],-a[0]],sub=(a,b)=>plus(a,neg(b)),mul=(a,b)=>{let v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];if(Math.max(...v.map(Math.abs))>1000)throw Error('range');return [Math.min(...v)-ep,Math.max(...v)+ep]},inv=a=>{if(a[0]<=0)throw Error('inverse');return [1/a[1]-ep,1/a[0]+ep]},div=(a,b)=>mul(a,inv(b)),root=a=>{let v=[Math.sqrt(a[0])-1e-9,Math.sqrt(a[1])+1e-9];if(!(v[0]>0&&v[0]*v[0]+ep<a[0]&&v[1]*v[1]-ep>a[1]))throw Error('root');return v;},sq=a=>[Math.max(0,a[0],-a[1])**2-ep,Math.max(a[0]*a[0],a[1]*a[1])+ep],hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])],zz=[0,0],one=[1,1];
 const u=inv(root(wr(3.4,ep))),qr=root(sub(one,sq(u))),kap=wr(.18,ep),x0=div(u,qr),y0=div(kap,sq(qr));
 function sc(t){const x=t*t;return [t*(1+x*(-1/6+x*(1/120+x*(-1/5040+x/362880)))),1+x*(-1/2+x*(1/24+x*(-1/720+x/40320)))];}
 let ans=[],delta=wr(.1544/rows[0].length,1e-16),wlast;
 for(let k=0;k<2;k++){let {r,z,s,c}=starts[k],inc=[0,0];
 for(let i=0;i<rows[k].length;i++){let Q=rows[k][i];if(Q[1]<Q[0]||Q[0]<.16)throw Error('axis cell');let t0=.1544*i/rows[k].length,t1=.1544*(i+1)/rows[k].length,a=sc(t0),b=sc(t1),sn=[a[0]-1e-11,b[0]+1e-11],co=[b[1]-1e-11,a[1]+1e-11],x=plus(mul(x0,co),mul(y0,sn)),y=sub(mul(y0,co),mul(x0,sn)),qr1=inv(root(plus(one,sq(x)))),cc=mul(y,qr1),w=div(y0,y),ka=mul(cc,qr1),turn=mul(delta,div(sq(ka),mul(Q,cc))),len=mul(delta,div(w,cc));wlast=w;
 const C=[c[0],c[1]+turn[1]+ep],S=[s[0]-turn[1]-ep,s[1]];if(C[0]<=0||S[0]<=0||S[1]>1||C[1]>1)throw Error('orientation');const v=sub(C,mul(wr(.4,ep),S));if(v[0]<=0)throw Error('axial support monotonicity');inc=plus(inc,mul(len,v));r=plus(r,mul(len,C));z=plus(z,mul(len,S));c=plus(c,mul(turn,S));s=sub(s,mul(turn,C));}
 const slip=plus(sub(starts[k].r,mul(wr(.4,ep),starts[k].z)),inc);ans.push({r,z,s,c,slip});}
 const gap=div(sub(ans[1].slip,ans[0].slip),root(wr(1.16,ep)));return{ans,gap,wlast};
}
const grid=makeInput(donor,...roots,4096,32768,.18),res=compute(grid[0],grid[1],4);const axial=axisProof(res.axis,grid[2]);delete res.axis;
if(!(res.low>.1544&&res.loU>.7819&&res.loN>.3960&&res.hiV<.248&&res.minQ>.1644&&res.maxQ<6.631&&res.shape<4.007&&res.minGap>.0857&&axial.gap[0]>.30269&&axial.gap[1]<.31704))throw Error('geometric gates');
console.log(JSON.stringify({field:res,axes:axial,entrance:grid[2],meshSha256:hash(grid[0])}));
