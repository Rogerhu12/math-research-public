'use strict';
// Exact rational arithmetic. All entries used for norm bounds are nonnegative.
function gcd(a,b) { a=a<0n?-a:a; b=b<0n?-b:b; while (b) [a,b]=[b,a%b]; return a||1n; }
function Q(a,b=1n) { a=BigInt(a);b=BigInt(b); if (b<0n){a=-a;b=-b;} if (!b) throw Error('zero denominator'); const d=gcd(a,b);return [a/d,b/d]; }
const add=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const sub=(x,y)=>Q(x[0]*y[1]-y[0]*x[1],x[1]*y[1]);
const mul=(x,y)=>Q(x[0]*y[0],x[1]*y[1]);
const div=(x,y)=>Q(x[0]*y[1],x[1]*y[0]);
const sq=x=>mul(x,x),cu=x=>mul(x,sq(x)),abs=x=>Q(x[0]<0n?-x[0]:x[0],x[1]);
const lt=(x,y)=>x[0]*y[1]<x[1]*y[0],max=(x,y)=>lt(x,y)?y:x;
const sum=(...xs)=>xs.reduce(add,Q(0)),prod=(...xs)=>xs.reduce(mul,Q(1));
function check(x,y,name) {if (!lt(x,y)) throw Error(name);}
function up(x) {const scale=10n**15n,n=(x[0]*scale+x[1]-1n)/x[1];return Number(n)/1e15;}
const one=Q(1),two=Q(2),r0=Q(51,50),rc=Q(101,100),inner=Q(31,10000),outer=Q(99,10000),width=sub(outer,inner);
const d=Q(33,32000000),k0=Q(100049,100000),lmin=Q(312,10000),lmax=Q(313,10000),wmin=Q(99987,100000);
const ell=Q(1,64),ep=mul(Q(3),ell),z2=sq(ell);
const U=mul(ell,add(Q(10),mul(two,sq(ep))));
const Ud=mul(ep,add(Q(8),mul(Q(30),z2)));
const logw=div(prod(Q(10),ell,ep),sq(wmin));
const db=prod(sq(div(k0,wmin)),div(add(Ud,prod(Q(3),U,logw)),mul(sq(wmin),lmin)));
check(db,Q(123,10),'ruling slope derivative');
const beta=mul(Q(123,10),Q(1,50)),gap=sub(sq(r0),sq(sub(rc,outer)));
const disc=sub(sq(r0),mul(add(one,sq(beta)),gap));
check(sq(Q(997,1000)),disc,'local material radial root');
const along=div(gap,add(r0,Q(997,1000)));
check(along,Q(1,50),'local ruling line magnitude');
const displacement=div(mul(beta,along),sub(r0,along));
check(displacement,Q(1,200),'polar angle change on enclosing ruling');
const angle=Q(1,100);
check(outer,prod(rc,sub(angle,div(cu(angle),Q(6)))),'material disk angular span');
const jac=sub(r0,prod(along,sum(one,db,sq(beta))));
const kap=div(mul(lmax,add(one,sq(beta))),jac);
const k=Q(45,1000);
check(kap,k,'original rolled patch second form');
function step(x){return mul(cu(x),sum(Q(10),mul(Q(-15),x),mul(Q(6),sq(x))));}
function run(panels=2048) {
    const mp=Q(panels);let K=Q(0), D=Q(0), H=Q(0), G=Q(0);
    for(let i=0;i<panels;i++){
        const a=div(Q(i),mp),b=div(Q(i+1),mp),r=sum(inner,mul(width,b)),rlo=sum(inner,mul(width,a));
        const cut=sub(one,step(a));
        const dc=div(prod(Q(30),sq(b),sq(sub(one,a))),width);
        const ddc=max(div(dc,rlo),div(prod(Q(60),b,sub(one,a),max(abs(sub(one,mul(two,a))),abs(sub(one,mul(two,b))))),sq(width)));
        const v=add(div(mul(k,sq(r)),two),d);
        const J=sum(prod(cut,k,r),mul(dc,v));
        const Jxy=sum(div(prod(cut,sq(k),sq(r)),two),div(prod(dc,sq(k),cu(r)),Q(6)));
        const Hess=sum(mul(cut,k),prod(two,dc,k,r),mul(ddc,v));
        D=max(D,J);H=max(H,Hess);G=max(G,add(mul(two,Jxy),sq(J)));
        K=max(K,div(Hess,sq(sub(one,J))));
    }
    const tiny=Q(1,1000);
    check(sum(mul(k,inner),Q(49,100000),mul(Q(1,10000000),k)),tiny,'marked derivative');
    check(D,tiny,'transition derivative');
    const maxNormals=div(tiny,sub(one,tiny)),rhoLow=Q(999,1000),rhoHigh=Q(1021,1000);
    const maxWorld=sum(div(prod(k,sq(outer)),two),d,Q(1,10000000));
    check(outer,sub(rc,one),'patch inside static material annulus');
    const height=mul(Q(5,4),sum(one,Q(-9,200),div(mul(two,sq(Q(9,200))),Q(7))));
    check(Q(119,100),sub(height,maxWorld),'lower height');
    check(add(height,maxWorld),Q(121,100),'upper height');
    check(maxWorld,Q(4,1000000),'world displacement');
    check(rhoLow,sub(sub(rc,outer),maxWorld),'cylindrical radius');
    check(add(add(rc,outer),maxWorld),rhoHigh,'maximum cylindrical radius');
    const rad=Q(59,160),R=Q(69,80);
    const Wn=sub(mul(Q(119,100),sub(one,sq(maxNormals))),mul(sub(rhoHigh,R),maxNormals));
    const offset=div(prod(R,sq(rhoHigh),sq(maxNormals)),cu(sub(rhoLow,rad)));
    check(Q(118,100),Wn,'support');
    check(offset,Q(1,10000),'normal offset');
    check(sum(sq(rhoHigh),sq(Q(121,100))),Q(251,100),'squared norm cap');
    check(G,Q(60,100000000),'transition Gram');
    check(K,Q(44,100),'transition curvature');
    // Inside the plateau the position is a rigid motion of the R446 B=0 marked disk.
    const coreCap=Q(200,81);
    check(mul(rad,coreCap),one,'marked curvature budget');
    return {stage:'four-local-Frenet-marks',radial_cut_cells:panels,max_patch_absolute_bare_curvature:up(kap),
            blend_relative_Gram_upper:up(G),blend_derivative_upper:up(D),blend_hessian_upper:up(H),
            blend_curvature_upper:up(K),marked_normal_tube_radius:'81/200 (R446, B=0) for curvature only',
            normal_slope_upper:up(maxNormals),offset_upper:up(offset),support_lower:'1.18',
            endpoint_chord_change:'33/16000000',patch_norm_squared_upper:'2.51'};
}
if(typeof module!=='undefined')module.exports={run};
if(typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(run()));
