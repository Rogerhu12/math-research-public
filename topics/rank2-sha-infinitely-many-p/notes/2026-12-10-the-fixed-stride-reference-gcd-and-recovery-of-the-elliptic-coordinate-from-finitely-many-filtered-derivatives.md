# The fixed-stride reference gcd and recovery of the elliptic coordinate from finitely many filtered derivatives

Use the actual degree-ninety rank-zero reference $V=a_{5625}/a_{5625}(0)$ with Néron variable $z$ on $E_1:y^2=x^3+1$, and write $h_n=V^{(n)}(0)$. Keep the number field and the primitive old marks of [the reference gcd for an interval](2026-12-10-the-common-divisor-in-a-multiplicative-interval-of-the-actual-rank-zero-reference-derivatives.md). Fix **any** positive multiple $s$ of six. There are a fixed finite set $S_s$ of rational primes and fixed integers $C_s,N_s$ such that the gcd ideal
$$
 \mathfrak g_{N,s}=(h_n:\ N\le n\le C_sN,\ s\mid n)
                                    \subset\mathcal O_F[1/S_s]       \tag{1}
$$
has no support over any split prime outside $S_s$, or over any prime $q>\sqrt{C_s N}+2$. For $N\ge N_s$ its integral representative outside $S_s$ satisfies
$$
 \frac{1}{[F:\mathbf Q]}\log\operatorname{Norm}\mathfrak g_{N,s}
  = N\sum_{\substack{q\notin S_s\\q\ \mathrm{inert\ in}\ K}}
          \frac{\log q}{q^2-1}+O_{V,s}(\sqrt N\log(2N)).             \tag{2}
$$
The stride $s$ applies to the weights of the original reference on the same curve. The proof does not insert any translated reference in (1). The constants may depend on $s$.

The large-prime step also holds on an arbitrary fixed residue class $a\bmod s$ with $6\mid a$. The additional congruence condition needed for the small-prime argument is given at the end. The proof requires recovering an elliptic coordinate from a sum of rotated sections. Such a sum need not itself be a section on any single elliptic curve.

## Algebraic parameters for a translated summand

Let $D=d/dz$ be the Néron invariant derivation. The function
$$
                       g=D^2\log V=V''/V-(V'/V)^2
$$
is a nonconstant algebraic elliptic function. Indeed the multiplier of $V$ is the exponential of a linear function, and in the algebraic theta presentation $g=-90\wp+D(Df/f)$ for the elliptic factor $f=V/\sigma^{90}$. The zeros of the nonzero positive-degree section give double poles of $g$, while $V(0)=1$ makes $g$ regular at the origin. Its group of translation symmetries $T$ is finite, since translation permutes its finite nonempty support of poles. This group and the quotient elliptic curve $B=E_1/T$ are defined over a fixed number field. Denote the descended function by $\bar g$ and transport $D$ to $B$ by the isogeny. No nonidentity translation on $B$ fixes $\bar g$.

Put $u=s/6$, choose a primitive $s$th root $\zeta$, and let $j=0,\ldots,u-1$. For a complex point $A$ of $B$ outside the poles of $\bar g$, a number $\ell$ and a nonzero scalar $b$, form the germ
$$
 f_{j,A,\ell,b}(z)
    = b\exp\left(\ell z+
             \sum_{t\ge2}\frac{\zeta^{jt}(D^{t-2}\bar g)(A)}{t!}
                         z^t\right).                                 \tag{3}
$$
Each finite invariant derivative at zero is an algebraic regular function on
$(B\setminus\operatorname{Poles}\bar g)\times\mathbf A^1\times\mathbf G_m$, over a fixed field containing $\zeta$. These functions are obtained by ordinary differentiation of (3). Over the complex numbers (3) extends to an entire function: for any lift $\tilde A$ with additive representative $w$, it is
$$
    b\,\frac{V(w+\zeta^jz)}{V(w)}
       \exp\big((\ell-\zeta^j V'(w)/V(w))z\big).
$$
The two germs have the same value and first logarithmic derivative at zero; their second logarithmic derivatives agree on the disk. This proves the formula without introducing any nonalgebraic translation constants into the finite Taylor functions of (3). The regularity condition guarantees $V(w)\ne0$ for every such lift.

## Separating all the summands of one germ

Consider two tuples of $u$ such parameters, one triple for each $j$. If their sums $\sum_j f_{j,A_j,\ell_j,b_j}$ are the same entire function, then the individual triples are identical.

To verify this assertion use the theta lattice $\Lambda$ of $V$, its positive curvature $c=90\pi/\operatorname{area}(\Lambda)$, the lattices $\Lambda_j=\zeta^{-j}\Lambda$, and
$$
 (T_x f)(z)=\exp(-c\bar xz-c|x|^2/2)f(z+x).
$$
Each entire summand in (3) is an eigenfunction of $T_x$ for each $x\in\Lambda_j$. Its eigenvalues are nonzero; the linear exponential in (3) need not give unitary eigenvalues. The operators for a basis of $\Lambda_j$ commute. Every finite sum of magnetic translates of finitely many such summands decomposes in finitely many simultaneous basis eigenspaces. For $i\ne j$ the rational spans of $\Lambda_i$ and $\Lambda_j$ meet only at zero: the ratio of two nonzero periods of $\Lambda$ belongs to $K$, and the roots of unity in $K$ are precisely $\mu_6$. For any $0\ne x\in\Lambda_j$ the commutator with the two basis elements of $\Lambda_i$ therefore gives a character of infinite order. Indeed finite order would put both $c\,\mathrm{Im}(\bar x\lambda)/\pi$ in $\mathbf Q$ for that basis, hence would put $x$ in its rational span. The operator $T_x$ translates the simultaneous eigencharacters by this infinite-order character. As a result, $T_x-d$ is injective on the space of finite sums for the $i$th lattice for **every** complex $d$: the finite nonempty eigensupport of an eigenvector could not remain invariant under an infinite-order translation.

In a putative relation between the sums of (3), fix one lattice with a nonzero difference of summands. For each other lattice choose a nonzero element $x$ of that lattice and annihilate its current finite sum by the polynomial in $T_x$ whose roots are the finitely many eigenvalues on its terms. All previously produced translates still have the same lattice eigenproperty. At each stage the chosen difference for the retained lattice survives by injectivity. This contradicts the relation, and proves equality separately for each $j$. The values at zero and first logarithmic derivatives identify $b_j,\ell_j$. Equality of the second logarithmic derivatives identifies the translates $\bar g(A_j+\zeta^j z)$ on $B$ for all $z$. The translation stabilizer on $B$ is trivial, so the points $A_j$ agree as well.

There is consequently a finite algebraic jet map that distinguishes these parameters. In the product of two copies of the parameter variety, the closed sets on which the first $J+1$ derivatives of the sums are equal form a descending chain. This variety is Noetherian, so the chain stabilizes. What was just proved over $\mathbf C$ implies that the stable set is the diagonal. Choose a finite such $J$ and write $\Phi$ for the resulting morphism to affine space of derivatives. On any irreducible subvariety of the parameter space the restricted map is birational to its image in characteristic zero: its fibers contain at most one geometric point, so it is generically finite and its separable degree is one. This assertion also follows after a finite extension of the field of the parameter variety by computing the characteristic-zero function field of the image.

## Rational recovery along the actual filtered germ

For $6\mid a$ define
$$
        F_a(z)=u^{-1}\sum_{j=0}^{u-1}\zeta^{-ja}V(\zeta^j z)
              =\sum_{n\equiv a\bmod s}\frac{h_n}{n!}z^n.             \tag{4}
$$
At a point $z_0$ near zero this sum, translated by $z\mapsto z+z_0$, is exactly the sum of the germs (3) with elliptic coordinates given by the images of $\zeta^j z_0$ in $B$, and with
$$
 b_j=u^{-1}\zeta^{-ja}V(\zeta^jz_0),\qquad
 \ell_j=\zeta^j V'(\zeta^jz_0)/V(\zeta^jz_0).
$$
These expressions are defined in a common neighborhood since $V(0)=1$. In particular the coordinates of $\Phi$ along this trajectory are $F_a,F_a',\ldots,F_a^{(J)}$.

Take the Zariski closure of this formal trajectory within the parameter variety. Its function field is obtained from the kernel of evaluation in the characteristic-zero ring of Laurent series in $z_0$, hence is a domain. It can be taken over $\overline{\mathbf Q}$: in algebraic affine charts all the formal series in these parameters have algebraic coefficients (use the fixed Néron exponential, the given algebraic theta series, and $V(0)=1$). The defining ideal and all later rational identities involve only finitely many algebraic coefficients, so may be taken over a number field. Restricting $\Phi$ to this closure avoids any assumption that an inverse for the full parameter variety is regular along a special trajectory.

The birationality just proved shows that $\bar g(A_0)$ is a rational function of the $J+1$ jet coordinates on this closure. Consequently there exist fixed polynomials $P_a,Q_a$ over a number field, with
$$
 g(z)=
 \frac{P_a(F_a(z),F_a'(z),\ldots,F_a^{(J)}(z))}
      {Q_a(F_a(z),F_a'(z),\ldots,F_a^{(J)}(z))}.                    \tag{5}
$$
The denominator on the true germ is not identically zero. It may have a zero of finite order $b_a$ at zero. Keep its nonzero leading coefficient when excluding the finitely many primes of bad reduction of this identity. Equation (5) recovers the same elliptic function $g$ for any of the indicated fixed residue classes.

The function field of the image of $(g,Dg)$ has genus one. The differential $dX/Y$ pulls back to the regular nonzero Néron differential; a pole would remain a pole under the characteristic-zero finite map. Riemann–Hurwitz gives the upper genus bound. Choose an irreducible plane equation $P_*(X,Y)=0$ of this image and exclude the finitely many primes at which the reduction of its function field loses the given smooth genus-one normalization. Also exclude primes at which the first nonconstant Taylor coefficient of $g$ vanishes, as well as the finitely many bad coefficients or denominators in (5). These exclusions and their rational primes can be included in $S_s$ for the finitely many relevant $a$.

Suppose that $q>C_{s,0}N$ and a place over $q$ divides all $h_n$ with $N\le n\le C_{s,0}N$, $n\equiv a\bmod s$. Here $C_{s,0}$ is a sufficiently large fixed integer depending only on (5), $P_*$ and the chosen stride. Let $T(z)$ be the truncation of $F_a$ below degree $N$. Since all factorials in the range are units,
$$
                    F_a=T+O(z^{C_{s,0}N+1})\quad\bmod q.
$$
This and the comparisons that follow are identities of finite jets. The derivatives up to $J$ lose at most $J$ in the precision. Substituting the derivatives of $T$ in the numerator and denominator of (5) gives a rational function $R(z)$ with numerator and denominator of degree $O_s(N)$. Its denominator is nonzero with order exactly $b_a$, and $R$ agrees with $g$ through order $C_{s,0}N-O_s(1)$. These statements follow by multiplying out (5), losing at most another $2b_a$ coefficients in the division. The same argument can use the identity in characteristic zero before any truncated reductions; all needed coefficients of the original series, its fixed elliptic function and their derivatives in these degrees are integral when $q>C_{s,0}N$ after the fixed exclusions. For the elliptic function this follows from an integral regular formal coordinate at $O$ and the Néron Lie expansion, whose coefficients through degree less than $q$ have only unit factorial denominators.

The numerator of $P_*(R,R')$ has degree $O_s(N)$ with constant independent of $C_{s,0}$. It vanishes to order $C_{s,0}N-O_s(1)$. Choose $C_{s,0}$ larger than the degree constant and then $N$ sufficiently large. This forces the rational identity $P_*(R,R')=0$ in the residue field. The first nonconstant coefficient of $g$ shows $R$ is nonconstant. We would obtain a nonconstant rational map from $\mathbf P^1$ to a curve with genus-one function field, contrary to Lüroth's theorem even in positive characteristic. This establishes the large-prime bound in every fixed admissible residue class.

## The rest of the local support and the inert main term

For the full gcd formula use $a=0$. When $q\le C_{s,0}N$, put $r=q-\chi_K(q)$ and choose the first positive multiple of $\operatorname{lcm}(s,r)$ at least $N$. It is less than $N+s(q+1)$ or equals $N$. Thus $j\le C_sN$ for a fixed integer $C_s>1+s(C_{s,0}+1)$. For $q>C_{s,0}N$ the preceding argument already applies to the shorter subwindow. The selected column retains the native reference character, since $r\mid j$.

At an ordinary prime the [reference interval proof](2026-12-10-the-common-divisor-in-a-multiplicative-interval-of-the-actual-rank-zero-reference-derivatives.md) gives $v_qh_j=0$ by its true primitive central formula, both Euler factors, and its rank-zero Katz unit. At an inert prime write $j=(q+1)m$. The full Newton transform of the reference is one modulo $q$ at every such integer, so
$$
 v_q h_j=v_q(j!)-m-v_q(m!)
       =\frac{m+s_q(m)-s_q(j)}{q-1}.                                \tag{6}
$$
If $q>\sqrt{C_sN}+2$ then $j<q^2$ and $m<q$, giving valuation zero. For the other $q$ one has $m\le N/(q+1)+s$. Formula (6) bounds $v_qh_j$ above by $N/(q^2-1)+O_s(1+\log_q(C_s N))$. On the other hand the original dephased sigma estimate supplies the lower bound $v_qh_n\ge n/(q^2-1)-s_q(n)/(q-1)$ for all the retained $n$, with no additional congruence. Dividing out
$$
 \prod_{\substack{q\notin S_s\\q\ {\rm inert}}}
 q^{\max(0,\lfloor N/(q^2-1)-1-\log_q(C_sN)\rfloor)}
$$
leaves only primes $q\le\sqrt{C_sN}+2$ with exponents at most $O_s(1+\log_q(C_sN))$. Summation of the logarithms and comparison of the omitted quadratic tail with the sum over all integers prove (2), with the same field-normalized convention at all coefficient places as in the interval proof.

For $a\ne0$, the local choice $n\equiv a\bmod s$, $r\mid n$ requires $\gcd(s,r)\mid a$. The large-prime gap proof above does not impose this extra condition, but the rank-zero unit argument at a small ordinary prime and the exact inert formula (6) are used only when this condition holds. Finally the proof of (5) fixes its stride before choosing $J$, the recovery functions, and their primes of good reduction. The constants and the set $S_s$ here are not asserted to be uniform in a stride growing with a study prime.
