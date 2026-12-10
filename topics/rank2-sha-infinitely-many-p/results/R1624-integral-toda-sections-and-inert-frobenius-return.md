# R1624 — Integral Toda sections and inert Frobenius return

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-integral-toda-sections-their-full-inert-frobenius-return-and-the-centered-smith-form.md)。以下保留全部证明正文。

# The integral Toda sections, their full inert Frobenius return, and the centered Smith form

Let \(E:y^2=x^3+1\), \(D=d/dz\) for \(dz=dx/(2y)\), and \(C=\sigma^{90}P(x^3)\), where \(P=P_{225}\) is [the original integral polynomial of degree fourteen](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md). Write \(h_n=D^nC(0)\). The first term of \(C\) is \(35z^6\). Define the consecutive Hankel Wronskians
$$
 \tau_m(z)=\det\big(D^{i+j}C(z)\big)_{0\le i,j<m},\qquad
 F_m=\tau_m/\sigma^{90m},\qquad F_0=1 .
$$

## An integral recurrence of linear pole degree

Every \(F_m\) belongs to \(\mathbf Z[x,y]/(y^2-x^3-1)\) and has pole order at most \(90m\) at \(O\). Indeed the change of the Taylor symbol at a fixed \(z\) by \(e^{ut}\) acts on the Hankel array by left and right triangular binomial translations with determinant one. Pull out \(\sigma(z)^{90}\) and center the Taylor expansion by subtracting \(90\zeta(z)t\) from its logarithmic multiplier. In the resulting derivatives the logarithm of the sigma multiplier has first derivative zero and its \(j\)-th derivative for \(j\ge2\) equals \(-90D^{j-2}x\). Its exponential derivatives are the integral complete Bell polynomials, as follows by summing over the set partitions of \(j\) labels. Multiplication by \(P(x(z+t)^3)\) uses integral binomial coefficients. Since \(Dx=2y,Dy=3x^2\), this gives the asserted integral affine polynomial determinant. The pole bound follows from the holomorphy of the original \(\tau_m\). All these polynomials are nonzero over characteristic zero: a vanishing Wronskian would give a constant linear relation among the first \(m\) derivatives of \(C\), whereas the fixed section has entire order two. A solution of a constant-coefficient differential equation is an exponential polynomial of order at most one.

The adjacent-minor determinant identity gives
$$
 F_{m+1}F_{m-1}=F_mD^2F_m-(DF_m)^2-90m x F_m^2,\qquad F_1=P(x^3).   \tag{1}
$$
In fact the same identity for \(\tau_m\) omits the last term, and \(D^2\log\sigma=-x\). For \(m=0,1\bmod6\) the transformation \(z\mapsto\zeta_6z\) fixes \(F_m\); thus \(F_m\) is an integer polynomial in \(X=x^3\) of degree at most \(15m\). Its coefficient of \(X^{15m}\), zero if the degree is smaller, is \(\tau_m(0)\). Put \(H_k(s)=\det(h_{6(i+j+s)})_{i,j<k}\), with indices starting at zero. Separating the six residue classes of the row and column indices gives
$$
       \tau_{6k}(0)=\pm H_k(0)H_k(1)^5,\qquad
       \tau_{6k+1}(0)=\pm H_{k+1}(0)H_k(1)^5.                       \tag{2}
$$
Only complementary residue classes pair. This retains the original central block even when the top polynomial coefficient vanishes.

## The whole first inert Hankel algebra

Let \(q>13\) be a good inert prime. Bars in the next calculations signify reduction modulo \(q\). These reductions work on an affine chart with either the original sigma frame or a torsion-translated frame \(\Sigma\) for which \(C=\Sigma^{90}P_*\). Put \(x_*=x(z)\) or \(x(z+B)\), respectively. Adjoin a *symbol* \(u\) with \(Du=-90x_*\), and use \(A=D+u\) on this polynomial algebra. The centered Hankel functional on polynomials in a new indeterminate \(X_0\) is
$$
             L_{P_*}(X_0^n)=(A^nP_*)|_{u=0}.
$$
It is the centered logarithmic-frame calculation above and represents \(\tau_m/\Sigma^{90m}\) by its leading Hankel determinant. This construction is algebraic even where the variable logarithmic gauge does not define an integral ordinary power series.

On the elliptic function field \(D^q=0\) and
\(\kappa=-90D^{q-1}x_*\) is a nonzero constant in \(\mathbf F_q\). For completeness the Cartier coefficient of \(dx/(2y)\) is zero by the powers of \(x\) in \((x^3+1)^{(q-1)/2}\). Thus the differential is exact on the function field, \(ds=dx/(2y)\), and \(D^q=0\) by expansion in the basis \(1,s,\ldots,s^{q-1}\) over the \(q\)-th powers. The Cartier coefficient of \(x\,dx/(2y)\) is \(\binom{(q-1)/2}{(q-2)/3}\ne0\): the term of degree \(q-1\) is the unique contributing one. In the same basis \(D^{q-1}x\) is minus the \(q\)-th power of this coefficient. Translation preserves the invariant differential and the constant.

Consequently \(D^q=\kappa\partial_u\) after adjoining \(u\). With \(\eta(u)=u^q-90D^{q-2}x_*\) one has \(D\eta(u)=\kappa\) and
$$
                  A^q=\kappa\partial_u+\eta(u).
$$
Indeed the Leibniz rule reduces the multiplication term to \(A^q1=u^q+D^{q-1}u\): every partition multiplicity in the \(q\)-th Bell polynomial except those from \(q\) singletons or one block of size \(q\) is divisible by \(q\). Write \(\eta=\eta(0)\) and \(J=X_0^q-\eta\). For any nonnegative \(n,b\) one obtains the exact moment rule
$$
      L_{P_*}(X_0^n J^b)=\kappa^b (n)_b L_{P_*}(X_0^{n-b}),           \tag{3}
$$
where the right side is zero for \(b>n\). To check it, expand \(J^b\) with its coefficient fixed at the point of evaluation. Before setting \(u=0\), \(A^{qj}P_*=\eta(u)^jP_*\), since \(\partial_u\eta(u)=0\). Apply \(A^n\) to this expression, using \(D\eta(u)=\kappa\). After summing the binomial expansion only the \(b\)-th derivative of the translated \(b\)-th power survives. This gives (3).

The functional factors through the free rank-\(q^2\) algebra \(R[X_0]/(J^q)\), where \(R\) is the chosen coefficient ring of regular functions. Use the monic basis \(X_0^rJ^a\) with \(0\le a,r<q\), in increasing order \(qa+r\). Pair two such elements by multiplication and application of \(L_{P_*}\). The blocks with \(a+b\ge q\) vanish. If \(a+b=q-1\), only \(r+s=q-1\) survives, with value
\((q-1)!\kappa^{q-1}P_*=-P_*\). This gives
$$
                 F_{q^2}\equiv-P(x^3)^{q^2}\pmod q,\qquad
                 F_m\equiv0\pmod q\quad(m>q^2).                       \tag{4}
$$
The sign of reversal on \(q^2\) coordinates is positive since \(q^2=1\bmod8\). Equation (4) is an identity of sections in the original affine model, and the same calculation holds for any of the regular local frames with \(P_*\) replacing \(P(x^3)\).

## Exact centered Smith factors at the original point

The pairing for \(L_1\) is unimodular by the preceding antidiagonal calculation. In this same algebra the pairing for \(L_{P_*}\) is its product with multiplication by
$$
       B_{P_*}(J)=\sum_{j=0}^{q-1}\frac{D^jP_*}{j!\,\kappa^j}J^j.
$$
To see this, pair with each monomial \(X_0^n\) and apply (3). The result is \(\sum_j\binom nj (D^jP_*)L_1(X_0^{n-j})=L_{P_*}(X_0^n)\) by Leibniz and \(D^qP_*=0\). Since \(J^q=0\), \(P_*\mapsto B_{P_*}\) is an algebra homomorphism.

Work over the completed special-fiber local ring \(R=k[[t]]\) at a point where \(x_*\) and \(P_*\) are regular. One can take \(t=(\eta-\eta(\mathrm{point}))/\kappa\), which satisfies \(Dt=1\). If \(P_*\) has a zero of order \(e<q\), then \(B_{P_*}(J)\) is a unit times \((t+J/\kappa)^e\). The algebra is free of rank \(q\) over \(R[J]/(J^q)\); this follows from the monic equation \(X_0^q=J+\eta\). On putting \(Z=t+J/\kappa\), the quotient by \(Z^e\) in this latter algebra is \(R[Z]/(t^q,Z^e)\), since \(Z^q=t^q\). Therefore the Smith form of the full \(q^2\) centered moment array over \(R\) consists of \(q^2-qe\) units and \(qe\) copies of \(t^q\).

For the original origin take the rational two-torsion point \(B=(-1,0)\). Its reduced translated sigma \(S_B\) is even with value one at zero, and the sigma addition law gives \(S_B(z)^2=\sigma(z)^2(x(z)+1)\). Hence in the chart \(\Sigma=S_B\) the actual input is \(P_*=P(x^3)/(x+1)^{45}\), of order \(e=6\) at \(O\) with leading coefficient \(35\). The logarithmic centering at \(O\) is zero by evenness. Thus \((h_{i+j}\bmod q)_{i,j<q^2}\) itself has rank \(q^2-6q\). Over the completed special-fiber parameter ring the \(6q\) nonunit factors of its centered deformation are all exactly \(t^q\). These valuations are in the geometric parameter at characteristic \(q\).

## The native block in the next arithmetic digit

For the native arithmetic digit instead use [the true corrected Newton expansion](../notes/2026-12-10-the-exact-inert-factorial-content-of-the-original-theta-jets-and-the-collective-cost-of-the-six-step-reference.md). Set \(Q=q+1\), let \(c_q\) be its curvature coefficient of valuation \(-1\), and let \(M=M_{q,0}\). Then for \(0\le n<q\),
$$
        \frac{h_{Qn}}q \equiv
                 (-qc_q)^n\, n!\,n\,\frac{M'(0)}q \pmod q.           \tag{5}
$$
Here \(M(0)=0\) and every term of Taylor degree at least two is divisible by \(q^2\), so \(M(n)\equiv nM'(0)\bmod q^2\). The exact multiplier from \(M(n)\) to \(h_{Qn}\) is \((Qn)!c_q^n/n!\). Removing the multiples of \(q\) from the factorial gives \((Qn)!/(q^n n!)\equiv(-1)^n n!\bmod q\) in this range. This proves (5), including at zero.

Let \(r\le(q+1)/2\). After unit diagonal changes the matrix \((h_{Q(i+j)}/q)_{i,j<r}\bmod q\) is the scalar \(M'(0)/q\) times \(((i+j)(i+j)!)_{i,j<r}\). The latter has rank at least \(r-1\). Indeed the functional on polynomials with \(n\)-th moment \(n!\) has nondegenerate form on degrees at most \(r\): \(\det((i+j)!)_{0\le i,j\le r}=\prod_{j=0}^r(j!)^2\), by Vandermonde after removing the row factorials. The claimed smaller form pairs \(f\) against \((X_0-1)g\) for \(\deg f,\deg g<r\), since \((n+1)!-n!=n\,n!\). Its kernel is at most one-dimensional by the codimension of the first space and the injectivity of multiplication by \(X_0-1\). Thus the first normalized native block has rank at least \(r-1\) at a unit derivative, and rank zero if \(v_qM'(0)>1\). The former condition suffices for finiteness of the usual primary group.

The full matrix in (4) has order \(q^2\); the block in (5) has order of size \(q\) and uses stride \(q+1\). The geometric \(6q\) defect is present at every retained inert prime. Determining a further arithmetic digit in the same fixed global minor, or proving nonzero native derivatives at infinitely many primes, still requires additional input.
