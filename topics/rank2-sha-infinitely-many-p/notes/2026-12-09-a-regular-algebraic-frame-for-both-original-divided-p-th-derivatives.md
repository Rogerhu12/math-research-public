# Both original coefficients as a p-th derivative at a regular algebraic frame point

Use the original \(f_2\), \(x_0=-4/27\), \(v=x_0t^3\), \(W=(1-v)^{-1}\), and period solutions \(A\), \(K=tB\) of [the positive-period coefficient identities](2026-12-09-positive-period-differentials-for-both-original-coefficients-at-the-same-derivative-order.md). Thus \(Z=K/A\), \(Y=t^6 f_2A\), \(y_i=[Z^i]Y\), and
\[
                         dZ=W A^{-2}\,dt .
\]
At a sufficiently large good prime put \(\epsilon=1\) in the inert case and \(\epsilon=-1\) in the split case, and \(r=p+\epsilon\). The original \(y_r\) includes the full marked theta section and both Hermite factors. We give a refinement in which all coordinates, forms, and reparametrized vector fields are regular at the actual algebraic frame point. In particular no specialization of \(K/t\) on a punctured ambient frame is needed.

## The regular Picard–Fuchs frame

The two periods satisfy the ordinary equation
\[
         D_t^2 F=3x_0t^2W D_tF+\frac{7x_0}{16}tWF,\qquad F=A,K .
 \tag{1}
\]
Indeed substitute \(v=x_0t^3\) in the Gauss equation with \(a=1/12\), \(b=7/12\), \(c=2/3\). The apparent coefficient \((2-3c)/t\) cancels, and \(9ab=7/16\). The second solution of that Gauss equation is a constant multiple of \(tB\), so it obeys the same equation.

Take independent frame coordinates \((a,b,a_1,b_1)\), standing for \((A,K,D_tA,D_tK)\), and the equation
\[
                       ab_1-ba_1=W .
\]
Over the algebraic base of the complete old marking define
\[
 D_t t=1,\quad D_ta=a_1,\quad D_tb=b_1,\quad
 D_ta_1=3x_0t^2W a_1+(7x_0/16)tWa,\quad
 D_tb_1=3x_0t^2W b_1+(7x_0/16)tWb .
\]
This preserves the determinant equation since \(D_tW=3x_0t^2W^2\). The distinguished point is
\[
                         x=(t,a,b,a_1,b_1)=(0,1,0,0,1).
\]
It is a smooth point of the frame and the vector field is regular there. One may take a fixed finite étale level cover near the smooth elliptic fiber at \(t=0\) to realize the old marking and \(f_2\). It remains étale and \(f_2\) remains regular after inverting a fixed integer. The formal horizontal leaf at \(x\) gives precisely the normalized \(A,K\). All constructions below are on an open neighborhood of this fixed point, after discarding only finitely many primes.

## A finite collection of regular coordinates

Fix \(k,L\ge1\). For \(j=2,\ldots,k+1\) set
\[
 c_j=(-1)^{j-2}(j-1)\binom{k+1}{j},\qquad
 z_j=K A^{Lj-1},
\]
and let \(P\) be a polynomial with integral coefficients of degree at most \(2L-2\). Define
\[
 \omega_{j,\epsilon,P}
    =t^6 f_2W\,P(K/A)\,A^{2Lj-2+\epsilon}K^{1-\epsilon}\,dt,
 \qquad
 g_{j,\epsilon,P}=\omega_{j,\epsilon,P}/dz_j,\qquad
 \mathcal D_j=(D_tz_j)^{-1}D_t .
 \tag{2}
\]
In these formulas \(A,K\) denote the frame coordinates when appropriate. Every monomial in the numerator of (2) has nonnegative \(A\) and \(K\) exponents. For \(P=Z^d\) these exponents are \(2Lj-2+\epsilon-d\) and \(1-\epsilon+d\). The first is at least \(2L-1\), using \(j\ge2\), \(\epsilon\ge-1\), and \(d\le2L-2\). The second is nonnegative.

Moreover \(z_j(x)=0\) and \((D_tz_j)(x)=1\). Thus both \(g_{j,\epsilon,P}\) and \(\mathcal D_j\), as well as \(\mathcal D_jg_{j,\epsilon,P}\), are regular at \(x\) over the same fixed localization of the integers. Their definition on this frame uses no \(K^{-1}\), \(t^{-1}\), or inverse formal-coordinate series. The inverse of \(D_tz_j\) is an ordinary regular function on the open set where it is nonzero.

The precise coefficient identity is
\[
 [Z^{p+\epsilon}]P(Z)Y(Z)\equiv
 \frac1{(p+1)!}
 \sum_{j=2}^{k+1}c_j\,
     \bigl(\mathcal D_j^p(\mathcal D_j g_{j,\epsilon,P})\bigr)(x)
                              \pmod {p^k}.
 \tag{3}
\]
Every term divided by \((p+1)!\) is separately integral. The operators and \(c_j\) are the same for all the prescribed polynomial tests and both signs; the two numerators retain their specified exponents. For fixed \(k,L\) this is a fixed finite collection of regular algebraic data. Taking \(L=m\) reads all the entries \(y_{r-a-b}\) with \(0\le a,b<m\). This last statement does not assert that the algebraic degrees stay fixed as \(m\) increases.

## Exact residues and the interpolation

Along the distinguished leaf \(z_j=t+O(t^2)\). Consequently the summand in (3), including its factorial, is
\[
  [z_j^{p+1}]g_{j,\epsilon,P}
        =\operatorname{Res}_{t=0}
                 \frac{\omega_{j,\epsilon,P}}{z_j^{p+2}} .
\]
Substitute \(K=tB\) only for this coefficient calculation. The expression becomes exactly
\[
 [t^{r-6}]P(Z)f_2W A^r B^{-r-1}\,A^{-Ljp}.                    \tag{4}
\]
Indeed the exponent of \(K\) in the quotient is \(-p-\epsilon-1\), while that of \(A\) is
\[
 (2Lj-2+\epsilon)-(Lj-1)(p+2)=p+\epsilon-Ljp .
\]
The original coefficient is the same residue without \(A^{-Ljp}\), since
\[
 P(Z)Y(Z)\frac{dZ}{Z^{r+1}}
       =t^{5-r}P(Z)f_2W A^rB^{-r-1}\,dt .
\]
This proves every factor in (4), including the factorial and the shift from derivative order \(p+1\) to \(p\) applied to \(\mathcal D_jg\).

Only period coefficients through \(v^{(p+\epsilon)/3-2}\) occur. They, their constant-one inverses, the required \(Z\)-jets, and the old marking are integral there. In this truncated ring
\[
                              A^{-Lp}=1+e,\qquad e\in pR,
\]
because \(A\) has constant one, its nonconstant \(t\)-degrees are multiples of three, and Frobenius places them in degree at least \(3p\). The \(c_j\) are the interpolation weights at zero for the nodes \(2,\ldots,k+1\). Hence
\[
 \sum_jc_j=1,\qquad
 \sum_j c_j\binom jd=0\quad(1\le d<k),\qquad
                       \sum_jc_j(1+e)^j\equiv1\pmod {p^k}.
\]
Applying this to (4) proves (3) and the separate integrality assertion. The fixed old denominators and any denominators of a chosen rational polynomial test can be included in the finite exceptional set.

## The characteristic-p operator and the divided value

On this genuine regular neighborhood, for any regular function \(H\), the Jacobson identity takes the form
\[
 \mathcal D_j^pH=(D_tz_j)^{-p}
       \left(D_t^pH-\frac{D_t^pz_j}{D_tz_j}D_tH\right)
                                  \quad\hbox{in characteristic }p.
 \tag{5}
\]
The identity follows either by the product-rule argument in the cited positive-period proof or by noting that both sides are derivations, with leading coefficient \((D_tz_j)^{-p}\), and both kill \(z_j\). The difference of \((fD_t)^p\) and \(f^pD_t^p\) is a multiple of \(D_t\); the commutator argument uses \(D_tt=1\). All its terms now specialize at \(x\) without a punctured-coordinate qualification. The operator \(D_t^p\) is vertical over the separable algebraic base: it kills \(t\), and a derivation killing that rational-function base also kills its finite separable extensions.

Formula (3) is nevertheless a characteristic-zero divided evaluation. Its denominator has valuation one. With \(k=4\), it retains the complete original coefficient through both distinguishing precisions: the unconditional inert valuation is at least one and the infinite-usual-primary condition raises it to at least three; the corresponding ordinary valuations are at least two and at least four. These statements concern the interpolated constant test. Formula (3) identifies all other prescribed tests but does not give them the same extra divisibility.

Thus the two original arithmetic coefficients have been placed at the same regular frame point and the same \(p\)-th derivative order, with the full division by \(p\) retained. Additional work is required to compute that divided operator or to propagate its one marked value to enough independent entries. Neither the characteristic-\(p\) identity (5) nor the extra divisibility of the single constant test asserts vanishing of the whole \(p\)-curvature or algebraicity of the full horizontal leaf.
