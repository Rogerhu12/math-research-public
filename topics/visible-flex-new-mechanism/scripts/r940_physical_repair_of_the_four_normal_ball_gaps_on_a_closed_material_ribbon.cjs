"use strict";
const {probeABC,markcfg,trace,exactParts,refine,fix,check,supports,shape,offsetCheck,truePosition,trueHead,on,quality,chain,pi,sin,cos,tan,hypot,abs,max,min,sqrt,atan2,dot,rows,add,mul,lin,cross,norm,diff,sq,arc,position,turn,smoothArc,lm,pocket,deck,debts,exportFile,log,assess}=require("./r940_close_the_actual_flat_material_strip_around_the_scaled_moving_roll_by_changing_rulings.cjs");

function walls(cfg,t,x,sub,W=cfg.strip,scan=true){
    let deck0=deck(cfg,t,sub,W),C=[],B=pocket(cfg,t,x,sub,W);
    let h=exactParts(cfg,t,x,true);
    const c=cos(t),s=sin(t),n=cfg.N,d0=cfg.right/c;
    for(let a of B){
        let p=h.parts[a.i],q=p.q;
        if(p.j<0&&!p.taper){
            let k=-1-p.j,l=k===0?-tan(t):x[n+k-1],r=k===n?-tan(t):x[n+k];
            q=l+a.r*(r-l);
        }
        a.u=d0+p.s+p.len*a.r-q*a.y;
        a.v=a.y;
    }
    for(let p of deck0){
        let n=scan?max(1,Math.ceil(sub*(p.hi-p.lo)/3)):2;
        for(let i=0;i<=n;i++){
            let y=p.lo+(p.hi-p.lo)*i/n;
            C.push({...p,X:[p.X[0],y,p.X[2]],u:p.x*c+y*s,v:y*c-p.x*s});
        }
    }
    let R=cfg.gap,th=cfg.gap_tol,far=cfg.minMaterial;
    let best=100,tr=null,m=new Map(),count=0;
    function test(a,b,sep){
        let h=abs(a.u-b.u);
        if(h>cfg.period/2)h=abs(h-cfg.period);
        if(h*h+(a.v-b.v)**2<far*far)return;
        let dx=a.X[0]-b.X[0],dy=a.X[1]-b.X[1],dz=a.X[2]-b.X[2];
        let d2=dx*dx+dy*dy+dz*dz;
        if(d2>(4*R+th)**2)return;
        let na=a.N,nb=b.N;
        let u=dx*na[0]+dy*na[1]+dz*na[2],v=dx*nb[0]+dy*nb[1]+dz*nb[2],w=dot(na,nb);
        let opp=R*(1+w)+abs(u+v),same=R*(1-w)+abs(u-v);
        let reach=sqrt(d2+2*R*max(opp,same));
        if(reach>4*R+th)return;
        let sig=opp>=same?1:-1,r=u+sig*v>0?1:-1;
        let key=a.i+'/'+(sep?'d'+Math.round(b.x):b.i)+'/'+sig+'/'+r;
        if(!m.has(key)||m.get(key).reach>reach)m.set(key,{a,b,sep,sig,r,reach});
        count++;
        if(reach<best){
            best=reach;tr=[a.u,a.v,b.u,b.v,a.i,sep?b.x:b.i,sqrt(d2),r,sig*r];
        }
    }
    for(let i=0;i<B.length;i++){
        for(let j=0;j<i;j++)test(B[i],B[j],false);
        for(let b of C)test(B[i],b,true);
    }
    return {walls:Array.from(m.values()),best,tr,count};
}
function repairDebt(cfg,t,x,ref,active,wall,price){
    let r=debts(cfg,t,x,ref,active,price);
    const h=exactParts(cfg,t,x,true),P=h.parts,R=cfg.gap,cache=new Map();
    function lift(a){
        if(!cache.has(a))cache.set(a,on(P,cfg,t,x,a.i,a.r,a.y));
        return cache.get(a);
    }
    for(let {a,b,sep,sig,r:g} of wall){
        const u=lift(a),w=sep?b:lift(b);
        let dx=add(diff(u.X,w.X),add(u.N,w.N,sig),R*g);
        r.push(cfg.wallPrice*max(0,4*R+cfg.wallPad-norm(dx)));
    }
    return r;
}
function pushWalls(cfg,t,x){
    let ref=x.slice(),history=[];
    for(let [sub,n,price] of cfg.stages){
        let w=walls(cfg,t,x,sub),g=supports(cfg,t,x,sub);
        history.push([g.ball,g.maxD,w.best,g.pairs.length,w.walls.length]);
        if(t===0){
            const extend=y=>y.concat(rows(cfg.N,()=>0));
            x=extend(lm(x.slice(0,cfg.N),u=>repairDebt(cfg,t,extend(u),ref,g.pairs,w.walls,price),n,.00015).x);
        }else x=lm(x,u=>repairDebt(cfg,t,u,ref,g.pairs,w.walls,price),n,.00015).x;
    }
    let z=refine(cfg,t,x);z.history=history;
    return z;
}
function trueCheck(cfg,t,x,n=5){
    let {pairs,...u}=supports(cfg,t,x,n);
    let {walls:w,...v}=walls(cfg,t,x,n);
    return {...u,...v};
}

function interior(cfg){
    const a=cfg.vertices,c=cos(cfg.phase/2),s=sin(cfg.phase/2);
    let out=[];
    for(let r of cfg.flaps){
        for(let i=0;i<a.length;i++){
            let p=a[i],q=a[(i+1)%a.length],n=Math.ceil(hypot(q[0]-p[0],q[1]-p[1])/cfg.spacing);
            for(let j=0;j<n;j++){
                let x=r*(p[0]*(1-j/n)+q[0]*j/n),y=r*(p[1]*(1-j/n)+q[1]*j/n);
                out.push([x*c-y*s,x*s+y*c]);
            }
        }
    }
    return out;
}
function sampleBridge(cfg,all){
    const n=cfg.cross;
    const pts=interior(cfg).concat(cfg.additional??[]);
    for(let v of [-cfg.strip,0,cfg.strip])for(let i=0;i<n;i++)pts.push([cfg.left+i*cfg.period/n,v]);
    const m=pts.length,r=cfg.want;
    let actual=all.map(({t,x})=>{let f=markcfg(cfg,t,x);return pts.map(([u,v])=>f(u,v))});
    let ratio=0,best=null,valid=0,smallest=Infinity,far=null,obstruct=0;
    for(let i=0;i<m;i++)for(let j=0;j<i;j++){
        let maxd=0,kt=-1;
        for(let k=0;k<all.length;k++){
            let a=actual[k][i].X,b=actual[k][j].X,d2=(a[0]-b[0])**2+(a[1]-b[1])**2+(a[2]-b[2])**2;
            if(d2>maxd){maxd=d2;kt=k}
        }
        maxd=sqrt(maxd);
        if(maxd<2*r)continue;
        for(let k=0;k<all.length;k++){
            let a=actual[k][i],b=actual[k][j],w=diff(a.X,b.X),d=norm(w);
            if(d>=2*sqrt(3)*r)continue;
            let u=dot(w,a.N),v=dot(w,b.N),f=dot(a.N,b.N);
            let D=sqrt(d*d+2*r*max(r*(1+f)+abs(u+v),r*(1-f)+abs(u-v)));
            if(maxd>=cfg.far&&D<smallest){
                smallest=D;
                far={i,j,a:pts[i],b:pts[j],t:all[k].t,alt:all[kt].t,maxd,d,D};
            }
            if(D>=4*r)continue;
            let M=mul(add(a.X,b.X),.5),p=M;
            let B=[add(a.X,a.N,r),add(a.X,a.N,-r),add(b.X,b.N,r),add(b.X,b.N,-r)];
            for(let step=0;step<24;step++){
                let fixed=true;
                for(let z of B){
                    let l=diff(p,z),h=norm(l);
                    if(h>=1.9999998*r){p=add(z,l,1.9999997*r/h);fixed=false}
                }
                if(fixed)break;
            }
            let dm=max(...B.map(z=>norm(diff(z,p))));
            if(dm>=2*r)continue;
            let L=hypot(d*.5,dm-r+norm(cross(w,diff(p,M)))/d);
            if(L>=2*r)continue;
            let U=4*r*Math.asin(L/(2*r));
            valid++;
            if(maxd>U*1.000002)obstruct++;
            if(maxd/U>ratio){
                ratio=maxd/U;
                best={i,j,a:pts[i],b:pts[j],t:all[k].t,alt:all[kt].t,maxd,d,D,L,U,ratio,p};
            }
        }
    }
    return {m,times:all.length,best,valid,obstruct,far};
}
function reflect(arr,cfg){
    return [...arr.slice(1).reverse().map(a=>({t:-a.t,x:a.x.map((v,i)=>i<cfg.N?v:-v)})),...arr];
}
function judge(cfg,A,stage,sub){
    let h=A.map(({t,x,L,err,focus,slope})=>{
        let g=trueCheck(cfg,t,x,sub);
        const good=err<1.e-9&&L>2*cfg.round&&focus*cfg.want<1&&(!g.ball||g.ball>cfg.want)
            &&g.best>4*cfg.gap&&(t<.43-1.e-12||g.maxD<=10*cfg.want);
        return {t,err,focus,slope,L,...g,good};
    });
    let bad=h.filter(p=>!p.good).map(p=>p.t);
    const peak=f=>h.reduce((a,b)=>f(a)>f(b)?a:b);
    log("WALL_REAL",{stage,phases:2*A.length-1,sub,last:h.at(-1),worst:peak(p=>p.ball?1/p.ball:0),
        steep:peak(p=>p.focus),gap:peak(p=>-p.best),maxWrap:peak(p=>p.err).err,bad:bad.length,t:bad.slice(0,12)});
    return h;
}
function runW(){
    const fs=require("node:fs"),cfg=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
    const dest=process.argv[3];fs.mkdirSync(dest,{recursive:true});
    let base=trace(cfg,rows(cfg.frames+1,i=>i*.43/cfg.frames));
    let arr=chain(cfg,base,cfg.subdiv);
    let rep=judge(cfg,arr,"incoming",6);
    exportFile({cfg,arr,rep},"before",dest);
    let nums=[];
    for(let j=0;j<=cfg.rounds;j++){
        if(j>0){
            arr=chain(cfg,arr,2);
            rep=judge(cfg,arr,"predicted-"+j,7);
        }
        let n=0;
        for(let i=0;i<arr.length;i++){
            if(rep[i].good&&(!cfg.force||j>0))continue;
            let p=arr[i],{t,x}=p;
            if(cfg.prefit&&j===0)x=fix(cfg,t,x).x;
            arr[i]=pushWalls(cfg,t,x);
            n++;
        }
        nums.push(n);
        rep=judge(cfg,arr,"wall-"+j,10);
        log("WALL_PAID",{j,nums});
        exportFile({cfg,arr,rep},"wall-"+j,dest);
    }
    let full=reflect(arr,cfg);
    const small=full.filter((p,i)=>i%cfg.test_stride===0||i===full.length-1);
    log("WALL_NECK",sampleBridge(cfg,small));
    let start=full[0],real=check(cfg,start.t,start.x,18),diam=offsetCheck(cfg,start.t,start.x,cfg.want,14);
    log("WALL_START",{real,diam});
}
module.exports={walls,trueCheck,pushWalls,judge,sampleBridge,reflect,interior};
if(require.main===module)runW();
