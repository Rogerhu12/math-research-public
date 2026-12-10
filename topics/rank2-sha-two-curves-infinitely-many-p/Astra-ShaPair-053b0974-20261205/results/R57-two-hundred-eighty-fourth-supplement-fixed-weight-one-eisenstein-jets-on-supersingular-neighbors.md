# Marked supersingular isogenies and the second tame Fourier coefficient for the two original curves

R57 Supplement 284. Session Astra-ShaPair-053b0974-20261205. This proves an auxiliary tame component at all sufficiently large original inert primes; it does not prove G1 or G2.

Let \(K=\mathbf Q(i)\), \(A_d:y^2=x^3-d^2x\), \(d=137,219\), with Gaussian Hecke character \(\psi_d\). We use the Gaussian period generator, fixed full conductor marking, fixed integer smoother, invariant derivation, and angular orientation of R280 and R282. In particular \(h_d=D\log R_c\), \(P\) is the primitive first division point of R282, \(N=p+1\), \(\rho(a)=[a]^{p-1}\) on \(\mathbf F_{p^2}^{\times}\), and
\[
 V_{u,d}=\sum_{a\in\mathbf F_{p^2}^{\times}}\rho(a)^{-u}h_d([a]P).
\]
All valuations in this note are at the chosen original embedding and satisfy \(v_p(p)=1\). At every sufficiently large inert \(p\), for each \(d\),
\[
                   v_p(V_{2,d})=\frac2{p+1}.                                      \tag{1}
\]
Here the character \(\theta^2=(\rho\circ\bar\psi_{d,p})^2\) has order \((p+1)/2\). In particular \(L_{fp}(\overline{\psi_d\theta^2},1)\ne0\) for all these \(p\), with the full old conductor and the chosen square of the tame angle. There is no primality or totient assumption on \(p+1\). The two curves can use the same set of primes. A characteristic-zero input to (1) is the pair of weight-four values evaluated in R257. The original \(u=1\) coefficient is the constant term of the same quasi-canonical parameter expansion. Its valuation can exceed the valuation in (1).

## The fixed section on the full old level

For each \(d\) let \(\mathfrak f=(f)\), and write \(\psi_d((z))=\varepsilon(z)z\) away from \(\mathfrak f\), with \(\varepsilon\) taking values in \(\mu_4\). On the Gaussian units its restriction is inversion. The old points are \(Q_b=b\Omega_d/f\) with \(b\) running through \(H=\ker\varepsilon\subset(\mathbf Z[i]/f)^\times\), as in the proof of R282 (6). On a full prime-to-\(p\) modular level fixing this entire labelled group, write \(\mathcal F_d\) for the weight-one section obtained by summing the smoothed first Eisenstein–Kronecker evaluations at these marked torsion sections. One can take an integral full level \(M\ge3\) divisible by the old orders and add a fixed auxiliary marking. The complex function on a marked elliptic curve with period lattice \(\Lambda\) is
\[
 \mathcal F_d(E,\omega)= \sum_{b\in H}\{c^2 E_1^*(Q_b,\Lambda)-c E_1^*([c]Q_b,\Lambda)\}.
\]
The old choices have \(c=1\bmod\mathfrak f\), so \([c]Q_b=Q_b\). The derivative identity for the Robert function used in R282 gives precisely this expression at the origin, with the same sign convention throughout. Equivalently, the section is the logarithmic Néron derivative at the origin of the product of the smoothed division functions translated by the labelled \(Q_b\). This definition proves algebraicity: the smoothed division function has divisor \([c]^*(0)-c^2(0)\) or its negative according to the convention, is unique up to a scalar, and its logarithmic derivative eliminates that scalar. On a characteristic-zero full-level modular curve the labelled torsion points are sections avoiding those poles, so this is a regular section near each marked CM point. All the germs and their first derivatives on this finite list extend integrally away from a fixed finite set. Multiplying the invariant differential by \(s\) multiplies its value by \(s^{-1}\).

At the square CM lattice it has value zero by the original central value \(L(\bar\psi_d,1)=0\). It has **order of vanishing exactly one** at this marked point. In complex uniformizing coordinates put \(z=m+n\tau\), where rational \(m,n\) include the labelled torsion shifts. A regularization for the weight-one sum uses \((\operatorname{Im}\tau)^s z^{-1}|z|^{-2s}\) and continuation to \(s=0\). For \(\operatorname{Re}s>1/2\), differentiating gives
\[
 \left(\partial_\tau+\frac1{\tau-\bar\tau}\right)
 \left((\operatorname{Im}\tau)^s z^{-1}|z|^{-2s}\right)
   =\frac{(1+s)(\operatorname{Im}\tau)^s}{\tau-\bar\tau}
        \frac{\bar z}{z^2}|z|^{-2s}.
\]
The identity continues to \(s=0\). For example split the Mellin integral of the corresponding Gaussian lattice sum at 1 and apply Poisson summation below 1. The nonconstant terms there and above 1, together with their \(\tau\)-derivatives, converge locally uniformly near \(\tau=i\); the constant terms are explicit meromorphic functions. The nonzero shifts and nontrivial odd finite character give the regular weight-one value. At \(\tau=i\), multiplying the \(z\)'s by \(f\) gives exactly one generator \(z'\) with \(\varepsilon(z')=1\) of each ideal prime to \(f\). In particular \(\bar z/z^2\) gives, up to the fixed nonzero scaling \(f^2/\bar f\), the term \(\overline{\psi_d(\mathfrak a)}^3/N\mathfrak a^2\). All terms carry the same nonzero smoother \(c^2-c\). Thus this derivative is a nonzero fixed multiple of \(L_{\mathfrak f}(\bar\psi_d^3,2)\). The two values are nonzero by the exact rational certificate of R257 for the cubic companions \(\operatorname{AI}(\psi_d^3)\) at their critical centers. At a deleted Euler prime, any extra good local factor has nonzero value there by the Weil weight. Since the section itself vanishes, the connection term has disappeared at the point. A full level gives an honest local parameter there even at \(j=1728\).

The same assertion holds at every Frobenius-marked canonical lift needed below. The curve itself is defined over \(\mathbf Q\). At an inert good prime, the arithmetic Frobenius acting on the fixed prime-to-\(p\) Gaussian torsion module is an invertible semilinear transformation \(x\mapsto t_p\bar x\), since it conjugates \(i\) to \(-i\). Switching Frobenius convention still gives this form. Also \(\varepsilon(\bar x)=\overline{\varepsilon(x)}\), and \(\bar f/f\) is a Gaussian unit. Consequently the set \(H/f\) of old marked points is carried to a single translate \(tH/f\), including the possible generator unit. Since \(\varepsilon|_{\mu_4}\) is onto, this is \(\zeta H/f\) for a Gaussian unit \(\zeta\). At \(\tau=i\) the two lattice sums just evaluated are multiplied by the nonzero unit phases \(\zeta^{-1},\bar\zeta/\zeta^2\), respectively. The finitely many auxiliary full markings used only to rigidify the curve do not enter the section. It follows after excluding fixed primes that the section has a simple zero with unit linear coefficient at each of these marked canonical lifts on the smooth integral full-level curve.

## The actual projective line sum and the differential

For a line \(L\) in \(A_d[p]\) over \(\mathbf F_p\), put \(S_L=\sum_{x\in L}h_d(x)\), and let \(\phi_L:A_d\to A'_L=A_d/L\) carry all the old marks. The kernel sum of the logarithmic derivatives equals the logarithmic derivative of their norm. The smoothed divisor before translation is the difference of the full \(c\)-torsion and \(c^2(0)\). The map on \(c\)-torsion is an isomorphism since \((p,c)=1\), so its pushforward is exactly the smoothed divisor on \(A'_L\). The norm and the quotient smoothed function therefore differ only by a scalar. This proves, at each old mark, the exact distribution law
\[
       S_L=\lambda_L\,\mathcal F_d(A'_L,\phi_L({\rm marks}),\omega'_L),
       \qquad \phi_L^*\omega'_L=\lambda_L\omega_d.                       \tag{2}
\]
In the notation \(\mathcal F_d\), changing curves always transports the old marks as displayed. The formula also follows by enlarging the complex lattice by the subgroup \(L\). Since \(h_d(0)=0\), adding the origin to every line leaves the Fourier sums unchanged.

Work over a completed maximal unramified extension of \(K_{(p)}\), with ring \(O\), so all prime-to-\(p\) old labels are available. Take the Honda coordinate \(w\) and its normalized invariant differential \(\omega_w\) of R280 on the source. Write \(\omega_d=s_p\omega_w\) with \(s_p\in O^\times\). If \(w_1=w(P)\), then \(w_1^{p^2-1}=p\). Set \(t=w_1^{p-1}\). For \(L_a=\mathbf F_p[a]P\) its nonzero coordinates are \(\xi[a]w_1\) for \(\xi\in\mu_{p-1}\), where the bracket on \(a\in\mathbf F_{p^2}^{\times}\) is its Teichmüller lift. The field of the line over the unramified base is the tame extension with uniformizer \(t\), \(t^N=p\), and the \(N\) conjugates are \(t_a=\rho(a)t\).

There is a choice of integral target differential which fixes the multiplier **exactly**. In the source Honda group law \(G\) take the quotient coordinate whose pullback is
\[
                        z_a(w)=\prod_{b\in L_a}G(w,-w(b)).
\]
Here inversion is linear in \(w\). Translation by the kernel permutes the factors; this is the quotient parameter (Lubin's finite-subgroup construction, also Gross (5.1)). Its reduction is \(w^p\), and the normalized invariant differential for this quotient coordinate is integral and primitive. Its pullback is \(z_a'(0)\omega_w\). Only the differentiated zero factor contributes, giving
\[
          z_a'(0)=\prod_{\xi\in\mu_{p-1}}(-\xi[a]w_1)=-t_a,
          \qquad \lambda_{L_a}=-t_a/s_p.                                 \tag{3}
\]
The derivative of a homomorphism determines its entire pullback on invariant differentials. The norm coordinates and their differentials are conjugate under tame inertia. The parameter \(t\) here is a uniformizer for the tame local field at the original study place.

The source is the canonical lift with unramified quadratic CM. Quotienting its Tate lattice by one rational line changes its multiplier ring to \(\mathbf Z_p+pO_{K_{(p)}}\). For example the target enlarged lattice, after a Gaussian unit change, is \(O_{K_{(p)}}+p^{-1}\mathbf Z_p\), whose stabilizing order is as asserted. Gross, *On canonical and quasi-canonical liftings*, Invent. Math. 84 (1986), §5 (5.1), Proposition 5.3(2),(3), proves that this is a level-one quasi-canonical lift and its formal modulus is a uniformizer of the tame extension of degree \(N\). His explicit proof also shows that it is not isomorphic to the canonical lift modulo \(t^2\). The formal parameter of the canonical lift belongs to \(pO\). Serre–Tate deformation and finite étaleness of the fixed prime-to-\(p\) full marking give the same order of displacement in the smooth integral modular curve. The reduction of the outgoing isogeny is relative Frobenius, up to the identification in the special fiber of the quotient, so the preceding Frobenius-mark argument applies to that center. Equivalently, changing any smooth centered coordinate multiplies its linear term by a unit. Given the simple zero proved above, and using an integral primitive target differential, we therefore have
\[
               v_p(\mathcal F_d(A'_{L_a},\omega'_{L_a}))=1/N,\qquad
               v_p(S_{L_a})=2/N                                           \tag{4}
\]
on **every** line. In particular the product of the \(N\) line sums has original-place valuation exactly two, for each original curve. Gross's author preprint appended to the 1985 MPIM scan gives (5.1) and all three clauses of Proposition 5.3 in the final pages: https://archive.mpim-bonn.mpg.de/id/eprint/3578/1/preprint_1985_30.pdf .

## Two distinct coefficients at the same study place

Let \(Y=\mathcal F_d(A'_{L_1},\omega'_{L_1})\in O[t]\). This is the evaluated section with the differential (3), rather than an arbitrarily re-framed modular function. The sum over \(a\) in \(V_{u,d}\) is the sum over the \(N\) lines of \(\rho(a)^{-u}S_{L_a}\); there is no additional factor \(p-1\), since each \(S_{L_a}\) already contains every nonzero point of the corresponding line. Combining (2) and (3) gives
\[
       V_{u,d}=-\frac{t^u}{s_p}\operatorname {Tr}_{O[t]/O}(t^{1-u}Y).       \tag{5}
\]
Write the unique expansion \(Y=\sum_{j=0}^{N-1} y_jt^j\). All \(y_j\) are integral; \(O[t]\) is the integer ring by tame total ramification. By (4), \(y_1\) is a unit and \(y_0\in pO\). Formula (5) at \(u=2\) is \(-Nt^2y_1/s_p\), which proves (1). Its associated nontrivial character has conductor one at \(p\); the CRT reindexing in R282 (6) uses only its nontriviality there and applies verbatim at \(u=2\). At \(u=1\), (5) instead gives \(-Nty_0/s_p\). On the original faithful normalization this says
\[
                   r_d(p)\le v_p(y_0)
\]
wherever the R282 elliptic-unit bound is applied. In fact the fixed-curve algebra gives an integral trace \(Ny_0\), while the original rank and Selmer argument supply the extra depth there. Since \(Y\) is a uniformizer, it generates the whole local extension and \(O[Y]=O[t]\). Its minimal polynomial over the unramified base is Eisenstein; its constant coefficient has valuation exactly one, and its next-to-leading coefficient is \(-Ny_0\). Even among Eisenstein uniformizers the latter trace can have arbitrary positive valuation (take \(Y=t+p^h\)). Thus the position-basis norm by itself does not bound the original Fourier coefficient.

Both old functions may also be compared on one full-level curve by the two fixed CM quadratic-twist isomorphisms, after a fixed enlargement of the old field and the level. If \(\mathcal F_b\) is a common rank-zero donor with nonzero old central value, its value on the corresponding canonical point and its deformations is a unit for all large \(p\), by exactly the Frobenius-mark argument above. The ratio \(\mathcal F_d/\mathcal F_b\) is then a fixed algebraic function of the marked curve with a simple zero. The factor \(\lambda_L\) cancels in this positional ratio; its value has valuation \(1/N\) on every quasi-canonical neighbor. The trace (5) still uses the specified primitive differential, or, if the ratio is used, retains the factor \(\mathcal F_b(A'_L,\omega'_L)\) at that same neighbor. The uniformizer and the trace represent two separately determined coefficients of the actual source.

## Exact registered inputs and review

The fixed cubic central certificates used above are [R257](R57-two-hundred-fifty-seventh-supplement-the-full-original-selmer-group-in-two-fixed-adjoint-tensors.md); they were not rerun. The original integral Honda/Robert normalization is [R280](R57-two-hundred-eightieth-supplement-pure-weight-p-and-the-original-inert-residual-selmer-group.md), and the full tame angle and original residual comparison are [R282](R57-two-hundred-eighty-second-supplement-faithful-tame-weight-one-and-sublinear-original-selmer-ranks.md), main 8bc8abbc84e6c7864ff0f040e268e756702778f5. Both root and the independent overall reviewer read the full present argument and Gross's actual §5, equation (5.1) and Proposition 5.3(2),(3), including the proof of the modulus valuation. The marked displacement and the quotient differential each contribute one power of the same tame parameter. Their sum proves the second coefficient's minimum valuation; it does not compare it to the independent trace coefficient carrying the original usual Selmer group.
