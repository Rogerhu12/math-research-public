# All ordered insertions in the actual northern relative Cayley form

The actual northern two-temporal Jost-versus-plane correction remains strictly negative after every ordered insertion is included, on each common high Fourier mask. The comparison uses the complete physical potential, the true inward clock, both angular signs, both temporal carriers, and the original one-sided material seams.

For any Fourier mask \(P\) supported on \(|j|\ge J\), the exact relative propagator and the selfadjoint form defined below satisfy
\[
 E\,\mathfrak C(V_1^{-1}V_a)\,E\preceq-\widetilde m_J I .
 \tag{1}
\]

| Minimum order | Previously proved complete physical first-insertion margin | Full higher-order and Cayley charge | Retained margin \(\widetilde m_J\) |
|---:|---:|---:|---:|
| \(2^{22}\) | .1056 | .000479 | .1051 |
| \(2^{24}\) | 1.2547 | .000191 | 1.2545 |
| \(2^{26}\) | 1.6959 | .000076 | 1.6958 |

The masks in the two compared propagators are identical and remain in place at every intermediate insertion. Thus (1) is an exact high-mask propagation statement. Returning paths through excluded lower angular orders and the original two-end boundary matching remain separate parts of the full problem. In particular, (1) does not assert an inverse for that boundary problem.

## 1. Exact propagators and the sign convention

All coefficient data are the ones in [the complete physical northern first insertion](2026-12-09-e68bc6c3-R624-complete-physical-northern-first-insertion.md), proved at commit 7032d706ca88393d427cbe2985d21a44d30211d3. The common inward collar is
\[
 0<s\le s_0=.0000038249.
\]
Write \(D=P|{-i\partial_u}|P\), \(\mathcal D=\operatorname{diag}(D,D)\), and \(\Sigma=\operatorname{diag}(1,-1)\). The actual positive Wronskian diagonal \(\mathcal W\) satisfies
\[
 \mathcal W\ge6\mathcal D ;
 \tag{2}
\]
the bound and temporal convention are those of [R630](../results/R630-a-two-temporal-buffer-for-the-complete-physical-negative-wave.md). In particular the carrier is \(\rho|j|\), including for negative angular orders.

Let \(\mathcal H_a(s)\) be the two-carrier true finite-interval Jost map, and let \(\mathcal H_1(s)\) have amplitudes one. The incident material foot is the same \(u_i=x-3s\) in all four temporal blocks. The fixed northern root phase has already been removed by its unitary Fourier diagonal. With the complete real physical potential \(U\), define
\[
 M_a(s)=\mathcal H_a(s)^*M_{U(s)}\mathcal H_a(s),\qquad
 M_1(s)=\mathcal H_1(s)^*M_{U(s)}\mathcal H_1(s),
\]
\[
 G_\sigma(s)=i\Sigma\mathcal W^{-1/2}
 M_\sigma(s)\mathcal W^{-1/2},\qquad
 V_\sigma'=G_\sigma V_\sigma,\quad V_\sigma(0)=I .
 \tag{3}
\]
The angular compressions at intermediate insertions are the fixed mask \(P\). No commutation of a physical multiplier with that mask is assumed.

Both \(M_\sigma\) are selfadjoint. Therefore \(G_\sigma^*\Sigma+\Sigma G_\sigma=0\), and
\[
 V_\sigma^*\Sigma V_\sigma=\Sigma,\qquad
 K=V_1(s_0)^{-1}V_a(s_0),\quad K^*\Sigma K=\Sigma .
 \tag{4}
\]
These propagators preserve the indefinite temporal form. Ordinary unitarity is not used.

Put \(Z=K-I\), \(\gamma=1/6\), and
\[
 E=\mathcal W^{1/2}\mathcal D^\gamma,\qquad
 \mathfrak C(K)=-2i\Sigma(K-I)(K+I)^{-1}.
 \tag{5}
\]
When \(K+I\) is invertible, (4) implies that (5) is selfadjoint: \(B=(K-I)(K+I)^{-1}\) obeys \(B^*\Sigma=-\Sigma B\). The sign in (5) is fixed by \(G=i\Sigma A\); its first term is \(+A\).

Following \(V_a\) and then \(V_1^{-1}\) expresses \(K\) as a single ordered exponential on a concatenated interval. The second path has generator \(-G_1(s_0-s)\), with its genuine reversed ordering. Its first Dyson term is
\[
 Z_1=i\Sigma\mathcal W^{-1/2}\mathcal R_{\rm phys}
                   \mathcal W^{-1/2},
 \qquad
 \mathcal R_{\rm phys}=\int_0^{s_0}(M_a-M_1)\,ds .
 \tag{6}
\]
Consequently
\[
 E(-i\Sigma Z_1)E
   =\mathcal D^\gamma\mathcal R_{\rm phys}\mathcal D^\gamma .
 \tag{7}
\]
The earlier first-insertion theorem supplies exactly the three margins in the second column of (1).

## 2. Complete physical multiplier mass

The higher-order bound needs the two directed fractional multiplier norms as well as the ordinary norm. A bound on \(\int\|M_\sigma\|\) alone would not justify moving the unbounded outer weights in (7).

For the actual scalar multiplier use the already proved fixed-\(s\) estimate
\[
 \|D^{\pm\gamma}PM_fPD^{\mp\gamma}\|
 \le \|f\|_\infty+
 \frac{17}{60J}\left(\|f'_{\rm ac}\|_\infty+
                         \frac{\sum|\Delta f|}{2\pi}\right)
              +\frac5\pi\sum|\Delta f|.
 \tag{8}
\]
The negative-weight direction follows by adjunction for real \(f\). The last term includes both angular signs. The zero-mean compensation in the sawtooth decomposition is the displayed jump contribution inside the parentheses, and is retained.

Here are all inputs needed to integrate (8). They are the complete physical bounds of the preceding paper, not root-frozen substitutes. Let \(L(s)=\log(s_0/s)\), \(C_2=250/(.00056)^2\). The real and absolutely continuous angular bounds can be taken as
\[
 A(s)=57.232s^{-2/3}+.962s^{-1/3}
       +5650.007+3(2364)s^{1/3}+6540.1,
 \tag{9}
\]
\[
 B(s)=2364s^{-2/3}+B_F(s)+3C_2s^{1/3}+1008000000,
 \tag{10}
\]
where
\[
 \begin{split}
 B_F(s)=\frac{2.718282}{.00028}\big\{&
 .962s^{-1/3}(10.11+L(s)/3)\\
 &+5650(5.59+2L(s)/3)+.131\big\}
 +18s^{-1/3}+40000 .
 \end{split}
 \tag{11}
\]
The four parts are respectively the entire signed root density, its actual time/density difference, the actual incident-foot displacement, and the complete label-pole and sine terms. The root density includes the pure third radial derivative. All four temporal blocks use the same scalar \(U\).

For the actual northern seam put
\[
 T=2.502,\quad J_B=.00000193137,\quad
 d_*=1.43913,\quad a_b=.99452,\quad t_k=.00015109 .
\]
The exact seam coarea argument of the first-insertion paper, now with unit temporal weight, gives the total jump charge
\[
 {\cal J}_J\le
 \frac{T J_B s_0}{d_*^2a_b t_k}
       \left(15+\frac{17}{40J}\right).
 \tag{12}
\]
Indeed the same seam graph obeys \(|s_k'(u)|\le(3/2)T s_k(u)\), and \(\int_0^{2\pi}du=2\pi\). Multiplying by \(5/\pi+17/(120\pi J)\) gives (12), including the compensation in (8). Coarea retains all fixed-\(s\) intersections; no straight seam or analytic continuation through a material seam is assumed.

At \(J_0=2^{22}\), direct integration gives the strict outward bounds
\[
 \int_0^{s_0}A(s)\,ds<2.74,\quad
 \frac{17}{60J_0}\int_0^{s_0}B(s)\,ds<.0004,\quad
 {\cal J}_{J_0}<.000001 .
 \tag{13}
\]
In particular a single scalar function \(b_U(s)\) can dominate all three norms in (8) and the unweighted norm, with
\[
 \int_0^{s_0}b_U(s)\,ds<3 .
 \tag{14}
\]
This holds for every \(J\ge J_0\). The proof of (13) uses only
\[
 \int s^{-2/3}=3s_0^{1/3},\quad
 \int s^{-1/3}=\tfrac32s_0^{2/3},\quad
 \int s^{1/3}=\tfrac34s_0^{4/3},
\]
\[
 \int s^{-1/3}L(s)=\tfrac94s_0^{2/3},\qquad
 \int L(s)=s_0 ,
\]
with all integrals over \((0,s_0)\).

The carrier and amplitude diagonals commute with all angular weights. Since the actual amplitudes satisfy \(|a|<1.000001\), the two-carrier map has norm at most \(\sqrt2(1.000001)\). Hence one may use
\[
 \int b_a<2(1.000001)^2(3)<6.1,\qquad
 \int b_1<2(3)<6.1,
 \tag{15}
\]
where \(b_\sigma\) simultaneously bounds
\[
 \|M_\sigma\|,\quad
 \|\mathcal D^\gamma M_\sigma\mathcal D^{-\gamma}\|,\quad
 \|\mathcal D^{-\gamma} M_\sigma\mathcal D^\gamma\|.
\]
For the full concatenated path let \(B_*=\int b\). Equations (14)–(15) give
\[
 B_*<12.2 .
 \tag{16}
\]

## 3. An absolute norm for the complete first insertion

The previously established negative margins alone do not give an upper bound on the norm of that insertion. We also use the full Mellin multiplier estimate of [the two-temporal root reference](2026-12-09-e68bc6c3-R624-complete-two-temporal-root-reference.md).

Its constant matrix has norm \(C_P<2.126275\). Thus the whole infinite-reference principal term is bounded by
\[
 \frac{2.126275(57.232)}{3^{1/3}}.
\]
At \(J_0=2^{22}\) add its full angular error \(1.68(669100)/J_0\), the finite-collar tail
\[
 \frac{5C_H}{36(J_0s_0)^{2/3}},\qquad
 C_H=57.232+2364/J_0,
\]
and the true finite-beta replacement
\[
 6s_0^{1/3}(.59058)J_0^{-2/3}
          (2+.59058/J_0)C_H .
\]
Finally add the complete actual time/density, foot, seam, and label/sine charges
\[
 .174368+.001212+.000000830+.189191.
\]
The resulting bound is strictly below \(100\). Each error bound is nonincreasing for \(J\ge J_0\), so
\[
 \|\mathcal D^\gamma\mathcal R_{\rm phys}
                         \mathcal D^\gamma\|<N=100 .
 \tag{17}
\]
The signed first insertion and this separate absolute norm concern the identical full potential.

## 4. Every ordered insertion, with the outer weights retained

Set \(c=B_*/(6J)\). Equation (2) and the three norms in (15) give ordinary integrable generator norm at most \(c\), and therefore convergence of the whole ordered exponential. They also bound both \(E\)-similarities: explicitly
\[
 E^{-1}GE=i\Sigma\mathcal W^{-1}
        (\mathcal D^{-\gamma}M\mathcal D^\gamma),
\]
\[
 EGE^{-1}=i\Sigma
        (\mathcal D^\gamma M\mathcal D^{-\gamma})
              \mathcal W^{-1}.
 \tag{18}
\]
In particular the inverse needed in (5) exists, since
\(\|K-I\|\le e^c-1<1\).

For an ordered product of \(n\ge2\) generators, keep one middle factor
\[
 \|\mathcal D^\gamma\mathcal W^{-1}
                     \mathcal D^\gamma\|
 \le\frac1{6J^{2/3}}.
\]
Use the plus-directed multiplier norm to its left and the minus-directed norm to its right. Every other intervening \(\mathcal W^{-1}\) costs at most \(1/(6J)\). Factors \(\Sigma\) commute with the weights and have norm one, even though they need not commute with \(M\). It follows that
\[
 \|EG(t_n)\cdots G(t_1)E\|
 \le\frac{J^{-2/3}}6
       \left(\frac1{6J}\right)^{n-2}
       \prod_{i=1}^n b(t_i).
 \tag{19}
\]
This estimate includes the genuinely reversed second path.

The ordered scalar simplex integral is \(B_*^n/n!\). Sum all \(n\ge2\), using
\(1/n!\le1/[2(n-2)!]\), to obtain
\[
 \|E(-i\Sigma Z)E-
       \mathcal D^\gamma\mathcal R_{\rm phys}
                                  \mathcal D^\gamma\|
 \le\eta_J=\frac{B_*^2}{12J^{2/3}}e^{B_*/(6J)}.
 \tag{20}
\]
There is no finite truncation of the propagation in (20). Equations (19)–(20) are uniform on every finite mask and on finite Fourier test vectors. Integrable domination gives the infinite-mask propagators, and the weighted quadratic forms extend by the displayed bounded norms.

## 5. Exact Cayley remainder

Put \(H=EZE\). By (17) and (20), \(\|H\|\le N+\eta_J\). The bounded inverse weight has
\[
 \|E^{-2}\|\le\frac1{6J^{4/3}} .
\]
The precise weighted identity is
\[
 E\mathfrak C(K)E
  =-i\Sigma H\left(I+\tfrac12E^{-2}H\right)^{-1}.
 \tag{21}
\]
It follows first on finite masks by multiplication, and then on the full weighted form by the same norm limit. This order of the two factors matters.

The geometric series in (21) gives
\[
 \|E\mathfrak C(K)E-E(-i\Sigma Z)E\|
 \le
 \frac{(N+\eta_J)^2}
      {12J^{4/3}-(N+\eta_J)} .
 \tag{22}
\]
Combining (20)–(22) gives the exact all-ordered charge
\[
 \epsilon_J=
 \eta_J+
 \frac{(N+\eta_J)^2}{12J^{4/3}-(N+\eta_J)}.
 \tag{23}
\]
Its strict outward bounds are the third column of (1). Subtracting them from the already proved actual first-insertion margins proves (1).

The \(E\)-weights use the actual Wronskians. No upper comparison for \(\mathcal W\) and no replacement of those Wronskians by \(6|j|\) is required: (2) is used only in the inverse weights.

## 6. Exact verification and scope for the remaining work

The accompanying [standalone integer verifier](2026-12-09-e68bc6c3-R624-all-ordered-northern-relative-cayley.mjs) checks 19 strict rational gates. Its source is pinned at commit 8fd20b803d472179d58df3d57c3134b33e9ff42b. Every input decimal is exact. Square and cube roots use integer-power enclosures at denominator \(10^{45}\); the exponential uses a positive Taylor sum and its full geometric tail. No floating-point special-function value enters a gate. The inherited Mellin constant bound and all physical coefficient bounds are the ones already verified in the linked papers.

Both the indefinite-form Cayley identity and the weighted ordered-product estimate were independently checked. In particular the review explicitly checked the necessary directed multiplier norms, the reversed inverse path, the sign of (7), and the order in (21). These are the points where an unweighted propagation estimate would not suffice.

Before this continuation, root personally read the actual partial-checkout/pull receipt at 2026-12-09 12:00:20.165354 UTC, commit 449fe5a649d9c6eca916e415f8ab2fab73b1252c, run48227060959/job148279229418. The root and topic instruction blobs remained b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12.

The immediate output is the exact, selfadjoint, strictly negative relative Cayley form for the actual whole northern common collar on the same high mask. Applying it to the full physical propagation still has to keep the excluded-order returning histories, both true endpoint maps, and the remaining finite matching matrix. Those operators are not replaced by the sign of this local form.


The 19-gate source was subsequently checked at its exact blob in run48299774798/job148288641923; all gates passed, with SHA-256 696aa5eeb4bdc66fb462c3c4e75bc99ae9a1f6e22062b468623d005faeb6ed2f. That runner performed an actual pull at 12:16:06.329225 UTC, HEAD 78d4d5932694f8b70768b26a1953d089bbb8977b, with both instruction blobs unchanged. Before the buffered continuation below, root personally read the later actual pull at 12:22:51.556330 UTC, HEAD fdc8f10bef4bee017a019cac7d7873b826757c60, pure run48227060959/job148292772902. This pull followed the intervening external-main CAS rejection; both instruction blobs again matched.


## 7. A larger propagation space: all intermediate orders down to 4096

The observed angular space need not be the space retained between insertions. Let \(P_L\) be any Fourier mask with minimum absolute order \(L\), and let \(\Pi_J\le P_L\) have support in \(|j|\ge J\). Define \(V_{a,L},V_{1,L}\), \(K_L=V_{1,L}^{-1}V_{a,L}\), and \(E_L\) on the entire \(P_L\) space exactly as in (3)–(5). The following inequalities include **every intermediate order of \(P_L\)**, also the orders between \(L\) and \(J\):
\[
 \Pi_JE_L\mathfrak C(K_L)E_L\Pi_J
       \preceq-\widetilde m_{L,J}\Pi_J .
 \tag{24}
\]

| Intermediate minimum \(L\) | Observed minimum \(J\) | Whole higher-order and Cayley charge | Retained negative margin |
|---:|---:|---:|---:|
| \(2^{12}=4096\) | \(2^{24}\) | .54 | .7146 |
| \(2^{12}=4096\) | \(2^{26}\) | .54 | 1.1558 |
| \(2^{14}=16384\) | \(2^{22}\) | .0394 | .0661 |
| \(2^{14}=16384\) | \(2^{24}\) | .0394 | 1.2152 |
| \(2^{14}=16384\) | \(2^{26}\) | .0394 | 1.6564 |

Here the Cayley transform is formed before the final compression. A Cayley transform of a compressed propagator would not have this interpretation.

### The whole directed mass on \(P_L\)

For this extension use the universal actual amplitude bound \(|a|<1.24\) from R630, rather than the sharper high-order bound used in (15). Equations (9)–(12) hold at the new intermediate minimum \(L\). Put
\[
 {\cal A}=\int_0^{s_0}A(s)\,ds,\qquad
 {\cal B}=\int_0^{s_0}B(s)\,ds,\qquad
 M_L={\cal A}+\frac{17}{60L}{\cal B}+{\cal J}_L .
\]
The unrounded values are evaluated as exact rational root enclosures; for orientation they are \({\cal A}<2.732437\), \({\cal B}<5422.868\). These are integrals of the whole real multiplier and its absolutely continuous angular majorant; the original seam is the separate \({\cal J}_L\).

Both directed fractional norms and the ordinary norm of the concatenated generator have parent mass bounded by
\[
 B_L=2(1+1.24^2)M_L .
 \tag{25}
\]
The factor contains the Jost and plane paths, each with both temporal carriers. The strict directed bounds are
\[
 B_{4096}<15.8,\qquad B_{16384}<14.4 .
 \tag{26}
\]
No observed minimum \(J\) is substituted for \(L\) in these mass bounds.

### An absolute first-insertion bound on the whole propagation space

The same finite-beta approximation used in section 3 gives
\[
 |a_{n,\rho}(s)-1|
 \le\min\left(2.24,\frac{\delta}{|n|s}\right),
 \qquad\delta=.024 .
 \tag{27}
\]
Indeed \(|a|+1<2.24\), while the Bessel difference costs \(5/(216|n|s)\) and the finite-beta difference costs \(.59058/|n|\). Their numerator is at most \(5/216+.59058s_0<.024\). Both signs use this same bound.

For every positive \(s\), including when its maximizing frequency is outside \(P_L\),
\[
 \sup_{n\in P_L}|n|^{1/3}|a_{n,\rho}(s)-1|
 \le A_*s^{-1/3},\qquad
 A_*=(2.24^2\delta)^{1/3}.
 \tag{28}
\]
Using a supremum over all positive real frequencies only enlarges the right side. The full four-block difference is therefore bounded by \(4.48A_*s^{-1/3}\) times its directed scalar multiplier bound. This follows by splitting each product into its two amplitude differences; the two-by-two row factor is \(2(1+1.24)=4.48\).

The root-frozen part still uses its exact Mellin kernel, including all unequal angular orders. Its absolute norm on \(P_L\) is bounded by
\[
 \begin{split}
 N_{\rm root}(L)={}&
 \frac{2.126275(57.232)}{3^{1/3}}+\frac{1.68(669100)}L
 +\frac{5C_H(L)}{36(Ls_0)^{2/3}}\\
 &+6s_0^{1/3}(.59058)L^{-2/3}
                (2+.59058/L)C_H(L),\\
 &C_H(L)=57.232+2364/L .
 \end{split}
 \tag{29}
\]
Thus the potentially nonintegrable absolute root estimate near \(s=0\) is never used.

For the complete physical differences \(F\), the actual incident foot, and the label/sine terms, multiply their respective real and directed derivative bounds in (9)–(11) by (28). All resulting integrals are finite. The needed moments, with \(L_0(s)=\log(s_0/s)\), are
\[
 \begin{aligned}
 I_0&=\int_0^{s_0}A_*s^{-1/3}ds
                  =\tfrac32A_*s_0^{2/3},&
 I_1&=\int_0^{s_0}A_*s^{-2/3}ds
                  =3A_*s_0^{1/3},\\
 I_{0,\log}&=\tfrac94 A_*s_0^{2/3},&
 I_{1,\log}&=9A_*s_0^{1/3},&
 I_{\rm foot}&=A_*s_0 .
 \end{aligned}
 \tag{30}
\]
For example the full label/sine charge is at most
\(4.48[6540.1+17(1008000000)/(60L)]I_0\); its large angular derivative has not been omitted.

The original northern seam has the uniform positive lower clock
\[
 s_k\ge s_{k,-}
   =\tfrac23(1.43455)(.00015109)^{3/2}.
\]
Its entire additional first-insertion charge is at most
\[
 4.48A_*s_{k,-}^{-1/3}{\cal J}_L .
 \tag{31}
\]
This uses the same full coarea charge as (12), then takes an upper bound of the temporal amplitude weight on the seam. It does not assign the seam the high observed frequency \(J\).

Adding (29), all three continuous physical-difference charges from (30), and (31) gives
\[
 \|\mathcal D_L^{1/6}\mathcal R_{{\rm phys},L}
                       \mathcal D_L^{1/6}\|<N_L,\qquad
 N_{4096}=600,\quad N_{16384}=250 .
 \tag{32}
\]
These are bounds on the **whole** \(P_L\) operator, including its cross terms to the observed high orders.

### Ordered propagation followed by observation

Apply (19)–(23) to the whole \(P_L\) space, using \(B_L,N_L,L\):
\[
 \eta_L=\frac{B_L^2}{12L^{2/3}}e^{B_L/(6L)},\qquad
 \epsilon_L=\eta_L+
       \frac{(N_L+\eta_L)^2}{12L^{4/3}-(N_L+\eta_L)} .
 \tag{33}
\]
The ordinary and weighted Cayley denominators are positive. The exact bounds are
\[
 \epsilon_{4096}<.54,\qquad
 \epsilon_{16384}<.0394 .
 \tag{34}
\]
At this point all intermediate insertions, including every crossing between the observed high subspace and its complement inside \(P_L\), have been summed.

Only now compress with \(\Pi_J\). The first insertion has no intermediate angular projection, and all exterior weights are diagonal. Hence its high compression is exactly the previously proved first insertion at \(J\):
\[
 \Pi_J\mathcal D_L^{1/6}\mathcal R_{{\rm phys},L}
                         \mathcal D_L^{1/6}\Pi_J
       \preceq-m_J\Pi_J .
 \tag{35}
\]
Compression cannot enlarge the error norm \(\epsilon_L\). Subtract (34) from the original \(m_J\) to obtain every row of (24).

The [buffered standalone rational verifier](2026-12-09-e68bc6c3-R624-buffered-northern-relative-cayley.mjs) checks 23 strict gates, including the two full parent masses, the two whole first-insertion norms, both types of Cayley denominator, and all five observed margins. Its exact-source commit is 6b1a0df0bf4d68064ca57603110d39ac63a235bf. The expanded propagation-space argument and its constants were independently reviewed before this continuation was submitted.

This extends the actual local propagation to a much larger intermediate angular space. It still excludes orders below \(L\), and it still concerns the common optical collar. In particular the full-band material-slice propagator of R630 is not identified with this fixed-optical-time Galerkin operator. Using its returning-history estimate here requires the actual intervening leaf maps or a separate estimate for the omitted orders. The original two-boundary matching retains those terms.
