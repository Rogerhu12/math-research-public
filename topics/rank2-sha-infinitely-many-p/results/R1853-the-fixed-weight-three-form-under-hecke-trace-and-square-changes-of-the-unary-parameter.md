# R1853 — The fixed weight-three form under Hecke trace and square changes of the unary parameter

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-fixed-weight-three-form-under-hecke-trace-and-square-changes-of-the-unary-parameter.md)。以下保留全部证明正文。

# The fixed weight-three form under Hecke trace and square changes of the unary parameter

Use the notation of [the fixed-level test](../notes/2026-12-11-a-weight-three-test-on-one-fixed-level-with-all-moving-primes-removed.md), with $f=q$ or $qr$ and the same choices at every marked vertex. Write
$$
       g=\overline G_{p,f,\eta}(a),\qquad M=\operatorname{lcm}(16N,4a),\qquad
       \psi(d)=\left(\frac{a}{d}\right)\eta(d)
$$
for units $d$ of the level, using the Kronecker symbol. This is the fixed-level character. Indeed in the theta slash law an upper triangular matrix with lower-right entry $d$ sends the coset component of index $u$ to that of index $d^{-1}u$, times the determinant character. Summing with the marking weight gives $\eta(d)$, and the rank-four determinant square class is $a$. The moving auxiliary factors act trivially on the reduction as proved in the fixed-level calculation.

Choose a prime $s\nmid 2aNpf$. Put
$$
      h_j=\overline G_{p,f,\eta}(a s^{2j})\quad(j\ge0),\qquad
      \delta=(a/s),\qquad \lambda=s\psi(s),\qquad A_s=a_s(E).
$$
Choose square roots at $p$ and $i\mid f$ by multiplying the former roots by $s^j$. Then $h_j$ is exactly the subseries of the defining lattice sum for $g$ with $s^j\mid n$, by changing the unary variable. Here $h_0=g$. These are all weight-three forms, of level dividing $Ms^{2j}$, with the same character on the relevant units. Write $U_s$ for taking the coefficients at multiples of $s$, and $V_s$ for substitution $X\mapsto X^s$. Thus $T_s g=U_sg+s\lambda V_sg$.

Without any Selmer hypothesis we obtain the two trace formulas
$$
 \boxed{\quad
     \operatorname{Tr}_{Ms^2/M} h_1=(s+1)g,\qquad
     \operatorname{Tr}_{Ms/M} U_s h_1=T_sg.
       \quad}                                                       \tag{1}
$$
The second trace is at level $Ms$ already. The eigenvalue on the original elliptic curve enters through the relation
$$
 \boxed{\quad
         (U_s^2-\lambda)\, U_s h_1
                 =s\eta(s) A_s\,U_s g-\lambda T_s g .
       \quad}                                                       \tag{2}
$$
For every $j\ge2$ one has a full-index recursion
$$
       U_s^2 h_j=s\eta(s)
          \left(A_s h_{j-1}
               -\left(\frac{-pf}{s}\right)
                      h_{j-1}\otimes\left(\frac{\cdot}{s}\right)\right)
                            -s^3\eta(s)^2 V_s^2h_{j-2}.              \tag{3}
$$
The twists multiply the coefficient at $m$ by $(m/s)$, including zero at multiples of $s$.

## The two traces

We use the trace with the common character, summing the slashes over cosets with the factor $\psi(d)^{-1}$. There is no division by the index. The representatives can be taken upper triangular at $f$ and trivial on the other fixed finite discriminant factors by the Chinese remainder theorem and surjectivity of the reduction of $\mathrm{SL}_2(\mathbf Z)$. Thus one can calculate at $s$ alone before reducing, using the same fixed-level descent at $f$ afterwards.

First restrict $n$ to $s\mathbf Z$. The finite module at $s$ for this sublattice is cyclic of size $s^2$ with form $c x^2/s^2$ for a unit $c$. The component at zero gives $h_1$, and the sum over the isotropic subgroup $s\mathbf Z/s^2$ gives $g$. The latter vector is invariant under phase and normalized Fourier action, since the subgroup is self-dual and the normalized Gaussian scalar is one. The whole invariant space is its span. Indeed invariance under phase requires support in that subgroup, and invariance under Fourier then forces constancy on it. The trace of the zero component is therefore a multiple of this sum. Pairing with the invariant vector in characteristic zero gives the multiple $s(s+1)/s=s+1$ by unitarity and the index. This proves the first trace identity.

For $U_s h_1$, use the rank-four lattice with exponents divided by $s$ and local weight
$$
               F(w,n)=\mathbf1_{R(w,n)=0,\ n=0}
$$
on its reduction modulo $s$. Indeed the first condition extracts the multiples of $s$ of the original index. This is a cone weight fixed by the upper triangular action apart from the determinant character. The other finite factors are rescaled by units as in the fixed-level construction. In particular the same argument puts its reduction at level $Ms$.

Write $V$ for the four-dimensional quadratic space modulo $s$, $R_s$ for the form with the unit scaling from the denominators absorbed, and $E_0=\mathbf1_{R_s=0}$. Let $\mathcal F$ be the unnormalized Fourier operation using the polarization of $R_s$ and a nontrivial additive character. The determinant sign on $V$ is $\delta$. The local trace on $F$ is
$$
                    F+\delta s^{-1} E_0\,\mathcal F F,              \tag{4}
$$
using inversion followed by each of the $s$ phases. This follows from the rank-four normalized Fourier scalar $\delta/s^2$ and the $s$-term additive orthogonality relation.

To evaluate it, write $R_s(w,n)=T(w)+u n^2$ with $T$ nonsingular ternary and $u$ a unit. For the Fourier transform of $F$, summation is just over the zero cone of $T$. At $(z,m)$ the result is
$$
            s^2\mathbf1_{z=0}
                    +s\left(\frac{-\det(T)T(z)}{s}\right),        \tag{5}
$$
where $\det(T)$ uses the symmetric matrix of the quadratic polynomial. Indeed express the cone by additive orthogonality. Frequency zero gives the first term, and completing the square at nonzero frequency $b$ gives the ternary Gaussian factor times the character at $-T(z)/b$. The remaining sum over $b$ is a quadratic Gauss sum with character $(-T(z)/s)$. The fourth power of the one-variable Gauss sum is $s^2$, giving (5). On $R_s(z,m)=0$ the character in (5) equals $\delta$ for $m\ne0$, and zero otherwise. Also $z=0$ there forces $m=0$. Thus (4) is precisely
$$
                          E_0+\delta s\,\mathbf1_{\{0\}} .
$$
The first vector gives $U_sg$. For the zero vector rescale $(w,n)$ by $s$. The line weights are invariant by simultaneous scaling, the polynomial contributes $s$ and the marking character contributes $\eta(s)$. This gives $\delta s^2\eta(s)V_sg$, proving the second trace identity.

## Counting the ternary neighbors

For fixed positive $B=Q_0(w)$ and fixed $n$ write $C(B,n)$ for the entire coefficient sum in the defining expression for $g$ restricted to these parameters, without its exponent. Set it to zero at nonpositive $B$. Thus
$$
                    [X^m]g=\sum_n C(pfm-a n^2,n) .
$$
For purposes of the recurrence $n$ in the second slot need only be specified modulo $pf$. In particular $n/s$ denotes division by a unit there. One has
$$
 \begin{split}
      C(s^2 B,sn)={}&s\eta(s)
                     \left(A_s-\left(\frac{-B}{s}\right)\right)C(B,n)\\
              &-s^3\eta(s)^2 C(B/s^2,n/s),                            \tag{6}
 \end{split}
$$
where the last term is zero unless $s^2\mid B$.

For the proof, start with each old marked vector $w$ and transport it through every $s$-quotient $g_H$, replacing it by $w'=s g_Hwg_H^{-1}$ on the new source. This vector is integral and has norm $s^2B$. The condition at $p$ is transported to the one for $sn$. The marking factor changes by $\eta(s)$. At $i\mid f$ the conjugated matrix and the assigned root are simultaneously scaled by $s$, so the line weights are transported unchanged up to constants. Constants disappear by the full $i$-neighbor sum as in the fixed-level test. The $s$-quotients commute with the indicated line quotients at $f$. On their common target the sum of the linear polynomials on the transported vector is $A_s$ times the original polynomial before the scaling by $s$. Indeed for $p\nmid B$ or $p\parallel B$ apply the corresponding logarithm reading to the full Hecke relation on the CM lift of the old point. For $p^2\mid B$ it is pointwise zero. This gives $s\eta(s) A_s C(B,n)$.

To count in reverse, each target $w'$ of norm $s^2B$ occurs once if it is primitive at $s$. In fact its reduction is nonzero nilpotent, so the reverse line must be its kernel. In coordinates with this as the first line and matrix entries $d,b,c,-d$, one has $s\mid d,c$ and $b$ is a unit. The determinant condition gives $s^2\mid c$, exactly what is needed for inverse transport with division by $s$. Explicitly conjugation by $\operatorname{diag}(s,1)$ followed by division by $s$ gives entries $d/s,b,c/s^2,-d/s$. This also proves necessity of the kernel. For $w'=s w''$ the reverse lines are precisely the lines stable by $w''$. Their number is $1+(-B/s)$ when $w''$ is primitive, and $s+1$ when also $s\mid w''$. The marked automorphisms are scalar, and reversal by the dual isogeny counts the same individual lines.

Counting one copy of every target first, the excess on all multiples of $s$ contributes $s\eta(s)(-B/s) C(B,n)$. On multiples of $s^2$ the character in this term is zero and the excess is $s$ times the scaled polynomial and marking weight, giving $s^3\eta(s)^2 C(B/s^2,n/s)$. This proves (6).

## Projection to the fixed Hecke action

For $[X^m]U_s^2 h_1$ put the unary integer equal to $sn$. Then the old norm is $s^2B$ with $B=pfm-a n^2$. If $s\mid m$ one has
$$
               (-B/s)=\delta\,\mathbf1_{s\nmid n}.
$$
Also $s^2\mid B$ is then equivalent to $s\mid n$ and $s^2\mid m$. Sum (6) at these $m$ and apply $U_s$ once to obtain
$$
       U_s^3h_1=s\eta(s) A_s U_sg
                     -\lambda U_s(g-h_1)-s^3\eta(s)^2 V_sg .
$$
Since $\lambda^2=s^2\eta(s)^2$, this is (2). For $j\ge2$ the substitution already has $s^{j-1}\mid n$. Thus $(-B/s)=(-pf/s)(m/s)$ at every $m$, and $s^2\mid B$ is equivalent to $s^2\mid m$. Summing (6) now gives (3).

In particular when $s\equiv2\bmod3$, the middle eigenvalue $A_s$ is exactly zero and $(U_s^2-\lambda)U_s h_1=-\lambda T_sg$. On the old space from a fixed-level $T_s$-eigenform of eigenvalue $t$, the operator $U_s$ on the two degeneracy copies has characteristic polynomial $X^2-tX+s\lambda$. Thus the determinant of $U_s^2-\lambda$ on them is $\lambda((s+1)^2\lambda-t^2)$. The relation itself holds also at the exceptional congruence $t^2=(s+1)^2\lambda$ and requires no semisimplicity. These formulas do not imply that the original fixed-level form is nonzero.