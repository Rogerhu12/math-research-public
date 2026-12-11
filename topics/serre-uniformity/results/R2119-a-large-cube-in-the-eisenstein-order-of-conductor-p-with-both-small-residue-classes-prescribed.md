# A large cube in the Eisenstein order of conductor p with both small residue classes prescribed

Use the hypotheses of [the forced ternary orientation](R2119-the-forced-ternary-orientation-on-the-odd-pure-cubic-unit-line.md), including an integral actual B2 point with $p$ sufficiently large, $3\parallel p+1$, $c$ odd,
$$
 D=1-c^3,\quad Y=2c^3-1,\quad J=6912c^3D,\quad H=\log|J|,\qquad
           M=\mathbf Q(\omega),\quad \mathcal O=\mathbf Z[\omega].
$$
Write $m=\pm1$ for $(p+1)/3\bmod3$, $L$ for the opposite product there, and $\varphi$ for the **unchanged** rational cubic character of
$$
                  \gamma=\frac{c-\omega}{1-\omega c}
$$
in [the two nonresidue tests, §1](R2119-two-prescribed-cubic-nonresidues-on-the-direct-part-of-the-odd-unit-line.md). Thus on $G_M$ the value of $\varphi$ is the Kummer exponent with respect to $\omega$, using arithmetic Frobenius. In particular no component at three is removed here.

**Theorem.** There are $\eta,\xi\in\mathcal O$ with coprime positive norms such that
$$
 \begin{gathered}
      c-\omega=\eta\xi^3,\qquad \xi\in\mathbf Z+p\mathcal O,\qquad
      \log N\eta\ll H/p,\qquad \log N\xi=H/9+O(H/p).              \tag{1}
 \end{gathered}
$$
For every rational $q\mid N\xi$ one has $q\equiv1\bmod3$, $q\nmid6pL$ and
$$
        L,\quad D p^m/2\ \in\mathbf Q_q^{\times3}.                  \tag{2}
$$
Also $q$ splits completely in the projective $p$-division field of the original curve.

More precisely let $\mathfrak q$ be the prime over $q$ with $\omega\equiv c\bmod\mathfrak q$, and write $\ell_{\mathfrak q}$ for the cubic residue exponent at that prime. One can take
$$
             \xi=\prod_{q\mid N\xi}\pi_{\mathfrak q}^{\,v_q(N\xi)}
$$
with $(\pi_{\mathfrak q})=\mathfrak q$ and each factor satisfying
$$
 \boxed{\quad
 \pi_{\mathfrak q}\in\mathbf Z+p\mathcal O,\qquad
 \pi_{\mathfrak q}\equiv\omega^{\varphi(\operatorname{Frob}_q)}\bmod 2\mathcal O,
 \qquad
 \pi_{\mathfrak q}\equiv\pm\omega^{-m\ell_{\mathfrak q}(p)}\bmod3\mathcal O .
 \quad}                                                            \tag{3}
$$
Thus the product of the last two prescriptions also holds for $\xi$, with the exponents summed with the multiplicities $v_q(N\xi)$. For each $q$ put
$$
  b_q=2^{\mathbf1_{\varphi(\operatorname{Frob}_q)=0}}
              3^{\mathbf1_{p\in\mathbf Q_q^{\times3}}}.
$$
The factor $\pi_{\mathfrak q}$ then belongs to $\mathbf Z+b_q p\mathcal O$. In particular
$$
       4q=x^2+3 b_q^2 p^2 y^2\qquad
                 (x,y\in\mathbf Z,\ xy\ne0).                       \tag{4}
$$
This concerns primes of **triple** valuation in $c^2+c+1$. Their combined logarithmic mass, including multiplicity, is $H/3+O(H/p)$ even though [the genuine split contacts](R2119-a-quadratic-lower-bound-up-to-logarithms-on-the-split-part-of-the-odd-cubic-unit-line.md) outside this factor are also compulsory.

## 1. Paying for every nonscalar action

Use the source and the actual comparison from the forced orientation,
$$
    B:y^2=x^3+3cD x-DY,\qquad A_C:y^2=x^3+C,\quad C=-D/L^2,
                              \qquad B[p]\simeq A_C[p].
$$
Let $q\ne3$ divide $c^2+c+1$. Then $q\ge7$, $q=1\bmod3$, and $h=v_qD=v_q(c^2+c+1)>0$ since $c$ has order three modulo $q$. In particular $q\ne p$, and $q$ splits in the actual rotation field $M$. Write $D_0=D/q^h$.

Scale the abscissa and ordinate on $B$ by dividing by the square and cube of $q^{h/6}$. The resulting good model has linear coefficient of valuation $h/3$ and constant coefficient $-D_0Y$ reducing to $-D_0$. On the reduction let $[\omega]$ multiply the abscissa by the chosen residue $c$ of $\omega$. It acts to depth $h/3$ on the thickening, since the linear term vanishes there.

Call $q$ exceptional in this proof if its decomposition group does not act entirely by scalars on $B[p]$. All $q$ with $3\nmid h$ are exceptional. Indeed the tame scaling gives an inertia action of order divisible by three in that case, with nontrivial projective image. If $3\mid h$, the inertia action is at most a central sign.

The action of the entire decomposition group commutes with the specialization of $[\omega]$. In the good chart inertia acts by sixth-root automorphisms, and a Frobenius lift fixing $q^{1/6}$ acts by the usual $q$-power Frobenius, which commutes with this automorphism since its residue multiplier belongs to $\mathbf F_q$. This lift exists because the radical extension is totally ramified. On $B[p]$ the image of this decomposition group belongs to the actual nonsplit Cartan by splitting in $M$. At an exceptional prime a nonscalar element therefore forces the specialized $[\omega]$ into the actual Cartan algebra by its centralizer.

Thus $1+2[\omega]$ on the thickening is a degree-three endomorphism of square $-3$ matching one of the two trace-zero roots in the actual Cartan algebra on $B[p]$. Here the identities hold on the equianharmonic equation, and identification of the marked action from the reduction uses prime-to-$q$ étaleness. The two roots are opposite, and the global Galois orbit preserves this pair. One may negate the local endomorphism to use the same one at all these places. Consequently [the rectangular torsion determinant, (1)](R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction.md) with degree three gives
$$
                      \sum_{q\ {\rm exceptional}} h\log q
                                  \ll (H+\log p)/p .               \tag{5}
$$
The period lower bound at fixed $M$ in [R2065, (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) gives $H\gg p^2$.

## 2. Equality of two oriented Frobenius generators

Take any remaining $q\ne3$ in this factor. We have $3\mid h$ and hence $q\nmid L$. In the same chart on both models the special equations are
$$
                 y^2=x^3-D_0,\qquad y^2=x^3-D_0/L^2 .
$$
The same Frobenius lift acts by scalar matrices on both $p$-torsion modules, with **equal** scalars by the actual comparison. Each special equation has the full geometric endomorphism ring $\mathcal O$: the split prime gives ordinary reduction, and the order-three automorphism already gives the maximal order. Identify $\omega$ with abscissa multiplication by $c\bmod q$ on each equation.

For either equation the $q$-power Frobenius is an element of $\mathcal O$ of norm $q$. It belongs to $\mathfrak q$, since its differential is zero and the differential of $[\omega]$ is $c\bmod q$. Thus the two elements generate the same prime ideal. They agree modulo $p\mathcal O$, since the action of $\mathcal O/p\mathcal O$ on the geometric $p$-torsion is faithful and they act as the same rational scalar. Their ratio is a unit of $\mathcal O$ congruent to one modulo $p$, hence one. Denote their common value by $\pi_{\mathfrak q}$. Its scalar action proves the first part of (3).

On two-torsion the first equation has abscissas the cube roots of $D_0$, the second those of $D_0/L^2$. The identity of the two Frobenius elements gives equality of their cubic residue exponents, since the powers of $[\omega]$ are distinct on the three points. Therefore $L$ is a cube at $q$. The first equation also gives
$$
                  \pi_{\mathfrak q}\equiv
                       \omega^{\ell_{\mathfrak q}(D_0)}\bmod2\mathcal O .
$$
Here the action of the endomorphism ring modulo two is faithful, as follows also by factoring through multiplication by two. Since $c=\omega\bmod\mathfrak q$, the identity
$$
                 \gamma/D=\omega^2/((c-1)(c-\omega^2)^2)
$$
reduces to $(\omega-1)^{-3}$. This is the local calculation of §4 of the forced orientation. As $3\mid h$, the source character is unramified at $q$ and its Frobenius exponent is precisely $\ell_{\mathfrak q}(D_0)$. This proves the prescription at two.

The projective representation is trivial on the entire decomposition group. In particular its cubic quotient has trivial local character. By (4) of the forced orientation this quotient has Kummer class
$$
                     -[p]-m([D]+[L]-[2])
$$
over $M$. Since $L$ is locally cubic and $q$ is split, this proves the remaining assertion of (2).

For the prescription at three, the three-torsion abscissas of the first equation are zero and the three cube roots of $4D_0$, by the three-division polynomial. The action of $\mathcal O/3\mathcal O$ is faithful by the same factorization through multiplication. Its unit group consists of $\pm\omega^i$ for $i=0,1,2$, with the sign having no effect on the abscissas. Therefore
$$
       \pi_{\mathfrak q}\equiv\pm\omega^{\ell_{\mathfrak q}(4D_0)}
             =\pm\omega^{-m\ell_{\mathfrak q}(p)}\bmod3\mathcal O ,
$$
using (2). This proves (3).

## 3. The product

Take all the nonexceptional $q\ne3$ above and use $\pi_{\mathfrak q}$ with exponent $h/3$. The product $\xi$ has cube dividing $c-\omega$ in $\mathcal O$, since $q$ splits and $c-\omega$ and its conjugate have no common prime outside three. Its quotient $\eta$ as in (1) retains all exceptional prime powers and only the possible additional factor over three, where $v_3(c^2+c+1)\le1$. Thus the norms are coprime and (5) proves the estimate for $\eta$. Since $\log(c^2+c+1)=H/3+O(1)$, the norm estimate for $\xi$ and the mass assertion follow. Finally the Chinese remainder theorem applied to (3) gives the stated order of conductor $b_qp$ and the norm formula (4). Both coordinates there are nonzero since $q$ is prime to $3p$ and is not a square.

## 4. A ninth-power test when the opposite product has one prime

Let
$$
           \gamma_\eta=-\omega^2\eta/\bar\eta .
$$
The oriented factorization (1) gives
$$
            \gamma/\gamma_\eta=(\xi/\bar\xi)^3,\qquad
                           \gamma_\eta\equiv\gamma\bmod p\mathcal O
$$
with the last congruence interpreted on local units. Indeed $p$ is inert, so $c-\omega$ is a unit there, and $\xi\bmod p$ is rational. Thus if $\eta=a+b\omega$ in the chosen factorization, then $p\nmid b$ and $c\equiv-a/b\bmod p$ by (1).

For any $L$, choose one prime $\mathfrak r_q$ of $M$ over each $q\mid L$, let $e_q$ be the number of primes over $q$ in $M$, and write $(\cdot/\mathfrak r_q)_3$ for the cubic power residue symbol. Then
$$
       \prod_{q\mid L}
       \left(\frac{\xi/\bar\xi}{\mathfrak r_q}\right)_3^{e_q v_qL}=1 .       \tag{6}
$$
Indeed $\xi/\bar\xi$ is a local unit at all these primes by (1) and the definition of $L$. Apply cubic Hilbert reciprocity in $M$ to $\xi/\bar\xi,L$. The second entry is locally cubic at three by the forced orientation, and also at every prime of the first entry's divisor by (2). All other places outside $L$ contribute trivially by the tame unit formula. The symbols above a split $q\mid L$ agree since conjugation inverts both $\xi/\bar\xi$ and $\omega$. The tame formula at $L$ therefore gives (6), independently of the convention for the common sign of the exponents.

Suppose $L$ has just one prime divisor $q$. Then $3\nmid e_q v_qL$, so (6) implies that $\xi/\bar\xi$ is a local cube at every place of $M$ above $q$. Consequently
$$
                   \gamma/\gamma_\eta\in M_{\mathfrak r_q}^{\times9}.
$$
If $q\mid c-1$, then $\gamma\equiv1\bmod\mathfrak r_q$ and hence **$\gamma_\eta$ itself must be a ninth power there**. This is a residue condition on the short factor $\eta$ at a prime absent from $c^2+c+1$. Indeed $q=1$ or $-1\bmod9$ in this singleton case, since $L$ is a rational three-adic cube and $3\nmid v_qL$. Thus the residue field contains the ninth roots of unity.
