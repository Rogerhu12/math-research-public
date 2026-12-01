'use strict';
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs'),H=require('./3f95_strong_waist_equator_bearing_physical.cjs');
const END=.64,D=.045,P0=1.12**4,H0=1.25*(1-D+2*D**2/7);
const add=(a,b)=>a.map((v,i)=>v+b[i]),scale=(a,k)=>a.map(v=>k*v),minus=(a,b)=>add(a,scale(b,-1));
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const prod=(a,b)=>[a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]];
const pow=(a,p)=>[a[0]**p,p*a[0]**(p-1)*a[1],p*(p-1)*a[0]**(p-2)*a[1]**2+p*a[0]**(p-1)*a[2]];
const smooth=[[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]];
function poly(c,x,d){let r=0;for(let j=c.length-1;j>=d;j--)r=r*x+c[j]*(d===0?1:d===1?j:j*(j-1));return r;}
function profile(j,x,beta){const top=j<3,sz=top?1:-1;
 if(j===1||j===4){const s=j===1?-.12:.12,r=j===1?1.12-.12*x:1+.12*x,z=sz*H0;
 const p=(r-1.02)/.1;let c=0,cv=0;
 if(p>0){const y=[P0*1.12/3,.1*3*P0,.01*3*8*.8*P0/1.12];
 for(let d=0;d<3;d++){c+=y[d]*poly(smooth[d],p,0);cv+=y[d]*poly(smooth[d],p,1)*s/.1;}}
 return {r:[r,s,0],z:[z,0,0],E:s*s+cv*cv/320000,G:r*r+9*c*c/320000,v:null};}
 const outer=j===0||j===5,sv=j===0||j===3?-1:1,v=sv===1?x:1-x,t=outer?1:-1,b=outer?beta:.2,R=outer?1.12:1;
 const w=Math.sqrt(2-v*v),y=t*v*w,yp=t*2*(1-v*v)/w,ypp=t*(-4*v/w+2*v*(1-v*v)/w**3);
 const r=R+.75*y+b*y**6,ry=.75+6*b*y**5,rv=ry*yp,rw=ry*ypp+30*b*y**4*yp**2;
 let f,fp,fpp;if(v<D){const u=v/D;f=D*D*u**5*(1-u+2*u*u/7);fp=D*u**4*(5-6*u+2*u*u);fpp=u**3*(20-30*u+12*u*u);}
 else{f=v*v-D*v+2*D*D/7;fp=2*v-D;fpp=2;}
 return{r:[r,sv*rv,rw],z:[sz*(H0-1.25*f),-sz*sv*1.25*fp,-sz*1.25*fpp],E:rv*rv+(1.25*fp)**2,G:r*r,v};}
function targets(model,vs){const values=new Map(),rhs=(x,y)=>{const g=C.radial(x,model.beta,...y);return[g.Pv,g.barv];};
 let x=2**-24,g=C.radial(0,model.beta,1,1),Y=[1+x*g.Pv,1+x*g.barv];values.set(0,C.radial(0,model.beta,1,1));
 for(const v of [...new Set(vs.concat([D]))].sort((a,b)=>a-b)){if(v===0)continue;
 while(x<v){let h=Math.min(v-x,.0008,x/8);Y=C.rk4(x,Y,h,rhs);x+=h;}values.set(v,C.radial(v,model.beta,...Y));}return values;}
function atAngle(row,u){
 return row.map(r=>{const s=C.six([r,r,r],u);return [s[0],s[2],s[5]];});}
function orientAngle(x,u,d){return d===0?[Math.cos(u),Math.sin(u),0]:d===1?[-Math.sin(u),Math.cos(u),0]:[-Math.cos(u),-Math.sin(u),0];}
const ZZ=[[0,0,1],[0,0,0],[0,0,0]],coords=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]];
function samples(model,t,p,opt={}){
 const END=opt.end??.64;
 const cfg={end:END,N:64,M:22,degree:27,cells:45,sub:9,b4:.015,b8:0,six:0,...opt,...p};
 const generate=opt.generator||H.produce;
 const fields=[generate(model,t,-1,cfg),generate(model,t,1,cfg)],edge=profile(0,1-END,model.beta),r0=edge.r[0],z0=edge.z[0];
 for(let d=0;d<3;d++)for(let j=0;j<3;j++){const side=fields[1].rows[0].row[d][j],neg=fields[0].rows[0].row;for(let k=0;k<side.length;k++)side[k]=d===0?neg[0][j][k]:d===1?-neg[1][j][k]:neg[2][j][k]+800/391*fields[1].rows[0].row[1][j][k];}
 const nr=opt.rad||13,nu=opt.ang||27,ar=opt.alpha??3.5,br=opt.beta??1,st=[];
 for(let j=0;j<6;j++){for(const x of [...new Set([0,1,...Array.from({length:nr},(_,i)=>(i+(opt.rs??.347))/nr),...(j===0?[1-END]:j===5?[END]:[])])].sort((a,b)=>a-b)){
 const g=profile(j,x,model.beta),side=j===0?-1:1;let row;if((j===0||j===5)&&g.v>=END)row=C.evaluateRows(fields[(side+1)/2],g.v);
 st.push({j,x,g,row,side});}}
 const width=opt.arcWidth||0;
 const qL=[0],full=[];
 function arc(j,left,right){const n=48,h=(right-left)/n;let sum=0;for(let k=0;k<=n;k++){
 const raw=profile(j,left+h*k,model.beta);sum+=(k===0||k===n?1:k%2===1?4:2)*Math.hypot(raw.r[1],raw.z[1]);}return h*sum/3;}
 for(let j=0;j<6;j++){const l=j===0?1-END:0,r=j===5?END:1;full.push([l,r]);qL.push(qL[j]+arc(j,l,r));}
 for(const a of st){if(!a.row){const [l,r]=full[a.j];a.s=qL[a.j]+arc(a.j,l,Math.max(l,Math.min(r,a.x)));}}
 const tar=targets(model,st.filter(s=>s.j===0||s.j===5).map(s=>s.g.v));
 const output=[];const label=[];const all=[0];for(let j=0;j<6;j++)all.push(all[j]+arc(j,0,1));
 for(const b of st){const g=b.g,vv=Math.hypot(g.r[1],g.z[1]);b.mer=[2*Math.PI*(all[b.j]+arc(b.j,0,b.x))/all[6],2*Math.PI*vv/all[6],2*Math.PI*(g.r[1]*g.r[2]+g.z[1]*g.z[2])/(vv*all[6])];}
 for(let hi=0;hi<nu+4;hi++){const u=hi<nu?2*Math.PI*(hi+(opt.us??.237))/nu:(2*(hi-nu)+1)*Math.PI/4,er=[0,1,2].map(d=>orientAngle(0,u,d));
 const ends=fields.map(f=>atAngle(f.rows[cfg.cells].row,u)),A=[],B=[];
 for(let o=0;o<3;o++){let up=ends[0][0][o],down=ends[1][0][o];A.push(minus(scale(add(up,down),.5),scale(er[o],r0)));B.push(minus(scale(minus(up,down),.5/z0),ZZ[o]));}
 const base=g=>{const aa=pow(scale(g.r,1/r0),ar),bb=prod(g.z,pow(scale(g.r,1/r0),br));return [0,1,2].map(d=>[0,1,2].map(o=>
 add(add(scale(er[o],g.r[d]),scale(ZZ[o],g.z[d])),add(scale(A[o],aa[d]),scale(B[o],bb[d])))));};
 const delta=fields.map((f,i)=>{let s=i?1:-1,orig=base(profile(i?5:0,i?END:1-END,model.beta));
 return ends[i].map((q,d)=>q.map((v,o)=>minus(v,scale(orig[d][o],s**d))));});
 for(const {j,x,g,row,side,s,mer} of st){
 let jets;if(row){let q=C.six(row,u);jets=q.map((v,i)=>scale(v,side**coords[i][0]));}
 else{let b=base(g);
 if(width){
 for(let i=0;i<2;i++){const sg=i?1:-1,dist=i?qL[6]-s:s;if(dist>=width)continue;
 const gap=delta[i],gg=profile(i?5:0,i?END:1-END,model.beta),edgeSpeed=Math.hypot(gg.r[1],gg.z[1]),edgeSpeedV=sg*(gg.r[1]*gg.r[2]+gg.z[1]*gg.z[2])/edgeSpeed;
 const speed=Math.hypot(g.r[1],g.z[1]),wx=sg*speed,wxx=sg*(g.r[1]*g.r[2]+g.z[1]*g.z[2])/speed,xi=1-dist/width;
 for(let o=0;o<3;o++){const v1=scale(gap[1][o],1/edgeSpeed),a2=scale(minus(gap[2][o],scale(v1,edgeSpeedV)),1/edgeSpeed**2),data=[gap[0][o],v1,a2];
 for(let k=0;k<3;k++){
 const p0=width**k*poly(smooth[k],xi,0),p1=width**(k-1)*poly(smooth[k],xi,1),p2=width**(k-2)*poly(smooth[k],xi,2);
 const co=[p0,wx*p1,wx*wx*p2+wxx*p1];for(let d=0;d<3;d++)b[d][o]=add(b[d][o],scale(data[k],co[d]));}}}
 }else if(j===0||j===5){const diff=delta[(side+1)/2];for(let d=0;d<3;d++)for(let o=0;o<3;o++)for(let k=0;k<3;k++)b[d][o]=add(b[d][o],scale(diff[k][o],poly(smooth[k],g.v/END,d)*END**(k-d)*side**d));}
 jets=coords.map(([d,o])=>b[d][o]);}
 if(hi>=nu&&j===0&&x===0)label.push(output.length);
 output.push({j,x,u,mer,y:jets.flat()});}
 }return {output,label};}
module.exports={samples,profile};