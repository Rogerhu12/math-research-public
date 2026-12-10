# A three-coefficient second difference on the original Honda expansion

R57 Supplement 365. For \(d=137,219\), a sufficiently large inert \(p\), \(q=p^2,\ N=q-1,\ k=\mathbf F_q\), use the complete R306 smoothed old Robert function in the actual R312 Honda coordinate \(X\):
\[
 \lambda(X)=\sum_{i\ge0}(-p)^{-i} X^{q^i},\qquad
 C_m=[X^{mN}]\,G'(X)/G(X)\pmod p .
\]
Choose the second Lubin–Tate division point in this coordinate compatibly with the unit tower. The following combination, using just three coefficients of the mod-\(p\) expansion, detects the original height and primary:
\[
 C_3-2C_{p+2}+C_{2p+1}\ne0
 \quad\Longleftrightarrow\quad
   \mathrm{Sha}(E_d/\mathbf Q)[p]=0\ \text{and}\ \nu_d=0.               \tag{1}
\]
The valuation \(\nu_d\) is R360's height valuation. There is also an unconditional congruence \(C_{p+1}=0\). We prove a simultaneous formula on all local degree-\(p\) lines; only the anticyclotomic one is used for (1).

Let \(x\) be the chosen point's parameter in \(F_2\). For \(\alpha\in k^\times\) use the subgroup
\[
       J_\alpha=\{[1-p\widetilde a]:a\in\alpha\mathbf F_p\}
                   \subset\operatorname{Gal}(F_2/F_1)
\]
where \(\widetilde a\) is the Teichmüller lift. Write \(z_\alpha\) and \(u_\alpha\) for the norms of \(x\) and the principal part of \(G(x)\) to the fixed field. Norming out the cyclotomic line \(J_1\) gives exactly R364's field \(L\). Put \(A_r^\alpha=[z_\alpha^r]z_\alpha u_\alpha'/u_\alpha\) modulo \(p\) there, as in R364. If \(w=\alpha^{p-1}\), then
\[
         A_{p+2N}^\alpha=C_{2p+1}-2w C_{p+2}+w^2 C_3.                 \tag{2}
\]

## The truncated substitutions

In the second division field modulo \(p\) one works through degree \(3pN+1<qN\), below the absolute ramification index. Put \(S=x^N\) and \(x_a=[1-p\widetilde a]x=xH_a(S)\). Then
\[
 H_a=1+aS+a^p S^{p+1}-\tfrac12 a^{2p}S^{2p+1}
                    \pmod{S^{3p+1}},\qquad x_a'=1.                   \tag{3}
\]
Indeed the Honda endomorphism \([-p]\) reduces to \(X^q\), and Teichmüller multipliers act linearly. For the first assertion about \([-p]\), use \(\lambda(X^q)=-p(\lambda(X)-X)\): the difference in the formal group is the inverse logarithm at \(-p X\), zero modulo \(p\) by integrality on \(pO[[X]]\) (equivalently solve \(\lambda(pY)/p=-X\), with integral inverse). Thus we may compute \(x_a\) as the formal sum of \(x,\widetilde a x^q\) modulo \(p\). Dividing this formal sum by \(x\) before reduction gives an integral series \(H\) satisfying to the required order
\[
      H=1+\widetilde a S+
                 S(H^q-1-\widetilde a^{\,q}S^q)/p.
\]
This follows directly by adding logarithms, since \(q^2>3pN+1\). In the expansion of \((H^q-1)/p\) only indices \(pj\), \(1\le j\le p-1\), can contribute modulo \(p\) in this range. Their binomials divided by \(p\) reduce to \((-1)^{j-1}/j\), by factoring \(q/(pj)\) and using \(\binom{q-1}{pj-1}\). First \(H=1+aS+O(S^{p+1})\) after reduction; taking \(p\)-th powers now gives (3). The derivative follows also from \(\lambda'\equiv1\bmod p\) and the endomorphism identity.

By multiplying over the line,
\[
 z_\alpha=x^p(1-w S^{p-1}+\cdots),\qquad
             xz_\alpha'/z_\alpha=-w S^{p-1}+\cdots .
\]
Indeed \(\prod_{a\in\alpha\mathbf F_p}(1+aS)=1-w S^{p-1}\) and \((p-1)N=1\bmod p\). In the following equalities we take coefficients of \(x S^{hp}\) for \(h=1,2,3\) in the identity
\[
  \left(\sum_{r>0}A_r^\alpha z_\alpha^r\right)\frac{x z_\alpha'}{z_\alpha}
                 = x\sum_{a\in\alpha\mathbf F_p} (G'/G)(x_a).        \tag{4}
\]
This is the chain rule for the norm, using (3). One can first use any unit representative in the truncated polynomial ring of R364 and then substitute \(z_\alpha\). Changing the representative by \(z_\alpha^{pN}\) does not affect (4) at our degrees, as its substituted order is \(p^2N\); use \(x\,d/dx\) to preserve that bound. No division by the zero derivative of a purely inseparable leading monomial is made.

On the left only \(r\equiv p\bmod N\) can occur. For \(r=p+jN\) the leading contribution is \(-w A_r^\alpha x S^{(j+1)p}\), since \(p^2=1+N\). Hence the three equations are triangular with diagonal \(-w\).

## The three trace coefficients

On the right of (4) the indicated coefficient is
\[
              \sum_{m=0}^{hp} C_m
              \sum_{a\in\alpha\mathbf F_p}[S^{hp-m}]H_a^{-m}.
\]
Indeed \(H_a^{mN}=H_a^{-m}\) through degree \(3p\), by Frobenius and \(q>3p\). The term with \(m=0\) does not contribute. In a binomial term of order \(t\) using \(j\) copies of the first correction in (3) and \(l\) copies of the second, we must have
\[
        m+t+pj+2pl=hp,\qquad
             (p-1)\mid t+l,\quad t+l>0 .
\]
The latter conditions follow by summing \(a^{t+(p-1)j+(2p-1)l}\); the sum of the constant is zero as well.

Here \(C_0=0\) by the old-only computation of R364 and the original zero central value. Thus \(C_1=C_0^q=0\) by the logarithmic derivative identity at degree \(p^2\) (twice the Cartier calculation in R364). Also \(C_2=0\) by R312, the double zero of (A1) and its linear term modulo \(p^2\). At \(h=1\) the only possible \(m>0\) is \(1\), so \(A_p^\alpha=0\) on every line. At \(h=2\) the correction terms have only \(m=1\); the uncorrected terms have \(m=p+1,2\). The resulting right side is \(-w C_{p+1}\), since \(\binom{-p-1}{p-1}=1\bmod p\). Thus \(A_{p+N}^\alpha=C_{p+1}\). On the line \(\alpha=1\) this is zero: R364 gives an element divisible by \(D^2\) on its tame component and no index \(p+N\) term can survive two jumps of size at least \(N\). This proves the extra congruence and removes this term on **all** lines.

At \(h=3\), if \(l=1\) then \(j=0,\ t=p-2,\ m=2\); \(l>1\) is impossible. If \(l=0,\ j>0\), only \(m=p+1,2,1\) can occur. All these contributions vanish. The remaining terms have \(t=p-1,2p-2,3p-3\), and \(m=2p+1,p+2,3\), respectively. Since \(t\) is even, the coefficients \(\binom{-m}{t}=\binom{3p-1}{t}\) reduce to \(1,-2,1\) by Lucas. The power sums contribute \(-w,-w^2,-w^3\), respectively. Cancelling \(-w\) on both sides proves (2), and R364 gives (1).

In particular \(w\) ranges through the entire norm-one group of order \(p+1\), and zero readings at three different lines would force all three coefficients to vanish. This inference alone does not show that a nonzero original residual Sha forces vanishing outside the anticyclotomic choice, or give a supply of primes where (1) holds.
