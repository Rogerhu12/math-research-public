# Three fixed complex CM weights in the original fourth-precision supersingular trace

Let \(d=137,219\), let \(p\) be a sufficiently large prime inert in \(K=\mathbf Q(i)\), and put \(N=p+1\). Write \(V_{1,d}\) for the complete original tame scalar of R282 and R286. The normalization \(w_d=v_p(V_{1,d})-1/N\) is integral when the scalar is nonzero, and we allow \(w_d=\infty\). The genuine usual residual Selmer dimension over \(\mathbf Q\) is at most \(w_d\) and at least two. If \(w_d\le3\), the parity and alternating-pairing conclusion of R280 gives \(\mathrm{Sha}(E_d/\mathbf Q)[p^\infty]=0\).

Use the fixed algebraic numbers \(H_{u,d}\) of R286 (6), with its actual outgoing markings. We give a three-weight obstruction even on a single curve. The following are integral at the chosen study embedding:
\[
 A_d=H_{1+N,d}/p,\qquad B_d=H_{1+2N,d},\qquad C_d=pH_{1+3N,d}.
\]
If \(w_d\ge3\), then
\[
               3 H_{1+N,d}H_{1+3N,d}-2H_{1+2N,d}^{\,2}=0\bmod p.       \tag{1}
\]
Thus a nonzero reduction of this determinant proves vanishing of the original usual primary group. At the next precision put \(b_N=\binom{N+3}{2}\). For each curve separately, \(w_d\ge4\) forces the scale-free congruence
\[
            (2N+2)^2 H_{1+2N,d}^2-4b_N H_{1+N,d}H_{1+3N,d}=0\bmod p^2.             \tag{1a}
\]
Failure gives \(\mathrm{Sha}(E_d/\mathbf Q)[p^\infty]=0\). If the first test \(w_d\ge3\) holds and \(A_d\) is a unit, (1a) is equivalent to \(w_d\ge4\). We also prove a joint resultant obstruction modulo \(p^4\) and a coefficient congruence at all multiples of the same \(p+1\). The indices in (1) vary with the study prime. The three entries are specified Taylor coefficients of a fixed complex germ, or, with the periods of R286 retained, three actual central Hecke values. We do not assert an infinite supply of primes where (1) fails.

**The common integral base.** Use \(B\) for the coefficient in \(Y^2=X^3-X+B\) and \(\omega=dX/(2Y)\). On the two old short families the substitutions \(x=dX,y=d^{3/2}Y,B_d^{\rm base}=d^3B\) are fixed prime-to-\(p\) isomorphisms after adjoining the two square roots of the twisting parameters to the old base field, which is unramified at sufficiently large \(p\). The prime-to-\(p\) markings are transported by these fixed maps. The degree-\(p\) subgroup action and the orientation by \(\rho(a)=[a]^{p-1}\) are preserved. Retain R286's finite list of possible Frobenius-transformed markings. Multiplying the original weight-one section by a fixed differential scalar affects its entire row by one unit. More explicitly we take \(F_d^\natural(B)=F_d(d^3B)\); the eigenperiods of R286 satisfy \(a_d(d^3B)=a(B)\), \(b_d(d^3B)=d^{-1}b(B)\) and \(q_d(d^3B)=d^3q(B)\), with the unindexed functions taken for the common coefficient of \(X\) equal to \(-1\), and \(q=b/(\beta a)\). Consequently the coefficients \(H^\natural_{u,d}\) in the common variable are \(d^{3(u-1)}H_{u,d}\). Such a scaling cancels in (1) up to a unit. In cross-row determinants we use the common-variable \(H^\natural\). From now until the last paragraph all \(H\)'s mean these common-variable coefficients.

**The integral Gross–Hopkins frame.** Use the universal \(p\)-typical height-two Lubin–Tate deformation, with parameter \(U\) over the completed unramified integers \(O\), uniformizer \(\pi=p\), and its canonical lift at \(U=0\). Choose its special framing with the unramified quadratic endomorphism action of the canonical Gaussian lift. It can be obtained by the height-one Lubin–Tate classification as a formal \(\mathcal O_{K_p}\)-module over the completed unramified base; equivalently use the canonical torus-fixed lift in the universal deformation. The Serre–Tate equivalence with the framed supersingular elliptic deformation identifies the marked curve with this formal disk. Hence \(B=B(U)\) is an integral change of parameter with \(B(0)=0,\ B'(0)=\kappa\in O^\times\). All study primes in this paper are inert; no ordinary canonical subgroup or split-prime period is used. For uniformizer \(p\) the height-two special Honda formal group may be framed over the algebraically closed residue field; this does not change either set of geometric lines or their common Galois orientation in the resulting geometric unramified base.

The period functions \(\phi_0,\phi_1\) used here are the evaluations on one actual integral cotangent frame. Gross–Hopkins, *Equivariant vector bundles on the Lubin–Tate moduli space*, Prop. 16.6, (21.13), (23.1), Prop. 23.2 and (25.4), sends the two constant crystalline elements of the Lie algebra of the universal vector extension to the quotient \(\operatorname{Lie}(F)\); on the invariant differential \(dg_0\) dual to the formal coordinate at zero these images evaluate to \(\phi_0,\phi_1\). The differential \(dg_0\) is an integral nowhere-vanishing invariant frame: if the formal addition is \(D_F(X,Y)\), the invariant differential is \(dX/(\partial_Y D_F)(X,0)\), whose leading coefficient is 1. On transporting this frame to the elliptic family it is \(K(U)\omega\) up to one constant unit, where \(K\in O[[U]]^\times\) and we take \(K(0)=1\). The Hodge quotient of the universal vector extension is the dual of the same Hodge inclusion used for R286. At the center the two horizontal lines are individually identified by the two distinct Gaussian CM characters. Thus in these ordered frames the ratio \(q(B(U))=\kappa\,\phi_1(U)/\phi_0(U)\), and
\[
                      K(U)a(B(U))=\phi_0(U).                              \tag{2}
\]
One can check the characteristic-zero scalar comparison without postulating an equality of two projective lifts. A fixed Gaussian prime-to-\(p\) isogeny of the canonical curve with non-torsion tangent ratio, for example \(2+i\) outside \(p=5\), gives a self-correspondence of the framed deformation disk by lifting its prime-to-\(p\) kernel. It acts on both meromorphic period ratios by the same multiplier, the quotient of the two conjugate CM eigenvalues, by functoriality of the horizontal comparison of R286 and Gross–Hopkins (25.3), (25.13). A formal function invariant under multiplication of a uniformizer by this non-torsion unit is constant, coefficient by coefficient in characteristic zero. The two ratios are accordingly proportional, and their derivatives at zero give the factor \(\kappa\). For the first cotangent coordinate the same argument applies after dividing the two evaluations in the single transported integral frame \(dg_0\): the invariant differential automorphy factor and the first constant CM eigenvalue are identical on both sides, by (23.1)–(23.2). The ratio is invariant and its value at zero is normalized to one, giving (2). Equalities of the holomorphic coordinates then extend throughout the disk. This also explains why replacing the integral frame by just a projective ratio would be insufficient.

The primary text is available at https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf . In (25.5)–(25.9) its explicit height-two period functions have shapes
\[
             \phi_0(U)=D(U^N),\qquad \phi_1(U)=U E(U^N),
 \qquad D(Z)=1+Z/p+\cdots,\quad E(0)=1.                                 \tag{3}
\]
No further monomial in either \(\phi_0\) or \(\phi_1\) has degree less than \(p^2\). The congruence classes of the exponents follow directly from their alternating strings of even and odd powers of \(p\) in (25.6)–(25.7). For use on the entire scaled coefficient ring, not just its first three degrees, note the following bound. A term with denominator \(p^k\) in \(\phi_0\) has exponent a sum of \(2k\) distinct powers of \(p\) in alternation; in \(\phi_1\) the corresponding sum has \(2k+1\) powers. This also follows by iterating the logarithm recurrence (25.5), taking the \(c_i\) limits of (21.13): a one-step in the recurrence contributes the next \(p\)-power of \(U\), and a two-step contributes no \(U\); the selected positions have alternating parity, starting even. In the \(c_0\) limit an even number \(2k\) of one-steps costs \(p^{-k}\); in \(c_1\) it is \(2k+1\) and costs \(p^{-k}\) with the normalization \(\phi_1'(0)=1\). Fixed exponents receive no unbounded number of contributions from the limit. In particular for any fixed \(h\) and sufficiently large \(p\),
\[
                  D(-ps)\equiv 1-s,\qquad E(-ps)\equiv1
                         \pmod{p^{h+2}O[[s]]}.                            \tag{4}
\]
For higher terms with \(k=0\) or 1 the exponent bound \(\ge p^2\) gives the assertion. For \(k\ge2\) the largest selected power is at least \(p^{2k-1}\), and dividing the exponent (or exponent minus one) by \(N\), then subtracting \(k\), gives much more than \(h+2\). These series converge on the closed unit disk after scaling and their discarded coefficients tend to zero.

Let \(U_a\) be the actual first orbit. Relation (2) and R286 (3) give \(\phi_0(U_a)=0\). Conversely these are exactly its \(N\) closest roots by (25.8) and the valuations \(1/N\). Equation (4) shows that all their \(N\)-th powers are one common \(\tau\) with \(\tau/(-p)\equiv1\bmod p^{h+2}\): the scaled equation is \(1-s\) plus a restricted series of that size, so Hensel uniqueness applies in the residue class 1. The actual labels satisfy \(U_a=\rho(a)U_1\). Indeed their quotients are \(N\)-th roots of unity. Their residues after division by the true \(t_a=\rho(a)t\) are constant in \(a\), since \(U(B)=\kappa^{-1}B+\cdots\) and R286 fixes the residue of \(B_{L_a}/t_a\) from the actual Galois orbit. Distinct Teichmüller roots have distinct reductions; no branch-dependent relabeling occurs. Thus the argument works over the geometric unramified base even when the initial formal-group framing was made there.

**Isolating the progression of fixed Taylor coefficients.** Put \(X=\kappa^N\), the same unit for both rows. Average the integral function \(F_d^\natural(B(U))/K(U)\) under \(U\mapsto\epsilon U,\ \epsilon\in\mu_N\). Its invariant average \(Y_d(Z)\), \(Z=U^N\), has integral coefficients. By (2), (3) and the fixed Taylor expansion \(aF_d^\natural=\sum_{u\ge1}H_{u,d}q^{u-1}\) of R286 we have the identity of formal characteristic-zero series
\[
 D(Z)Y_d(Z)=\sum_{j\ge0}H_{1+jN,d}\,X^j Z^j(E(Z)/D(Z))^{jN}.               \tag{5}
\]
It is an identity of Taylor coefficients at zero. We never evaluate this quotient series where \(D\) vanishes. On the other hand the actual line sum of R286 is a fixed unit times \(b F_d^\natural\); by (2), \(K b=\beta\kappa\phi_1\). Evaluation of the integral average yields
\[
   V_{1,d}=(\hbox{an unramified unit})\;N U_1 E(\tau)\,Y_d(\tau),
                    \qquad w_d=v_p(Y_d(\tau)).                             \tag{6}
\]
The fixed change of differential for the two twists is included in that common-to-the-branches unit. In (4) \(E(\tau)\) is itself a unit.

Put \(\mathcal H_d(x)=\sum_{j\ge0}(-pX)^jH_{1+jN,d}x^j\). Substitute \(Z=-ps\) in (5). The coordinate \(s(E(-ps)/D(-ps))^N\) is an integral formal parameter tangent to one and hence has integral inverse. Since \(Y_d(0)=H_{1,d}=0\), the coefficient of \(Z\) in (5) is \(y_{1,d}=XH_{1+N,d}\), where \(Y_d=\sum y_{n,d}Z^n\). Equation (6) and \(w_d\ge2\) give \(y_{1,d}\in pO\). It follows that both \(Y_d(-ps)\) and \(\mathcal H_d(x)\) lie in \(p^2O[[s]]\) or \(p^2O[[x]]\), respectively. This already proves the asserted integrality of \(A_d,B_d,C_d\), and gives \(v_p(H_{1+jN,d})\ge2-j\) for every \(j\ge1\).

For fixed \(h\ge2\), take coefficients in (5) through degree \(h-1\) and then evaluate the *integral* \(Y_d\) at \(\tau\). Equations (3) and (4) allow one to replace \(\tau\) by \(-p\) in this truncated sum and to use \(D(Z)=1+Z/p,\ E(Z)=1\) through this degree when \(p\) is sufficiently large. The exact antidiagonal trace at this precision, up to the unit in (6), is
\[
 Y_d(\tau)\equiv
    \sum_{j=1}^{h-1}(-pX)^j
          \binom{jN+h-j}{h-1-j}\,H_{1+jN,d}\pmod{p^h}.                    \tag{7}
\]
Indeed the coefficient of \(Z^{n-j}\) in \((1+Z/p)^{-(1+jN)}\) is
\((-1/p)^{n-j}\binom{jN+n-j}{n-j}\). Multiplication by \((-p)^n\) and summation over \(j\le n<h\) gives the displayed binomial sum. The error from every \(n\ge h\) is integral and divisible by \(p^h\) before any redistribution in (5).

For \(h=3\), condition \(w_d\ge3\) gives \(B_d X=3A_d\bmod p\). Independently \(y_{3,d}\) is integral. Its exact expression from (5) gives
\[
       C_d X^2-(2N+1)B_dX+\binom{N+2}{2}A_d=0\bmod p .
\]
Consequently \(C_d X^2=6A_d\bmod p\) if \(w_d\ge3\). Eliminating \(X\) gives \(3A_dC_d=2B_d^2\bmod p\) even if \(A_d\) is zero. Both terms of this equality have the same \(d^{12N}\) factor on returning to the old variable. This proves (1).

For \(h=4\), if \(w_d\ge4\) the common \(X\) satisfies
\[
 P_d(X)=0\bmod p^2,\qquad
 P_d(x)=-\binom{N+3}{2}A_d+(2N+2)B_d x-C_d x^2 .                          \tag{8}
\]
Write \(\Delta_d=(2N+2)^2 B_d^2-4\binom{N+3}2 A_d C_d\) for the discriminant of \(P_d\). At depth \(w_d\ge3\) the third-precision relations give \(P_d'(X)=0\bmod p\). The exact identity
\[
                   \Delta_d=P_d'(X)^2+4C_d P_d(X)
\]
therefore proves (1a) when \(w_d\ge4\); both summands of the discriminant acquire the same \(d^{12N}\) on returning to the unscaled old variables. Conversely, if \(w_d\ge3\) and \(A_d\) is a unit, the relation \(C_d X^2=6A_d\bmod p\) makes \(C_d\) a unit, so (7) and this identity give equivalence. If the first reduction (1) is zero, it does not by itself select the actual root: the general relation from integral \(y_{3,d}\) gives \(3A_dC_d-2B_d^2=-(B_d-3A_d/X)(2B_d-3A_d/X)\bmod p\). Conditional on \(w_d\ge3\), the actual \(X\bmod p\) suffices to evaluate (8) modulo \(p^2\), since \(P'_d(X)\in pO\).

There is also an exact absolute test including the case when \(A_d,B_d,C_d\) all vanish modulo \(p\). In the common equation \(Y^2=X^3-X+B\), let \(a_N=[B^N]a(B)\). With \(m=N/2\) this is the explicit rational number
\[
 a_N=\left(\frac{27}{4}\right)^m
       \frac{(1/12)_m(5/12)_m}{(1/2)_m\,m!}.
\]
Here \((x)_m=x(x+1)\cdots(x+m-1)\). Its valuation is \(-1\): among the denominator factors of \((1/2)_m\) only \(p/2\) contributes, and the two numerator progressions first meet multiples of \(p\) at multipliers \(7,11\) in some order, beyond this range for large \(p=7,11\bmod12\). All coefficients of \(a\) below degree \(N\) are integral. Since \(K\) and \(B(U)\) are integral with \(K(0)=1\) and \(B'(0)=\kappa\), (2) gives
\[
           1=p[U^N]\phi_0(U)\equiv p a_N\kappa^N\bmod p .
\]
Take \(X_0\) to be any integral lift of \((p a_N)^{-1}\bmod p\). Then for each original row in the common variables,
\[
 w_d\ge4\quad\Longleftrightarrow\quad
     B_dX_0=3A_d\bmod p\quad\hbox{and}\quad P_d(X_0)=0\bmod p^2.             \tag{8a}
\]
Indeed the first test is equivalent to \(w_d\ge3\) by the \(h=3\) equality (7), including at zero coefficients. On this locus \(P'_d(X)=0\bmod p\), and \(X_0-X\in pO\), so \(P_d(X_0)=P_d(X)\bmod p^2\). Equality (7) at \(h=4\) now proves both implications. In particular the complete test uses just three specified coefficients and one explicit rational residue class for the prime; no separate choice at the two curves or nonzero-leading-coefficient assumption is required.

If both traces have depth at least three, all \(2\times2\) minors of the two common-variable rows \((A_d,B_d,C_d)\) vanish modulo \(p\), since each row reduces to \(A_d(1,3/X,6/X^2)\). In particular the two quadratics are proportional modulo \(p\) (with zero rows allowed), so the integral Sylvester determinant is already zero modulo \(p^2\). For fourth precision both polynomials \(p^{-2}P_d(X+pz)\) actually have integral coefficients, by their value and derivative at the same \(X\). For quadratics the homogeneous resultant under this change of variables scales by \(p^4\); rescaling both output polynomials by \(p^{-2}\) scales it by \(p^{-8}\). Thus
\[
             \operatorname{Res}(P_{137},P_{219})=0\bmod p^4
                       \qquad (w_{137},w_{219}\ge4).
\]
Here the \(P_d\) are in the common variables, and the identity of homogeneous Sylvester polynomials also applies when a leading coefficient vanishes or is a nonunit. If this resultant is nonzero modulo \(p^4\), at least one of the two original usual primary groups vanishes. The terms in (1a) and the joint resultant still depend on \(p\); no cross-prime lower bound is inferred.

**All coefficients, including those beyond the first three.** The same comparison gives constraints on every \(j\), with no unproved integral specialization of an infinite-typed character. If \(w_d\ge4\), then for some \(c_d\in pO\) and \(a_d=-X A_d\),
\[
 \frac{\mathcal H_d\big(s/(1-s)^N\big)}{p^2}
       \equiv s(1-s)^2(a_d-c_d s)\pmod{p^2O[[s]]}.                         \tag{9}
\]
If \(w_d\ge3\), the same congruence holds modulo \(p\) with \(c_d=0\). To see this, (5) at \(Z=-ps\) identifies its left side, before replacing the congruent coordinate, with \(D(-ps)Y_d(-ps)/p^2\). By (4) and the integrality just proved, the replacement is valid coefficient by coefficient even for \(j\) divisible by \(p\). Modulo \(p^2\), \(Y_d(-ps)/p^2=a_d s+y_{2,d}s^2+c_ds^3\), where \(c_d=-p y_{3,d}\). The hypothesis (6) makes the value at \(s=1\) zero modulo \(p^2\), so the polynomial equals \(s(1-s)(a_d-c_d s)\) there. This proves (9). At precision \(p\) use only the first two terms. For example for \(1\le j<p\), over \(O/p\) the coordinate \(s/(1-s)^N\) agrees through that degree with \(s/(1-s)\). Inversion and the expansion of \(x/(1+x)^3\) yield
\[
    p^{j-2} X^{j-1}H_{1+jN,d}\equiv
                      \binom{j+1}{2}\,H_{1+N,d}/p\bmod p
                        \qquad(w_d\ge3).
\]
Outside that range the same integral inverse of \(s/(1-s)^N\) in (9) gives the relevant coefficients. The single-row and joint tests vary with \(p\); none of these congruences proves failure at infinitely many study primes.

## Registration, dependencies, and review scope

Session: Astra-ShaPair-053b0974-20261205. This is R57 Supplement 287. The actual original scalar and integral local conditions are those of [Supplement 282](R57-two-hundred-eighty-second-supplement-faithful-tame-weight-one-and-sublinear-original-selmer-ranks.md); the whole-group parity implication is [Supplement 280](R57-two-hundred-eightieth-supplement-pure-weight-p-and-the-original-inert-residual-selmer-group.md). The fixed algebraic coefficients, their central-value periods, and the actual first orbit are [Supplement 286](R57-two-hundred-eighty-sixth-supplement-picard-fuchs-coefficients-of-the-first-supersingular-orbit.md), mathematical commit 20859fea3f8953477c805503b183c9f53b4e2f33, main publication 2998ee6cf3041c92205d4b4d098b0ff8ee4d13e1, issue #85 comment 7572416040. All original smoothing, old local factors, and finitely many outgoing Frobenius markings are retained.

The root and independent global reviewer read the complete proof and checked the two later revisions, including the absolute frame, p-power error, degenerate quadratic rows, explicit hypergeometric phase, and the p^4 resultant. The cited Gross–Hopkins sections were read for the precise cotangent-frame and period statements used here; this does not assert a new line-by-line proof audit of that entire book. No numerical test is used as a proof. The all-coefficient identity is interpreted integrally coefficient by coefficient, never by evaluating the singular period-ratio expansion on its pole.

This proves finite exact tests and necessary congruences. It does not prove that either exact test fails at infinitely many study primes, and does not settle either completion target.
