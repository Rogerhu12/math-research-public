# Local restrictions on a torsion ternary block in the second aligned family

**Proved.** Keep the actual second aligned family B2 and the actual points and blocks of
[the ternary Hecke-block construction](R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family.md).
Write
$$
 \begin{gathered}
 J=1728-3u^2,\qquad Y=u/24,\qquad d=J/1728=1-Y^2,\\
 M=\mathbf Q(\sqrt{-3}),\qquad
 p+1=3^e m,\quad 3\nmid m,\qquad
 \kappa=[(Y-1)/(Y+1)].
 \end{gathered}
$$
Suppose $v_3(u)=0$. There is an absolute effective $P_0$ such that, for $p>P_0$, a torsion block $S_j$ is possible only if all of the following hold.
$$
 \begin{gathered}
 J\in\mathbf Z,\qquad e=1,\qquad
 n=v_p(J)>0,\qquad n\equiv(p+1)/3\pmod3,\\
                          u/8\equiv5\text{ or }7\pmod{12}.
                                                                  \tag{1}
 \end{gathered}
$$
In particular, every block has infinite order at every height if
$$
                       9\mid p+1\quad\text{or}\quad3\mid v_p(J).
                                                                  \tag{2}
$$
Nonintegral $J$ was already covered by the cited theorem. The assertions here concern the remaining integral case and hold for both B2 congruence classes of $p$ modulo twelve.

Let $\kappa_p\in\mathbf Q^\times/\mathbf Q^{\times3}$ be the rational cubic class of the unique cubic subextension of the actual projective $p$-field over $M$. In the exceptional torsion alternative of (1) one has
$$
                 \kappa=[2]^a\kappa_p^c,\qquad
                     a,c\in\{1,-1\}.                            \tag{3}
$$
The signs in this expression are genuine necessary conditions. The theorem leaves open the indicated integral subfamily, as well as the branch $v_3(u)=1$.

## 1. The exact torsion and its Kummer consequence

Let $L_p$ be the actual projective $p$-field and let $T=M(\sqrt[3]d)$. The previous construction gives
$$
 \operatorname{Gal}(L_p/M)=C_{p+1},\qquad T\cap L_p=M,
 \qquad \delta_{1-\omega}(S_j)=\kappa^{2m}
                         \quad\text{over }TL_p.                 \tag{4}
$$
It also proves that each block is nonzero, and that its only possible torsion values on $A_1\colon y^2=x^3+1$ are
$$
                              (0,1),\ (0,-1).                   \tag{5}
$$
Their extended cubic Kummer values are $[2]^{-1}$ and $[2]$, respectively. If a block is torsion, (4) therefore implies
$$
                         \kappa=[2]^a[d]^b\kappa_p^c
                         \quad\text{in }\mathbf Q^\times/
                                             \mathbf Q^{\times3},
 \qquad a\in\{1,-1\},\quad b,c\in\mathbf F_3.                     \tag{6}
$$
Indeed the kernel of restriction of cube classes from $M$ to $TL_p$ is the span of $[d]$ and $\kappa_p$, by the cyclic description and the disjointness in (4). The exponent $2m$ is invertible modulo three. Restriction of rational cube classes to $M$ is injective, because its composite with norm is multiplication by two.

A true pole of $J$ already makes every block infinite order. Hence we can assume $J$ is integral. If $u=A/B$ in lowest terms, the identity $3A^2=B^2(1728-J)$ implies $B^2\mid3$ and therefore $B=1$. Thus $u$ is an integer.

The previously established dyadic conditions are
$$
 v_2u=3,\qquad v_2J\ge15,\qquad3\mid v_2J .
                                                                  \tag{7}
$$
They follow from
[the simultaneous sextic descent](R2119-a-nontorsion-actual-sextic-trace-and-its-simultaneous-binary-and-ternary-covers.md).
In particular $u/8$ is an odd integer.

## 2. The local cubic class at three

Our assumption $v_3u=0$ gives
$$
                      v_3d=-2,\qquad v_3\kappa=0.
                                                                  \tag{8}
$$
Moreover
$$
 \frac{u-24}{u+24}
       \equiv1-\frac{48}{u}\pmod9
$$
is congruent to either four or seven. It is a noncube unit in $\mathbf Q_3$.

We record why rational cubic classes have no nonzero unramified restriction over $M_3=\mathbf Q_3(\sqrt{-3})$. If $z\in\mathbf Q_3^\times$ is a noncube, then $x^3-z$ is irreducible and its splitting field $M_3(\sqrt[3]z)$ has Galois group $S_3$ over $\mathbf Q_3$. If its cubic extension of $M_3$ were unramified, it would equal the compositum of $M_3$ with the unique unramified cubic extension of $\mathbf Q_3$. That compositum has abelian Galois group $C_6$, a contradiction. Also tame inertia in residue characteristic three has no quotient of order three.

For $e=1$, the cubic quotient of $C_{p+1}$ is injective on its subgroup of order three. The actual binary and projective $p$-representations have the same projective wild kernel in this situation, as proved in
[the dyadic and wild profile](R2119-dyadic-depth-and-an-explicit-wild-test-for-the-common-eisenstein-field.md).
Their two nonzero cubic characters on wild inertia therefore differ by a power $s\in\{1,-1\}$. The rational class $\kappa_p\kappa^{-s}$ is then unramified over $M_3$, and the preceding paragraph makes it trivial. Thus
$$
                 [\kappa_p]_3=[\kappa]_3^s,\qquad s\in\{1,-1\},
                 \qquad v_3\kappa_p\equiv0\pmod3.                \tag{9}
$$
Consequently (6) and (8) force $b=0$ when $e=1$.

## 3. Higher powers of three in p+1

Suppose $e\ge2$. We prove the precise global identity
$$
                               \kappa_p=[p].                    \tag{10}
$$
At a prime $q\ne p$ of potentially good reduction, the three-primary part of projective finite inertia has order at most three. This follows directly from the automorphism groups of geometric elliptic curves in the possible residue characteristics. In the actual cyclic Cartan group, the quotient onto $C_3$ kills every subgroup of order at most three when $9\mid p+1$. At potentially multiplicative primes, projective inertia is trivial in the normalizer, since its possible nontrivial unipotent part would have order $p$. Thus the cubic extension given by $\kappa_p$ is unramified outside the unique prime above $p$.

The field $M$ has class number one. A nontrivial cyclic cubic extension unramified away from this prime is therefore tamely ramified there with conductor exactly $(p)$. Its ray class character factors through
$$
                           (\mathcal O_M/p)^\times/\mu_6,
$$
which is cyclic. There is at most one cubic extension of this conductor.

Since $p\equiv-1\pmod9$, the rational number $p$ is a cube in $\mathbf Q_3$. The extension $M(\sqrt[3]p)/M$ is consequently unramified at three, is tamely ramified at $p$, and is unramified at all remaining primes. It is the cubic extension just identified. This proves (10).

Taking the valuation at three in (6) again gives $b=0$, so
$$
                              \kappa=[2]^a[p]^c.                 \tag{11}
$$
For each prime $q\nmid6p$, the integers $u-24$ and $u+24$ cannot both be divisible by $q$, since their difference is forty-eight. Formula (11) therefore forces
$$
                              3\mid v_qd .
$$
The pure cubic field $U=\mathbf Q(\sqrt[3]d)$ is thus unramified outside $2,3,p$. Its discriminant exponent at $p$ is at most two, and its exponents at two and three are absolutely bounded. Hence
$$
                                  |D_U|\ll p^2.                 \tag{12}
$$
The uniform four-cycle theorem for this same actual B2 field gives
$$
                 p^2\ll\sqrt{|D_U|}\log^7(2p|D_U|).
                                                                  \tag{13}
$$
Combining (12) and (13) would give $p\ll\log^7(2p)$, impossible for all sufficiently large $p$. This excludes a torsion block whenever $e\ge2$.

## 4. A divisible p-adic order also excludes torsion

Suppose $3\mid v_pJ$, allowing $v_pJ=0$. The relation
$$
                       J-1728=-3u^2
$$
gives an even valuation of $J-1728$. For $p\ge5$, the minimal discriminant valuation of a potentially good curve is congruent to $-v_pJ$ modulo three and to $-v_p(J-1728)$ modulo two. It is therefore a multiple of six. The usual integral short Weierstrass equation shows that a quadratic twist has good reduction.

This good reduction is supersingular. Good ordinary reduction would preserve a line in $E[p]$ under inertia. Inertia lies in the nonsplit Cartan because the actual quadratic field $M$ is unramified at $p$. Any nonscalar element of that Cartan preserves no $\mathbf F_p$-line, while a purely scalar inertia image is impossible because its determinants would be squares and the cyclotomic determinant on inertia is all of $\mathbf F_p^\times$.

For a supersingular good model over $\mathbf Q_p$ with this irreducible inertia, the argument of §5 with discriminant valuation zero gives the full projective inertia group $C_{p+1}$. Thus its cubic quotient ramifies at $p$, so
$$
                               v_p\kappa_p\not\equiv0\pmod3.
$$
On the other hand the valuations of both $\kappa$ and $d$ are zero modulo three. For $\kappa$, use again that at most one of $u-24,u+24$ is divisible by $p$. Equation (6) forces $c=0$. Then (8) forces $b=0$ and
$$
                                   \kappa=[2]^a.
$$
The same coprimality argument shows $|D_U|\ll1$. Equation (13) excludes this for sufficiently large $p$. This proves the second sufficient condition in (2).

## 5. The remaining p-adic inertia character

We give the local computation needed for the congruence in (1). Suppose $n=v_pJ>0$. Take an integral short Weierstrass equation with discriminant $\Delta$, put
$$
               N=p^2-1,\qquad a=v_p(\Delta)/12,
$$
and choose $w$ with $v_p(w)=a$ in a finite extension. The change
$$
                           x=w^2x',\qquad y=w^3y'
$$
gives a good model. Indeed $v_p(c_4)\ge v_p(\Delta)/3$ and $v_p(c_6)\ge v_p(\Delta)/2$ follow from integrality of $J$ and $J-1728$. Its special fibre has $j=0$, and is supersingular since $p\equiv2\pmod3$.

Let $T'=-x'/y'$ and $T=-x/y=w^{-1}T'$. Every nonzero geometric point of $E[p]$ specializes to the origin. Their positive numbers $v_p(T'(P))$ are all equal. Otherwise the points with valuation strictly greater than the minimum, together with the origin, form a proper nonzero $\mathbf F_p$-subspace by the integral formal group law. It is stable under $G_{\mathbf Q_p}$, since
$$
                 v_p(T'(\sigma P))=v_p(w)+v_p(\sigma T(P))
                                  =v_p(T'(P)).
$$
It would be an inertia-stable line, excluded by the nonsplit Cartan and determinant argument in §4.

The height-two formal group has, after dividing its multiplication-by-$p$ series by $T'$, a Weierstrass polynomial of degree $N$ with constant term of valuation one. All its roots have the same valuation, so this common valuation is $1/N$.

Choose $\varpi$ with $\varpi^N=p$, and set
$$
                         k=1-Nv_p(\Delta)/12\in\mathbf Z.
$$
The integer assertion holds because $24\mid N$. Define
$$
        \ell(P)=\overline{T(P)/\varpi^k}\quad(P\ne O),
                              \qquad \ell(O)=0.
$$
This is an injective $\mathbf F_p$-linear map $E[p]\to\overline{\mathbf F}_p$. To check linearity, write the quotient as $T'(P)/(w\varpi^k)$, where the denominator has valuation $1/N$. After dividing the formal group addition law by this denominator, every term of degree at least two has positive valuation and disappears on reduction. A nonzero point gives a nonzero residue.

For $\tau$ in inertia,
$$
                    \ell(\tau P)=\theta_2(\tau)^k\ell(P),
          \qquad \theta_2(\tau)=\overline{\tau(\varpi)/\varpi}.
$$
The tame character $\theta_2$ has full image of order $N$. Scalars on this residue model are exactly $\mathbf F_p^\times$. Hence the projective inertia order is
$$
                         \frac{p+1}{\gcd(k,p+1)}.                \tag{14}
$$

We have already excluded $e\ge2$ and $3\mid n$. For $e=1$, equation (9) removes $b$ from (6), so $\kappa=[2]^a\kappa_p^c$. Since
$$
                             v_p\kappa=\pm n\not\equiv0\pmod3,
$$
one has $c\ne0$ and the cubic quotient ramifies at $p$. Formula (14) then requires $3\nmid k$. Finally
$$
 v_p(\Delta)\equiv-n\pmod3,\qquad
             N/12\equiv(p+1)/3\pmod3.
$$
Therefore
$$
                       k\equiv1+\frac{p+1}{3}n\pmod3 .
$$
Both $n$ and $(p+1)/3$ are nonzero modulo three. The condition $k\ne0$ is exactly
$$
                                n\equiv(p+1)/3\pmod3,
$$
as asserted.

## 6. The remaining small-prime congruence

Let $w_0=u/8$, an odd integer prime to three. Write $s_2\in\{1,-1\}$ for the residue of $Y=w_0/3$ modulo four. One of $Y-1,Y+1$ has valuation one, and the other has valuation congruent to two modulo three, by (7). Thus
$$
                                v_2\kappa\equiv s_2\pmod3.
$$
The actual projective $p$-field is unramified at two, with projective Frobenius of order two outside the Cartan. Its extension over $M_2$ is therefore trivial. In particular $v_2\kappa_p\equiv0\pmod3$. Equation (3) forces $a=s_2$.

In $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$ write the nontrivial unit class of $\kappa$ as $[2]^\lambda$, where $\lambda\in\{1,-1\}$. The expansion in §2 gives
$$
                              \lambda\equiv u\equiv-w_0\pmod3.
$$
By (9), the local class of $\kappa_p$ is $[2]^{s\lambda}$ for some $s\in\{1,-1\}$. If $a=\lambda$, the local version of (3) would force $c=0$, already excluded in §5. Thus $a=-\lambda$. Since
$$
                              s_2\equiv-w_0\pmod4,
$$
enumerating the four odd nonzero residue classes modulo twelve gives exactly
$$
                              w_0\equiv5,\ 7\pmod{12}.
$$

The proof uses the actual projective field and the uniform discriminant estimate on its actual ternary resolvent. It yields the restrictions (1), without assuming a fixed discriminant or a height bound.

## Earlier results used

* [Genuine ternary Hecke blocks and rational Mordell points for the second aligned family](R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family.md), the actual block fields, cubic Kummer value, exact torsion alternatives and the nonintegral case.
* [Dyadic depth and an explicit wild test for the common Eisenstein field](R2119-dyadic-depth-and-an-explicit-wild-test-for-the-common-eisenstein-field.md), the actual small-prime inertia and disjointness.
* [A uniform four-cycle prime and discriminant bound for the second aligned family](R2119-a-uniform-four-cycle-prime-and-discriminant-bound-for-the-second-aligned-family.md), the absolute effective inequality (13).
