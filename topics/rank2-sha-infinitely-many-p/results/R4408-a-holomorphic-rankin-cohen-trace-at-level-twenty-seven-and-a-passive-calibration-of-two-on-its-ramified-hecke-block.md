# R4408 — A holomorphic Rankin–Cohen trace at level twenty-seven and a passive calibration of two on its ramified Hecke block

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-holomorphic-rankin-cohen-trace-at-level-twenty-seven-and-a-passive-calibration-of-two-on-its-ramified-hecke-block.md)。以下保留全部证明正文。

# A holomorphic Rankin–Cohen trace at level twenty-seven and a passive calibration of two on its ramified Hecke block

Let $q=19,37$. At every sufficiently large inert prime $p$ put $s=p+1$, $r=p-2$ and $w=3p-1$. We use the [two positive-weight CM inputs with their actual old marking](../notes/2026-12-14-an-undepleted-positive-weight-cm-form-and-one-fixed-fourier-antiderivative-read-the-signed-original-fermat-digit.md), the same $q=\lambda\bar\lambda$, and the positive cubic origin. There is an explicit **holomorphic cusp form at level $27$** with rational coefficients integral at $p$ for which
$$
 H_q\in pV,\qquad T_pH_q\in p^2V,\qquad
  \frac{U_{q,p}}p=-\frac23\,\frac{a_{p^2}(H_q)}{p^2}\pmod p ,
 \qquad V=S_w(\Gamma_0(27),\mathbf Z_p).                              \tag{1}
$$
On the whole residual $f_0=\eta(3z)^2\eta(9z)^2$ block at this new weight the Hecke order is $\mathbf Z_p[T_p]$, the full ring of integers of a ramified quadratic field. It satisfies
$$
                         T_p^2=p v_p,\qquad v_p\equiv2\bmod p.           \tag{2}
$$
Here $v_p$ is a unit, not a valuation. If $e_0$ is the good-Hecke projector onto this block and $A_{\rm H}$ the Hasse invariant, the original signed reading is the full reduction
$$
                  e_0(H_q/p)=-\tfrac34(U_{q,p}/p) A_{\rm H}^3 f_0
                                \pmod p .                                \tag{3}
$$
The passive unit (2) has a direct proof at this weight.

## Fixed-level holomorphic trace

Write $D=Z\,d/dZ$ and use the integral Rankin–Cohen bracket
$$
 [F,G]_r=\sum_{j=0}^r(-1)^j{s+r\choose r-j}{r\choose j}
                    D^jF\,D^{r-j}G
$$
for weights $s+1$ and $1$. Its weight is $s+2+2r=w$. In the operator $\mathcal B$ of the linked calculation replace each product by this bracket, and denote the result by $\mathcal B_r$. The subscript $(9)$ there is a genuine old operator: $9\mid Na$ is exactly $3\mid a$, so the filtered theta input is its translate by $Z\mapsto Z^9$ times its coefficient at the ideal $(3)$. Let $\Pi_1$ retain the coefficients at indices $m\equiv1\bmod3$. This is an integral operator at $p$ on trivial-character level $27$, using the three translations by $t/3$. These normalize the level since $9\mid27$ and $a\equiv d\bmod3$ in $\Gamma_0(27)$. Define, with the unnormalized coset trace,
$$
 H_q=q^r\bar\lambda^{\,s}\Pi_1\,\operatorname{Tr}_{27q}^{27}
          \frac12\sum_{\epsilon=\pm1}
             \mathcal B_r(f_{\lambda,\epsilon,s},g_{-\epsilon}).         \tag{4}
$$
The two nebentypes multiply to one. The theta newforms have level $3q$, and the old translates have level dividing $27q$.

For the chart and rationality check put $x=NA,y=NB$ and
$$
       P_r(x,y)=\sum_{j=0}^r(-1)^j{s+r\choose r-j}{r\choose j}
                                     x^j y^{r-j}.
$$
The polynomial $A^sP_r(x,y)$ is harmonic for the norm form $NA+NB$: consecutive coefficients have ratio $-(r-j)^2/((j+1)(s+j+1))$, which cancels its two complex Laplacians. It is exactly the archimedean coefficient of the double theta bracket. Use the [two-chart trace in the hyperbolic Weil model](../notes/2026-12-14-a-cubic-character-of-one-projective-line-computes-the-full-tame-trace-in-the-rank-two-fermat-derivative.md), which acts only at $q$. For clarity the local sum on the mixed columns is zero at rank two, and is $q$ times the real color of the image line at rank one. Partial Fourier inversion on the second column gives the upper-row color when that row is nonzero and the opposite perpendicular color when it is zero. If both rows vanish the color is zero by the vanishing sum of the nontrivial character. The new denominators are exactly allowed at $\bar\lambda$. Clearing both variables by $\bar\lambda$ gives $NA+NB=qm$ at index $m$, and homogeneity removes exactly $\bar\lambda^{-s}q^{-r}$. The trace leaves the $3$-adic divisibility tests unchanged.

Consequently for $m\equiv1\bmod3$ one has exactly $a_m(H_q)=S(A^sP_r(x,y))$, with the complete ordered measure $1/36$ and the old colors of the linked calculation at this index. This includes $q\mid m$ with zero weight on the zero matrix. The color and the old norm test are invariant under conjugation of the pair and under swapping the two entries. Thus these coefficients are rational integers away from the fixed old denominators. The same scalar sum $S(1)$ vanishes at every such $m$: the undifferentiated product of the two genuine weight-one cusp forms with its old operator has trace in $S_2(\Gamma_0(27))$, and the old signed period at its first coefficient is zero. This space is one-dimensional with normalized generator $f_0$. Alternatively this is the rank-two old toric period followed by the full Hecke operators. If $p^2\mid m$, the mass of the nonprimitive part also vanishes, by scaling both entries by $p$ and using the mass at $m/p^2$.

## The integral normalization and the oriented coefficient

Modulo $p$, the homogeneous bracket reduces to $-(x+y)^r$: since $s+r=2p-1$, its first binomial coefficient modulo $p$ is $(-1)^{r-j}$ and $r$ is odd. Further $A^s\equiv x\bmod p$, also at nonunits. Symmetry gives $S(x)=qm S(1)/2=0$. This proves $H_q\in pV$. At a shell $x+y=M$ expand instead in $M,y$. The terms of orders zero and one are
$$
 P_r(M-y,y)=B_0 y^r-MB_1y^{r-1}+M^2(\text{integral polynomial}),
 \quad
 B_0={3p-3\choose p-2},\quad
 B_1=(p-2){3p-4\choose p-3}.
$$
This is Vandermonde's identity, also after replacing $j$ by $j{r\choose j}/r$. Both $B_0,B_1$ are divisible by $p$, and
$$
  B_0=\frac{2p}{3p-2}{3p-2\choose p-2}\equiv -p\bmod p^2 .
$$
When $p\mid m$ the nonprimitive positive-degree terms vanish modulo $p^3$. On the primitive terms $A^s y^r\equiv x/y\equiv-1\bmod p$. Their scalar mass is zero, including when $p$ divides $m$ just once and there are no nonprimitive pairs. The displayed expansion proves $a_{pm}(H_q)\in p^2\mathbf Z_p$ for every index. The good-level $T_p$ differs from coefficient selection by $p^{w-1}V_p$, giving the second full-lattice assertion of (1).

For $m=p^2,p^4$, write $X_m=S^*(Q_p(x))$ on the primitive shell. Formula (2) of the linked antiderivative calculation applies verbatim at either square power since $p^2\mid M$; in particular $S^*(A^s/y)\equiv-pX_m/2\bmod p^2$. Since $y^{p-1}=1+pQ_p(y)$, $Q_p(y)=Q_p(x)\bmod p$ and $A^s/y\equiv-1\bmod p$, it follows that
$$
          S^*(A^s y^{p-2})\equiv-\tfrac32pX_m\bmod p^2 .
$$
At this depth the $M B_1$ term vanishes modulo $p^3$, proving $a_m(H_q)/p^2\equiv3X_m/2\bmod p$. The [oriented single-shell formula and cancellation at the fourth shell](../notes/2026-12-14-one-inert-sphere-and-fixed-rational-functions-with-disjoint-divisors-read-both-original-fermat-digits.md), with the [passive weight-$2p$ normalization](../notes/2026-12-14-the-passive-zonal-theta-series-calibrates-the-ramified-hecke-generator-and-both-signed-fermat-digits.md), give $X_{p^2}=-U_{q,p}/p$ and $X_{p^4}=0\bmod p$. This proves the coefficient formula in (1).

## The complete marked block and the passive form

Use the fixed-level definite multiplicity calculation of [the weight-$2p$ block](../notes/2026-12-14-the-entire-weight-twice-the-prime-fermat-block-is-generated-by-its-bad-hecke-operator-and-the-genuine-zonal-row-has-only-the-original-hasse-line.md). The conductor of the residual system at $3$ is still $27$, and all the possible old conductor-three local types must be included. For the coefficient of degree $3p-3$ there is a quadratic determinant twist in the central-trivial definite normalization. To work with the unshifted residual classical eigenvalues, tensor by the quadratic Dirichlet character $(\cdot/p)$ of the reduced norm: at $p$ this cancels $\det^{-3(p-1)/2}$ modulo $p$, at good $l$ it cancels the weight normalization $l^{3(p-1)/2}$ modulo $p$, and at $3$ its unramified norm twist permutes the permitted old types. The integral interpretation of this finite twist is the same as in the [directed-edge comparison](../notes/2026-12-14-a-primitive-directed-edge-test-on-the-unique-weight-prime-plus-one-brandt-line-measures-half-the-entire-quadratic-midpoint-selmer-length.md). The finite old invariants and the finite stabilizers are exact at all sufficiently large $p$.

The residual coefficient $\operatorname{Sym}^{3p-3}$ maps onto the functions on $\mathbf P^1(\mathbf F_p)$ by evaluation, with kernel the Dickson polynomial times $\operatorname{Sym}^{2p-4}$. The quotient $1\oplus{\rm St}$ contributes one occurrence each, by the same scalar and weight-two Iwahori count as in the linked block calculation. In the kernel, evaluate the degree-$2p-4$ polynomials on nonzero vectors, homogeneous of scalar weight $p-3$. Its own kernel is Dickson times $\operatorname{Sym}^{p-5}$ and its quotient has the two factors of degrees $p-3$ and $2$, up to determinant twists. Indeed the homogeneous functions contain the degree-$p-3$ polynomials. Pairing with quadratics and summing products on the projective line annihilates this subspace, since every homogeneous polynomial of degree $p-1$ has zero projective sum modulo $p$. The pairing surjects onto the dual of the quadratics by point evaluations. These three smaller symmetric powers cannot contribute: for a nonordinary system their norm-one inertia exponents in the small weight range are respectively $\pm5,\pm3,\pm3$ modulo $p+1$, whereas the original exponents are $\pm1$. Ordinary systems restrict trivially on that norm-one inertia, and determinant twists do not affect this exclusion. Thus the full marked rank is two.

On its reduction the basis is $A_{\rm H}^3 f_0,A_{\rm H} f_0^p$. Both lift in the full Fourier lattice by high-weight Serre duality and are independent at indices $1,p$. In this basis $T=T_p$ kills the first and takes the second to the first. Newform multiplicity one and Nakayama give the full integral order $\mathbf Z_p[T]$ as in the linked calculation. The usual Cartier test works on $V$: a reduced form divided by $A_{\rm H}^3$ gives a differential with poles of order at most three at the supersingular points. One application of Cartier leaves at most simple poles, and the residues lie in $\mathbf F_{p^2}$ after unramified base extension at the supersingular points of $X_0(27)$. Over the rational coefficient field this gives
$$
                  (T-T^3)V\bmod p\ \subset\ \mathbf F_p A_{\rm H}^3f_0
$$
since the difference has no residues and the curve has genus one. This is the full-lattice argument of the [two-shell Cartier calculation](../notes/2026-12-14-two-primitive-quaternion-norm-shells-read-the-original-fermat-first-digit-through-the-ramified-quadratic-hecke-block.md) at pole order three.

Take the passive input $H^0=3\Pi_1\mathcal B_r(f_{1,s},g_1)$, where the finite characters are trivial, the high theta has its usual normalization, and $g_1=\frac16\sum_{B\in\mathcal O_K}Z^{NB}$ includes $B=0$. Both the constant and every nonzero multiple of nine are retained by its old coefficient sieve. The bracket is cuspidal since its positive-weight CM input is cuspidal. The ordered shell has measure $1/12$ after normalization. At $m\equiv1\bmod3$ its unweighted old mass is $a_m(f_0)$: each left-unit class gives the one integral norm-$m$ ideal in its Hecke sum, and the old matrix coefficient is exactly the fixed one. At all remaining indices the projection gives zero, as does $f_0$. Thus by the same polynomial reduction and the swap symmetry,
$$
                         H^0\equiv-\tfrac12 A_{\rm H}^3 f_0\bmod p.
$$
For $m=p^2,p^4$ the $p$-primitive masses are respectively $-p-1$ and $p^2+p$, since the full masses are $a_{p^2}(f_0)=-p,a_{p^4}(f_0)=p^2$ and scaling by $p$ gives the preceding full mass. On each primitive summand $A^s y^{p-2}\equiv-1$. All nonprimitive positive-degree terms vanish modulo $p^2$, including points with a zero coordinate. The same $B_0/p=-1\bmod p$ therefore gives the two actual values
$$
             a_{p^2}(H^0)/p=-1,\qquad a_{p^4}(H^0)/p=0\pmod p.
$$

Now $TH^0/p$ is integral. The Cartier test puts $(T^2-T^4)H^0/p$ on the marked Hasse line on reduction, with first coefficient $-1$. In particular $T$ has a nonzero characteristic-zero eigenvalue on the marked block. The fixed quadratic twist by the CM field preserves this block and interchanges the sign of $a_p$. At $3$ it preserves the conductor-three new type since its twist is tame and the supercuspidal parameter has zero wild invariants, as in the weight-$2p$ calculation. Thus the rank-two block has opposite nonzero eigenvalues and $T^2$ is a rational integral scalar divisible by $p$. Write $T^2=p v_p$. The reduction just calculated is $v_p(1-p v_p)e_0 H^0$, hence $v_p\equiv2\bmod p$. Its eigenvalues have valuation $1/2$, and the quadratic Eisenstein generator generates the full integer ring. This proves (2).

Finally $TH_q\in p^2V$ gives $e_0(H_q/p)=c A_{\rm H}^3f_0\bmod p$. Apply the Cartier test to $TH_q/p^2$. Its marked output is $v_p(1-pv_p)e_0(H_q/p)$; its first coefficient is $(a_{p^2}(H_q)-a_{p^4}(H_q))/p^2$. The good-level correction terms have the factor $p^{w-1}$ and disappear at this precision. Formula (1), the vanishing at the fourth shell and (2) give $2c=-3U_{q,p}/(2p)$, proving (3). A nonzero reduction in (3) still implies finiteness of the entire usual original primary by the inverse-weight criterion. The independent passive calculation controls the operator, while the remaining question concerns the valuation of the active Rankin–Cohen projection for at least one of the two fixed curves.
