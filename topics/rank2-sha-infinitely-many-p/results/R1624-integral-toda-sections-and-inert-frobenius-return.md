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


## 补证：The original principal Hankel minor at inert square size

完整补证原稿见 [来源笔记](../notes/2026-12-10-an-exact-inert-valuation-for-a-nonzero-principal-hankel-minor-of-the-original-theta-derivatives.md)。以下保留全部证明正文。

# An exact inert valuation for a nonzero principal Hankel minor of the original theta derivatives

Use \(h_n=D^nC(0)\) for \(C=\sigma^{90}P_{225}(x^3)\) on \(y^2=x^3+1\). For each retained inert prime \(q>13\) put \(Q=q+1\), \(k=(q^2-1)/6\). Then the following determinant is a nonzero rational integer with a specified valuation:
$$
           v_q\det\bigl(h_{6(i+j)}\bigr)_{0\le i,j\le k}=q.           \tag{1}
$$
The matrix uses the same original sequence at every prime. Its size depends on \(q\). We also identify the exact number of elementary divisors of valuation at least two in the adjacent shifted block.

## The first unit block and the second digit

Work first with the full \(q^2\) square matrix \((h_{i+j})\), starting at index zero. Put \(u=q^2-6q\). In the [regular two-torsion frame and its moment formula](../notes/2026-12-10-the-integral-toda-sections-their-full-inert-frobenius-return-and-the-centered-smith-form.md), the scalar \(\eta\) at the origin is zero. Indeed \(x(z+(-1,0))\) is even and \(q-2\) is odd. For \(0\le a,r<q\) the centered formula becomes
$$
        h_{qa+r}\equiv \kappa^a(r)_a h_{r-a}\pmod q,                 \tag{2}
$$
where the right side is zero for \(r<a\), and \(\kappa\in\mathbf F_q^\times\) is the curvature constant of that frame. For \(n\ge q^2\) the moments vanish modulo \(q\) by the same truncated algebra. For \(u\le n<q^2\), (2) gives zero because \(r-a<6\), while \(n=u-1\) gives the nonzero sixth moment. Thus the first \(u\) rows and columns form an invertible antitriangular leading block modulo \(q\); every entry outside it is zero modulo \(q\).

Eliminate this leading block over \(\mathbf Z_q\). Its off-diagonal rectangles have all entries divisible by \(q\), so after dividing the remaining Schur complement by \(q\) its reduction is the \(6q\) square Hankel matrix with entries \(b_{i+j}\), where
$$
              b_s=h_{2u+s}/q\bmod q,\qquad 0\le s\le12q-2.           \tag{3}
$$
We compute its entire list of nonzero antidiagonals. Write \(2u+s=Qm+r\) with \(0\le r\le q\), and \(m=2q-j\). Here \(2\le j\le14\). From the corrected Newton expansion,
$$
 h_{Qm+r}=\frac{(Qm+r)!}{(qm)!}
              \frac{(qm)!\,c_q^m}{m!}\,M_r(m).
$$
The second factor is a unit reducing to \(\rho^m\) with \(\rho=-q c_q\bmod q\), since each complete block of residues prime to \(q\) has product \(-1\bmod q\). The first factor has at least one multiple of \(q\); its valuation can be exactly one only for \(r<j\). In that case the length of the interval is \(m+r\) between \(q\) and \(2q-1\), its sole multiple of \(q\) is \(q(m+1)\), and \(m+1\not\equiv0\bmod q\). The reduction of \(M_r(m)\) is \(H_r=h_r/r!\) for the relevant \(r<j\), so the nonzero possibilities are \(r=6,12\). Their actual values are \(H_6=35,\ H_{12}=-1300\). The latter follows directly from \(x=z^{-2}-z^4/7+\cdots\), \(\sigma^{90}=z^{90}(1+3z^6/7+\cdots)\), and the two leading coefficients \(35,-1105\) of \(P_{225}\).

At the indicated positions one therefore has
$$
 b_s=(j-1)\frac{(-1)^{j-r}}{(j-r-1)!}\rho^{2q-j}H_r .              \tag{4}
$$
This follows by removing \(q(m+1)\) from the factorial interval and using Wilson's formula on the residual factorial \((q-j+r)!\). The full support is
$$
 s=q-7+iQ\quad(0\le i\le6),\qquad s=q-1 .
$$
The first positions come from \(r=6,\,j=13-i\), the last from \(r=12,\,j=13\). At \(j=14\) the lower end of the original interval imposes \(r\ge14\). All listed values are units. Comparing (2) at \(n=q+7\) with the first \(m=1,r=6\) Newton formula also gives \(\rho=\kappa\).

## A complementary inverse of size \(q\)

Set \(R=7q-1\), the last nonzero index of \(b\), and extend \(b_s\) by zero beyond \(R\). The Hankel matrix \(H=(b_{i+j})_{0\le i,j\le R}\) is invertible. Reversing its columns gives a triangular Toeplitz matrix, whence
$$
 (H^{-1})_{ij}=[z^{i+j-R}]
           \left(\sum_{l=0}^R b_{R-l}z^l\right)^{-1}.                \tag{5}
$$
A negative-index coefficient is zero. The nullity of the first \(6q\) principal block of \(H\) equals that of the complementary \(q\) principal block of \(H^{-1}\): pad a kernel vector of the first block by zeros and apply \(H\), and use \(H^{-1}\) for the inverse identification.

Write the reverse polynomial as \(V(z^Q)+B z^{6q}\), \(\deg V=6\), with \(V(0)\) and \(B=b_{q-1}\) units. In the complementary block the exponent in (5) ranges from \(5q+1\) through \(7q-1\). Only \(5Q,6q,6Q\) contribute. Indeed up to that precision the inverse is \(1/V(z^Q)-Bz^{6q}/V(z^Q)^2\). Starting the complementary block at zero again, its three possible antidiagonals have sums \(4,q-1,q+5\) with values respectively
$$
       A=[y^5]\,1/V(y),\qquad B'=-B/V(0)^2,\qquad
       C'=[y^6]\,1/V(y).
$$
In particular \(B'\) is nonzero. Reversing its \(q\) columns gives a matrix with diagonal \(B'\), lower shift six with coefficient \(C'\), and upper shift \(q-5\) with coefficient \(A\). Put \(v=(q+1)/6\). The classes \(0,\ldots,4\bmod6\) each give a block of size \(v\) with the same bidiagonal matrix and one upper-right entry \(A\). Class five gives a block of size \(v-1\) with just the bidiagonal matrix. Thus the short block is invertible. Each equal long block has nullity at most one, and it is singular exactly when
$$
                        (B')^v+(-1)^{v-1}A(C')^{v-1}=0.             \tag{6}
$$

For clarity the complement identification preserves the required class. The matrix \(H\) is supported on \(i+j=4\bmod6\); its inverse interchanges the same classes, and the complementary shift \(6q\) is zero modulo six. Class five is self-paired, also after reversing the complementary columns. The original Schur block starts at \(u=1\bmod6\), so its class five is exactly the original class zero. The first unit block likewise pairs opposite original classes: the initial \(u\) indices contain \(q\) fewer indices of each residue class than the full \(q^2\) indices. Elimination therefore applies separately to every angular block. It follows that the central block in (1) has precisely \(q\) elementary divisors of valuation one, all its others being units. This proves (1). For the shifted matrix \((h_{6(i+j+1)})_{0\le i,j<k}\), there are again \(q\) nonunit elementary divisors; exactly one has valuation at least two when (6) holds, and none does otherwise.

One may express (6) using fixed rational constants. Put
$$
 e_j=[y^j]\left(\sum_{l=0}^6(1+l/6)(-y)^l/l!\right)^{-1},
             \qquad s=-2H_{12}/H_6 .
$$
Formula (4) gives \(V(y)=V(0)\sum_{l=0}^6(1+l/6)(-y/\rho)^l/l!\). Dividing \(A,B',C'\) by the common unit \(V(0)^{-1}\rho^{-6}\) gives \(\rho e_5,s,e_6\). Thus the test is \(s^v+(-1)^{v-1}\kappa e_5 e_6^{v-1}=0\bmod q\), including primes dividing \(e_5e_6\). No division by these constants is needed.

The native first derivative concerns the sparse stride \(q+1\) block. Formula (1) shows exactly how the full angular-zero principal determinant at this size accommodates that subblock: the central determinant has the same \(q\)-valuation at every retained inert prime, including when the native first digit vanishes. This supplies a nonzero global minor and an exact valuation at its matched prime; the argument does not compute its valuations at other primes.


## 补证：A nonzero stride minor with all exterior denominators controlled

完整补证原稿见 [来源笔记](../notes/2026-12-10-an-explicit-nonzero-stride-minor-with-all-exterior-denominators-controlled-under-the-finite-prime-hypothesis.md)。以下保留全部证明正文。

# An explicit nonzero stride minor with all exterior denominators controlled under the finite-prime hypothesis

Keep \(h_n=D^nC(0)\), the original section \(C=\sigma^{90}P_{225}(x^3)\), the fixed exceptional set \(S\), and [the fixed divisor \(W_n\) of the Cayley polynomial](../notes/2026-12-10-the-cayley-fixed-divisor-and-the-exact-strong-divisibility-law-of-the-single-theta-denominators.md). Put \(Q_q=q-\chi(q)\) for \(q\notin S\). At an inert prime the explicit factorial content has exponent
$$
                  c_q(n)=v_q\big(n!/(q\lfloor n/(q+1)\rfloor)!\big).
$$
Retain it only on the native class, by setting
$$
 D_*(n)=\prod_{\substack{q\notin S\ {\rm inert}\\ q+1\mid n}}q^{c_q(n)},
 \qquad
 Y_0=0,\qquad Y_n=\frac{h_n\operatorname{rad}(W_n)}{D_*(n)W_n^2}
                         \quad(n\ge1).                               \tag{1}
$$
This is a fixed rational sequence. All products in its definition are finite and there are no unknown local derivatives in it.

At every index its reduced denominator is explicitly
$$
       \operatorname{den}Y_n
       =\prod_{\substack{q\notin S\\Q_q\mid n}}
                     q^{\max(0,v_qn-s_q)}\quad\mid n,                 \tag{2}
$$
where \(s_q=v_q(L'_{q,0}(0)/q)\) is the true normalized derivative valuation, including infinity for zero. At a nonnative place \(h_n\) is multiplied by a unit. At a native place put \(b=v_qn\); \(h_n/D_*(n)\) has the valuation of the native germ \(L_{q,0}(n)\), and the further denominator has exponent \(1+2b\). By the exact two-term truncation \(L_{q,0}(z)=A_qz+q^2z^2H(z)\), its valuation when less than \(2+2b\) is \(1+b+s_q\). This proves (2). At a place with infinite usual primary group one has \(s_q=\infty\), and all native terms \(Y_n\) are divisible by \(q\). This last whole native vanishing explains the factor \(\operatorname{rad}(W_n)\) in (1).

## A specified principal minor

Fix \(6\mid L\) and let \(n_0\) be the smallest nonnegative multiple of \(L\) with \(h_{n_0}\ne0\). It is positive and finite by the previously established [order of the original theta section on each such progression](../notes/2026-12-10-a-rational-matrix-for-both-reductions-and-the-growth-of-its-arithmetic-rows.md). Take an inert prime \(q\notin S\) such that
$$
 q=-1\bmod L,\qquad q>n_0+1,\qquad q\nmid h_{n_0},\qquad
                    \Sha(E_{225}/\mathbf Q)[q^\infty]\text{ is infinite}.
$$
In particular if there are just finitely many primes with finite usual primary group, all sufficiently large primes of the progression satisfy these conditions. Define
$$
          n_* = q^2-qn_0-1,\qquad m=n_*/L+1.
$$
Then the single rational determinant
$$
             \Delta_m(L)=\det(Y_{L(i+j)})_{0\le i,j<m}                \tag{3}
$$
is a \(q\)-adic unit.

Indeed [the centered Frobenius calculation](../notes/2026-12-10-the-integral-toda-sections-their-full-inert-frobenius-return-and-the-centered-smith-form.md) gives \(h_{qa+r}\equiv \kappa^a(r)_a h_{r-a}\bmod q\) for \(0\le a,r<q\), with zero for \(r<a\). The centered moment in every degree \(\ge q^2\) is zero modulo \(q\). For \(L\mid qa+r\), one has \(L\mid r-a\). After \(n_*=q(q-1-n_0)+(q-1)\) any nonnegative \(r-a\) is smaller than \(n_0\), so the moment vanishes. At \(n_*\) its reduction is \(-\kappa^{-n_0}h_{n_0}/n_0!\ne0\). Now \(n_*\equiv n_0\bmod(q+1)\), with \(0<n_0<q+1\), so (1) preserves its unit valuation. At all larger *nonnative* indices on this progression (1) preserves vanishing modulo \(q\), while every *native* \(Y_n\) is zero modulo \(q\) by (2) and the preceding valuation calculation. Thus \(\sum_{j\ge0}Y_{Lj}T^j\bmod q\) is a polynomial of exact degree \(m-1\). This makes (3) antitriangular with a unit antidiagonal after reversing one ordering.

## Other primes on the same determinant

For every \(m\ge2\), including those in (3), a common denominator of all entries divides \(L\,\operatorname{lcm}(1,\ldots,2m)\) by (2). Thus the logarithm of the entire reduced denominator of the determinant is \(O(m\log(2L)+m^2)\). Under the finite-prime hypothesis there is a stronger bound
$$
               \log \operatorname{den}\Delta_m(L)
                         =O_G(m\log(2Lm)),                           \tag{4}
$$
where \(G\) is the finite set of retained primes with finite whole usual primary group. Only primes of \(G\) can occur in the entry denominators, and each has exponent at most \(\lfloor\log(2Lm)/\log p\rfloor\). This proves (4) without selecting a different minor to clear different primes.

At any other retained inert prime \(p\) with infinite whole usual primary group the same method gives \(Y_n\equiv0\bmod p\) at every \(n\ge p^2-6p\): for nonnative indices use the centered formula and \(h_0=\cdots=h_5=0\), and for native indices use (1). Hence the matrix in (3) has rank at most
\(\min(m,\lceil(p^2-6p)/L\rceil)\) after reduction there. Its nonzero determinant satisfies
$$
 v_p\Delta_m(L)\ \ge\
           \max\!\left(0,m-\left\lceil(p^2-6p)/L\right\rceil\right). \tag{5}
$$
If \(G\) is finite, the sum of the displayed lower bounds times \(\log p\) over retained inert primes outside \(G\), for each fixed \(L\), is
$$
                \left(\frac{\sqrt L}{3}+o_L(1)\right)m^{3/2}.
$$
This follows by partial summation of the prime number theorem in the inert class, integrating \((m-x^2/L)_+\) with density \(1/2\). The \(6p/L\) and rounding errors in the active range, the bounded change at its upper endpoint, and the finitely many discarded primes all contribute \(o_L(m^{3/2})\).

Here the quantities in (4) and (5) and the unit at the selected prime all concern the same nonzero integer numerator of (3), with its true reduced denominator accounted for. The lower bound in (5) alone remains smaller than the available Archimedean factorial scale of the determinant, and does not prove infinitude.


## 补证：All prescribed native places with an integral affine stride

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-marked-affine-stride-with-no-exterior-denominators-and-all-prescribed-native-places.md)。以下保留全部证明正文。

# A marked affine stride with no exterior denominators and all prescribed native places

Use the fixed rational coefficients \(Y_n\) of [the explicit principal minor](../notes/2026-12-10-an-explicit-nonzero-stride-minor-with-all-exterior-denominators-controlled-under-the-finite-prime-hypothesis.md), built from the single original theta derivative \(h_n\), the native inert factorial and the Cayley fixed divisor. Recall their exact denominator and the stronger native vanishing at retained primes with infinite usual primary group:
$$
 \operatorname{den}Y_n=\prod_{\substack{p\notin S\\p-\chi(p)\mid n}}
                        p^{(v_p n-s_p)_+},\qquad
 \bigl(s_p=\infty,\ p-\chi(p)\mid n\bigr)\ \Longrightarrow\
                              v_p(Y_n)\ge1.                           \tag{1}
$$
Here \(s_p=v_p(L'_{p,0}(0)/p)\) with infinity for a zero derivative.

Assume the set \(G=\{p\notin S:s_p<\infty\}\) is finite and put \(M=\prod_{p\in G}p\). This product is greater than one since it contains the certified prime \(89\). Let \(L_0\) be *any* positive multiple of \(90\). There exists a fixed \(a\), independent of \(L_0\), for which
$$
              b=89^aL_0,\qquad h_b\ne0 .
$$
Indeed the native germ at \(89\) has a simple zero. On a sufficiently small punctured disk its first term after division by its argument is a unit times a fixed nonzero scalar. Every index \(89^a L_0\) is native there and belongs to that disk when \(a\) is sufficiently large, by the inert coefficient formula.

Set \(Z_j=bY_{b(1+Mj)}\), \(j\ge0\). All \(Z_j\) are rational integers. In fact at each \(p\in G\) the valuation of the index is precisely \(v_p b\), independently of \(j\), so the denominator in (1) divides \(b\). All other places are integral already. Every prescribed native place \(p-\chi(p)\mid L_0\) sees the same genuine native angular component throughout. For \(p\notin G\) the index \(b(1+Mj)\) tends to zero \(p\)-adically on taking \(j\) to \(-1/M\), a rational center common to all these places. In particular (1) gives \(p\mid Z_j\) for every \(j\) at each such retained \(p\notin G\). This construction allows \(L_0\) to have prime factors in \(G\).

There are explicitly specified unbounded orders at which the principal determinant of these integers is nonzero. Take
$$
       q=-1\bmod bM,\qquad q>b+1,\qquad q\notin S,\qquad q\nmid h_b
$$
prime. Infinitely many such \(q\) exist by Dirichlet's theorem, and they are inert. The progression \(b\bmod bM\) is wholly nonnative at \(q\). In the centered Frobenius formula \(h_{qc+r}\equiv\kappa^c(r)_c h_{r-c}\bmod q\), the nonnegative integer \(r-c\) in this progression is at least \(b\). The largest degree with nonzero coefficient is exactly \(n_*=q^2-qb-1\): it is obtained at \(c=q-1-b,r=q-1\) and its coefficient is \(-\kappa^{-b}h_b/b!\bmod q\). Beyond that degree within the first \(q^2\) moments the candidate \(r-c\) is too small; all moments from \(q^2\) on vanish modulo \(q\). Since \(q+1\) is divisible by \(bM\), one has \(n_*\equiv b\bmod bM\). In every index in this progression the factor multiplying \(h_n\) in \(bY_n\) is a \(q\)-unit. It follows that for
$$
                  m=1+\frac{q^2-qb-1-b}{bM}
$$
the integer \(\det(Z_{i+j})_{0\le i,j<m}\) is a \(q\)-adic unit by its last nonzero antidiagonal. This auxiliary nonvanishing uses no information about the usual group at \(q\).

For each retained inert \(r\notin G\) the mod-\(r\) polynomial cutoff for \(Y_n\) remains \(r^2-6r\). Thus the rank of this same marked integral matrix modulo \(r\) is at most
$$
 \min\!\left(m,\max\!\left(0,\left\lceil
                (r^2-6r-b)/(bM)\right\rceil\right)\right).
$$
It is zero at a retained inert or split \(r\notin G\) if \(r-\chi(r)\mid b\). The analytic native data and their indices are unchanged by the choice of \(M\). The integer weights from the other primes can still vary with \(j\); integrality on this progression does not establish a divided-difference bound for those weights. The Archimedean height and the net gain from the native conditions remain to be controlled on the same determinant.


## 补证：The ordinary spectral curve and exact factorial content at all depths

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-ordinary-artin-schreier-spectral-curve-and-the-exact-factorial-content-of-the-original-theta-hankel-determinants.md)。以下保留全部证明正文。

# The ordinary Artin–Schreier spectral curve and the exact factorial content of the original theta Hankel determinants

Let \(E:y^2=x^3+1,\ D=d/dz,\ dz=dx/(2y)\), and \(C=\sigma^{90}P_{225}(x^3)\). Put \(h_n=D^nC(0)\). Take a sufficiently large split prime \(q\), a place \(\pi\mid q\) of \(K=\mathbf Q(\sqrt{-3})\), and \(k=\overline{\mathbf F}_q\). All finite algebra calculations here take place at the good ordinary fibre. The additive moment is the one for the entire section \(C\), including the connected Euler term. We first identify its first spectral cover intrinsically and then compute a characteristic-zero determinant at every depth.

## The connected unramified spectral cover

Put \(B=(-1,0),\ x_*(z)=x(z+B)\).
In the reduced frame \(\Sigma=S_B\) of [the integral Toda sections](../notes/2026-12-10-the-integral-toda-sections-their-full-inert-frobenius-return-and-the-centered-smith-form.md) one has
\[
      P_*=C/\Sigma^{90}=P_{225}(x^3)/(x+1)^{45}.
\]
Thus \(P_*\) is a section of \(\mathcal O(90[-B])\) in the rational-function convention. To compute centered moments at a point use the formal symbol \(u\) with \(Du=-90x_*\), set \(A=D+u\), and put \(L(T^n)=(A^nP_*)|_{u=0}\). At \(O\) this gives \(h_n\bmod q\), since \(\Sigma(0)=1,\ D\Sigma(0)=0\).

Write \(a\in\mathbf F_q^\times\) for the constant defined by \(D^q=aD\) on \(k(E)\). Indeed \(D^q\) is a translation-invariant derivation and its coefficient is nonzero by ordinarity. One has
\[
    D^{q-1}x_*=a x_*.
\]
The derivative of the difference vanishes, so it is a \(q\)-th power in the function field. Its sole possible pole, at \(-B\), has order at most \(q+1\); a \(q\)-th root with a single pole of order one is impossible on an elliptic curve. The difference is therefore constant. In the coordinate centered at \(-B\), rotation by a primitive sixth root scales both terms with the same nontrivial weight since \(6\mid q-1\). The constant vanishes.

Let \(\eta=-90D^{q-2}x_*\). The equation
\[
                     X^q-aX=\eta                                      \tag{1}
\]
defines a connected unramified cover \(\pi_1:E'\to E\) of degree \(q\). To verify the claim at the only possible pole, use the parameter \(t=-x_*/y_*\) at \(-B\). Its leading term is \(z+B\) in a local additive coordinate, and \(Dt=1+O(t^6),\ x_*=t^{-2}+O(t^4)\). The leading coefficient of \(D^{q-2}x_*\) at order \(-q\) is \((-1)^{q-2}(q-1)!=1\) modulo \(q\). Since \(D\eta=-90a x_*\), its principal part is exactly
\[
               -90t^{-q}+90a t^{-1}=(-90/t)^q-a(-90/t).
\]
In fact subtracting the displayed principal part removes the term of order \(-q\) and leaves a function whose derivative is regular. No negative order strictly smaller than \(q\) can survive. Thus changing \(X\) by \(90/t\) gives a regular Artin–Schreier equation with unit derivative. Conversely a rational solution of (1) would have one simple pole at \(-B\), which is impossible. Over \(k\) the group of translations of a geometric fibre is the constant group \(\lambda\mathbf F_q,\ \lambda^{q-1}=a\). Its prime order proves connectedness. The projective smooth cover has genus one. With the lift \((O,0)\) as origin it is an étale isogeny; here \(\eta(O)=0\) by evenness of \(x_*\) at \(O\).

On \(E'\) one has \(DX=90x_*\). The twisted derivative \(\nabla=D-X\) acts regularly on \(\pi_1^*\mathcal O(90[-B])\): the polar term of \(-X\) is \(90/t\), which cancels the logarithmic derivative of the local generator \(t^{-90}\). On all rational sections
\[
                          \nabla^q=a\nabla .                           \tag{2}
\]
Indeed \(D^q=aD\) extends over the separable function-field extension, and in the \(q\)-th power of \(D-X\) the multiplication part is \((-X)^q+D^{q-1}(-X)\). The last derivative is \(\eta\); (1) gives (2).

The following is a nonzero global horizontal section:
\[
              f=\left(1-a^{-1}\nabla^{q-1}\right)\pi_1^*P_* .         \tag{3}
\]
The \(q\) deck translates of \(f\) sum to \(\pi_1^*P_*\), by the polynomial identity \(\sum_{j\in\mathbf F_q}(1-(Z-j\lambda)^{q-1}/a)=1\). Each zero of \(f\), including in the chart of \(-B\), has multiplicity divisible by \(q\): in a regular line frame a horizontal scalar satisfies \(Df_0=c f_0\) with \(c\) regular and \(D\) a nowhere-zero vector field. Thus (3) has at most ninety distinct geometric zeros on the *entire* cover. On a geometric fibre, the spectral mass at a label \(X_0\) is \(f(P,X_0)\). In fact \(D(-X)=-90x_*\) is exactly the centered-symbol rule. Translation of the starting symbol to \(-X_0\) gives the idempotent with the other \(q-1\) labels as roots. Alternatively, on symbols \(A^q-aA\) is multiplication by \(u^q-au+\eta\), which is horizontal because \(D\eta=-90a x_*\); evaluating powers at \(u=0\) proves that \(L\) factors through (1). At \(O\) the idempotents have the familiar form \(1-(T-j\lambda)^{q-1}/a\). This realizes the finite differential calculation on a proper spectral curve.

## All additive cylinders for the original numerator

For the full ordinary measure \(\mu_C\) use its integral Igusa normalization, so that \(\int x^n\,d\mu_C=\Omega_q^n h_n\) with \(\Omega_q\) a unit. For \(N=q^s,\ s\ge1\), the [opposite-ray Fourier transform, (2), (9), and the model norm calculation](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) gives
\[
             \mu_C(j+N\mathbf Z_q)
                = (\eta_C/\bar\pi)^s C_{\bar\pi}(Q'_{s,j}).
\]
The marking \(j\mapsto Q'_{s,j}\) is an isomorphism of finite groups onto \(E[\bar\pi^s]\), and the right side is a unit exactly when the reduced section is nonzero at this étale point. For this target the exceptional residue class can be determined exactly. Its [six-factor divisor, (2)](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md) is
\[
 E[3\delta]+2E[2\delta]+E[5]+E[2+3\omega]+E[2+3\omega^2].
\]
Every one of these is a prime-to-\(q\) subgroup, whereas the \(Q'_{s,j}\) have \(q\)-power order, preserved by reduction. Thus precisely the class \(j=0\) has zero mass, with equality already in characteristic zero. Every other class has unit mass, including nonzero labels divisible by \(q\). This determines the original fibre of (3) at depth one after rescaling its moment variable by the Igusa unit.

## A prescribed nonzero minor with an exact local valuation

Put \(m=N-1\). For the *same* characteristic-zero principal Hankel determinant of the original \(h_n\) one has
\[
 \boxed{\displaystyle
 v_q\det(h_{i+j})_{0\le i,j<m}
       =2\sum_{i=0}^{m-1}v_q(i!).}                                  \tag{4}
\]
The normalized Gram array pairs \(\binom{x}{i}\) with \(\binom{x}{j}\) under \(\mu_C\). It is integral. For \(i<N\), the binomial polynomial reduced modulo \(q\) depends only on the input modulo \(N\), by \((1+T)^N\equiv1+T^N\bmod q\) and continuity. Restricting this evaluation matrix to the representatives \(1,\ldots,N-1\) gives a square matrix with determinant one: the determinant in consecutive integer arguments is the Vandermonde divided by \(\prod_{i<m}i!\). All masses on these representatives are units and the excluded mass is zero. Hence the normalized Gram determinant is a unit. The leading coefficients of the binomial polynomials are \(1/i!\), and the Igusa factors on the rows and columns are units, proving (4). With \(N\) rows and columns the normalized Gram array instead has residue rank exactly \(N-1\), by the full triangular Pascal evaluation at \(0,\ldots,N-1\).

For the six-step arrays \(H_k(b)=\det(h_{6(i+j+b)})_{0\le i,j<k}\), take \(k=(q^s-1)/6\). Equation (2) of the integral Toda calculation gives
\[
        v_q H_k(0)+5v_q H_k(1)=2\sum_{i<6k}v_q(i!).
\]
In particular both blocks are characteristic-zero nonzero for every such \(q,s\). At \(s=1\) both are \(q\)-units. This computes the factorial contribution at one place of the actual rational minors. The unit additive masses are summed with further weights in the native logarithmic derivative; (4) does not determine that weighted sum.

## 补证：The exact product and the ordinary block law

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-exact-product-of-the-original-additive-masses-and-a-block-law-for-the-same-hankel-determinants.md)。以下保留全部证明正文。

# The exact product of the original additive masses and a block law for the same Hankel determinants at almost all ordinary primes

Let \(h_j=D^jC(0)\) for the marked coefficient-225 section \(C=\sigma^{90}P_{225}(x^3)\) on \(E:y^2=x^3+1\), and write
\[
           \tau_t(z)=\det(D^{i+j}C(z))_{0\le i,j<t},\qquad
           F_t(z)=\tau_t(z)/\sigma(z)^{90t}.
\]
The [Toda construction](../notes/2026-12-10-the-integral-toda-sections-their-full-inert-frobenius-return-and-the-centered-smith-form.md) makes \(\tau_t\) a global holomorphic theta section of degree \(90t\) with an integral rational-function presentation. At \(O\) its value in the rigidified frame is the integer \(\tau_t(0)\). Put \(H_k(b)=\det(h_{6(i+j+b)})_{0\le i,j<k}\).

## The product of all nonzero-labeled cylinders

Fix a sufficiently large ordinary split prime \(q=\pi\bar\pi\), using the place where \(\pi\) is connected. Put \(N=q^s,\ s\ge1,\ b=\bar\pi^s,\ \kappa=\eta_C/\bar\pi\). Let \(\mu_C\) be the full Igusa measure with \(n\)-th moment \(\Omega^nh_n\), for the Igusa unit \(\Omega\), and \(m_j=\mu_C(j+N\mathbf Z_q)\). In addition to the [unique zero label and the exact factorial valuation](../notes/2026-12-10-the-ordinary-artin-schreier-spectral-curve-and-the-exact-factorial-content-of-the-original-theta-hankel-determinants.md), the true algebraic masses satisfy
\[
              \prod_{j=1}^{N-1}m_j
                    = b^6\left(\frac{\eta_C^s}{1296\,b}\right)^{N-1}.       \tag{1}
\]
In particular the unit obtained by dividing the Igusa-scaled determinant of order \(N-1\) by \(\prod_{i<N-1}(i!)^2\), then reducing modulo \(q\), equals the reduction of (1). The determinant of the consecutive Pascal evaluation on \(1,\ldots,N-1\) is one.

For (1) use the [actual opposite-ray transform](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). The mass at \(j\) is \(\kappa^s C_{\bar\pi}(Q_j)\) with \(Q_j\) running once through \(E[b]\). The [normalized product for \(C\)](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md) is \(-1/(36\delta)\) times \(\prod_\alpha\sigma(\alpha z)\) with \(\delta^2=-3\) and the six multipliers \(3\delta,2\delta,2\delta,5,2+3\omega,2+3\bar\omega\). This identity of germs holds in the opposite connected disk with its original rigidification. Each multiplier permutes \(E[b]\setminus\{O\}\). Write \(S_b=\prod_{T\in E[b]\setminus\{O\}}\sigma_{\bar\pi}(T)\). The identity \(\sigma(\delta z)=\delta\sigma(z)^3x(z)\) then gives
\[
 S_b^6=\frac{\delta^{-3(N-1)}b^6}{\psi_b(P)^6},\qquad P=(0,1).
\]
Here the division function \(\psi_b(z)=\sigma(bz)/\sigma(z)^N\) is even and equals \(b\prod_{T/\{\pm1\}}(x-x(T))\), with the nonzero kernel in the product. The sign of evaluating at \(x(P)=0\) disappears after squaring. Since \(2P=-P,\ bP=\pm P,\ \psi_2(P)=-2y(P)=-2\), comparing the two compositions for \(\psi_{2b}(P)\) gives \(\psi_b(P)^3=\pm(-2)^{N-1}\). Inserting the factor \(-1/(36\delta)\) once per nonzero label yields (1), since \(N\) is odd and \(\delta^4=9\).

There is also a separate exact valuation for each six-step determinant at \(k=(N-1)/6\):
\[
 \begin{split}
 v_q H_k(0)&=2\sum_{j<k} v_q((6j)!),\\
 v_q H_k(1)&=v_q H_k(0)+(N-1)/(q-1)-s .                             \tag{2}
 \end{split}
\]
For \(0\le i<N-1\) apply the sixth-root projector of weight \(i\bmod6\) to \(\binom{x}{i}\), that is, average \(\epsilon^{-i}\binom{\epsilon x}{i}\) over \(\mu_6\). The result is integer valued with the same leading coefficient, so the change of basis in the integral Mahler lattice is unit triangular. The original measure is invariant under sixth-root dilation, by its moments and the bounded Amice transform. Complementary weights alone pair. Each square block of the resulting permutation-block Gram matrix is therefore unimodular. The zero block in monomials gives the first equality. Pairing weights \(3,3\) gives \(v_q H_k(1)=2\sum_{j<k}v_q((6j+3)!)\). For each \(d=1,2,3\) and \(1\le i\le s\), there are \((q^{s-i}-1)/6\) multiples of \(q^i\) in the list \(6j+d,\ 0\le j<k\), since \(q^i=1\bmod6\). This proves (2).

## A complete first block with arbitrary multiplicity

For \(m\ge1\) let \(\mathcal H_m\) be the integral Gram matrix of \(\binom{x}{i}\) under \(\mu_C\), with indices \(0\le i<m\). Up to the row and column Igusa units its determinant is \(\tau_m(0)/\prod_{i<m}(i!)^2\). Take \(m=tN,\ 1\le t<q\). Over the residue field \(\mathcal H_m\) is congruent by an invertible change of basis to the direct sum, over \(j=0,\ldots,N-1\), of the \(t\)-row Mahler arrays for the conditional measures in the variable \(v=(x-j)/N\) on the cylinder \(j+N\mathbf Z_q\). Indeed for \(0\le r<N,\ 0\le l<t\),
\[
       \binom{j+Nv}{r+Nl}\equiv \binom jr\binom vl\pmod q .
\]
This follows by expanding \((1+T)^{j+Nv}\) on nonnegative integers and then by continuity. The full matrix \((\binom jr)_{j,r<N}\) is unit triangular, which gives the asserted block change.

For each nonzero \(j\) the determinant of the conditional block is a unit exactly when the reduction of the *same* global section \(\tau_t\) is nonzero at \(Q_j\). At zero this condition is precisely \(q\nmid\tau_t(0)\). Here is the analytic normalization behind this assertion. The [translated cylinder germ](../notes/2026-12-10-the-complete-native-logarithmic-tangent-at-an-ordinary-prime-from-one-opposite-isogeny.md) at depth one holds unchanged at depth \(s\), with \(\pi,\bar\pi\) replaced by \(\pi^s,b\) and with scalar \(\kappa^s\). Indeed translate the depth-\(s\) connected identity (7) of the opposite-ray transform by a lattice period representing label \(j\); the common Gaussian and linear exponential cancel on the two sides since \(\pi^s/b\) has norm one. Differentiation retains the full translated germ \(C^{Q_j}\) in its opposite rigidification. Thus the exponential transform of the conditional variable is
\[
                    \kappa^s e^{-jz/N} C^{Q_j}(\Omega z/b^2).
\]
Translation of a moment variable by a scalar acts on its Hankel determinant by two unit-diagonal triangular matrices, also when the scalar is nonintegral. Dilating its variable contributes \((\Omega/b^2)^{t(t-1)}\), a unit. The translated Hankel determinant is the value of \(\tau_t\) with the \(t\)-th tensor power of the original torsion rigidification: its common linear exponential drops out again. The model norm statement in the opposite-ray transform applies to this section, which has integral coefficients in the Toda chart. The binomial leading factors through \(t-1\) are units since \(t<q\). This proves the claim for every label, including nonprimitive ones.

In particular, whenever the reduction of \(\tau_t\) avoids all the opposite \(q\)-primary points, one gets the exact equality
\[
            v_q\tau_{tq^s}(0)=2\sum_{i<tq^s}v_q(i!) \quad(s\ge1).     \tag{3}
\]
If \(q\nmid\tau_t(0)\), the following more quantitative version handles many input sizes and all depths with a single exceptional set of primes.

## Uniformly excluding the noncentral zeros

Fix \(0<\varepsilon<1/4\), let \(T=\lfloor X^{1/4-\varepsilon}\rfloor\), and restrict to split \(q\in[X,2X]\). Except for
\[
       O\big(\sqrt X(1+T)^2+T^3\log(2T)/\log X\big)                 \tag{4}
\]
such primes, (3) holds simultaneously at every depth \(s\ge1\) and every \(1\le t\le T\) for which the characteristic-zero integer \(\tau_t(0)\) is nonzero.

Indeed, first discard the primes in this interval dividing some nonzero \(\tau_t(0)\) for \(t\le T\). The maximum principle for the fixed theta metric gives \(|C(z)|\le A\exp(B|z|^2)\) with fixed constants. Cauchy's inequality, or the weaker bound from any fixed circle, thereby yields \(\log^+|\tau_t(0)|=O(t^2\log(2t))\). Counting prime divisors of the product gives the second term of (4). For each remaining such \(t\) the section \(\bar\tau_t\) is nonzero with a rational zero divisor of total degree \(90t\). If a nonzero geometric \(q\)-primary point is a zero, its Frobenius orbit has size \(f\le90t\). Let \(c_q\) be the rational Frobenius trace. On the étale \(q\)-power group the unit root reduces to \(c_q\bmod q\), by the quadratic Frobenius polynomial. A multiple of this point of exact order \(q\) is fixed by the same \(f\)-th power; thus \(c_q^f=1\bmod q\).

There are \(O(\sqrt X)\) possible integers \(c_q\) by Hasse. For each \(c\notin\{0,1,-1\}\) the primes in this interval with the requisite divisibility divide \(\prod_{i=1}^{90T}(c^i-1)\), whose logarithmic absolute value is \(O(T^2\log X)\); hence there are \(O(T^2)\) of them. The trace zero cannot contribute. At traces \(\pm1\) use the CM norm equation \(4q=c_q^2+3v^2\) with integral \(v\). These two traces together contribute \(O(\sqrt X)\) primes. This proves (4), which is \(o(X/\log X)\). For example \(t=7\) is an unconditional starting size since \(\tau_7(0)=\pm h_6^7\ne0\) by the six residue blocks. Formula (3) preserves the characteristic-zero input and its principal determinant. It computes the factor at each indicated place without a conclusion about the logarithmic sum defining the native tangent.

## 补证：The ordinary Frobenius return as a complete section

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-complete-ordinary-frobenius-return-of-the-original-toda-section-on-the-whole-elliptic-curve.md)。以下保留全部证明正文。

# The complete ordinary Frobenius return of the original Toda section on the whole elliptic curve

Keep the original degree-ninety section \(C=\sigma^{90}P_{225}(x^3)\) on \(E:y^2=x^3+1\), \(F_m=\det(D^{i+j}C)_{i,j<m}/\sigma^{90m}\), \(B=(-1,0)\), \(\Sigma=S_B\), \(x_*(z)=x(z+B)\), and \(P_*=C/\Sigma^{90}\). Let \(q=\pi b\) be a sufficiently large split prime, \(b=\bar\pi\), choosing \(\pi\) as the arithmetic CM Frobenius. Reduce at the connected prime \((\pi)\). Define \(\eta_C(b)\) by the actual normalized connected trace \(W_{90}(b)C=\eta_C(b)C\); it is the scalar in the cylinder formula \(\kappa=\eta_C(b)/b\). Over the entire good special fibre one has the rational-function identity
\[
       F_q=(-1)^{(q+1)/2}\,\bar a\,\bar\kappa\, P_{225}(x^3)^q,\qquad
       F_m=0\quad(m>q),                                                \tag{1}
\]
where \(D^q=\bar aD\) and bars mean specialization at \((\pi)\). In this Frobenius normalization the Hasse coefficient \(\bar a\) is \(b\bmod\pi\). Thus the scalar is the signed reduction of the true old eigenvalue. Together with the [inert return at \(q^2\)](../notes/2026-12-10-the-integral-toda-sections-their-full-inert-frobenius-return-and-the-centered-smith-form.md) this computes the maximal generically nonsingular Toda determinant at both reduction types.

## The original horizontal projection

Use the [ordinary spectral equation](../notes/2026-12-10-the-ordinary-artin-schreier-spectral-curve-and-the-exact-factorial-content-of-the-original-theta-hankel-determinants.md)
\[
 X^q-\bar a X=\eta,\qquad \eta=-90D^{q-2}x_* .
\]
Its cover is connected, unramified and of prime degree. Write \(w\) for the coordinate on another copy of \(E\), set \(z=[b]w\), and define the following actual rational section in characteristic zero:
\[
 H(w)=\frac{C(\pi w)}{\Sigma(bw)^{90}}
      =\left(\frac{\psi_\pi(w)}{\psi_b(w)}\right)^{90}
        \frac{P_{225}(x([\pi]w)^3)}{(x([b]w)+1)^{45}} .               \tag{2}
\]
The second equality accounts for the equal-norm pullback rigidification, using \(\Sigma^2=\sigma^2(x+1)\). In the special fibre \(\psi_b\) is primitive with its indicated étale kernel. The function \(\psi_\pi=\pi\prod_{T/\{\pm1\}}(x-x_T)\) reduces to a nonzero constant \(c_\pi\): in the connected kernel each nonzero point has \(v_\pi(x_T)=-2/(q-1)\) by height one, so after multiplication by \(\pi\) just the constant term is a unit. Moreover \(c_\pi^6=1\). Indeed at \(P=(0,1)\), the two compositions for \(\psi_{2\pi}(P)\) in [the complete mass product](../notes/2026-12-10-the-exact-product-of-the-original-additive-masses-and-a-block-law-for-the-same-hankel-determinants.md) give \(\psi_\pi(P)^6=2^{2(q-1)}\). These calculations show directly that (2) reduces to a nonzero rational section.

Put \(X=D_z\log\bar H\), with \(D_z=b^{-1}D_w\). One has \(D_zX=90x_*(z)\). Indeed in characteristic zero there is a second term \((\pi/b)^2(D^2\log C)(\pi w)\). The rational function \(D^2\log C=D^2\log P_{225}(x^3)-90x\) has integral generic reduction, and \([\pi]\) reduces to a dominant morphism. Thus this second term vanishes in the residue function field. Since \((D_z-X)\bar H=0\) and \(D_z^q=\bar aD_z\), its \(q\)-th iterate gives \(X^q-\bar aX=-90D^{q-2}x_*\). This identifies \([b]\) with the spectral cover. Its \(q\) deck translates of \(X\) differ by the complete group \(\lambda\mathbf F_q,\ \lambda^{q-1}=\bar a\). The lift at \(w=O\) is the one with \(X=0\), since \(H\) is even and \(X\) is regular there by the spectral equation.

In characteristic zero the opposite norm-one operator gives
\[
            \operatorname{Tr}_{[b]} H
                       =b\,\eta_C(\pi)\,P_* .
\]
In the rational-function frame this follows by taking the trace of (2) over \(z\); multiplication by \(\Sigma(z)^{90}\) is the equal-norm trace on the fixed line. The normalized operators for the two opposite norm-one elements act on the physical line by inverse scalars. Equivalently, their composition on sections is the identity: the two complementary order-\(q\) kernels on the common degree-\(90q\) pullback have perfect commutator pairing; averaging over the first, the second, then the first equals \(1/q\) times the first projection, and the two trace normalizations have product \(q\). Thus \(\eta_C(\pi)=\eta_C(b)^{-1}\). The trace reduction is valid since the map \([b]\) is étale on the special fibre and \(b\) is a unit at the study place.

On the cover the translated summands \(\bar H(w+T)\), \(T\in E[b]\), are killed by \(D_z-X(w+T)\). Apply \(1-\bar a^{-1}(D_z-X(w))^{q-1}\) to the reduced trace. It keeps only the term \(T=O\). Consequently the horizontal fibre weight of the original centered spectral functional is precisely
\[
                   f=\bar\kappa\,\bar H .                             \tag{3}
\]
There is no unspecified change of the old theta section.

## Norm and discriminant

As a meromorphic function the divisor of \(\bar H\) is the pullback of the original zero divisor of \(C\) by \([\pi]\), minus \(90[b]^*[-B]\). This also follows from the divisors of the two division functions in (2), including the point \(w=O\). Arithmetic Frobenius pulls each rational old kernel divisor back to \(q\) times itself. The étale isogeny \([b]\) permutes each of the six old kernel sets of \(C\), since it is prime to their orders. Its pushforward of its own pullback of \([-B]\) is \(q[-B]\). Therefore
\[
              \operatorname{div}\operatorname{Norm}_{[b]} f
                              =q\,\operatorname{div}P_* .
\]
To determine the constant use \(t=-x/y\) at the origin on both curves. On the central sheet (2) has leading term \(35c_\pi^{90}t_w^{6q}=35t_w^{6q}\): \([\pi]\) is arithmetic Frobenius, \(\psi_b\) has leading coefficient \(b\) in pole order \(q-1\), and \(x([b]w)+1\) has leading coefficient \(b^{-2}\) in pole order two. Thus (3) has first coefficient \(35\bar\kappa b^{-6q}\) in \(t_z\). On each other sheet the centred Fourier weights are the physical additive masses up to a common permutation of the labels, by comparing \(L(T^n)=h_n\bmod q\) with the Igusa moments \(\Omega^n h_n\) on the first residue grid. More explicitly \(\lambda=\Omega^{-1}\) up to \(\mathbf F_q^\times\): the Igusa identification on invariant derivations gives \(\bar a=\bar\Omega^{1-q}\), since \(((1+T)\partial_T)^q=(1+T)\partial_T\). Hence the first \(q\) moments identify the weights by Vandermonde inversion. The product (1) of the complete mass formula specializes to \(b^6\) at this layer. Comparing with \(P_*^q=35t_z^{6q}+\cdots\) proves
\[
                        \operatorname{Norm}_{[b]} f
                                           =\bar\kappa\,P_*^q.
\]

Finally the monomial Hankel matrix is the Vandermonde matrix at the \(q\) distinct roots, times the diagonal matrix of horizontal weights, times the transposed Vandermonde. The square Vandermonde is the discriminant of \(T^q-\bar aT-\eta\), equal to \((-1)^{(q+1)/2}\bar a\). This proves (1) in the \(\Sigma\)-frame; multiplying by \((\Sigma/\sigma)^{90q}=(x+1)^{45q}\) gives the displayed original normalization. The coefficient \(\bar a=b\bmod\pi\) follows equivalently from the Cartier operator on the invariant differential: the coefficient for \(D^q\) is its \(q\)-th power, and the pullback by the Verschiebung \([b]\) is \(b\,dz\); the curve and differential are defined over \(\mathbf F_q\). The assertion about larger determinants follows from the degree-\(q\) spectral equation. Equation (1) is an identity of rational sections before evaluation at any torsion point; the next arithmetic digit of a tame-projected tangent is a further constraint.