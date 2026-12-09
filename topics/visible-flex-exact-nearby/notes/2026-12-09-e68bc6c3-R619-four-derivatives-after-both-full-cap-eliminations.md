# Four derivatives after eliminating both complete physical cap graphs

At the explicit R607 lock all three [complete-cap finite reductions](2026-12-09-e68bc6c3-R617-whole-physical-cap-graphs-in-the-finite-matrix.md) have a four-derivative inverse on their infinite exterior. This includes the 91316-dimensional reduction with weak exterior inverse below 39.321250. Write \(D_j=\max(1,|j|)\), \(W=(1+2^{-120}D)^4\), \(\theta=2^{-440}\), and
\[
 g(D)=(1+\theta^2W^2)^{1/2}.
\]
For each of the three masks the raw inverse has \(g\)-weighted norm \(<51.091535\), and the compensated inverse has \(g\)-weighted norm \(<51.105\). In the single polynomial weight \((1+2^{-230}D)^4\) the compensated inverse has norm \(<819\). For the ordinary fourth-derivative conjugation by \(D^4\) the corresponding certified upper bound is \(2.3\,10^{260}\). The norm 819 belongs to the specified shifted polynomial. These estimates give quantitative regularity at the same field on the exterior of each finite problem. The finite matrix, the nonlinear estimates over a neighborhood, and the equations selecting a full closed zero still require their own bounds.

## Comparing the actual raw equations

Use the inward Frobenius conventions of R615 and R619, including the northern physical conormal subtraction and the two R518 exterior halfweights \(d=D^{1/2}\). In the following products we display the physical row before the R548 left change. Its fixed scalar normalization and bounded diagonal phase changes can stay at the outside of every identity. They commute with \(d\), all angular projections and \(W\). Let \(P_o\) be the original R619 mask at 170000 and \(P\) one of the new three. Put \(Q_o=I-P_o,\ Q=I-P,\ H=2^{48}\). The old enumeration and the three new enumerations put both finite complements in \(|j|\le H\). In particular one need not compare the two masks element by element.

For an angular boundary projection \(A\), put
\[
 F_A=(-C_N A,I),\qquad G_A=(I,A C_S)^t,\qquad R_A=d F_A T G_A d .
\]
The column notation means \(x\mapsto(x,A C_Sx)\). Here \(C_e\) is the complete positive graph in its own normal coordinates and \(T\) is the complete negative propagator. Every coefficient of the latter includes both temporal signs and all intermediate angular frequencies. The old exterior had two additional independently specified boundary traces, zero when forming its infinite diagonal block, and therefore uses \(A=P_o\). The new exterior uses \(A=I\). Extend each raw exterior by the identity on its own finite complement. With the fixed outside factors understood its difference is
\[
 K=(Q-Q_o)+(P-P_o)R_I P+P_oR_I(P-P_o)
                +P_o(R_I-R_{P_o})P_o .                    \tag{1}
\]
The only difference in the last term is at the two cap-wave interfaces. With \(\pi_y\) the output height and \(\iota_p\) the input in the independent fast component, it is the sum of
\[
 -P_o(d C_N d)\,Q_oD^{-1}Q_o(d\pi_y T G_I d)P_o,\qquad
 P_o(d F_{P_o}T\iota_p d)\,Q_oD^{-1}Q_o(d C_Sd)P_o.       \tag{2}
\]
Indeed subtract the two **ordered** products by changing the northern projection first and the southern one second. Formula (2) does not discard any physics on the finite band: it identifies the exact finite input or output of each term of the difference. Acts on projected data in (1) are first defined on the finite angular core of the diagonal graph domain. The estimates below extend their difference to the whole weak space. Both extended raw operators thus have the same closed graph domain, since the free principal angular diagonal agrees away from \(H\).

## Finite-ended physical arms

Set \(S=2^{54}=64H\). We claim that each arm in (1)–(2), restricted at one end to \(|j|\le H\), has norm \(<2^{200}\) with the output weighted by \(W\) when the output is unrestricted. The reverse read has ordinary norm \(<2^{200}\). This claim includes a cap alone, a masked or unmasked cap-terminated wave, and a wave with independent fast input or independent outgoing height. The following deliberately coarse estimates only occur multiplied by \(\theta\) in the final bound.

First, without external halfweights both graph norms are \(<2^{25}\). The [whole translated cap form](2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.md) may be evaluated at zero translation. Its uniform lift costs are \(r_j\le1.69,\ c_{e,j}<100\) for arbitrary superpositions, including zero: each summand in the two-component tent attains its largest at zero. In (5) of that proof use \(l_*=.005999,\ m_e<1.73,\ d_e<2031,\ k_t\le60\). At zero the radical is \(<13\) and \(\sqrt{k_t/12}<2.24\). Hence the graph itself costs at most
\((3/2)^{2/3}[1034(100)^2+36000(1.73)^2(1.69)^2]<2^{25}\).
The reference identity, if additionally needed in a graph difference, fits into \(2^{26}\), as do the graph projection and injection on the two-component space.

For a bound in the unweighted Frobenius pair, return to (1) and the midpoint conversion in the [complete physical reduction](2026-12-09-e68bc6c3-R617-whole-physical-cap-graphs-in-the-finite-matrix.md). With \(X=1.21582^2(2150)<3180,\ Y=1.21582(8827)<10740\), use
\[
 V=6000+3(2/3)1.000003\,\{X^2/2+96.086XY^2/2\}.
\]
The first term pays the single insertion, and the braces pay the full ordered remainder using both genuine uncut edges of the retarded read. The midpoint comparison to either Frobenius component is covered by the factor 100 on each end, including the actual beta function and Wronskian of the mean. One may drop the two exterior halfweights in this upper bound since \(d^{-1}\) is contractive. The free part costs less than 2. Thus \(2+100^2 V<2^{59}\) bounds an individual component, and \(4\cdot2^{59}<2^{62}\) bounds the pair. In particular the cap, full return and one-ended arm products before external halfweighting have norm \(<2^{132}\): it suffices to use \(256\cdot 2^{26}2^{62}2^{26}\), allowing up to 16 on each outside for the fixed R518 row conventions (their scalar modulus is at most 2). Any internal angular boundary mask is contractive here.

On \(|j|\le S\) at one end and \(|j|\le H\) at the other, the external halfweights together cost at most \(S\), and \(W(S)<2\). This controls the central rectangles. For larger output cut \(s\ge S\) use the [complete optical off-cone inequality](2026-12-08-e68bc6c3-R607-optical-boundary-off-cone.md). It bounds the two-halfweighted rectangle in either direction for input \(|j|\le H\) by
\[
 1.408\,10^{39}\,(1+s)(1+H)^2\sqrt{2H+1}
       \exp(-.000060s+.000795H)/170001 .
\]
The same physical lemma allows the northern projection in \(F_{P_o}\) and the independent fast input in (2). A cap-only arm uses (1) of the separated-cap proof with \(J=s,m=0,M=H\); any added reference identity vanishes between these disjoint bands. Its translated coefficient is \(<2^{25}\) by the same uniform tent bounds on the signed contour. For both types the exponent is at most \(-.000047s\). On the dyadic shell \([s,2s)\), the fixed endpoint constants, the displayed polynomial prefactors and \(W(2s)\) fit in \(10^{50}(1+2s)^{10}\). Its logarithm at \(S\) is less than 1000 (use \(10<2^4,\ 1+2S<2^{56},\ \log 2<1\)); its logarithmic derivative is at most \(10/S<.000010\). The weighted dyadic sum is therefore below \(\sum_{k\ge0}e^{-.000037\,2^k S}<1\). The transposed inequality gives the same ordinary price on the reverse arm. This uses no common strip for the combined two-foot evolution.

Since \(2S\,2^{132}+1<2^{200}\), the arm claim follows. Apply it to (1)–(2); \(\|Q_oD^{-1}Q_o\|\le1\), \(\|P-P_o\|\le1\), and \(W(H)<2\). Including the finite identity difference and the purely low output factor in (1) gives
\[
                         \|WK\|<2^{404}.                     \tag{3}
\]
It is the unrestricted weak **input** on the left of (3). No fourth derivative of that input is assumed.

## Transfer of the inverse bound

Denote the identity-extended old and new raw operators by \(M_o\) and \(M\). The [R619 four-derivative calculation](2026-12-08-e68bc6c3-R619-shifted-four-derivative-matching.md) gives \(\|WM_o^{-1}W^{-1}\|<I_o=51.091534\), including its then-independent boundary traces on the stated exterior. Extending the inverse by the identity preserves the bound. The new raw inverse on the weak space has norm
\[
 N<39.321250/(1-17.1/75000)<39.34
\]
by the R548 left factor and the weakest of the three complete-cap bounds. If \(Wf\in\ell^2\) and \(x=M^{-1}f\), then \(x=M_o^{-1}(f-Kx)\); (3) can already be applied to \(x\) using just its weak bound. Thus \(Wx\in\ell^2\), and \(\|Wx\|\le I_o\|Wf\|+I_o2^{404}N\|f\|\). The product norm \(\|g x\|^2=\|x\|^2+\theta^2\|Wx\|^2\) gives, by the triangle inequality in the two summands,
\[
 \|gM^{-1}g^{-1}\|
 \le \max(N,I_o)+\theta I_o2^{404}N<51.091535 .
\]
This argument transfers the already inverted old equation. It needs no smallness assumption on the unweighted finite difference.

The inverse R548 left factor, in the notation of R619, is \(\mathcal L^{-1}-iA\). Its norm on both the weak and the \(W\) space is at most \(1+(2.23+17.1+10^{-15})/75000\); the original translated single-foot symbol proof costs \(<5.47\,10^{-16}\), and projection onto each new mask commutes with \(W,D\). The same bound holds on the product graph norm. Right multiplication by that factor proves the stated \(51.105\) after compensation. Restrict to the exterior again. For \(x=2^{-230}D\), one has \(\theta W=(2^{-110}+x)^4\). Therefore \(g\le\sqrt2(1+x)^4\) and \((1+x)^4\le8(1+x^4)\le8\sqrt2\,g\). The two comparisons multiply to 16, giving the stated 819. Comparing this weight to \(D^4\) on \(D\ge75000\) costs at most \((1+2^{230}/75000)^4\). The [standalone exact arithmetic](2026-12-09-e68bc6c3-R619-four-derivatives-after-both-full-cap-eliminations.mjs) checks all scalar gates.

The estimated operator acts on every source in the specified exterior space. For the three original controls, the body forcing and the two gauges and phase observations the full Schur equations and their canonical reconstructions remain those of the complete-cap reduction. Bounds on those physical source columns or on the variation of this inverse along a family are additional inputs to a nonlinear existence proof.