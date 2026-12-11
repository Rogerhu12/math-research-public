# R2050 — One fixed integer Brandt table and a product of residue directions detecting every usual primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md)。以下保留全部证明正文。

# One fixed integer Brandt table and a product of residue directions detecting every usual primary

Keep $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$ with positive imaginary part, $\mathcal O=\mathcal O_K$. Write $A,B,C$ for the elliptic curves with coefficients $225,2025,25$. Use all split rational primes $s$ prime to $30$ with $\mathfrak s=(\pi)$ above them, taking the unique primary generator $\pi\equiv1\bmod3\mathcal O$. We can require $s$ larger than a fixed constant. Write
$$
     \alpha_D=\psi_D(\mathfrak s),\qquad
          \alpha_A=\delta\alpha_C,\qquad \alpha_B=\delta\alpha_A,
                         \qquad \delta\in\mu_3 .
$$
As before these are in the arithmetic Frobenius convention. Identify $\mathcal O/\mathfrak s$ with $\mathbf F_s$.

We give a single integer table $w(a,b;\pi)$ depending only on three residues modulo $720\mathcal O$, for
$$
                    a,b\in\mathcal O,\qquad N(a)+N(b)=s .
$$
For $j\in\mathbf F_s^\times$ use any such pair with $j=b/a\bmod\mathfrak s$. The table value $w_s(j)$ is independent of the pair; it satisfies
$$
              w_s(-j)=w_s(j),\qquad w_s(1/j)=-w_s(j).
$$
Define two elements of the prime field by
$$
       Z_s=\prod_{j\ne0} j^{w_s(j)},\qquad
       Z_s^*=Z_s^{a_s(A)-\delta-\bar\delta}.                      \tag{1}
$$
In particular the second exponent is an ordinary integer. For **each sufficiently large study prime $p$** we have the alternative
$$
 \boxed{\begin{array}{ll}
 \Sha(A/\mathbf Q)[p^\infty]\ \mathrm{infinite}
     &\Longrightarrow\quad p\nmid{\rm ord}(Z_s^*)\text{ for every }s,\\
 \Sha(A/\mathbf Q)[p^\infty]\ \mathrm{finite}
     &\Longrightarrow\quad \sup_s v_p({\rm ord}(Z_s^*))=\infty .
 \end{array}}                                                      \tag{2}
$$
Thus the infinitely-many-prime goal for this curve is equivalent to infinitely many different prime divisors of the orders in (1) with the star. The raw and starred products both use just the fixed table and the indicated CM Euler data. The values of the unknown arithmetic coefficient are not used to define them.

## 1. The table

We use [the arithmetic unitary action, (10)–(13)](../notes/2026-12-08-the-arithmetic-unitary-group-and-a-finite-ordinary-brandt-model-for-the-three-original-logarithmic-periods.md) and [the uniform Brandt normalization, (19)](../notes/2026-12-08-one-ordinary-brandt-table-at-every-study-prime-and-the-complete-good-hecke-identities-of-the-original-theta-sections.md). These results construct the action on a full theta space. We specify the input, the dependence on nontrivial primary residues, and the antisymmetric integer projection that reads a logarithm at an **exterior** prime.

Put $d=360$. On $E_1:y^2=x^3+1$, with period lattice $\Lambda=\Omega\mathcal O$ and $H=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$, use the two sections
$$
              S_A(z)=-27s_{225}(2z)/64,\qquad
                     S_C(z)=G_{25}(2\lambda z).
$$
They have centers zero and one respectively and are real-normalized and invariant under $\mu_6$. Their elliptic functions after division by $\sigma(z)^d$, where $\sigma$ is reduced sigma, belong to $K(E_1)$. For the numerator use [the degree-fourteen polynomial](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) and the division function for two. For the other section use [the five-adic row, (1)](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md). Indeed the sigma quotient in (1) there and its pullback at $2\lambda$ give, after division by $\sigma^d$, an elliptic function with divisor defined over $K$ and initial Laurent scalar in $K$. The divisor follows from the CM kernels and the leading scalar from $\sigma'(0)=1$, so the rigidified function is defined over $K$.

Write $S=S_A\boxtimes S_C$ on the product with degrees $(d,d)$, and
$$
    B(a,b)=\begin{pmatrix} a&-\bar b\\ b&\bar a\end{pmatrix},\qquad
                 U=B(a,b)/\pi,\qquad g=\bar U .
$$
The matrix $U$ is unitary. At $\mathfrak s$, $g$ is integral with determinant of valuation one. Put
$$
      W_s(g)=\pi^{-1}P_g,\qquad
             (P_gS)(z)=\sum_{v\in(U\Lambda^2+\Lambda^2)/\Lambda^2}
                                      (\mathcal T_v S)(Uz),        \tag{3}
$$
with lifts in $U\Lambda^2$ and the reduced translates of the cited unitary action. Read $V(a,b;\pi)=(W_s(g)S)(0)$.

For precision about the modulus, the unitary proof of (10) applies for every primary $\pi$. The intertwining on the two degree-$d$ Heisenberg pairs is determined by $U\bmod 2d$. The congruence-kernel calculation uses $\pi\equiv1\bmod3$ for the three-adic normalization, and any radial clearing power can be taken with $(\pi/\bar\pi)^l\equiv1\bmod 2d$. Thus for each fixed prime the operator for integral $g$ has finite order: powers have integral $g_\pi$, their composition is the inverse-argument action of (13), and a power in the congruence kernel is the identity. Only the integral case of the composition law is needed here. It also follows directly from (10) on standard-lattice measures by composing the formulas for the opens $g_\pi C\subset\mathbf Z_s^2$. In particular the ray $\pi\equiv1\bmod 2d$ used in some of the Hecke applications is unnecessary for this step.

For two matrices giving the same old residue, irreducibility of the two Heisenberg pairs makes the ratio of their operators a scalar, and finite order makes this a root of unity. Evaluate both operators on $D_* = S_*\boxtimes S_*$ at zero with $S_*=(-y\sigma^3)^{d/3}$. Each such evaluation belongs to $1+3\overline{\mathbf Z}_3$ by (19) of the uniform normalization: the origin contributes one before division by $\pi$, the simultaneous six rotations act freely on the nonzero labels with equal three-integral values, and $\pi\equiv1\bmod3$. Hence the scalar is one. This proves that $V$ is a single table on the indicated old residues. We take the entry zero on residues that never occur. The weight below also uses $\pi/\alpha_B$, a sixth root of unity determined by the old residue: the CM character of $B$ has conductor of norm $24300/3=90^2$ by the conductor formula for induction and [the rank-one companion](../notes/2026-12-11-one-residual-scalar-for-the-complete-self-cm-derivatives-and-the-rank-one-companion.md). The ideal is $90\mathcal O$, since two and five are inert and three is ramified.

The maximal order of discriminant three with matrices $B(a,b)$ has one right ideal class and twelve right units, as proved by Euclidean division in the uniform Brandt calculation. Each line of $\mathbf F_s^2$ occurs as the image of reduction modulo $\mathfrak s$ for exactly twelve matrices $B(a,b)$ of norm $s$. Indeed requiring that image to lie in the given line defines the right ideal of index $s^2$ in this order, principal of norm $s$, and all generators differ by the twelve units. The two coordinate axes consist here simply of the separate $a=0$ or $b=0$ matrices: if a nonzero coordinate is divisible by $\pi$, it already contributes at least $s$ to the norm. All other matrices have direction $j=b/a$ with both coordinates nonzero and of norm less than $s$.

For this direction the subgroup in (3) is
$$
                           \{(P,jP):P\in E_1[\pi]\}.
$$
This follows by reducing $B(a,b)$ modulo $\mathfrak s$. In (3) one can take lifts $U\bar\pi v'$ with $v'\in\Lambda^2$, since $\bar\pi$ is a unit on this subgroup. Each coordinate is consequently in $(\bar\pi/\pi)\Lambda$, so the sum at zero is exactly the rigidified one of [the split theta logarithm](../notes/2026-12-11-a-single-split-ray-logarithm-with-its-exact-sign-at-every-auxiliary-depth.md). In that notation, using the same generator of the ray in both slots,
$$
               V_s(j)=V(a,b;\pi)
                  =\pi^{-1}\sum_{x\in\mathbf F_s} f_A(x)f_C(jx).
                                                                    \tag{4}
$$
This verifies independence of the matrix choice. The values belong to $K$ because the sections in the sigma frame are defined over $K$, the rigidified sigma values on this line are equivariant over $K$ by [the opposite-ray calculation](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md), and the whole sum is invariant under the scalar CM action.

## 2. One integer projection

In the two rows the split Fourier calculation of Section 2 of the split theta logarithm at the trivial retained character gives a common nontrivial additive character $\mathbf e$ of $\mathbf F_s$ such that
$$
             \sum_x\mathbf e(xy)f_D(x)=\alpha_D\overline{f_D(y)}
                             \qquad(D=A,C).
$$
The common scaling of the dual label is absorbed in $\mathbf e$, and the constant phase is one by $S_C(0)=1$ and its full mass $\alpha_C$. One may use any generator for the primal ray; rescaling that generator in both rows only changes the common additive character. Hence by summing the product of the two Fourier expressions and using evenness,
$$
       \overline{V_s(j)}
         =\frac{\pi^2}{\alpha_A\alpha_C} V_s(j^{-1})
         =\left(\frac{\pi}{\alpha_B}\right)^2 V_s(j^{-1}).        \tag{5}
$$
For the first equality the additive sum requires $x+jy=0$, and $s/\bar\pi=\pi$. For the second use the cubic twist relations. This is the reason for using these two actual theta rows.

Fix one positive integer $d_0$ clearing the traces of the finite table below. Define
$$
       w(a,b;\pi)=d_0\operatorname{Tr}_{K/\mathbf Q}
                    \left(\lambda\,\frac{\pi}{\alpha_B}V(a,b;\pi)\right).
$$
On the nonaxial directions (5) reads
$$
              w_s(j)=d_0\lambda\frac{\pi}{\alpha_B}
                               (V_s(j)-V_s(j^{-1})).
$$
This proves the two stated symmetries and gives a single integer table with fixed finite image. In particular $\sum_{j\ne0}w_s(j)=0$ exactly.

## 3. The logarithm of the residue product

Take $m=p^h\mid s-1$ for any sufficiently large study prime $p$. Use the same Artin logarithm $\ell_s$ as in the split theta logarithm and put $J_s=\sum_{x\ne0}\ell_s(x)f_A(x)$. At every coefficient place above $p$, (4) gives
$$
    \begin{split}
     \pi\sum_{j\ne0}\ell_s(j)V_s(j)
         &=\sum_{x,y\ne0}(\ell_s(y)-\ell_s(x)) f_A(x)f_C(y)\\
         &=-(\alpha_C-1)J_s \pmod m .
    \end{split}
$$
The two true masses on the nonzero ray are zero and $\alpha_C-1$, respectively. Consequently
$$
             \boxed{\displaystyle
       \ell_s(Z_s)=-2d_0\lambda\,\frac{\alpha_C-1}{\alpha_B}
                                                J_s\bmod m .}     \tag{6}
$$
There is no division by a nonunit in this formula. In particular when
$\alpha_A\equiv1\bmod m,\ \delta\ne1,\ \eta_0({\rm Fr}_{\mathfrak s})\ne1$
with the marker of the split theta logarithm, it becomes
$$
                     \ell_s(Z_s)
             =-6d_0\,d_s\,c(p)\Delta_{s,h}/k\bmod m,\qquad
                          d_s=(\bar\delta-\delta)/\lambda.       \tag{7}
$$
Indeed $(\alpha_C-1)/\alpha_B\equiv(\bar\delta-1)/\delta=-\lambda d_s$. Here $k\in\mathbf Q^\times$ is the single signed constant of the common orientation and $\Delta_{s,h}$ uses the same generator and singular-first convention.

When $p$ divides none of the three group orders at $s$, (3) of [the split point derivative](../notes/2026-12-11-the-split-point-derivative-and-the-elliptic-theta-logarithm-in-the-fixed-mordell-weil-pairing.md) gives
$$
             \ell_s(Z_s)=2d_0\big(a_s(B)-\delta-\bar\delta\big)
                                     c(p)H_s/k\bmod m.           \tag{8}
$$
To see the coefficient, reduce the product
$$
   (\alpha_C-1)(\alpha_A-1)/\alpha_B
          \equiv\delta\alpha_A+\bar\delta\alpha_A^{-1}
                                             -\delta-\bar\delta
$$
using $s\equiv1\bmod m$. The input $H_s$ is the everywhere compact Poincaré pairing of $P_2,\lambda P_1$. At the original admissible primes with the corresponding index, $2H_s=j_s$ modulo $p$. In particular at $\delta=1$ the multiplier $a_s(B)-2$ in (8) is $-\#A(\mathbf F_s)\bmod m$.

## 4. Detecting unbounded orders

If $c(p)=0$, equation (6) of [the unrestricted linear test](../notes/2026-12-11-a-single-linear-elliptic-ray-test-with-no-auxiliary-exclusion-at-either-cm-type.md) gives
$$
           \big(a_s(A)-\delta-\bar\delta\big)J_s=0\bmod p^{v_p(s-1)}
$$
at every split $s$ with $p\mid s-1$. By (6) above this kills the entire $p$-part of $Z_s^*$. The logarithm from the chosen local Artin axis is an isomorphism on that part, since the split torus modulo scalars is the unit ratio. If $p\nmid s-1$ the assertion is automatic.

Conversely assume $c(p)\ne0$. Choose $h>v_p c(p)$ arbitrarily large and take a prime satisfying the hypotheses of (7) with unit $\Delta_{s,h}$, possible in positive density at every depth by the split theta logarithm. At these primes the star exponent is three modulo $m$. Thus
$$
                 v_p({\rm ord}(Z_s^*))
                         =v_p(s-1)-v_p c(p)\ \ge h-v_p c(p).
$$
This proves (2) by (3) of the adelic coefficient. The same conclusions hold if the choice of a prime over each rational $s$ is made in advance. Indeed the active conditions, the nontriviality of the marker, and the unit determinant test are unchanged by conjugation, which inverts the auxiliary direction. The coefficients for the two markings have the same valuation.

In particular one may restrict (1)–(2) to the split primes with $\delta\ne1$, on which the star exponent is $a_s(A)+1$. All directions and exponents of the raw product in this restriction still use the same old integer data. To conclude infinitely many finite usual primaries by this criterion one must prove unbounded prime support of the starred residue orders; unbounded sizes of the integer representatives alone would not give that assertion.
