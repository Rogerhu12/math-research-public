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
