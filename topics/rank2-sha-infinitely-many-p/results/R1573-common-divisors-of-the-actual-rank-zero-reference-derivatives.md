# R1573 — Common divisors of the actual rank-zero reference derivatives

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-common-divisor-in-a-multiplicative-interval-of-the-actual-rank-zero-reference-derivatives.md)。以下保留全部证明正文。

# The common divisor in a multiplicative interval of the actual rank-zero reference derivatives

Keep $E_1:y^2=x^3+1$ with differential $dz=dx/(2y)$, $x=\wp(z)$, and $\sigma'(0)=1$. Let $V(z)=a_{5625}(z)/a_{5625}(0)$ be the **individual** reference in the scalar-five comparison with the curve $y^2=x^3+225$. Write $v_j=[z^j]V$ and $h_j=j!v_j$. This is the original finite vector for $E_{5625}$, with the opposite five-adic cubic and the high three-adic coefficient $\gamma(\omega)=\omega^2$. The degree-ninety chart is $F_{5625}(c_*\delta z/4)$. On the common degree-360 cover it is evaluated at $2z$ on both sides of the pair. The primitive central value of $E_{5625}$ at the center is nonzero and $V(0)=1$. The actual local tests and the reference center are given in [the two binary axes, (6)–(7)](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md) and [the scalar-five rows in every six-divisible weight](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md).

Take a fixed number field $F$ containing $K=\mathbf Q(\sqrt{-3})$, the coefficients of the old rational section and the fixed algebraic normalizations. There is a fixed finite set $S$ of rational primes, an integer $C>2$, and an integer $N_0$ with the following property. For $6\mid N$, $N\ge N_0$, form the integral ideal outside $S$
$$
          \mathfrak g_N=(h_j:\ N\le j\le CN,\ 6\mid j)
                                    \subset \mathcal O_F[1/S].       \tag{1}
$$
Use its integral representative with zero valuations above $S$. Every prime of $F$ in (1)'s support lies over a prime $q$ inert in $K$ with $q\le\sqrt{2N}+2$. With natural logarithms one has
$$
 \frac{\log \operatorname{Norm}_{F/\mathbf Q}\mathfrak g_N}{[F:\mathbf Q]}
   = N\sum_{\substack{q\notin S\\ q\ {\rm inert\ in}\ K}}
              \frac{\log q}{q^2-1}
      +O_{F,V,C}\big(\sqrt N\log(2N)\big).                           \tag{2}
$$
An explicit prime-by-prime inert factor below accounts for the main term. The proof uses the fixed reference at the original marking. No averaging over auxiliary old vectors is needed.

## The fixed elliptic function controlling primes above the window

The section $V$ is invariant under the six rotations, so $v_j=0$ unless $6\mid j$. Its multiplier is that of $\sigma^{90}$; the degree-ninety chart and the even pullbacks in the binary comparison give the symmetric line with trivial semicharacter. Indeed the ratio of its line with $\mathcal O(90[O])$ is a degree-zero class fixed by the six rotations. The endomorphism $\zeta_6-1$ is a unit of $\mathcal O_K$, as is its dual, so the class is trivial. In the reduced Néron frame used in the binary axes there is no residual quadratic exponential; the sixfold symmetry would also kill its coefficient. We use
$$
                         H(z)=V(2z)/V(z)^4\in F(E_1).
$$
Indeed $[2]^*\mathcal L\simeq\mathcal L^4$ for a symmetric rigidified line. The quadratic exponential factors cancel in the analytic expression. Its algebraicity also follows by expressing $V$ as $\sigma^{90}$ times its fixed elliptic rational function, and using the division function $\sigma(2z)/\sigma(z)^4$. Since $V(0)=1$, $H$ is regular at the origin. It is nonconstant: otherwise its finite nonempty zero support on the elliptic curve would satisfy $[2]^{-1}\operatorname{supp}\operatorname{div}_0 V=\operatorname{supp}\operatorname{div}_0 V$, whereas each point has four distinct preimages. Here the support equality would come from $[2]^*\operatorname{div}_0V=4\operatorname{div}_0V$.

Write $\partial=d/dz$ for the invariant derivation. Let $E'$ be the smooth projective normalization of the image of $(H,\partial H)$, and choose an algebraic equation $P(X,Y)=0$ for this image over $F$. It is geometrically integral. The differential $dX/Y$ on $E'$ pulls back to the nowhere vanishing $dz$ on $E_1$. It has no poles: in characteristic zero a pole of order $b\ge1$ pulls back at ramification index $e$ to a pole of order $e(b-1)+1$. Hence the genus of $E'$ is positive, and by Riemann–Hurwitz it is one. Enlarge $S$ so that $E'$ and the finite map have good reduction, the plane model has its same geometrically integral genus-one function field after reduction, and the first nonconstant Taylor coefficient of $H$ is a unit at all remaining places. For the plane equation this follows by spreading its birational inverse with the normalization over the complement of finitely many primes. These exclusions concern a single curve, function and polynomial throughout.

After enlarging $S$, all $h_j$ are integral outside $S$. In detail $V/(x\sigma^2)^{45}$ is the fixed elliptic rational function regular at the origin in the six-invariant algebraic theta model. Its only poles can occur over $x=0$, since $x\sigma^2$ is a nonzero theta section whose zero divisor lies there. It is a polynomial of degree at most fifteen in $x^{-3}$, by the sixfold invariance and the allowed pole degree. Thus $V$ is a sum of fixed algebraic multiples of $\sigma^{6j}(x\sigma^2)^{45-3j}$, $0\le j\le15$. Since $x\sigma^2=(\sigma')^2-\sigma\sigma''$, [Ônishi, *Universal elliptic functions*, Theorem 2.10](https://arxiv.org/pdf/1003.2927) gives the claimed integrality of the derivatives in the Néron parameter. Alternatively one can use the regular fixed algebraic quotient in the same Hurwitz-integral formal curve coordinate. The constant term equals one.

Let $C$ be an integer larger than $12(\deg P+1)$ and larger than two. Suppose a prime of residue characteristic $q>CN$ divides all the entries of (1). Write $T(z)$ for the truncation of $V(z)$ below degree $N$. In the residue field,
$$
 V(z)=T(z)+O(z^{CN+1}),\qquad
 H(z)=R(z)+O(z^{CN+1}),\qquad R(z)=T(2z)/T(z)^4 .                  \tag{3}
$$
Here factorials up to $CN$ are units, the omitted non-six weights are identically zero, and $T(0)=1$. Differentiating reduces the precision by at most one. These are truncated formal identities even though the additive parameter may later have denominators at higher degrees. In particular $P(R,R')$ vanishes to order at least $CN$ at zero. With a common denominator $T^8$ for $R,R'$, each numerator has degree at most $8N$; thus the numerator of the substituted polynomial after clearing $(T^8)^{\deg P}$ has degree at most $8N\deg P<CN$. It must vanish identically in the residue field.

It follows that $z\mapsto(R(z),R'(z))$ gives a rational map from the projective line into the reduction of the plane curve. If $R$ were nonconstant this would induce an inclusion of its genus-one function field into the rational function field, impossible by Lüroth's theorem even for an inseparable map. On the other hand $R$ cannot be constant in (3), since the first nonconstant coefficient of $H$ is a unit, in a fixed degree smaller than $N$ for all sufficiently large $N$. This proves the exclusion of every $q>CN$ from the actual common divisor.

## Finding an integral reference weight at each remaining prime

Enlarge $S$ once more by the fixed exceptional primes in the primitive comparisons and by the primes ramified in $F$. We write $v_q$ for the additive valuation at any chosen place of $F$ over $q$, with $v_q(q)=1$. For a split prime $q\notin S$ choose a positive $j$ divisible by $q-1$. The [absolute primitive formula, (1)](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md) identifies $2v_q h_j$ with the valuation of the original algebraic $H_{5625}(j)$. The factor $2^j$ between the two charts and the fixed algebraic constants are units. The ordinary primitive Katz interpolation identifies this with the valuation of the rank-zero branch at the positive weight, up to units. In that interpolation both factors $1-\psi_j(\mathfrak q)/q$ and $1-\psi_j^{-1}(\bar{\mathfrak q})$ are used in the Néron marking. Each subtracted term has valuation $j>0$, hence each factor is a unit. At weight zero the two subtracted terms are the inverse ordinary unit root, up to exchange of the two places. They are different from one modulo $q$ for all sufficiently large such $q$: $E_{5625}$ has the rational point of order three $(0,75)$, so $a_q\equiv q+1\equiv2\bmod3$. If the ordinary root were one modulo $q$, then $a_q\equiv1\bmod q$, whence $a_q=1$ by the Hasse bound for sufficiently large $q$, a contradiction. The primitive central value at zero is fixed, nonzero algebraic, and a unit outside a fixed set. The formal CM period is a unit. Thus the integral Katz series has unit constant, and $v_q h_j=0$ for all positive $j$ divisible by $q-1$. This argument applies at either ordinary marking and under each coefficient embedding used in the algebraic primitive formula.

For an inert prime $q\notin S$ and all $m\ge1$, the same absolute formula and the [complete reference Newton transform, (2)](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md) give instead the exact equality
$$
 v_q h_{(q+1)m}
     =v_q(((q+1)m)!)-m-v_q(m!)
     =\frac{m+s_q(m)-s_q((q+1)m)}{q-1}.                              \tag{4}
$$
Here $s_q$ denotes base-$q$ digit sum. Indeed in the degree-ninety normalization the angular correction $c=90[z^{q+1}]\log(\sigma/z)$ has $v_q c=-1$ and the corrected value $m!c^{-m}v_{(q+1)m}$ has constant-one reduction for the integral reference. The same conclusion follows in degree 360 with its actual curvature and dividing the coefficient by $2^{(q+1)m}$. The equality holds through all possible factorial carries. It is independent of coefficient place outside $S$.

For every $q\le CN$ in the complement of $S$, put $r=q-1$ in ordinary reduction or $r=q+1$ in supersingular reduction. Both are multiples of six. If $r\ge N$, then $r\le CN$ since $CN$ is divisible by six, and we take $j=r$. If $r<N$, take $j=r\lceil N/r\rceil<2N$. This supplies a weight in (1) at each such prime. In the ordinary case it is a unit. If $q$ is inert and $q>\sqrt{2N}+2$, then either $m=1$ or $j<2N<q^2$. In the latter case $m<q$, $j=(q+1)m=qm+m$ and $v_q(j!)=m$, $v_q(m!)=0$. Also (4) is zero for $m=1$. This proves the stated support assertion.

## The size of the remaining inert part

For any remaining inert $q$, the [corrected curvature estimate](../notes/2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md) in the same fixed symmetric line gives
$$
 v_q([z^b]e^{-c z^{q+1}}V(z))
                      \ \ge -\left\lfloor b/(5(q-1))\right\rfloor .
$$
The proof uses the integral old quotient in a frame nonzero at the origin and works for $V(0)=1$. Put $\gamma_q=q/(q^2-1)$. The coefficient of degree $a(q+1)$ in $\exp(cz^{q+1})$ has valuation $-a-v_q(a!)\ge-\gamma_q a(q+1)$. The corrected series has valuation in degree $b$ at least $-\gamma_q b$. Multiplication proves $v_q(v_j)\ge-\gamma_q j$ in every degree, including those outside the exact multiple progression of (4). Therefore
$$
      v_q h_j\ \ge\ \frac{j}{q^2-1}
                         -\frac{s_q(j)}{q-1}.                         \tag{5}
$$
Choose the explicit lower factor
$$
 B_N=\prod_{\substack{q\notin S\\ q\ {\rm inert}}}
 q^{\,\max(0,\lfloor N/(q^2-1)-1-\log_q(CN)\rfloor)} .
$$
Using $s_q(j)/(q-1)\le1+\log_q(CN)$ on the window, (5) shows that $B_N$ divides every member in (1). At the weight chosen for (4), $m\le N/(q+1)+1$ when $q< N$ and $m=1$ when $q\ge N$. Thus the valuation in (4) is at most $N/(q^2-1)+O(1+\log_q(CN))$. The valuations of the ideal after division by $(B_N)$ are nonnegative. They vanish outside $q\le\sqrt{2N}+2$ and are at most $O(1+\log_q(CN))$ over each remaining $q$. Summing the resulting logarithms proves
$$
   0\le\frac{\log\operatorname{Norm}(\mathfrak g_N/(B_N))}{[F:\mathbf Q]}
                       \ll_{V,C} \sqrt N\log(2N).                    \tag{6}
$$
The extension is unramified outside $S$, so the sum of residue degrees over each $q$ is $[F:\mathbf Q]$. The contribution of the omitted tail to $N\sum_{q\ {\rm inert}}\log q/(q^2-1)$ above $\sqrt{2N}+2$ is $O(\sqrt N\log(2N))$, by comparison with the sum over all positive integers. Errors in the exponents of $B_N$ below that cutoff satisfy the same estimate. This establishes (2).

Consequently the fixed physical reference denominators in ratios of Hermite derivatives cannot all acquire a large common prime through such a window; the common part of their known inert factorial scale is the main term in (2). The bound is for the ideal generated by the whole interval. It does not assert that a single nonzero $h_j$, or the subsequence with an additional growing congruence imposed on $j$, has only these prime factors. Passing from the block result to a nonzero residue for the original rank-two numerator still requires a relation on the same selected weights.


## 补证：The fixed-stride reference gcd and recovery from finitely many filtered derivatives

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-fixed-stride-reference-gcd-and-recovery-of-the-elliptic-coordinate-from-finitely-many-filtered-derivatives.md)。以下保留全部证明正文。

# The fixed-stride reference gcd and recovery of the elliptic coordinate from finitely many filtered derivatives

Use the actual degree-ninety rank-zero reference $V=a_{5625}/a_{5625}(0)$ with Néron variable $z$ on $E_1:y^2=x^3+1$, and write $h_n=V^{(n)}(0)$. Keep the number field and the primitive old marks of [the reference gcd for an interval](../notes/2026-12-10-the-common-divisor-in-a-multiplicative-interval-of-the-actual-rank-zero-reference-derivatives.md). Fix **any** positive multiple $s$ of six. There are a fixed finite set $S_s$ of rational primes and fixed integers $C_s,N_s$ such that the gcd ideal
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

At an ordinary prime the [reference interval proof](../notes/2026-12-10-the-common-divisor-in-a-multiplicative-interval-of-the-actual-rank-zero-reference-derivatives.md) gives $v_qh_j=0$ by its true primitive central formula, both Euler factors, and its rank-zero Katz unit. At an inert prime write $j=(q+1)m$. The full Newton transform of the reference is one modulo $q$ at every such integer, so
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


## 补证：Every Smith factor of the actual degree-ninety derivative window

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-invariant-factors-of-a-window-of-elliptic-theta-derivatives-in-the-original-degree-ninety-line.md)。以下保留全部证明正文。

# The invariant factors of a window of elliptic theta derivatives in the original degree-ninety line

Put $E_1:y^2=x^3+1$, $dz=dx/(2y)$, $x=\wp(z)$, $\sigma'(0)=1$ and $d=90$. Fix the reduced Néron frame in which the scalar-five sections for $E_{225}$ and its individual reference $E_{5625}$ are
$$
 U=s_{225}=35z^6+O(z^{12}),\qquad
 V=a_{5625}/a_{5625}(0)=1+O(z^6).
$$
The two sections have degree $d$ on $E_1$. On the degree-360 cover both are evaluated at $2z$. We keep the complete old vectors, including the opposite quinary cubic and the high ternary character of the reference, as in [the scalar-five comparison in all six-divisible weights](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md). Write $h_n(W)=W^{(n)}(0)$.

Let $W_1,\ldots,W_e$ be any fixed independent algebraic sections in the six-invariant part $\mathcal L$ of $H^0(E_1,\mathcal O(d[O]))$, including, in particular, the actual pair $U,V$. Use a number field $F$ of definition. There are an integer $C$, a fixed finite set of primes $S$, and a starting index $N_0$ such that the matrix
$$
      D_N=(h_n(W_i))_{1\le i\le e,\ N\le n\le CN,\ 6\mid n}
                                                                        \tag{1}
$$
has full rank for every $N\ge N_0$. All its local Smith factors in $\mathcal O_F[1/S]$ are units at split primes and above inert primes $q>\sqrt{CN}+4d+10$. At each remaining inert prime and each coefficient place the exponent of **each** Smith factor is
$$
                 \frac{N}{q^2-1}+O_{W_1,\ldots,W_e}(1+\log_q(CN)).
                                                                        \tag{2}
$$
The estimate holds for every factor, including the smallest and the largest. Thus the ideal of minors of size $b$, $1\le b\le e$, with the factors at $S$ omitted, has field-normalized log norm
$$
        bN\sum_{\substack{q\notin S\\q\ {\rm inert\ in}\ K}}
                    \frac{\log q}{q^2-1}+O_{F,W,C}(\sqrt N\log(2N)).
                                                                        \tag{3}
$$
Here $K=\mathbf Q(\sqrt{-3})$. The constants for the window length can be chosen using only $d$. No statement of unit rank on a single varying angular residue class is needed in (1).

## Uniform reduction of the whole linear system

The sixteen sections
$$
             S_j=\sigma^{6j}(x\sigma^2)^{45-3j},\qquad 0\le j\le15
$$
give a basis. Indeed $S_j/\sigma^d=x^{45-3j}$, and an invariant function with sole allowed pole $d[O]$ is a polynomial of degree at most fifteen in $x^3$. Their leading terms are $z^{6j}$. The Hurwitz derivatives are integral outside a fixed set by the integral sigma theorem and $x\sigma^2=(\sigma')^2-\sigma\sigma''$, as in [the reference-ideal proof](../notes/2026-12-10-the-common-divisor-in-a-multiplicative-interval-of-the-actual-rank-zero-reference-derivatives.md). Enlarge $S$ so the basis coordinates of all $W_i$ are integral, one of their nonzero maximal coordinate minors is a unit at every remaining place, and $F$ is unramified there.

In each characteristic outside $S$ and larger than $8d+6$, consider any nonzero linear combination $W$ of the reduced basis sections, allowing the coefficients to depend on the characteristic. Its zero divisor has degree $d$. Use the elliptic function
$$
                    H_W(P)=W(P)^4/W([2]P).
$$
The quotient is taken in the symmetric rigidified line. Equivalently the factor $W/\sigma^d$ is the polynomial described above and $\sigma(2z)/\sigma(z)^4$ is the normalized division function for $[2]$. This expression makes $H_W$ a rational function in every indicated characteristic. Its pole degree is at most $4d$, and it is regular at $O$, including when $W$ vanishes there. It is nonconstant. Otherwise the finite, nonempty support of the zero divisor of $W$ would equal its full preimage by $[2]$, although every point has four distinct preimages.

With $\partial$ the invariant derivation, $\partial H_W$ is nonzero and has degree at most $8d$: differentiation increases each pole order by at most one. Let $D_W$ denote the smooth projective normalization of the image of $(H_W,\partial H_W)$. The extensions from the rational field generated by $H_W$ to the elliptic function field, here understood over the algebraic closure of the residue field, have degrees at most $4d$. They are separable and tame. On $D_W$ the differential $dX/Y$ pulls back to $dz$; a pole would therefore pull back to a pole, also in positive characteristic by tameness. Thus $D_W$ has positive genus, and Riemann–Hurwitz gives genus one. An irreducible affine plane equation $P_W(X,Y)$ has total degree at most $12d$, by bounding the degrees of the two coordinate projections by $4d$ and $8d$.

Set $I=4d+6$. The positive columns $h_i$, $6\mid i$, $0<i\le I$, separate the entire reduced pencil whenever $q>I+8d$. To see this, lift the coefficients of any nonzero pencil member, and take its expansion up to degree $I$, whose factorials are units. If its constant is zero, its order at the origin is at most $d$, also seen from the leading terms of the basis. If its constant is $a\ne0$ and all its positive columns through $I$ vanish, $H_W=a^3+O(z^{I+1})$. This contradicts $\deg H_W\le4d$. The additive parameter here is only needed through $I$ where its integral change of coordinate has unit tangent. We may and do exclude the finitely many smaller primes.

Take $K_0=100d+100$, and $N>I+2d$. For a prime $q>K_0N$, suppose the columns through $K_0N$ in (1) fail to have full rank. There is a nonzero member $W$ of the reduced pencil for which they all vanish. Let $T(z)$ be the Taylor polynomial below degree $N$ of a lift. Its reduction is nonzero since $\operatorname{ord}_O(W)\le d$. All coefficients through $K_0N$ can be reduced, and the non-six degrees vanish. Thus $W=T+O(z^{K_0N+1})$ to this precision, and
$$
        H_W=R+O(z^{K_0N+1-2d}),\qquad R=T(z)^4/T(2z).
$$
This safe precision allows the leading $d$ zeros in the denominator. This identity and its derivative hold in the truncated additive parameter: conversion from $t=-x/y$ uses the integral formal point through order $K_0N<q$. Equivalently one may first truncate in the integral parameter and convert with the available precision loss. The orders of the rational function $H_W-\mathrm{constant}$ in the two parameters agree. After substitution into $P_W(R,R')$, a common denominator for $R,R'$ is $T(2z)^2$, with both numerator degrees at most $5N$. The cleared polynomial has degree at most $60dN$ and vanishes to order at least $K_0N-2d$. It vanishes identically. The rational function $R$ cannot be constant, since a nonconstant rational function of degree at most $4d$ on $E_1$ cannot have contact with a constant beyond degree $4d$. Thus the substitution gives a nonconstant rational map from $\mathbf P^1$ to $D_W$, impossible by Lüroth. This proves full rank modulo every $q>K_0N$ with a bound uniform in the reducing pencil. In this argument the genus-one equation is chosen anew for the actual reduced section; its coefficients need no height bound.

## Integral transport on the other primes

For a split prime $q$ use an integral height-one isomorphism $\iota:\widehat{\mathbf G}_m\longrightarrow\widehat E_1$ over the completed unramified integer ring. Write $\log_{E_1}\iota(T)=\Omega_q\log(1+T)$ with $\Omega_q$ a unit. In the ordinary parameter the Néron sigma is integral, with simple leading term, by [Mazur–Stein–Tate, Theorem 1.3](https://doi.org/10.4171/dms/4/17). Here its correction constant is zero: the automorphism $z\mapsto\zeta_3 z$ and uniqueness send the weight-two constant to $\zeta_3^{-2}$ times itself. Thus the formal sigma of that theorem is precisely the normalized $\sigma(z)$ used in $S_j$. Also $x\sigma^2$ is integral in the same parameter: the double pole of $x$ is cancelled by the two simple zeros. Consequently each $W_i(\Omega_q\log(1+T))$ is integral and is the Amice transform of a bounded measure $\mu_i$ on $\mathbf Z_q$. For every positive $i$ and $m\ge0$ this gives the simultaneous column congruence
$$
    \Omega_q^{i+m(q-1)}h_{i+m(q-1)}(W)
            \equiv\Omega_q^i h_i(W)\pmod q .                         \tag{4}
$$
Indeed both columns are moments of the same measure on the full $\mathbf Z_q$ and the two monomials agree modulo $q$ there. Positivity of $i$ handles the nonunits. The unramified coefficient extension is faithfully flat, and all column scalars are units.

At an inert prime put $r=q+1$, $c=d[z^r]\log(\sigma(z)/z)$ and $\widetilde W=e^{-cz^r}W$. Then $v_q(c)=-1$ and
$$
          v_q([z^b]\widetilde W)\ge-\lfloor b/(5(q-1))\rfloor.
$$
The [integral curvature estimate, (3)](../notes/2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md) applies to each basis member: its proof takes $t^dW/\sigma^d$ integral in $t=-x/y$, which follows directly from the displayed polynomials in $x$. It therefore applies to arbitrary integral pencil coefficients. For $0\le i\le I$, $r>I$, expand the exponential to obtain
$$
 \frac{m!c^{-m}}{((q+1)m+i)!}\,h_{(q+1)m+i}(W)
   =\sum_{a=0}^m(m)_a c^{-a}[z^{ar+i}]\widetilde W
   \equiv \frac{h_i(W)}{i!}\pmod q.                                 \tag{5}
$$
Here $(m)_a$ is the falling factorial. For $q>2I+10$, $a-\lfloor(ar+i)/(5(q-1))\rfloor\ge1$ for all $a\ge1$. This proves integrality and the congruence even when $m!$ has many factors of $q$.

Fix $C>K_0+I+10$. For $q\le K_0N$ use a set of $e$ independent positive columns $i\le I$ obtained above. For each take the least $m\ge0$ with $n_i=i+(q-1)m\ge N$ at split $q$, or with $n_i=i+(q+1)m\ge N$ at inert $q$. These indices are in $[N,CN]$, are multiples of six, and are distinct as their residues $i$ are distinct. At a split prime (4) yields a unit maximal minor of the actual matrix. At an inert prime, (5) gives a unit maximal minor after each column is divided by its scalar
$$
       D_{q,m,i}=((q+1)m+i)!\,c^m/m!,\qquad
       v_qD_{q,m,i}=\frac{m+i+s_q(m)-s_q((q+1)m+i)}{q-1}.           \tag{6}
$$
All large primes in this argument are outside the fixed $S$, which also absorbs $q\le2I+10$ and $q\le I+8d$.

If $q>\sqrt{CN}+I+2$, then $m+i<q$ and $v_q(((q+1)m+i)!)=m$, so these columns already have a unit determinant. At smaller inert primes the right side of (6) is at most $N/(q^2-1)+O_I(1+\log_q(CN))$. Every entry of (1) has valuation at least $N/(q^2-1)-1-\log_q(CN)$ by the same exponential estimate and Legendre's formula, as in the [reference ideal, (5)](../notes/2026-12-10-the-common-divisor-in-a-multiplicative-interval-of-the-actual-rank-zero-reference-derivatives.md). Taking the selected maximal minor bounds the sum of the Smith exponents above, while each exponent separately is at least this entrywise lower bound. This proves (2) for every exponent. Summing their first $b$ valuations and the quadratic tail of the convergent prime sum gives (3).

## The two original rows at angles zero and six

For $U,V$ the two inert reduced columns in (5) at $i=0,6$, in that order, give the exact determinant $-35$ with rows $U,V$. The first column is $(0,1)$ and the second is $(35,[z^6]V)$. At a split $q$, take one **positive** index divisible by $q-1$, and one index congruent to $6$ modulo $q-1$. In the first column the target is zero modulo $q$ and the reference is a unit outside a fixed set. This uses the original ordinary primitive central interpolation with its two Euler factors: at positive weight both are units, the target has zero central value at weight zero, and the reference has a unit zero-weight value, including the factors from its rational three-torsion and the Hasse bound as in the reference proof. For the target one can equivalently use the [ordinary unary square, (5)](../notes/2026-12-09-two-integral-unary-theta-measures-and-the-first-logarithmic-moment-of-the-original-coefficient-225-section.md). In the second column (4) gives the target $35\cdot6!$ multiplied by the explicit unit $\Omega_q^{6-n}$. The resulting determinant is again a unit. The same construction works in the window by choosing each index as above.

Thus the first positive Taylor term of the target gives an explicit second direction in the window matrix at either reduction type. It has angular residue six. To obtain nonvanishing of a logarithmic derivative of the original rank-two branch one would still have to transfer this column back to residue zero while controlling the native analytic derivative. Neither (4) nor (5) changes the angular residue, and (1) also contains all the intervening columns.


## 补证：Growing rank of the actual theta ratios on a short window of a growing stride

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-growing-rank-for-the-actual-theta-ratios-on-short-windows-of-any-six-divisible-stride.md)。以下保留全部证明正文。

# A growing rank for the actual theta ratios on short windows of any six-divisible stride

Let $U=s_{225}$ be the original section on $E_1:y^2=x^3+1$, $V=a_{5625}/a_{5625}(0)$ its individual rank-zero reference, and $B=(x\sigma^2)^{45}$ the algebraic reference of the signed graph. The sections have degree $90$ in the Néron parameter $z=\int dx/(2y)$ and are fixed by the six rotations. Put $h_n(W)=W^{(n)}(0)$. We consider the two characteristic-zero ratios
$$
              r_n^{(V)}=h_n(U)/h_n(V),\qquad
              r_n^{(B)}=h_n(U)/h_n(B) .                              \tag{1}
$$
The signed-graph numerator called $C$ differs from $U$ by a fixed nonzero algebraic factor; the degree-360 change $z\mapsto2z$ on both sections cancels. The second ratio thus gives the actual values used in the [linear window of binomial returns](../notes/2026-12-10-a-linear-window-and-an-exact-anti-diagonal-valuation-for-the-original-divided-angular-moments.md). The first uses the physical $E_{5625}$ column with its opposite quinary cubic and high ternary character. The theorem below keeps both columns.

There is a fixed number field $F$ of definition and a fixed finite set $S$ with the following property. Take $Q\ge3$, $6\mid s$, an integer $1\le d\le\sqrt Q$, and write $\tau(s)$ for the number of positive divisors. Outside a set of rational primes of total logarithmic weight
$$
        \sum_{q\ {\rm exceptional},\ q\le Q}\log q
             \ll \tau(s)d\sqrt Q\,\log(2Q),                           \tag{2}
$$
at **every** coefficient place above $q\le Q$ the following holds. In every interval of $\lceil(Q+1)/6\rceil$ consecutive positive integers $h$, each of the two lists $r^{(V)}_{s h}$ and $r^{(B)}_{s h}$ has at least $d$ distinct finite residue values. The witnessing denominators have unit reductions after the original common column normalization, including the inert factorials. The intervals and coefficient places may be chosen after the exceptional primes have been removed. More precisely, for an individual retained $q$ only $(q-\chi_K(q))/\gcd(s,q-\chi_K(q))$ consecutive integers $h$ are needed, where $K=\mathbf Q(\sqrt{-3})$.

Thus for $s\le Q^A$, any fixed $\epsilon>0$, and $d=\lfloor Q^{1/2-\epsilon}\rfloor$ at least one, the excluded prime weight is $o(Q)$ uniformly in $s$. Here one uses the elementary divisor bound $\tau(s)=s^{o(1)}$ and the prime number theorem. This gives relative density one in the interval up to $Q$, also separately in the split and inert prime classes. For a window of $m$ rows in the fixed matrix one may take $Q=6m-1$. For each list, evaluating $1,X,\ldots,X^{d-1}$ at the actual reduced values gives rank $d$ by the Vandermonde determinant. These are powers of the numbers in (1). No identification of these powers with separately chosen theta derivatives is required.

## Exact characteristic-zero witnesses from the known prime

Use the [physical signed-graph comparison at 89](../notes/2026-12-09-a-uniform-nonzero-return-on-every-column-divisible-by-ninety-and-an-integer-growth-bound.md) and [the complete Rubin ideal](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md). In the identical old line the tame coordinates for $U,V,B$ have respective constants $0,90,90$ up to the one fixed numerator scaling. Along $90\mid n$, where these expressions are defined, the Hermite eigenfunctional gives
$$
     r_n^{(W)}=\Phi_W(n),\qquad
     \Phi_W(x)=(D_U/D_W)\big(\exp(x\log g_{89})-1\big),
                      \qquad W=V,B.                                  \tag{3}
$$
Here $g_{89}$ is the marked generator of principal norm-one units at $89$. The common factorials, signed period and the factor $2^n$ cancel. The original comparison includes both seven tests and the original $2,3,5$ components. The previously certified finiteness of the whole usual $89$-primary group implies that $(D_U/D_B)'(0)\ne0$. The second denominator has the same nonzero constant at zero, so $(D_U/D_V)'(0)\ne0$ as well. All three coordinates converge on a fixed neighborhood of zero, even if a coefficient field scaling is first used for the physical reference. Both primitive denominator coefficients in (1) are nonzero at all sufficiently deep positive weights in (3): the unit-frame eigenfunctional is nonzero there by the full Newton comparison, and both $D_W$ remain nonzero near zero.

Each $\Phi_W$ has nonzero linear coefficient. On a sufficiently small fixed disc it is injective, with
$$
       v_{89}(\Phi_W(x)-\Phi_W(y))
          =v_{89}(\Phi_W'(0))+v_{89}(x-y)\qquad(x\ne y).              \tag{4}
$$
Indeed shrink the disc until all higher terms in the divided difference have norm strictly less than the linear coefficient, using convergence on a larger disc. Choose once and for all a positive integer $c_0=90\cdot 89^t$ so that both assertions hold for $x\in c_0\mathbf Z_{89}$. For every positive integer $g$ and every $M$, the $M$ indices
$$
                i_j=c_0gj,\qquad 1\le j\le M,                        \tag{5}
$$
therefore give $M$ distinct finite values for each ratio. This proof uses the simple zero at the one known prime. It imposes no hypothesis on the other usual primary groups.

We use a fixed set $S$ containing ramified primes, the fixed small primes of the two local comparisons, and the denominators of the Néron sections. Write $V_{j,W}=h_{i_j}(W)$ and
$$
  D_{ij,W}=h_{i_i}(U)h_{i_j}(W)-h_{i_j}(U)h_{i_i}(W)
                    \qquad(1\le i<j\le M).
$$
All these are nonzero algebraic $S$-integers. Their logarithmic heights are $O(Mg\log(2Mg))$. For clarity, $w=x^{-1/2}$, $Y=\sqrt{1+w^6}$, $v=(1+Y)^{-1}$, $Z=\zeta(z)-1/w$ and $L=\sigma(z)/w$ obey the fixed polynomial system
$$
    D(w,Y,v,Z,L)=(Y,\,3w^5,\,-3w^5v^2,\,w^4v,\,(Z-w^5v)L).
$$
Its initial point is $(0,1,1/2,0,1)$. Each of $U,V,B$ is $L^{90}$ times a fixed polynomial in $w^6$, by the description of the [degree-ninety pencil](../notes/2026-12-10-the-invariant-factors-of-a-window-of-elliptic-theta-derivatives-in-the-original-degree-ninety-line.md). Applying the polynomial field $n$ times raises the degree by $O(n)$, multiplies each archimedean coefficient norm by at most $O(n+1)$ per step and creates at most $O(n+1)$ powers of fixed denominator primes. Hence the derivative heights are $O((n+1)\log(n+2))$ at every embedding. The same bound for a cross product follows by height inequalities, including its two terms. In particular the weight of all primes outside $S$ at which any particular one of these algebraic integers reduces to zero at **some** place is bounded by its absolute height times $[F:\mathbf Q]$. This is the numerator-ideal inequality for an $S$-integer.

## Counting the disappearing values on one group of primes

For each $q\notin S$ write $r=q-\chi_K(q)$ and $g=\gcd(s,r)$. Thus $g\mid s$, $g\le Q+1$ for $q\le Q$, and $q\equiv1$ or $-1\bmod g$. Use (5) with $M=4d$. First exclude $q\le 2c_0Mg+20$ in this group. There are $O_{c_0}(M)$ such primes by their two residue classes, of weight $O(M\log(2Q))$. For every remaining $q$, all $i_j<r/2$ and $i_j!$ is a unit.

Fix $W=V$ or $B$. At one chosen coefficient place either at least $M/4$ denominators $V_{j,W}$ vanish modulo $q$, or more than $3M/4$ indices remain usable (the equality case may be included with the first alternative). If the usable indices take fewer than $d$ distinct ratios, partition them by their values. There are at least a constant times $M^2/d$ unordered colliding pairs. This follows from Cauchy–Schwarz on the class sizes and $M=4d$. Each colliding pair gives $D_{ij,W}\equiv0$ at the chosen place. The case $d=1$ has no colliding alternative if any index remains usable.

Sum over rational primes where a failure occurs at any place, choosing one failing place per such prime. The sum of the log weights of the primes in the denominator alternative is at most
$$
 \frac{4}{M}\sum_{j=1}^M [F:\mathbf Q]h(V_{j,W})
             \ll Mg\log(2Mg).
$$
In the collision alternative it is at most
$$
 \frac{O(d)}{M^2}\sum_{1\le i<j\le M}[F:\mathbf Q]h(D_{ij,W})
             \ll dMg\log(2Mg).
$$
Taking both $W$ and adding the initial small primes yields $O(d^2g\log(2Q))$ for this $g$. Independently the two residue classes allow at most $O(Q/g+1)$ primes. Therefore its exceptional log weight is
$$
     \ll \min(d^2g,Q/g+1)\log(2Q)\ll d\sqrt Q\,\log(2Q).
$$
Here $M=4d\le4\sqrt Q$ and $g\le Q+1$. Summation over divisors of $s$ proves (2), with $S$ absorbed. This counts the failure of reduction for the actual original numbers at the witnesses, including denominators.

## Transport to the actual columns

For each retained $q$, multiplication of $h$ by $s$ modulo $r$ visits every multiple of $g$ once per block of $r/g$ consecutive values. All indices (5) are multiples of $g$ and are distinct modulo $r$. Thus every block contains a representative $n=sh$ congruent to each $i_j$ modulo $r$. A selected representative can lie below its witness, but since $0<i_j<r$ and $n>0$, one always has $n=i_j+br$ with $b\ge0$.

At an ordinary $q$, the integral Amice transform of each of $U,V,B$ in the Néron height-one frame gives
$$
                \Omega_q^n h_n(W)\equiv
                \Omega_q^{i_j}h_{i_j}(W)\pmod q .
$$
Both exponents are positive; the nonunit part of the measure is retained on both sides and contributes zero modulo $q$. At an inert $q$ put $\kappa=90[z^{q+1}]\log(\sigma/z)$ and $\widetilde W=e^{-\kappa z^{q+1}}W$. The corrected radius bound for this same degree gives, for all $i_j<r/2$,
$$
        \frac{b!\kappa^{-b}}{n!} h_n(W)
              \equiv h_{i_j}(W)/i_j!\pmod q .
$$
Indeed the terms after the first in the exponential expansion have valuations at least $a-\lfloor(a(q+1)+i_j)/(5(q-1))\rfloor\ge1$ for all $a\ge1$. These proofs are the local column formulas (4) and (5) in [the full pencil calculation](../notes/2026-12-10-the-invariant-factors-of-a-window-of-elliptic-theta-derivatives-in-the-original-degree-ninety-line.md). The bound just checked allows the low index here to grow with $q$. Both normalizing multipliers are common to the three rows, so each usable ratio at a witness is a finite residue of the actual ratio at its corresponding $sh$. This proves the asserted ranks and denominator statements.

The study prime whose entire stride is a multiple of its own angle has $g=r$. Its local transport visits just one residue in a block. The exceptional set of (2) allows such primes. Consequently the growing rank here is an estimate for primes external to the chosen stride's angular condition, in precisely the same row indices used by the native binomial comparison. A lower bound for the first derivative on that one native branch has yet to be obtained.


## 补证：One integer ideal of the original Hankel numerators at both native reductions

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-integer-numerator-ideal-of-the-original-hankel-minors-at-all-primes-and-both-native-reductions.md)。以下保留全部证明正文。

# The integer numerator ideal of the original Hankel minors at all primes and both native reductions

Let $E:y^2=x^3+225$. Retain the actual degree-ninety target $U=s_{225}$ and the two fixed references
$$
       V=a_{5625}/a_{5625}(0),\qquad B=(x\sigma^2)^{45}
$$
on $E_1:y^2=x^3+1$ in the marked Néron parameter $z$. Write $h_k(W)=W^{(k)}(0)$ and $R_k^W=h_k(U)/h_k(W)$ for $W=V,B$. Their identical degree-360 pullback by $2z$ cancels. The $B$ ratio differs from the original [binomial-return matrix](../notes/2026-12-09-a-fixed-rational-matrix-of-binomial-returns-to-the-original-signed-derivative.md) only by a fixed nonzero numerator scalar. The $V$ ratio retains the physical reference and its two old characters. Fix an unramified-outside-$S$ number field $F$ of definition and invert the fixed finite set $S$ of primes needed in the physical comparisons. Use $v_{\mathfrak q}(q)=1$ outside $S$.

Fix a matrix size $m\ge1$ and a positive integer $L$ divisible by $90$. For arbitrary increasing lists $x_1,\ldots,x_m$ and $y_1,\ldots,y_m$ of nonnegative integers with all sums positive put
$$
 \mathcal D_L^W(x,y)=\det\left(
       \frac{R^W_{L(x_i+y_j)}}{(x_i+y_j)^2}\right)_{1\le i,j\le m}.
                                                                        \tag{1}
$$
All selected denominators $h_k(W)$ are required to be nonzero; this always holds on these multiples of $90$ once $L$ is in a fixed sufficiently deep $89$ neighborhood as below. Define $\mathcal I_m^W(L)$ as the sum of the **numerator ideals in lowest terms** of all nonzero (1), omitting the factors in $S$. Equivalently at each $\mathfrak q$ it has valuation
$$
   e_{\mathfrak q}(L)=
     \min_{x,y,\ \mathcal D\ne0}\max(0,v_{\mathfrak q}\mathcal D_L^W(x,y)).
                                                                        \tag{2}
$$
This is a single integral ideal; at every finite rectangle the definition takes the integral positive part of its actual maximal-minor ideal on the admissible blocks. It permits different pairs of row and column lists in evaluating the one gcd. No product of valuations of separately chosen minors enters its definition.

We prove three assertions. First, for every sufficiently large $p>2m$ outside $S$ with $r_p=p-\chi_K(p)\mid L$, where $K=\mathbf Q(\sqrt{-3})$, and $W=V$, one has
$$
 \begin{cases}
     e_{\mathfrak p}(L)=0,&\#\Sha(E/\mathbf Q)[p^\infty]<\infty,\\
     e_{\mathfrak p}(L)\ge m(m+1)(1+v_pL),
                         &\#\Sha(E/\mathbf Q)[p^\infty]=\infty .
 \end{cases}                                                         \tag{3}
$$
Use a coefficient marking in the original CM comparison. The same result holds for the exact $B$ matrix at its inert study primes. The finite-primary assertion invokes the complete original equivalence with a simple zero, including the ordinary mixed regulator.

Second, away from $q\mid L$ there is a simultaneous upper bound on the **whole valuations** in (2). Write $g=\gcd(L,q-\chi_K(q))$. There is an explicit nonzero small determinant $\delta_g^W$ whose indices are $O_m(g)$ and whose log height is $O_m(g\log(2g))$. At all inert primes and all but $O_m(1)$ split rational primes for each fixed divisor $g$, one has
$$
                     e_{\mathfrak q}(L)\le
                     \max(0,v_{\mathfrak q}\delta_g^W).               \tag{4}
$$
In particular the sum of these external valuations times their logarithmic prime weights, with residue degrees and division by $[F:\mathbf Q]$, is $O_m(\sum_{g\mid L}g\log(2g))$. The omitted split primes in the group indexed by $g$ have total logarithmic weight $O_m(\log(2g))$. There is no high-prime tail in (4). Third, one fixed $89$ witness at the actual stride bounds the numerator of the whole ideal, including all remaining exponents, by $\exp(O_m(L\log(2L)))$ in field-normalized norm. This last upper bound remains too large to contradict (3).

## A nonzero block at every stride and the native analytic expansion

Use the two actual analytic ratios at $89$ in [the sparse-window theorem, (3)–(4)](../notes/2026-12-10-a-growing-rank-for-the-actual-theta-ratios-on-short-windows-of-any-six-divisible-stride.md). The marked graph coordinate has a simple zero for $U/B$ by the strict certificate at $89$; replacing $B$ by $V$ retains its nonzero first derivative. For $90\mid a$ write $\phi_W(a t)=R_{a t}^W$ at positive integer $t$ in a sufficiently deep fixed $89$ disc. The analytic expansion there gives
$$
            R^W_{a t}/t^2=a\phi'_W(0)/t + O_{89,W}(a^2)
$$
uniformly for all positive $t$, where the last term has valuation at least $2v_{89}(a)-C_W$. Fix $c_0=90\cdot89^{t_0}$ as in that theorem. Fix $\ell$ so that $89^\ell\ge m$ and the first term dominates the error at $t=89^\ell$, for all positive $a$ divisible by $c_0$. Set $b=89^\ell-m+1$. The square with sums $t_{ij}=b+i+j$, $0\le i,j<m$, then has a unique minimal entry on each row in the anti-diagonal column, by the same expansion. Its determinant is nonzero. For general $90\mid L$ one may use stride $c_0 L$ by multiplying both integer lists by $c_0$; the matrix acquires only the common scalar $c_0^{-2}$. This supplies a witness for (2) and shows that $e_{\mathfrak q}(L)$ is finite. For the small determinant take
$$
         \delta_g^W=\det(R^W_{c_0g\,t_{ij}}/t_{ij}^2).
$$
Every denominator involved is nonzero. The actual fixed polynomial vector field for $U,B,V$ gives $h(h_k(W))=O((k+1)\log(k+2))$ for the logarithmic height, as proved in the sparse-window theorem. Therefore $h(\delta_g^W)=O_m(g\log(2g))$ and the same witness with $g=L$ gives the asserted whole-ideal bound. In particular all primes exceeding $\exp(C_mL\log(2L))$ have zero valuation, with a fixed enlarged constant including $[F:\mathbf Q]$.

Consider an inert native $p$, $r=p+1$. The exact signed interpolation in the original degree and the $B$ or $V$ denominator gives $R^W_{rt}$ as the value of the ratio of tame coordinates at $\exp(rt\log g_p)-1$, with $g_p$ the marked generator of the principal norm-one group. The denominator is a unit at zero. The indicated integral coordinates or their common normalized unit factors may be used outside $S$. The ratio has a zero of order at least one, precisely one for a finite usual primary group, and order at least two otherwise. This is the original [complete signed graph and primitive order](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md). The ordinary-exponential coefficients of the bounded ratio have valuation at least $k-v_p(k!)$, since $v_p(\log g_p)=1$ and the Stirling coefficients in the expansion at the identity are integral.

For a split native $p$ use $W=V$. The [integral height-one evaluation](../notes/2026-12-10-the-invariant-factors-of-a-window-of-elliptic-theta-derivatives-in-the-original-degree-ninety-line.md) gives measures for both rows and the common unit $\Omega_p$ with moments $\Omega_p^k h_k$. On the unit part let
$$
       Z_W(t)=\int_{\mathbf Z_p^\times}
                         \exp(t\log\langle x\rangle)\,d\mu_W(x).
$$
For $p-1\mid k>0$ one has $\Omega_p^k h_k(W)=Z_W(k)+O(p^k)$. The primitive rank-zero reference with its two ordinary Euler factors has $h_k(V)$ a unit on this progression outside $S$, by [the original reference comparison](../notes/2026-12-10-the-common-divisor-in-a-multiplicative-interval-of-the-actual-rank-zero-reference-derivatives.md). Consequently $Z_V(0)$ is a unit, by taking $k=(p-1)p^a$, and $Z_V(t)$ is a unit for all integral $t$. The ratio $Z_U/Z_V$ has coefficients of order $k$ of valuation at least $k-v_p(k!)$: viewed in $p t$ its Hurwitz derivatives are integral, and inversion at a unit and multiplication preserve that ring. In particular, on the indicated progression,
$$
                    R_k^V=(Z_U/Z_V)(k)+O(p^k).                       \tag{5}
$$
To identify its order, the exact square-Katz comparison gives $2v_p h_{(p-1)p^a}(U)=d_p(a+1)+O_p(1)$ for large $a$, with $d_p$ the finite order of the actual Katz series. Both Euler factors at positive weight are units. The error in (5) has valuation at least $(p-1)p^a$, so the order of the ratio at zero is exactly $d_p/2$. By the [ordinary mixed-height theorem](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md), $d_p=2$ for a finite usual primary group and $d_p\ge4$ otherwise. This handles both reductions on the same physical ratio, without treating the ordinary inner-ball contribution as an exact interpolation.

## Divisibility on arbitrary minors and the pole in the finite case

Put $\tau=1+v_pL$ and $S_0=x+y>0$. In the infinite-primary case the analytic part of $R^W_{LS_0}/S_0^2$ is $\sum_{j\ge0}a_j S_0^j$ with
$$
                  v_p a_j\ge(j+2)\tau-v_p((j+2)!).                  \tag{6}
$$
The coordinate $t$ in this statement is the weight itself; an inert expression in $k/(p+1)$ only changes it by a unit. For an analytic $h$-row minor, $h\le m$, expand $S_0^j=(x+y)^j$. If $j=u+v$, the coefficients of $x^u y^v$ have valuation at least
$$
       (2+\min(u,h-1)+\min(v,h-1))\tau .
$$
Indeed for $j+2\le 2h$ its factorial is a unit. Beyond that range one uses $j+2-v_p((j+2)!)\ge2h$ for $p>2m$. The latter follows directly from Legendre's formula for integers at least $p$, and is immediate below $p$. In the Cauchy–Binet expansion of the minor both the $u$'s and the $v$'s must be distinct. The sum of the truncated degrees on either side is at least $h(h-1)/2$. This proves divisibility by $p^{h(h+1)\tau}$ for arbitrary integer row and column lists. One can first truncate the series, apply the finite determinant identity, and then pass to the limit by (6).

At split primes the error in an actual entry in (5), divided by $S_0^2$, has valuation at least
$$
                 L S_0-2v_p S_0\ge L\ge 2m\,\tau .
$$
Here $p-1\mid L$, $L\ge(p-1)p^{v_pL}$ and $p>2m$. Expanding a determinant using $j$ error entries adds at least $2mj\tau$ to the analytic minor of size $m-j$. Since $2mj+(m-j)(m-j+1)\ge m(m+1)$, the actual determinant obeys the same bound. This is needed even if the mesh and the starting row both vary with $p$.

In the finite-primary case the analytic function in $S_0$ has a simple pole at zero after division by $S_0^2$, with nonzero residue $L$ times the native linear coefficient. Choose consecutive row and column lists whose middle anti-diagonal sum is $p^b$ and let $b$ tend to infinity. At every other offset $j$, $0<|j|\le m-1$, the denominator $p^b+j$ is a unit, and the ratio stays bounded. The anti-diagonal valuations tend to minus infinity, including in the split case by (5). They uniquely minimize the valuation of the determinant for all sufficiently large $b$. Its numerator is then a unit, proving (3). The needed size may depend on the true local derivative. Equation (3) does not make a single preassigned finite rectangle an unconditional test for both cases.

## Pulling the external comparison back to a fixed positive seed

Now $q\notin S$, $q\nmid L$, $r=q-\chi_K(q)$ and $g=\gcd(L,r)$. We may put the finitely many primes up to a constant depending on $m$ into $S$. Fix $a=c_0g$ and take a sequence of positive integers $e_j\longrightarrow+\infty$ such that
$$
                Le_j\equiv a\bmod r,\qquad
                Le_j\longrightarrow a\quad\text{in }\mathbf Z_q.
                                                                        \tag{7}
$$
The first condition is solvable because $g\mid a$; its period $r/g$ is prime to $q$. The second is solvable modulo every $q^k$ because $q\nmid L$. This proves (7) by the ordinary Chinese remainder theorem. Take the true row and column lists giving sums $e_jt_{ij}$. For inert $q$ the entries multiplied by $e_j^2$ converge exactly to the small block defining $\delta_g^W$. Here is the verification at every angular residue. For $n=r b+i$, $0\le i<r$, and $c=90[z^r]\log(\sigma/z)$, define
$$
 M_{W,i}(X)=\sum_{j\ge0}(X)_j c^{-j}
                         [z^{jr+i}]e^{-cz^r}W(z).
$$
The full curvature bound $v_q([z^k]e^{-cz^r}W)\ge-\lfloor k/(5(q-1))\rfloor$ and $v_q c=-1$ make this series restricted integral. At every $b\ge0$ it equals $b! c^{-b}h_n(W)/n!$, including the terms at $b=0$. The same scalar occurs in the numerator and denominator. In (7) the residues of each weight are exactly those of the seed and the quotients $b$ converge to the nonnegative seed quotients. At the seed the denominator is nonzero by (3) of the sparse-window theorem. This proves convergence of the ratios even at primes dividing the seed derivatives. Hence the actual determinants tend to $(L/a)^{2m}\delta_g^W$, whose scalar is a $q$-unit outside the fixed set. They are nonzero and have its valuation eventually. This proves (4) at all the indicated inert places.

For a split $q$ one has, in a chosen Igusa frame, for each $k_t=a t$ in the block,
$$
 \Omega_q^{Le_jt}h_{Le_jt}(W)\longrightarrow
              \Omega_q^{k_t}h_{k_t}(W)+O(q^{k_t}).                   \tag{8}
$$
Indeed on the units the exponents are congruent modulo $q-1$ and converge $q$-adically to $k_t$. On the nonunits the exponents tend to infinity in the ordinary integers. The removed part of the moment at $k_t$ is divisible by $q^{k_t}$. The Igusa factors cancel in the ratios. This comparison applies equally to $B$ and $V$.

Let $t$ run through the distinct positive sums in the small block. Form the actual algebraic integers outside $S$
$$
       H_g=\prod_t (t^2 h_{a t}(W))^m,\qquad
       N_g=H_g\,\delta_g^W.                                         \tag{9}
$$
They are nonzero and have heights $O_m(g\log(2g))$. The determinant numerator after common multiplication in (9) is an integral polynomial in the finitely many derivative values, allowing the fixed integer $t$ factors in the cleared expression. Thus changing the derivative at index $k_t$ by a multiple of $q^{k_t}$ changes both expressions in (9) by multiples of $q^{ab}$. Strip the unit $\Omega_q^{k_t}$ from each entry of (8) before this substitution. If $v_{\mathfrak q}H_g$ and $v_{\mathfrak q}N_g$ are both less than $ab$, the two valuations stay equal to those of the small rational block in (9). This proves (4) without any exclusion based merely on first-digit divisibility. A possible failing place therefore satisfies
$$
                \max(v_{\mathfrak q}H_g,v_{\mathfrak q}N_g)\ge ab.
$$
The numerator-ideal height bound and $ab=c_0 b g$ show that the rational primes admitting any such place have total log weight $O_m(\log(2g))$. Each has $q\equiv1$ or $-1\bmod g$, hence $q\ge g-1$. There are $O_m(1)$ of them per $g$, and all satisfy $q\le(2g)^{O_m(1)}$. For the remaining external primes, sum the full valuations of $\delta_g^W$ using the numerator-ideal bound once per divisor $g$, proving the second assertion.

For a simple additional support check, outside the primes dividing the finite seeds $h_{c_0g t}(W)$ for $1\le t\le2m-1$ and $h_{c_0g m}(U)$, every $q>4c_0gm+20$ in this group is excluded from (2) already by a finite block with a pole in each anti-diagonal position. Choose a positive step $e$ with $Le\equiv c_0g\bmod r$, $q\nmid e$, and $e\le 2(r/g)+q$. Then choose the middle sum $h_0>(m-1)e$ congruent to $me$ modulo $r/g$ and to zero modulo $q$, and use sums $h_0+(i+j-m+1)e$. This allows $h_0\le (m-1)e+q(r/g)+1$. Every angular residue is represented by the corresponding small positive seed. The ordinary moment congruence or the inert corrected expansion makes the ratios integral, and the central numerator is a unit. Only the middle sum has nonunit denominator. Thus the determinant has negative valuation. This explicit rectangle can be used for all such $q$ up to any specified $Q$, at row indices $O_m(Q^2)$ and weights $O_m(LQ^2)$. For larger $q$ the whole-ideal argument (4) and the single fixed $89$ witness still count their full contribution as above.

In particular one may take finitely many native $p_i$, all their $r_{p_i}\mid L$, and a common scale $L=\operatorname{lcm}(90,r_{p_i})(\prod_i p_i)^k$. The lower bound in (3) is imposed on **this same integer ideal** at each infinite-primary native prime. The finite set $q\mid L$ and the identified split high-valuation exceptions are still covered by the total $O_m(L\log(2L))$ bound; their exponents have not been discarded. The construction applies to the original Hankel matrix and both actual ratio references as specified. Its external estimate does not transfer unchanged to the distinct, factorial-weighted curvature minor $\det(Z(r_i,n_jL))$, whose entries involve a difference of two unnormalized Hermite coefficients. Even for (1), the bounds currently proved do not force infinitely many finite usual primary groups.


## 补证：All-size native lower bounds and one fixed prime support for the actual tail ideals

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md)。以下保留全部证明正文。

# A fixed prime support and an all-size quadratic bound for the numerator ideals of the original Hankel matrices

Use the physical ratio $R_k=h_k(s_{225})/h_k(a_{5625}/a_{5625}(0))$ and the $B=(x\sigma^2)^{45}$ ratio of [the integer Hankel numerator ideal, (1)–(5)](../notes/2026-12-10-the-integer-numerator-ideal-of-the-original-hankel-minors-at-all-primes-and-both-native-reductions.md). All fixed normalization primes are omitted. Fix $90\mid L$. Write $J_m(L)$ for the integral numerator ideal of that source with the same increasing nonnegative integer row and column indices and the additional restriction
$$
                           x_i+y_j\ge 2m .
$$
This simply shifts the available Hankel window by an amount linear in its size. The $89$ anti-diagonal proof still gives a nonzero witness within weights $O(Lm)$. We obtain the following results with $m$ tending to infinity for a **fixed** prime and stride.

* At a native $p$ with $p-\chi_K(p)\mid L$, finite whole usual primary group implies $v_pJ_m(L)=0$ for every $m$. Infinite group implies
$$
             v_p J_m(L)\ \ge\ (1+v_p L)m^2-O_p(m\log(2m))             \tag{1}
$$
for all $m$, with no condition $2m<p$. This holds for both reduction types on the physical ratio and at inert primes on the $B$ ratio.
* There is a finite set $\mathcal P(L)$ of rational primes supporting **all** $J_m(L)$ simultaneously, at either ratio, and
$$
    \sum_{q\in\mathcal P(L)}\log q\ \ll\
                       \sum_{g\mid L}g\log(2g) .                       \tag{2}
$$
The right side has no dependence on $m$. A description by fixed positive Hermite values is given below. This concerns the numerators of the determinantal ideals; the rational Hankel entries can have denominators at other primes.
* Uniformly in $m,L$ (outside the same fixed normalization set),
$$
      \frac{\log\operatorname{Norm}J_m(L)}{[F:\mathbf Q]}
                        \ll Lm^3\log(2Lm).                            \tag{3}
$$
Thus defining the liminf of the left side divided by $m^2$ makes sense as an extended nonnegative real number, over one finite prime support for fixed $L$. Formula (1) gives a lower bound from each bad native place on that scale. Formula (3) does not assert a finite upper bound for that liminf after the division.

## The integer Vandermonde factors and the ordinary inner ball

At a native infinite-primary place set $\tau=1+v_pL$ and $a=\tau-1/(p-1)$. For $f_L(s)=R_{Ls}/s^2$ the analytic part has a series $\sum_j c_j s^j$ with
$$
               v_p c_j\ge (j+2)\tau-v_p((j+2)!)
                         \ge a(j+2).
$$
This follows for the inert graph in its true ratio coordinate, and for the ordinary physical pair after restricting the two actual integral measures to the units. On the ordinary side the discarded entry has valuation at least $Ls-2v_p(s)$, by (5) of the linked proof with its rank-zero unit denominator. The split native order of the analytic part before dividing by $s^2$ comes from the original two Euler factors and the mixed-height comparison. At an inert prime there is no discarded entry.

For an $h$-row minor of the analytic part, expand its matrix on the two monomial bases in $x$ and $y$. Its coefficient at $x^u y^v$ has valuation at least $a(u+v+2)$. By Cauchy–Binet the surviving monomial determinants have distinct exponents on each side, so their coefficient determinant has valuation at least $a h(h+1)$. In addition
$$
 \det(x_i^{u_j})\ \text{is divisible by}\
       \prod_{i<j}(x_j-x_i),\qquad
 \prod_{i<j}(x_j-x_i)\ \text{is divisible by}\ \prod_{j=0}^{h-1}j! .
$$
The first assertion is division of an alternating polynomial by the integral Vandermonde. For the second, the determinant on the binomial-polynomial basis of degrees $0,\ldots,h-1$ is integral at all the chosen integer arguments and equals the Vandermonde divided by the stated factorials. The second monomial determinant gives the same factor using the $y$'s. Thus the analytic minor has valuation at least
$$
           a h(h+1)+2\sum_{j=0}^{h-1}v_p(j!)
               \ \ge\ \tau h^2-O_p(h\log(2h)).                       \tag{4}
$$
Indeed the digit sum of any $j\le h$ is at most $(p-1)(1+\log_p h)$, and hence the leading $h^2/(p-1)$ from the two Vandermondes pays the entire factorial slope in $a$. The argument applies first to polynomial truncations and then to their convergent determinants. Use value one for an empty minor.

In the ordinary case, $s\ge2m$ gives
$$
          Ls-2v_p s\ \ge\ (L-2/p)s\ \ge\ 2m\tau .
$$
Here $v_p(s)\le s/p$ for all positive integers and $L\ge(p-1)p^{v_pL}$. On expanding the actual determinant, a term using $j$ ordinary errors contains an analytic minor of size $m-j$. By (4) its valuation is at least $\tau(2mj+(m-j)^2)-O_p(m\log(2m))$. This proves (1). In the finite-primary case the native ratio divided by $s^2$ has a nonzero simple-pole term as $s$ tends $p$-adically to zero. Taking the middle anti-diagonal sum to be a sufficiently large $p$ power leaves all other offsets bounded and the middle uniquely dominant, also when some offsets are divisible by $p$. The size restriction $s\ge2m$ is satisfied. This proves the finite-primary assertion in every size. These arguments concern the whole usual primary group in the equivalences of the linked proof.

## One nonzero angular value excludes a prime in every size

Let $c_0=90\cdot89^{t_0}$ be the fixed integer of the [sparse-window comparison, (3)–(5)](../notes/2026-12-10-a-growing-rank-for-the-actual-theta-ratios-on-short-windows-of-any-six-divisible-stride.md). The nonzero linear coefficient of both original ratios at $89$ guarantees, after fixing $t_0$ once, that for every divisor $g$ of $L$ the three numbers
$$
                    h_{c_0g}(U),\quad h_{c_0g}(V),\quad h_{c_0g}(B)
                                                                        \tag{5}
$$
are nonzero algebraic integers outside the fixed set. Their heights are $O(g\log(2g))$. For a good prime $q$ take $r=q-\chi_K(q)$ and $g=\gcd(L,r)$. In its group include in $\mathcal P(L)$ the primes $q\le 2c_0g+20$ and all $q$ for which at least one value in (5) vanishes at some place over $q$. By $q\equiv\pm1\bmod g$ the first list in this group has bounded cardinality and log weight $O(\log(2g))$; the true heights bound the weight of the second by $O(g\log(2g))$. Fixed normalization primes can be included. This proves (2) for this finite set.

For every other $q$ the low angle $i=c_0g$ is smaller than $r$ and has nonzero numerator and denominators modulo $q$. The original ordinary positive moment congruence and the inert corrected exponential congruence show that $R_n$ is a local **unit** for every $n\equiv i\bmod r$, $n>0$. These are (4)–(5) of [the full degree-ninety pencil](../notes/2026-12-10-the-invariant-factors-of-a-window-of-elliptic-theta-derivatives-in-the-original-degree-ninety-line.md). At an inert prime the common factor is $b!c^{-b}/n!$ for $n=rb+i$, with $v_qc=-1$; the error bound $j-\lfloor(jr+i)/(5(q-1))\rfloor\ge1$ allows every $b$. Thus this statement uses the actual ratios even when the individual raw derivatives are both divisible by $q$.

Use the **same level for every matrix size** and set its row and column step to $e=r/g$, which is prime to $q$. Choose the central sum $h_0$ with
$$
         L h_0\equiv i\bmod r,\qquad q^b\mid h_0,\qquad
         h_0>(m-1)e+2m
$$
by the Chinese remainder theorem. The first congruence is solvable modulo $e$. Every sum $h_0+(i'+j'-m+1)e$ now lies in the same angular class after multiplication by $L$. All numerator ratios are consequently units. The valuations of the off-diagonal denominators are bounded in terms of $m,q$ as $b$ tends to infinity: their valuations are eventually $2v_q(i'+j'-m+1)$ because $e$ is a unit. The middle entries have valuations at most $-2b$, in disjoint rows and columns. The anti-diagonal is the unique term of least valuation for sufficiently large $b$. A negative determinant valuation excludes $q$ from the entire numerator ideal in that size. This works for every $m$, including $m\gg q$. It justifies the simultaneous support in (2) using one seed per divisor, instead of multiplying local choices for distinct primes.

## Global cost of a common finite rectangle

To see (3) choose the $89$-adic root $89^\ell$ larger than $3m$ and large enough for the known nonzero simple coefficient to dominate its bounded analytic tail. Use the fixed common multiplier $c_0$ on the integer row and column lists if necessary. The minimal such power is $O(m)$ with an absolute constant for the two fixed original references. The resulting anti-diagonal determinant has sums at least $2m$, all in a fixed interval of length $O(m)$, and weights at most $O(Lm)$. It is nonzero at $89$. The archimedean determinant bound uses $m!$ products of at most $m$ entries. For a common global denominator one may use the product, over the $2m-1$ different sums $t$, of $(t^2 h_{Lt}(W))^m$, with $t$ including its fixed common multiplier. The field-normalized heights of each denominator and numerator derivative are $O(Lm\log(2Lm))$. Clearing this one common product produces a numerator of height $O(Lm^3\log(2Lm))$, including the finitely many fixed denominator places and the factor $m!$. Since $J_m(L)$ divides the numerator ideal of this particular determinant, every finite place is included in (3).

The lower bound from a fixed bad native prime in (1) has order $m^2\log p$. The global witness here has height of order at most $Lm^3\log(2Lm)$. A global estimate on the same true ideals at the quadratic scale, sufficiently precise to distinguish the native places, would give further information. The slope in (1) by itself provides no such upper bound.


## 补证：A quadratic upper bound from an actual cyclotomic pole of the native measure

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-quadratic-upper-bound-for-the-actual-hankel-numerator-ideals-from-a-cyclotomic-pole-of-the-native-measure.md)。以下保留全部证明正文。

# A quadratic upper bound for the actual Hankel numerator ideals from a cyclotomic pole of the native measure

Let $J_m(L)$ be the [tail numerator ideal of the original Hankel minors](../notes/2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md) for the physical ratio of $E_{225}$ to $E_{5625}$. Its entries before taking a minor are $R_{L(x+y)}/(x+y)^2$, with $90\mid L$ and $x_i+y_j\ge2m$. Use the same field $F$ and fixed set $S$. Then for every such fixed $L$,
$$
             \log\operatorname{Norm}J_m(L)=O_{F,L}(m^2).              \tag{1}
$$
The proof estimates the valuations of the actual integral determinantal ideal on integer grids. A single true finite-character value supplies the upper bound at each of its finitely many supporting places. This removes the factor $m\log(2Lm)$ in the previous fixed-stride upper bound. We give the constants' dependence on the first available cyclotomic pole; a bound uniform of size $O(\log L)$ for the quadratic coefficient in (1) remains open.

Here is a more precise local statement. At each sufficiently large good prime $p\notin S$ write $r=p-\chi_K(p)$, and at the chosen coefficient place take the native measure ratio $\mathcal F_p$ described below. If the usual primary group is finite then $v_{\mathfrak p}J_m(L)=0$ for every $m$, whether or not $r\mid L$. If the primary group is infinite, choose any $p$-power root of unity $\zeta\ne1$ of order $p^k$ where $\mathcal F_p(\zeta-1)\ne0$. Put $a=\zeta-1$ and $\tau=1+v_pL$. There is a positive integer $D_p\le2p^k$ depending only on this local choice and the fixed physical data such that
$$
        \limsup_{m\longrightarrow\infty}\frac{v_{\mathfrak p}J_m(L)}{m^2}
         \ \le\ D_p^2\left(\tau-v_p(a)+\frac{1}{p-1}\right).          \tag{2}
$$
The dependence on the prime-to-$p$ part of $L$ has disappeared in (2). As in the earlier proofs, the $B=(x\sigma^2)^{45}$ ratio admits the same local conclusion at the inert study primes. Formula (1) uses the physical reference at both reduction types.

## The actual analytic rows available to the ideal

Let $b=r/\gcd(L,r)$, a $p$-unit. Replacing every row and column argument by $b$ times itself changes the stride to $L'=Lb$ and the Hankel entries by the common unit $b^{-2}$. Thus the original ideal can be tested from above on a native subgrid at any specified prime.

For inert $p$ the integral ratio of the true signed graph coordinates, with unit reference constant and numerator corresponding to $U$, gives a bounded series $\mathcal F_p(T)$, nonzero on the open unit disk. The exact physical ratio at weights $L's$ is $\mathcal F_p(\exp(\lambda s)-1)$, where $\lambda$ is the weight scale $L'\log g_p$ in the marked principal generator and $v_p\lambda=\tau$. A convention using weight divided by $r$ only changes this scale by a unit. Both the target and reference include their actual finite projectors and common even dilation.

For split $p$ use the two integral ordinary measures in the Néron height-one coordinate for $U,V$. For each unit $x$ put $d(x)=\log\langle x\rangle/\log(1+p)\in\mathbf Z_p$. Form the quotient of the two bounded Amice transforms $\int_{\mathbf Z_p^\times}(1+T)^{d(x)}d\mu_W(x)$. The physical rank-zero reference with its two primitive ordinary Euler factors gives a unit constant, so this quotient $\mathcal F_p(T)$ is bounded. In that coordinate put $\lambda=L'\log(1+p)$. The exact positive-weight ratio at $L's$ is
$$
            R_{L's}=\mathcal F_p(\exp(\lambda s)-1)+O(p^{L's})
                      \qquad(s\ \text{a positive integer}).          \tag{3}
$$
The ratio is nonzero as an analytic series. Its order at zero is precisely half that of the primitive ordinary Katz series at the target, by evaluation along $(p-1)p^t$ and the Néron moment formula. The unit-reference, order, and error statements are proved in [the two-reduction Hankel comparison, (3)–(6)](../notes/2026-12-10-the-integer-numerator-ideal-of-the-original-hankel-minors-at-all-primes-and-both-native-reductions.md). At either type the order of $\mathcal F_p$ is one for finite whole usual primary group and at least two otherwise.

In the finite case the pole in $s$ in the analytic entry $\mathcal F_p(\exp(\lambda s)-1)/s^2$ gives a unit numerator of a true minor on the native subgrid by the anti-diagonal argument. The split error is handled by (3). We henceforth assume the infinite case. The analytic kernel
$$
           f(s)=\mathcal F_p(\exp(\lambda s)-1)/s^2
$$
then extends integrally over $\mathbf Z_p$. Indeed bounded coefficients and the double zero give an analytic multiple of $(\exp(\lambda s)-1)^2/s^2$. Every order-$m$ minor of $f(x_i+y_j)$ for integer $x_i,y_j\ge0$ has valuation at least $e_m=v_{\mathfrak p}J_m(L)$ **when $e_m>0$**. To see this even when a sum is zero or below $2m$, add a positive integer multiple of $p^t$ tending to infinity in the ordinary integers to both lists before the multiplication by $b$. All arguments then lie in the prescribed tail. The analytic entries converge to the desired ones; (3) after division by the squared argument has error tending to zero, since $v_p(s)\le s/p$. Inert evaluation is exact. Nonzero limiting minors are attained in valuation eventually, and a zero limit satisfies the inequality. Integrality of $f$ and Laplace expansion give the same lower bound $e_m$ on **every** such minor of size at least $m$. The case $e_m=0$ already satisfies the desired upper bound.

## A single pole produces a Cauchy kernel

Work over the complete coefficient discrete valuation field, allowing the completed unramified field of the Igusa coordinate and a finite cyclotomic extension. The bounded nonzero series $\mathcal F_p(T)$ has only finitely many zeros in the open disk. Indeed divide by its minimal coefficient valuation and apply Weierstrass preparation at the first unit coefficient. Since there are infinitely many nontrivial $p$-power roots, the specified choice of $\zeta$ exists. Define
$$
                 \Psi(T)=\mathcal F_p(T)/\log(1+T)^2 .
$$
At zero it is regular. At $a=\zeta-1$ it has a double pole. On the closed disk of radius $|a|$ all possible other poles occur at $p$-power roots of unity minus one, of order dividing $p^k$. This uses the kernel of the $p$-adic logarithm on principal units; each of its zeros is simple. Choose a polynomial $P(T)$ which kills every other pole on this disk and leaves a simple pole at $a$. For example take the product of $(T-(\xi-1))^2$ for $1\ne\xi\ne\zeta$ with $\xi^{p^k}=1$, and one factor $T-a$. Let $D_p=\deg P+1\le2p^k$.

In the coordinate $W=T/a$, the function $P(aW)\Psi(aW)$ has a unique pole on $|W|\le1$, simple at $W=1$. It is meromorphic on a slightly larger disk with the same property, by discreteness of the next cyclotomic radius and bounded analyticity of the numerator. Subtract its principal part $c/(1-W)$ with $c\ne0$. The remainder extends analytically to the larger disk, so its coefficients in $W$ tend to zero. With $\varpi$ a uniformizer, truncate this remainder after dividing by $c$ to a fixed polynomial $H(W)$, sufficiently far that
$$
       c^{-1}P(aW)\Psi(aW)-H(W)
                  =\frac1{1-W}+\varpi B(W),\qquad B\in\mathcal O\langle W\rangle .
                                                                        \tag{4}
$$
The degrees, coefficients and ramified scale in this operation are allowed to depend on $p$ and the physical ratio. They are independent of $L'$ and $m$.

For nonnegative integers $x,y$ set $X=(\exp(\lambda x)-1)/a$ and $Y=(\exp(\lambda y)-1)/a$. They lie in the maximal ideal because $\tau>v_p(a)$. At $s=x+y$ the variable $W$ in (4) is exactly $X+Y+aXY$. Write $U'=X/(1-X)$, $V'=Y/(1-Y)$. Multiply the left and right sides of (4) by the units $(1-X)(1-Y)$. The resulting bivariate kernel $K(U',V')$ has integral power series and satisfies
$$
           K(U',V')=\frac1{1-(1+a)U'V'}+
                            \varpi B_1(U',V'),\qquad
                            B_1\in\mathcal O[[U',V']] .               \tag{5}
$$
Indeed $1-X-Y-aXY=(1-X)(1-Y)-(1+a)XY$. The substitution uses only rational formal power series with integral coefficients and unit denominators in this neighborhood.

Take $n$ consecutive integer nodes on each side, for example $x=0,\ldots,n-1$ and $y=1,\ldots,n$. The determinant of (5) is its two Vandermondes times a unit. To verify the unit, expand by Cauchy–Binet in both monomial bases after dividing by the two Vandermondes. The quotient of each alternating monomial determinant by its Vandermonde is an integral homogeneous symmetric polynomial. Noninitial exponent sets have positive excess degree and their quotients reduce to zero at these nodes in the maximal ideal. The remaining coefficient determinant from exponents $0,\ldots,n-1$ on both sides reduces by (5) to $\prod_{j=0}^{n-1}(1+a)^j$, a unit. Taking polynomial truncations gives the same identity in the limit; the excess degrees tend to infinity. Finally
$$
 v_p(U'(x)-U'(x'))=\tau-v_p(a)+v_p(x-x')
$$
by the ordinary exponential isometry, with the same identity for $V'$. Row and column multiplication by $(1-X),(1-Y)$ preserves the determinant valuation. The exact valuation for the matrix on the left of (4) at these $n$-node sums is therefore
$$
                 (\tau-v_p(a))n(n-1)+2\sum_{j=0}^{n-1}v_p(j!).       \tag{6}
$$

## Bounding the original minors by the transformed one

In (4), at $W=(\exp(\lambda(x+y))-1)/a$, one has $\Psi(aW)=f(x+y)/\lambda^2$. The polynomial $P(\exp(\lambda(x+y))-1)$ is a sum of at most $D_p$ monomials in $\exp(\lambda(x+y))$. Each acts on the original matrix $(f(x+y))$ by multiplication by $\exp(h\lambda x)$ on rows and $\exp(h\lambda y)$ on columns, both units. The polynomial $H(W)$ separately gives a matrix of rank at most $b_p=\deg H+1$, taking zero if $H=0$. Its entries have uniformly bounded denominators at all the selected $x,y$. The constant scalar $c^{-1}\lambda^{-2}$ in the first term and the polynomial coefficients cost at most $C_p+2\tau$ in negative valuation per selected entry after increasing a fixed $C_p$. Thus the left matrix in (4) is a sum of at most $D_p$ diagonally scaled copies of the true analytic matrix and a fixed-rank matrix. This step retains the actual original ratio; (4) alone would only evaluate a different kernel.

Take $n=D_p(m-1)+b_p+1$. Expand the determinant of the sum by column multilinearity and then by row subsets. A term has zero determinant if it uses more than $b_p$ columns from the polynomial matrix in its corresponding minor. In every other nonzero term at least one of the $D_p$ remaining minors has size at least $m$. Its valuation before the fixed scalar per column is at least $e_m$ by the true native-subgrid comparison. Every smaller minor of an unscaled analytic matrix is integral; all scalars and the polynomial matrix lose at most $n(C_p+2\tau)$ in total. Consequently (6) bounds
$$
          e_m\ \le\ (\tau-v_p(a))n(n-1)
                    +2\sum_{j=0}^{n-1}v_p(j!)
                    +n(C_p+2\tau).
$$
Division by $m^2$ gives (2).

For fixed $L$, the [one-angle support proof](../notes/2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md) leaves only the single finite set $\mathcal P(L)$ from its actual Hermite seeds, independent of $m$. Apply the local upper bound just proved at each of these primes and coefficient places, including any $p\mid L$ that remains outside $S$. Summing with residue degrees proves (1). More explicitly the limsup of the field-normalized quadratic coefficient is at most the sum, over those places, of (2) times $\log p$ and the normalized residue degree, with zero contribution whenever the whole usual primary group is finite. This derives the quadratic estimate from a genuine full minor on each supporting local grid. The finite support without that construction provides no bound on the multiplicities.

There is presently no uniform estimate sufficient to bound this sum by $O(\log L)$, or to show that its value conflicts with the lower contributions of the native primes as $L$ varies. In particular a nonzero finite-character theta value, which enters here through the pole of a logarithmic quotient, has not been identified with the first derivative at the trivial character.
