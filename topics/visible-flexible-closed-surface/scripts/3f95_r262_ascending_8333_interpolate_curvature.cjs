'use strict';
// The 8333 consumer uses raw matrices |N| (K*I +/- II); their
// determinants have quadratic leading coefficient |N|^4.
const canonical='045e7d5425d926a5ab8db3862def35bcf60fa73020f8a2becb5e3b92912a031e';
const old='3db2f384edf220a3949ca032193994729961b63b47442660aa02998b0abc4590';
const f='8333366613f6b9b4ffdd6b7effcf2aafea75a77fb979e1650b071aaefe554dec';
const coef='4465d6609e10d66ef1934dbfe9658969fa2c43d2ceb707fb4945609913773ea0';
const base='c4b3713f461de59034b6744fb7197f5af6de70c003b0f6a045341896adf3a36d';
function evaluate(m){
 const ep=dec(.0000001866),h=dec(.0049),H=dec(.00491);
 const fMax=dec(1.102),metricMin=sub(one,ep);
 const C=(...terms)=>terms.reduce(plus,zero),prod=(...v)=>v.reduce(mul,one);
 const length=(...v)=>root(C(...v.map(sq)));
 const onePlus=plus(one,ep),den=root(metricMin);
 const x=div(point(17),point(1024)),x2=sq(x),x3=mul(x,x2);
 // R358's exact .418 data have f<1.001, f'<.005 and mu<.701.
 // The remaining arc has mu*(s-.418)<.441; geometric series bound cosh/sinh.
 const w=dec(.441),ch=div(one,sub(one,div(sq(w),point(2))));
 const sh=div(w,sub(one,div(sq(w),point(6))));
 const fp=C(prod(dec(.701),dec(1.001),sh),mul(dec(.005),ch));
 const fSquarePrime=prod(point(2),fMax,fp);
 const fSquareSecond=C(mul(point(2),sq(fp)),prod(point(2),dec(.49),sq(fMax)));
 if(fSquarePrime[1]>=.75||fSquareSecond[1]>=1.6)throw Error('Profile derivative enclosure failed');
 const dv=div(prod(point(128),ep),h);
 const ef=div(prod(point(162),ep,fMax),h);
 const eu=mul(point(5762),ep);
 const dg=C(fSquarePrime,div(prod(point(200),C(mul(ep,sq(fMax)),div(mul(fSquareSecond,sq(H)),point(8)))),h));
 const qA=div(length(half(dv),C(ef,half(eu))),den);
 const qB=div(length(half(eu),half(dg)),den);
 const A=length(qA,prod(dec(8.64),onePlus)),B=length(qB,prod(dec(8.64),onePlus,fMax));
 const Au=mul(point(2881),A),Vu=mul(fMax,root(onePlus));
 if(!(dv[1]<.005&&ef[1]<.007&&eu[1]<.00108&&dg[1]<.96&&A[1]<8.65&&B[1]<9.6&&Au[1]<24922))throw Error('R358 point-jet enclosure failed');
 // Right exact rotational jet and the complete .0002 end germ.
 const cutoff=dec(.07),q=sub(one,cutoff),qx=mul(q,sub(one,q)),dx=sub(one,mul(point(2),q));
 const rr=prod(point(30),dec(.6),sq(qx)),rp=prod(point(60),dec(.6),qx,dx);
 const zz=prod(dx,plus(one,mul(point(2),qx))),zp=prod(point(12),qx);
 const rightV=length(rr,zz),rightA=length(rp,zp);
 const qg=[dec(.93)[0],dec(.930201)[1]],xg=mul(qg,sub(one,qg));
 const vGerm=length(prod(point(30),dec(.6),sq(xg)),prod(sub(one,mul(point(2),qg)),plus(one,mul(point(2),xg))));
 if(!(rightV[1]<1&&rightA[1]<2.2&&rr[1]<.08&&Math.max(-rp[0],rp[1])<2.1&&vGerm[1]<1))throw Error('Right cuff/germ enclosure failed');
 // The exact bare Hermite interpolant on all potentially unreached leaves.
 const L=[dec(.408)[0],dec(.41)[1]],dp=C(dec(1.544347),dec(1.70));
 const V=C(rightV,div(prod(point(30),x2,dp),L),prod(point(12),x2,root(onePlus)),
           prod(dec(1.5),L,x2,A),prod(L,x,rightA));
 const U=C(dec(1.05),prod(point(10),x3,C(Vu,dec(1.05))),prod(point(4),L,x3,B),
           prod(point(.5),sq(L),x3,Au),prod(L,x,rr),prod(point(.5),sq(L),x2,dec(2.1)));
 const area4=sq(sq(prod(plus(one,dec(.031384)),V,U)));
 if(!(V[1]<1.086&&U[1]<1.061&&area4[1]<2))throw Error('Bare target and 8333 physical area do not have the required upper envelope');
 // dec covers the two binary threshold literals, including the lower
 // nextafter neighbor used in the separate 9.41 run.
 const k0=dec(8.69),k=dec(9.34),k1=dec(9.41),t=div(sub(k,k0),sub(k1,k0));
 const linear=C(prod(sub(one,t),dec(-.432)),prod(t,point(m)));
 const determinant=sub(linear,prod(sub(k,k0),sub(k1,k),area4));
 return {source_h:[h[0],H[1]],R358_Es:dv[1],R358_Fs:ef[1],R358_Eu:eu[1],R358_Gs:dg[1],
   left_A:A[1],left_B:B[1],left_Au:Au[1],bare_V:V[1],bare_U:U[1],area4_upper:area4[1],
   determinant_lower:determinant[0],diagonal_lower:linear[0],
   proves_934:determinant[0]>0&&linear[0]>0&&m>0};
}
function build(original,hash,receipt){
 if(hash(original)!==canonical)throw Error('Different directed arithmetic');
 if(receipt.original_full_receipt!==old||receipt.physical!==f||receipt.coefficient!==coef||receipt.base!==base||
    receipt.threshold!==9.41||receipt.failed!==0||receipt.depth14_units!==512||receipt.angular_halfsector!==4096||
    receipt.original_R358_span!==344||receipt.frame!=='5a642b771439799ec13dd279145de1e8d599dee6639d6c8418de88575f2ad304'||
    !(receipt.minimum_sylvester>0))throw Error('A complete actual 8333 terminal-span proof is required');
 const core=original.split("if(typeof require==='function' && require.main===module){")[0];
 return new Function('m',core+'\nreturn ('+evaluate.toString()+')(m);')(receipt.minimum_sylvester);
}
module.exports={build,evaluate};
if(typeof require!=='undefined'&&require.main===module){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const r=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),raw=fs.readFileSync(path.join(__dirname,'2ecf-adjacent-low-ports-directed-geometry.cjs'),'utf8');
 console.log(JSON.stringify(build(raw,s=>crypto.createHash('sha256').update(s).digest('hex'),r)));
}
