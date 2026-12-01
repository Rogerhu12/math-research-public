'use strict';
// Bounded floating-point replay for the original Ubuntu 26.04.1 runner,
// 20261122.9, Node 24.22.3. Only the sine/cosine medium-argument path
// is needed for the finite three-chart producer. All results are hashed.
// The following is adapted from fdlibm (http://www.netlib.org/fdlibm).
//
// ====================================================
// Copyright (C) 1993 by Sun Microsystems, Inc. All rights reserved.
//
// Developed at SunSoft, a Sun Microsystems, Inc. business.
// Permission to use, copy, modify, and distribute this
// software is freely granted, provided that this notice
// is preserved.
// ====================================================
//
// The original source code covered by the above license above has been
// modified significantly by Google Inc.
// Copyright 2016 the V8 project authors. All rights reserved.

function trigonometry(math) {
 const view=new DataView(new ArrayBuffer(8));
 const hi=x=>{view.setFloat64(0,x);return view.getInt32(0);};
 const join=(h,l)=>{view.setInt32(0,h);view.setUint32(4,l);return view.getFloat64(0);};
 const npio2_hw=[
      0x3FF921FB, 0x400921FB, 0x4012D97C, 0x401921FB, 0x401F6A7A, 0x4022D97C,
      0x4025FDBB, 0x402921FB, 0x402C463A, 0x402F6A7A, 0x4031475C, 0x4032D97C,
      0x40346B9C, 0x4035FDBB, 0x40378FDB, 0x403921FB, 0x403AB41B, 0x403C463A,
      0x403DD85A, 0x403F6A7A, 0x40407E4C, 0x4041475C, 0x4042106C, 0x4042D97C,
      0x4043A28C, 0x40446B9C, 0x404534AC, 0x4045FDBB, 0x4046C6CB, 0x40478FDB,
      0x404858EB, 0x404921FB,
  ];function rem(x,y){const
      
      half = 5.00000000000000000000e-01,
      
      invpio2 = 6.36619772367581382433e-01,
      pio2_1 = 1.57079632673412561417e+00,
      pio2_1t = 6.07710050650619224932e-11,
      pio2_2 = 6.07710050630396597660e-11,
      pio2_2t = 2.02226624879595063154e-21,
      pio2_3 = 2.02226624871116645580e-21,
      pio2_3t = 8.47842766036889956997e-32;

  let z, w, t, r, fn;

  let i, j, n, ix, hx;

  z = 0;
  hx=hi(x);
  ix = hx & 0x7FFFFFFF;
  if (ix <= 0x3FE921FB) {
    y[0] = x;
    y[1] = 0;
    return 0;
  }
  if (ix < 0x4002D97C) {
    if (hx > 0) {
      z = x - pio2_1;
      if (ix != 0x3FF921FB) {
        y[0] = z - pio2_1t;
        y[1] = (z - y[0]) - pio2_1t;
      } else {
        z -= pio2_2;
        y[0] = z - pio2_2t;
        y[1] = (z - y[0]) - pio2_2t;
      }
      return 1;
    } else {
      z = x + pio2_1;
      if (ix != 0x3FF921FB) {
        y[0] = z + pio2_1t;
        y[1] = (z - y[0]) + pio2_1t;
      } else {
        z += pio2_2;
        y[0] = z + pio2_2t;
        y[1] = (z - y[0]) + pio2_2t;
      }
      return -1;
    }
  }
  if (ix <= 0x413921FB) {
    t = Math.abs(x);
    n = Math.trunc(t * invpio2 + half);
    fn = n;
    r = t - fn * pio2_1;
    w = fn * pio2_1t;
    if (n < 32 && ix != npio2_hw[n - 1]) {
      y[0] = r - w;
    } else {
      let high;
      j = ix >> 20;
      y[0] = r - w;
      high=hi(y[0]);
      i = j - ((high >> 20) & 0x7FF);
      if (i > 16) {
        t = r;
        w = fn * pio2_2;
        r = t - w;
        w = fn * pio2_2t - ((t - r) - w);
        y[0] = r - w;
        high=hi(y[0]);
        i = j - ((high >> 20) & 0x7FF);
        if (i > 49) {
          t = r;
          w = fn * pio2_3;
          r = t - w;
          w = fn * pio2_3t - ((t - r) - w);
          y[0] = r - w;
        }
      }
    }
    y[1] = (r - y[0]) - w;
    if (hx < 0) {
      y[0] = -y[0];
      y[1] = -y[1];
      return -n;
    } else {
      return n;
    }
  }

  throw Error('very large angle');}
 function sinK(x,y,iy){
  const
      half = 5.00000000000000000000e-01,
      S1 = -1.66666666666666324348e-01,
      S2 = 8.33333333332248946124e-03,
      S3 = -1.98412698298579493134e-04,
      S4 = 2.75573137070700676789e-06,
      S5 = -2.50507602534068634195e-08,
      S6 = 1.58969099521155010221e-10;

  let z, r, v;
  let ix;
  ix=hi(x);
  ix &= 0x7FFFFFFF;
  if (ix < 0x3E400000) {
    if (Math.trunc(x) == 0) return x;
  }
  z = x * x;
  v = z * x;
  r = S2 + z * (S3 + z * (S4 + z * (S5 + z * S6)));
  if (iy == 0) {
    return x + v * (S1 + z * r);
  } else {
    return x - ((z * (half * y - v * r) - y) - v * S1);
  }
}
 function cosK(x,y){
  const
      one = 1.00000000000000000000e+00,
      C1 = 4.16666666666666019037e-02,
      C2 = -1.38888888888741095749e-03,
      C3 = 2.48015872894767294178e-05,
      C4 = -2.75573143513906633035e-07,
      C5 = 2.08757232129817482790e-09,
      C6 = -1.13596475577881948265e-11;

  let a, iz, z, r, qx;
  let ix;
  ix=hi(x);
  ix &= 0x7FFFFFFF;
  if (ix < 0x3E400000) {
    if (Math.trunc(x) == 0) return one;
  }
  z = x * x;
  r = z * (C1 + z * (C2 + z * (C3 + z * (C4 + z * (C5 + z * C6)))));
  if (ix < 0x3FD33333) {
    return one - (0.5 * z - (z * r - x * y));
  } else {
    if (ix > 0x3FE90000) {
      qx = 0.28125;
    } else {
      qx=join(ix - 0x00200000,0);
    }
    iz = 0.5 * z - qx;
    a = one - qx;
    return a - (iz - (z * r - x * y));
  }
}
 function both(x){const ix=hi(x)&0x7fffffff;if(ix<=0x3FE921FB)return [sinK(x,0,0),cosK(x,0)];
 const y=[0,0],n=rem(x,y)&3,s=sinK(y[0],y[1],1),c=cosK(y[0],y[1]);return [[s,c],[c,-s],[-s,-c],[-c,s]][n];}
 const cache=new Map();function get(x){if(!cache.has(x))cache.set(x,both(x));return cache.get(x);}
 math.sin=x=>get(x)[0];math.cos=x=>get(x)[1];return math;
}

function exponentialAndHypotenuse(m){
 const bits=new DataView(new ArrayBuffer(8)),hi=x=>{bits.setFloat64(0,x);return bits.getUint32(0);};
 const special=m.exp, priorHypotenuse=m.hypot;
 m.exp=function(x){const hx=hi(x)&0x7fffffff;if(hx>=0x40862e42||!Number.isFinite(x))return special(x);const s=x<0?1:0;
 let h=0,l=0,k=0;const H=.69314718036912381649,L=1.90821492927058770002e-10;
 if(hx>0x3fd62e42){if(hx<0x3ff0a2b2){if(x===1)return 2.718281828459045;h=x-(s?-H:H);l=s?-L:L;k=1-2*s;}
 else{k=Math.trunc(1.442695040888963387*x+(s?-.5:.5));h=x-k*H;l=k*L;}x=h-l;}
 else if(hx<0x3e300000)return 1+x;
 const t=x*x,c=x-t*(.166666666666666019037+t*(-.00277777777770155933842+t*(.0000661375632143793436117+t*(-.00000165339022054652515390+t*.0000000413813679705723846039))));
 return k===0?1-(x*c/(c-2)-x):(1-((l-x*c/(2-c))-h))*2**k;};
 m.hypot=function(...x){const a=x.map(Math.abs),max=Math.max(...a);if(!max)return 0;if(!Number.isFinite(max))return priorHypotenuse(...x);
 if(a.length<=3){let q=a.map(x=>(x/max)*(x/max));if(q.length<3)return Math.sqrt(q.reduce((a,b)=>a+b,0))*max;
 let p=q[0]+q[1],c=(p-q[0])-q[1];return Math.sqrt(p+(q[2]-c))*max;}
 let sum=0,c=0;for(const z of a){let t=z/max,w=t*t-c,p=sum+w;c=(p-sum)-w;sum=p;}return Math.sqrt(sum)*max;};return m;
}

function arithmetic(){
 const math=Object.create(Math);
 trigonometry(math);
 return exponentialAndHypotenuse(math);
}
module.exports={arithmetic};
