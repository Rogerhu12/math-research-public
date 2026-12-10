# An exact inert valuation for a nonzero principal Hankel minor of the original theta derivatives

Use \(h_n=D^nC(0)\) for \(C=\sigma^{90}P_{225}(x^3)\) on \(y^2=x^3+1\). For each retained inert prime \(q>13\) put \(Q=q+1\), \(k=(q^2-1)/6\). Then the following determinant is a nonzero rational integer with a specified valuation:
$$
           v_q\det\bigl(h_{6(i+j)}\bigr)_{0\le i,j\le k}=q.           \tag{1}
$$
The matrix uses the same original sequence at every prime. Its size depends on \(q\). We also identify the exact number of elementary divisors of valuation at least two in the adjacent shifted block.

## The first unit block and the second digit

Work first with the full \(q^2\) square matrix \((h_{i+j})\), starting at index zero. Put \(u=q^2-6q\). In the [regular two-torsion frame and its moment formula](2026-12-10-the-integral-toda-sections-their-full-inert-frobenius-return-and-the-centered-smith-form.md), the scalar \(\eta\) at the origin is zero. Indeed \(x(z+(-1,0))\) is even and \(q-2\) is odd. For \(0\le a,r<q\) the centered formula becomes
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
