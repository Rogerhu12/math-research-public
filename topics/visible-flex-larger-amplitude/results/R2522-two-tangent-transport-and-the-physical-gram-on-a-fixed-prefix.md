# R2522. Transport of two tangential components and the actual nonlinear Gram on the waist prefix

Keep the original R2151 maps, angles, times and initial metric. For $P=P_t$ use the two covariant components $u_i=V\cdot P_i$ of a world correction. Apply the R2515 evolution with zero tangential trace at the waist and
$$
 S=g_0-g_t-dV_{\rm old}^TdV_{\rm old}.
$$
In particular the angular equation recovers the normal value $h=(\partial_q u_q-\Gamma_{qq}^iu_i-S_{qq}/2)/B_{qq}$. Recombine using the dual frame and the unit normal. Starting from zero correction do three solves, recomputing the quadratic term from the preceding spline. In all three, keep the exact same linearization at $P$. This is a numerical propagation across regions of varying type. The analytical saddle hypothesis of R2515 need not hold from the waist.

Use filtered periodic Fourier stages with angular cutoff $\lfloor n/3\rfloor$, RK4 in $x$, the original radial knots and equal subdivisions of each. At each radial node project the world positions onto the two meridian reflection symmetries. On the waist set the vertical increment to zero. Interpolate the correction by cubic splines with zero first derivative of horizontal coordinates and zero second derivative of the vertical coordinate at zero, not-a-knot at the far edge. Add this $C^2$ field to $P_t$. On the two prefixes take the maximum through the first probe at or beyond the stated depth. Check .161, .507, .893 of each radial substep and $n+23$ angles at shift .389, recomputing the full physical relative spectral norm. Each entry is the measured peak in ppb at 1.6 / 1.7.

Time|336 × 4|600 × 8|864 × 14
---:|---:|---:|---:
7/512|.762431/.762431|.001218/.001218|.003639/.003639
.25|.251783/.266007|.000944/.000944|.001184/.001184
.75|1.458645/1.458645|.004660/.005882|.001372/.023119
1|8.243128/8.243128|.036892/.036892|.001845/.124696

The finest maximum over four times through 1.6 is below .003640 ppb, but the first two times regress on that grid. At time one the peak through 1.7 increases by more than a factor of three from the medium to the fine grid. Neither the complementary surface nor all intervening clocks are included.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/08f3fb4af3daf6b68c6933d178f781e555230046/.github/workflows/larger-6b811939-initial-tangential-data-through-the-whole-saddle.yml) · [Public run 48945265220](https://github.com/Rogerhu12/math-research-public/actions/runs/48945265220). Each level has four parts in table row order. The fields are part, position NPZ SHA-256, artifact and ZIP SHA-256.

~~~text
0 8bd4a929bcc78f9b87d5e814a73555f663477079e69da3a90522620d80daa4f1 16605095279 0753b80155c6c3766d081a82cb21164c52a604f462d93f87d45ec4b1bb890daf
1 ec7ca2b4b238833fa1977b4612795d6a32bfe141632461cca07536107db6b920 16603974713 c62f20bed711691264da3a0bae414283cc6080a289ad7c1d40d6f56c78bb9412
2 af65e83e81fff58ddf6ff4177f48111d7a7a58b93bec46b15439e885f8b4ebca 16605035606 4c8669fdfe88492d06c3c065993790ea50f330fa86d54c54cb599efb201bc05f
3 91a9b79f080564fd5633da1f0e268cace545bac1777a6da4de367f93816e4658 16604499349 62b57d4e1e63895ba8308f8ffa55d8af3bd2caf056e598599c4980f7e7fbd7f9
4 ede7a0724f2804eefaeef31f58bc498edc70b671367b2cd3f5b2c9eede82991b 16605205690 6f2a6d8e20d8dfda2053cb3e7806f98ad72e50b64b5579f54f639936542a367a
5 d4f6f4a105ce821f9e8f2fcd5075003c45dde22cbc20e3ebea7ba9e46a77e516 16605460646 752b959b96ed6e2c876ac3b273d91630549602064969106ee7c85025b9fbd640
6 5aac08499770abe1d01a61f4486a9c4fd25e49ef2ac0c641243cda7f5e263720 16604633346 1435ffa9a7c2010b28eaa5e4252d893030f81b7d4443ff105b78258d1c49ffb2
7 cb083b5054fd2adfa7f22247dd490612acebaff0b5cd01fe4bf7e19f3f0689e7 16604916833 0692a0ea40c7f673879dc1536a0c5c40f1a61ae02f137f1496ab163c5e1fabc2
8 65181d0975a00f13cc9757cc1dad90f1078d02a2c23ca8e110f537e7b7ed57b1 16604668973 22c6cd9dfb05e3c293638ce1f4e493fa765f3cf7383ff81ddb3f3214e6a71a21
9 1edb1d94fd9461cad49233312ee54c3405e82d9adca72e67b3ad5e5c57d5d124 16604997653 6a5ec271da611528889d505c7dc0b258edd5804ff2229bb4beade58899dccd5b
10 30871ee4cd7940fa1ce44440d38a0b791551358be71ca41da5f07c3be1c3c079 16604966896 016881273f3f18121623d37511033060f870963269cfd92e7358ddfa5fd13b15
11 ae8eb8c634f10621a22538cd5139d87befd24d407b2c4aac877ea35bcc409f29 16605071829 9a421427ad737649807eba6cc167b292c2a08414578b9c1fa94bb54d4066fcc0
~~~
