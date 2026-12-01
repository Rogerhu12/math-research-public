'use strict';
// The signed arclength frame is common across the nonplanar waist equator.
// Every spatial derivative exported by six() is a derivative of its stored position.
const PI=Math.PI,TAU=2*PI,D=.045,E0=1/320000,P0=1.12**4;
const add=(a,b,k=1)=>a.map((v,i)=>v+k*b[i]);
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0);
function radial(v,beta,P,bar) {
 const w=Math.sqrt(2-v*v),y=v*w,yp=2*(1-v*v)/w,ypp=2*v*(1-v*v)/w**3-4*v/w;
 const r=1.12+.75*y+beta*y**6,ry=.75+6*beta*y**5,rv=ry*yp,rvv=ry*ypp+30*beta*y**4*yp*yp;
 let F,Fv,Fvv,be,al;
 if(v<=D){const x=v/D,a=1-x+2*x*x/7,b=5-6*x+2*x*x,c=20-30*x+12*x*x;
   F=D*D*x**5*a;Fv=D*x**4*b;Fvv=x**3*c;be=v*a/b;al=a*c/b**2;
 }else{F=v*v-D*v+2*D*D/7;Fv=2*v-D;Fvv=2;be=F/Fv;al=F*Fvv/Fv**2;}
 const init=8*(rv*al-rvv*be)/r,Pv=init*bar;
 const barv=v===0?5*Pv/6:(Fv/F)*(P-bar);
 const B=-1.25*P0*F*bar,Bv=-1.25*P0*Fv*P,Bvv=-1.25*P0*(Fvv*P+Fv*Pv);
 const C=P0/3*(r*P+8*rv*be*bar),Cv=3*P0*rv*P,Cvv=3*P0*(rvv*P+rv*Pv);
 const zv=-1.25*Fv,zvv=-1.25*Fvv;
 const E=rv*rv+zv*zv+E0*(10*Bv*Bv+Cv*Cv),Ev=2*(rv*rvv+zv*zvv+E0*(10*Bv*Bvv+Cv*Cvv));
 const G=r*r+E0*(64*B*B+9*C*C),Gv=2*(r*rv+E0*(64*B*Bv+9*C*Cv));
 const Gvv=2*(rv*rv+r*rvv+E0*(64*(Bv*Bv+B*Bvv)+9*(Cv*Cv+C*Cvv)));
 const e=Math.sqrt(E),f=Math.sqrt(G),fp=Gv/(2*e*f);
 const K=(Gv*Gv/(4*E*G)-Gvv/(2*E)+Ev*Gv/(4*E*E))/G;
 return {P,Pv,bar,barv,e,ev:Ev/(2*e),f,fp,K};
}
function rk4(x,Y,h,rhs){const k1=rhs(x,Y),k2=rhs(x+h/2,add(Y,k1,h/2)),k3=rhs(x+h/2,add(Y,k2,h/2)),k4=rhs(x+h,add(Y,k3,h));return Y.map((v,i)=>v+h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]));}
function volterra(beta,step){let v=2**-27,h0=radial(0,beta,1,1),Y=[1+v*h0.Pv,1+v*h0.barv];
 const rhs=(v,Y)=>{const d=radial(v,beta,...Y);return [d.Pv,d.barv];};
 for(const end of [D,1]){while(v<end){let h=Math.min(step,v/6,end-v);Y=rk4(v,Y,h,rhs);v+=h;}}
 return Y;
}
function shooting(step=.0007){let a=-.388303,b=-.388302,fa=volterra(a,step)[0],fb=volterra(b,step)[0];if(fa*fb>=0)throw Error('unbracketed shooting');
 for(let i=0;i<10;i++){const x=(a*fb-b*fa)/(fb-fa),Y=volterra(x,step);if(Math.abs(Y[0])<2e-14||x===a||x===b)return {beta:x,bar:Y[1],shooting:Y[0]};if(Y[0]*fa<0){b=x;fb=Y[0];}else{a=x;fa=Y[0];}}
 throw Error('unresolved shooting');
}
function fft(re,im,inverse=false){
 const n=re.length;if((n&(n-1))!==0)throw Error('FFT size');
 for(let i=1,j=0;i<n;i++){let bit=n>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]];}}
 for(let len=2;len<=n;len*=2){const angle=(inverse?1:-1)*TAU/len,c=Math.cos(angle),s=Math.sin(angle);
 for(let i=0;i<n;i+=len){let a=1,b=0;for(let j=i;j<i+len/2;j++){const h=j+len/2,x=a*re[h]-b*im[h],y=a*im[h]+b*re[h];re[h]=re[j]-x;im[h]=im[j]-y;re[j]+=x;im[j]+=y;[a,b]=[a*c-b*s,b*c+a*s];}}}
 if(inverse){for(let j=0;j<n;j++){re[j]/=n;im[j]/=n;}}
}
function derivative(values,M){const a=Float64Array.from(values),b=new Float64Array(a.length);fft(a,b);for(let j=0;j<a.length;j++){const k=j<=a.length/2?j:j-a.length;if(Math.abs(k)>M){a[j]=b[j]=0;}else{const x=a[j];a[j]=-k*b[j];b[j]=k*x;}}fft(a,b,true);return a;}
function initial(model,t,N){
 const g=radial(1,model.beta,0,model.bar),R=g.f,z=2*t/15,ce=(1-z*z)/(1+z*z),se=2*z/(1+z*z),a=2-3*ce,d=3*se,Y=new Float64Array(2+14*N);
 Y[0]=0;Y[1]=model.bar;
 for(let i=0;i<N;i++){const u=TAU*i/N,c2=Math.cos(2*u),s2=Math.sin(2*u),e=[Math.cos(3*u),Math.sin(3*u),0],v=[-ce*e[1],ce*e[0],se],w=[se*e[1],-se*e[0],ce],q=a*a+d*d*s2*s2;
 const T=e.map((x,j)=>s2*x+c2*v[j]),U=e.map((x,j)=>c2*x-s2*v[j]),normal=U.map((x,j)=>(a*x-d*s2*w[j])/Math.sqrt(q)),B=cross(T,normal);
 const X=[R*((1+ce)*Math.cos(u)/2-(1-ce)*Math.cos(5*u)/10),R*((1+ce)*Math.sin(u)/2-(1-ce)*Math.sin(5*u)/10),R*se*s2/2];
 Y.set([-d*c2/R*(1+2*a/q),Math.sqrt(q)/R,...X,...B,...T,...normal],2+14*i);
 }
 return Y;
}
function fields(model,sgn,N,M,v,Y){const g=radial(v,model.beta,Y[0],Y[1]),ds=sgn*g.e,fs=sgn*g.fp,bb=new Float64Array(N),ll=new Float64Array(N);
 for(let i=0;i<N;i++){let o=2+14*i;bb[i]=Y[o];ll[i]=(g.K+bb[i]*bb[i])/Y[o+1];if(!Number.isFinite(ll[i])||Math.abs(ll[i])>1e4||Y[o+1]<.001)throw Error('Cauchy chart or numerical instability at v='+v);}
 const lu=derivative(ll,M),bu=derivative(bb,M),out=new Float64Array(Y.length);out[0]=g.Pv;out[1]=g.barv;
 for(let i=0;i<N;i++){const o=2+14*i,b=bb[i],l=ll[i],c=Y[o+1];out[o]=ds*(lu[i]-2*fs*b)/g.f;out[o+1]=ds*(bu[i]+fs*(l-c))/g.f;
 for(let j=0;j<3;j++){const V=Y[o+5+j],T=Y[o+8+j],Nn=Y[o+11+j];out[o+2+j]=ds*V;out[o+5+j]=ds*l*Nn;out[o+8+j]=ds*b*Nn;out[o+11+j]=-ds*(l*V+b*T);}}
 return out;
}
function station(model,sgn,v,Y,N,degree){const g=radial(v,model.beta,Y[0],Y[1]),ds=sgn*g.e,dd=sgn*g.ev,row=[];
 for(let der=0;der<=2;der++){const axes=[];for(let ax=0;ax<3;ax++){const a=new Float64Array(N),b=new Float64Array(N);
 for(let i=0;i<N;i++){const o=2+14*i,l=(g.K+Y[o]**2)/Y[o+1],V=Y[o+5+ax];a[i]=der===0?Y[o+2+ax]:der===1?ds*V:dd*V+ds*ds*l*Y[o+11+ax];}
 fft(a,b);const c=[a[0]/N];for(let k=1;k<=degree;k++){c.push(2*a[k]/N,-2*b[k]/N);}axes.push(Float64Array.from(c));}row.push(axes);}
 return {v,row,P:Y[0],bar:Y[1]};
}
function produce(model,t,sgn,opt){const {end=.82,cells=32,N=64,M=20,degree=25,sub=8}=opt||{};if(degree>=N/2||M>=N/2||sgn**2!==1)throw Error('modes or side');
 let Y=initial(model,t,N);const rows=[station(model,sgn,1,Y,N,degree)],rhs=(v,y)=>fields(model,sgn,N,M,v,y);
 for(let i=0;i<cells;i++){const v=1+(end-1)*i/cells,vn=1+(end-1)*(i+1)/cells,h=(vn-v)/sub;
 for(let j=0;j<sub;j++)Y=rk4(v+j*h,Y,h,rhs);rows.push(station(model,sgn,vn,Y,N,degree));}
 return {t,sgn,end,cells,degree,rows,model};
}
function coefficients(A,B,h){const [p,v,a]=A,[q,w,b]=B;return [p,v*h,a*h*h/2,10*(q-p)-(6*v+4*w)*h+(b-3*a)*h*h/2,-15*(q-p)+(8*v+7*w)*h+(3*a-2*b)*h*h/2,6*(q-p)-3*(v+w)*h+(b-a)*h*h/2];}
function angles(k,u,d){return d===0?[Math.cos(k*u),Math.sin(k*u)]:d===1?[-k*Math.sin(k*u),k*Math.cos(k*u)]:[-k*k*Math.cos(k*u),-k*k*Math.sin(k*u)];}
function evaluateRows(f,v){const cell=Math.min(f.cells-1,Math.max(0,Math.floor((1-v)/(1-f.end)*f.cells))),a=f.rows[cell],b=f.rows[cell+1],h=b.v-a.v,x=(v-a.v)/h,out=[];
 for(let der=0;der<3;der++){let axes=[];for(let ax=0;ax<3;ax++){let c=new Float64Array(2*f.degree+1);for(let k=0;k<c.length;k++){const p=coefficients(a.row.map(q=>q[ax][k]),b.row.map(q=>q[ax][k]),h);let z=0;for(let j=5;j>=der;j--)z=z*x+p[j]*(der===2?j*(j-1):der===1?j:1);c[k]=z/h**der;}axes.push(c);}out.push(axes);}return out;}
function six(row,u){return [[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]].map(([p,d])=>row[p].map(c=>{let s=d?0:c[0];for(let k=1;2*k<c.length;k++){const [a,b]=angles(k,u,d);s+=a*c[2*k-1]+b*c[2*k];}return s;}));}
function observe(f,rad,ang){let peak=0,Kmax=0,minG=Infinity,where;let v=1,Y=[0,f.model.bar],rhs=(x,y)=>{const g=radial(x,f.model.beta,...y);return[g.Pv,g.barv];};
 for(let i=0;i<=rad;i++){const r=1+(f.end-1)*i/rad,h=(r-v)/4; if(i)for(let j=0;j<4;j++)Y=rk4(v+j*h,Y,h,rhs);v=r;
 const g=radial(v,f.model.beta,...Y),row=evaluateRows(f,v);
 for(let j=0;j<ang;j++){const u=TAU*(j+.317)/ang,[,V,U,A,B,C]=six(row,u),E=dot(V,V),F=dot(V,U),G=dot(U,U),d=E*G-F*F,n=cross(V,U).map(x=>x/Math.sqrt(d));
 const e=E/g.e**2-1,hg=G/g.f**2-1,ff=F/(g.e*g.f),err=(Math.abs(e+hg)+Math.hypot(e-hg,2*ff))/2;
 const l=dot(n,A),m=dot(n,B),c=dot(n,C),sum=(l*G+c*E-2*m*F)/d,kg=(l*c-m*m)/d,kap=(Math.abs(sum)+Math.sqrt(Math.max(0,sum*sum-4*kg)))/2;
 if(err>peak){peak=err;where=[v,u];} Kmax=Math.max(Kmax,kap);minG=Math.min(minG,d);
 }}
 return {peak,Kmax,minG,where};
}
module.exports={radial,shooting,initial,produce,evaluateRows,six,observe,fields,rk4,station,fft};
if(require.main===module){const model=shooting(),[end=.82,cells=32,N=64,M=20,degree=25,sub=8]=process.argv.slice(2).map(Number);
 for(const t of [0,.25,.5,.75,1])for(const side of [-1,1]){try{const f=produce(model,t,side,{end,cells,N,M,degree,sub});console.log(JSON.stringify({model,t,side,end,cells,N,M,degree,sub,...observe(f,2*cells+1,N+3)}));}catch(e){console.log(JSON.stringify({t,side,error:e.message}));}}
}
