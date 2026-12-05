/* All-point frame certificate on R450; IEEE 754 binary64 directed interval enlargement. */
import {readFileSync} from 'node:fs';
function compute(allRows,oldFrame,decimation=4,report=()=>{}) {
 const EPS=2**-38,one=[1,1],unit=[-1,1],zero=[0,0],M=65536,D=2**40;
 function out(l,h){if(l< -4096||h>4096||!(l<=h))throw Error('arithmetic range');return [l-EPS,h+EPS]}
 const add=(a,b)=>out(a[0]+b[0],a[1]+b[1]),neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b)),times=(n,a)=>n>0?out(n*a[0],n*a[1]):out(n*a[1],n*a[0]),abs=a=>Math.max(-a[0],a[1]);
 function mul(a,b){let A=a[0]*b[0],B=a[0]*b[1],C=a[1]*b[0],E=a[1]*b[1];return out(Math.min(A,B,C,E),Math.max(A,B,C,E))}
 function sq(a){return out(Math.max(0,a[0],-a[1])*Math.max(0,a[0],-a[1]),abs(a)*abs(a))}
 function inv(a){if(a[0]<=0)throw Error('inv');return out(1/a[1],1/a[0])}
 const div=(a,b)=>mul(a,inv(b)),hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
 function bar(a,b){let p=[Math.max(a[0],b[0]),Math.min(a[1],b[1])];if(p[0]>p[1])throw Error('intersection '+a+' '+b);return p}
 const rat=(a,b)=>out(a/b,a/b);
 function root(a){let p=out(Math.sqrt(a[0]),Math.sqrt(a[1]));if(!(p[0]>0&&mul([p[0],p[0]],[p[0],p[0]])[1]<=a[0]&&mul([p[1],p[1]],[p[1],p[1]])[0]>=a[1])){p=out(p[0]-1e-8,p[1]+1e-8);if(!(p[0]>0&&sq([p[0],p[0]])[1]<=a[0]&&sq([p[1],p[1]])[0]>=a[1]))throw Error('sqrt bounds')}return p}
 const cap=rat(39,100),t=rat(14901177,500000000),U=add(inv(root(rat(17,5))),mul(sq(cap),t)),qr=root(sub(one,sq(U))),C0=div(cap,qr),X0=div(U,qr),Y0=div(C0,qr);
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
 let loU=1,loN=1,hiV=0;
 for(let level=0;level<Math.ceil(N/9);level++){let nR=[],nF=[],low=1e3;for(let j=0;j<N;j++){let k=(j+1)%N,jj=level?k:j,diag=level===0,hx=h[(j+level)%N],hy=h[j],tx=[0,hx[1]],ty=[0,hy[1]],[ae,be,y]=cell(R[j][0],R[jj][1],hx,hy,diag);nR.push([ae,be]);
 let [x,w,g]=point(y[6]),qrad=inv(root(add(one,sq(x)))),u=mul(x,qrad),kap=mul(w,sq(qrad)),rb=mul(y[5],y[3]),va=mul(y[2],y[0]),
 a=[neg(mul(rb,u)),mul(rb,kap),mul(mul(y[5],qrad),y[4])],b=[neg(mul(va,u)),neg(mul(va,kap)),neg(mul(mul(y[2],qrad),y[1]))],a0=F[j][0],b0=F[jj][1],all=[unit,unit,unit];
 for(let c=0;c<3;c++)all=common(common(all,shift(a0,tx,spin(a,all))),shift(b0,ty,spin(b,all)));
 nF.push([common(all,shift(a0,diag?tx:hx,spin(a,all))),common(all,shift(b0,diag?ty:hy,spin(b,all)))]);
 low=Math.min(low,ae[3][0],be[3][0]);if(y[6][0]<=.030000000001){loU=Math.min(loU,all[0][0]);hiV=Math.max(hiV,abs(all[1]));loN=Math.min(loN,all[2][0]);}}
 R=nR;F=nF;if(level%32===0)report({level,N,low,loU,hiV,loN});if(low>.030000000001)return {N,level,low,loU,hiV,loN};}
 throw Error('coverage');
}
const table=readFileSync(process.argv[2],'utf8'),data=readFileSync(process.argv[3],'utf8').trim().split('\n');if(data.shift()!=='1024')throw Error('old angular cells');const frames=data.map(line=>{const a=line.split(' ').map(Number);if(a.length!==6||a.some(i=>!Number.isSafeInteger(i)))throw Error('frame input');return [[a[0],a[1]],[a[2],a[3]],[a[4],a[5]]];});
const result=compute(table,frames,4);if(!(result.loU>.7778&&result.hiV<.300&&result.loN>.4264))throw Error('frame gates');console.log(JSON.stringify(result));
