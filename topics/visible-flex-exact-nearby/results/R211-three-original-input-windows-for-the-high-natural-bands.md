# R211. Three orthogonal original-input windows for the two high natural bands

For the actual ASQ28 projected local terminal Ai source, the natural bands \(1024{:}4096\), \(4097{:}2^{20}\) and the infinite remainder together cost **less than \(1.151452957\)**. The first two separate contributions are \(<.859975123\) and \(<.276477835\). R209's finite band therefore gives the current upper \(7.386493595744+1.151452957=8.537946552744\), still above \(5.5\). All gains act on the actual projected physical waist. The proof receives the unchanged complete R188 pre-\(J\) terminals.

## A complete signed-divisor screen on the original input

Use the original model \(g_k=[4k|\cos\theta_k+\mu\sin\theta_k/(8k)|]^{-1}\), \(\theta_k=2k\omega+\pi/4\), on both signs per ordinary real line. This is exactly the signed denominator of the restored OT model; the all-frequency continuation and its infinite bound are [ASQ16.1](R149-supplement-actual-all-frequency-primitive-and-single-physical-gate.md). The [original angular carrier](../notes/original_alpha_carrier_ci/run-45914639857-1/actual-original-alpha-carrier.json) contains the exact rotation ball and the two signed endpoints of \(\mu\); its full SHA256 is 7ae6a9ad0c5d142250548e5c72d371b39e3685796ee3e38484ca3fbf0eadd68c. Set \(L=2^{20}\). The new bounds are
\[
 \sup_{97\le k\le L,\ k\ne190}g_k<.317,\qquad
 \sup_{k>L}g_k/(4k)^{1/3}<.001505 .
\]
Also \(g_{190}<.573\) by ASQ15.3. Here every index is an original input index.

The [integer checker](../scripts/fourfold_codazzi_high_natural_original_divisor_screen.py) uses \(D=10^{30}\), \(W=\lfloor D\omega\rfloor\), \(P=\lfloor D\pi\rfloor\), and \(A=4D\). It checks the first floor on the entire original ball, the second by the alternating series in Machin's identity, and \(|\mu-\mu_0|<.00004\), \(\mu_0=-73.913325\), on the entire endpoint enclosure. Put \(v=8kW-P\), \(m=\lfloor(v+2P)/(4P)\rfloor\), \(t=(v-4mP)/A\). The true displacement \(r=2k\omega-(m+1/4)\pi\) satisfies \(|r-t|\le E=3(k+1)/D\), since \(|m|\le k\). The distance of the true angle to the nearest pole is also bounded below by \(|t|-E\): apply the same approximation to its own nearest \(m'\), for which \(|m'|\le k\), and use the minimality of the approximate residue. The distance to that nearest pole is at most \(\pi/2\). Thus the true inverse primitive divisor is at least \((8/\pi)k(|t|-E)-37\), by the chord bound for sine and \(|\mu|<74\).

For \(97\le k\le L\), rejecting \(5k(|t|-E)>82\) gives an inverse primitive divisor \(>4\). For each of the 93 remaining integers put \(V=|t|+E\). Up to the common sign, the true denominator times \(4k\) is \(-4k\sin r+(\mu/2)\cos r\). Its absolute value differs from \(|-4kt+\mu_0/2|\) by at most
\[
 4kE+4kV^3/6+74V^2/4+.00002 .
\]
Rational lower endpoints exceed \(1/.317\) except at \(k=190\), whose rational upper endpoint is below that threshold. The inequalities come from the full true signed model.

For \(L<k<2^{34}\), every \(k\) with \(k(|t|-E)>20\) has inverse primitive divisor \(>13\), which suffices after the additional cube-root weight. The checker visits every other integer as follows. For each of the 262128 consecutive blocks \([a,b)\) of length at most 65536, sort once the residues \(8Wj\bmod 4P\) for its possible offsets \(0\le j<65536\). All potentially needed offsets have circular distance at most \(\lceil20A/a\rceil+12(b+1)\) from \(P-8Wa\bmod 4P\). Closed endpoint binary searches, including both parts of each wrapped interval, obtain 123 candidates after the last block's range cutoff. The preceding signed trigonometric estimate gives positive integer-scaled lower \(l\) in units \(U^{-1}\), \(U=6000000A^3\). Every candidate passes
\[
 (10^6 U)^3<4k(1505l)^3 .
\]
The independent ASQ16 infinite estimate \(g_k\le3/5\) applies to every \(k\ge2^{34}\) and gives the same weighted upper. This accounts for all original input integers. The screen proves new thresholds directly; it does not execute the old congruence/candidate computation.

## Ordered right action

Use [ASQ28.1--7](R149-supplement-natural-frequency-reception-before-the-waist-readout.md). Write \(P=P_{\ge97}\), \(Q=P_{\ge1024}\), \(I=\partial_\phi^{-1}P_{\ne0}\), \(f=I\bar G P u\) and \(B=Id-I\mathcal T_\alpha\). The exact compensated primitive is \(IC^{-1}A\bar G P=ZB I\bar G P\), where the true same-sign inverse composition \(R_s\) obeys \(\|P(Z-R_s)\|<.000053\). The full true input to the local physical source is \(\Lambda_+^{-1}T_F^{-1}P C^{-1}A\bar G P\). Because \(T_F-Id=QM_{F_*}IQ\), \(T_F\) and its inverse commute with \(Q\). In particular \(P_D T_F^{-1}P=P_D T_F^{-1}Q\) for every band \(D\subset[N,\infty)\), \(N\ge1024\). The individual band projection \(P_D\) stays **after** this complete inverse.

For original \(k=190\), first insert \(Q\) using this identity. The wrong-sign correction in \(Q Z B\) costs \(.000053(1+1.43/4)\) before the original \(g_{190}\). On each of the two original signs, shift the Fourier integral for \(Q R_s e_{\pm190}\) to the true \(1/256\) strip of ASQ28.3, on which \(\operatorname{Re}p'\le1.1\). The modulus on natural output \(j\ge1024\) is at most \(\exp[-(j-1.1\cdot190)/64]\). The two same-sign blocks have orthogonal range and domain. Taking the square sum for one sign gives
\[
 \frac{e^{-815/64}}{\sqrt{1-e^{-1/32}}}.
\]
The remaining \(Q R_s I\mathcal T_\alpha\) term costs \(\sqrt{\sup p'}\,1.43/4096<1.013(1.43)/4096\). Indeed the derivative of \((Ih)\circ p\) has \(L^2\) norm at most \(\sqrt{\sup p'}\|h\|_2\) by a real change of variable; differentiating commutes with the sign projectors and the final \(Q\). Here the true real bound is the one used in ASQ28.5. Summing the three terms times \(.573\) gives a strict intermediate \(\dot H^{-1}\) upper \(c_1=.000254\). In the arithmetic test \(1/\sqrt{1-e^{-1/32}}\le\sqrt{33}<5.745\), and the degree-60 positive Taylor sum bounds \(e^{815/64}\) below.

For \(97\le k\le L,\ k\ne190\), the complete original first and second primitives have norms \(<.317\) and \(<.317/388\). Applying the proof of [ASQ15.3](R149-supplement-entire-ordinary-waist-complement-from-two-actual-frequency-windows.md) on this input yields \(c_2=1.11(.317)(1+1.43/388)\) for the intermediate \(\dot H^{-1}\) norm. The additional projection \(Q\) contracts. On both of these input subspaces the full \(T_F^{-1}\) costs \(1.048\) in that homogeneous norm, followed by the actual \(P_D\) Sobolev gain \((4N)^{-1/3}\). On \(k>L\) the complete original \(\bar G\) on \(H^{-4/3}\) costs \(<.001505\), since \(\Lambda_k^{-4/3}/|q_k|\le g_k/(4k)^{1/3}\). On this support the true \(A\) has bound \(1.001\); \(C^{-1}\) costs \(5/2\), each projection is contractive and the full \(T_F^{-1}\) costs \(1.061\) in this norm. Put \(c_3=1.061(5/2)(1.001)(.001505)\).

The split into original \(190\), the other \(97{:}L\), and the whole \(>L\) is orthogonal before any right action. Cauchy--Schwarz and the true common scalar inverse therefore give the full right fee
\[
 U_N=10.611\sqrt{\{1.048(4N)^{-1/3}\}^2(c_1^2+c_2^2)+c_3^2}.
\]
After the genuine negative evolution the two output terms may align; add their norms. [R188](R188-actual-physical-leakage-of-both-GLW-natural-bands.md) supplies the actual pre-\(J\) source integrals \(B_1<.85397203137024,\ B_2<.42812090371085\). The whole true physical projection fees per such source are \(G_1=4.028426+.178(.080612)\) by [R206](R206-projected-strong-low-tail-of-the-high-natural-bands.md), and \(G_2=4.028027+8.553825(2.79\,10^{-10})\) by R188. Thus \(U_{1024}B_1G_1+U_{4097}B_2G_2+.015<1.151452957\), with the original independent infinite-natural charge paid once. The checker uses upward rational square and cube roots for this last comparison. All narrower inputs in this proof occur before the complete natural right normalization. Neither natural cutoff was used as a physical Fourier support assumption.
