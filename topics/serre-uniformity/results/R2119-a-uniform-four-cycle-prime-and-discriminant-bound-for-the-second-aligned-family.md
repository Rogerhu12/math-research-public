# A uniform four-cycle prime and discriminant bound for the second aligned family

**Proved.** Consider an actual non-CM exceptional pair $(E,p)$ in the second aligned family, denoted B2 in the handoff. Write
$$
 M=\mathbf Q(\sqrt{-3}),\qquad
 J=j(E)=1728-3u^2,\qquad Y=u/24,\qquad
 r^3=J/1728=1-Y^2,
$$
and put
$$
                         U=\mathbf Q(r),\qquad d=|D_U|.
$$
Here the actual normalizer quadratic character is that of $M$, $J$ is not a cube in $\mathbf Q_3$, and $p>67$. The already proved local conditions give
$$
 v_3(u)\in\{0,1\},\qquad
 v_2(J)\ge15,\qquad 3\mid v_2(J).
                                                                  \tag{1}
$$
These follow from [the dyadic and wild profile](R2119-dyadic-depth-and-an-explicit-wild-test-for-the-common-eisenstein-field.md) and
[the actual sextic trace](R2119-a-nontorsion-actual-sextic-trace-and-its-simultaneous-binary-and-ternary-covers.md).

Then the quadratic extension
$$
                              H=U(\sqrt{1-r})                     \tag{2}
$$
is nontrivial, unramified at every finite place, and split at the real place and every place over $2$ and $3$. In particular
$$
                2\mid h_U,\qquad
                2\mid\#\operatorname{Cl}(\mathcal O_U[1/6]).
                                                                  \tag{3}
$$
There is an absolute effective constant $C$ and a prime $q\ne3,p$ whose Frobenius on the four actual three-isogeny lines is a $4$-cycle, with
$$
                    q\le C\sqrt d\,\log^7(2pd).
                                                                  \tag{4}
$$
The actual mod-$p$ marking forces $q\ge p^2/4$. Consequently
$$
                    \boxed{\displaystyle
                       p^2\ll\sqrt d\,\log^7(2pd).}                \tag{5}
$$
All constants are independent of $E$, $u$, $U$ and $p$.

If $J$ is integral, this implies the more specific defect lower bound
$$
 \sum_{\substack{q\nmid6p\\3\nmid v_q(J)}}\log q
 \ \ge\
 \bigl(2-\mathbf1_{\,3\nmid v_p(J)}\bigr)\log p
                                  -O(\log\log p).                 \tag{6}
$$
The term at $p$ in this formula is necessary.

## 1. The actual S₄ extension and its quadratic subextensions

Let $P_3$ be the field of the four projective three-isogeny lines of the original $E$. The usual cubic resolvent gives
$$
                         T=M(r)\subset P_3.
$$
Since $J$ is not a cube in $\mathbf Q_3$, the necklace action on the three partitions into two pairs is $S_3$. A proper subgroup of $S_4$ mapping onto that $S_3$ would be a point stabilizer and would fix a three-isogeny line. The resulting rational three-isogeny is excluded for a sufficiently large exceptional $p$ by the rational-isogeny theorem used in the earlier reductions. Thus
$$
 \operatorname{Gal}(P_3/\mathbf Q)=S_4,\qquad
                    \operatorname{Gal}(P_3/T)=V_4.                \tag{7}
$$

The Hesse formulas for the same original three-isogeny lines identify the three nonzero quadratic classes over $T$ with
$$
                         [1-r],\quad[\omega-r],\quad[\omega^2-r],
                   \qquad \omega^2+\omega+1=0.                    \tag{8}
$$
Their product is $Y^2$, so their sum as square classes is zero. They span rank two because of (7). In particular none vanishes. These are the Hesse square classes already identified in the proof of
[the actual sextic trace](R2119-a-nontorsion-actual-sextic-trace-and-its-simultaneous-binary-and-ternary-covers.md).
It follows that (2) is nontrivial even after extension from $U$ to $T$.

## 2. Unramifiedness at every place

Use an additive valuation $v$ on any completion of $U$ of odd residue characteristic.

If $v(r)>0$, then $1-r\in1+\mathfrak q$ is a square by Hensel's lemma. If $v(r)<0$, use the exact identity
$$
          1-r=\frac{(Y/r)^2}{1+r^{-1}+r^{-2}}.
                                                                  \tag{9}
$$
The denominator lies in $1+\mathfrak q$ and is a square, so this case also splits.

If $v(r)=0$ and $v(1-r)=0$, the quadratic extension defined by $1-r$ is unramified or split. If $v(r)=0$, $v(1-r)>0$ and the residue characteristic is different from three, then
$$
                 (1-r)(1+r+r^2)=Y^2,\qquad
                            1+r+r^2\equiv3\pmod{\mathfrak q}.
$$
Thus $v(1-r)$ is even, which again gives an unramified quadratic extension.

It remains to check the unit cancellation case at three. The first condition of (1) rules it out. If $v_3(u)=0$, then $v_3(Y)=-1$ and $v_3(r^3)=-2$, so $v(r)<0$ at every place above three. If $v_3(u)=1$, then $Y$ is a $3$-adic unit and $1-Y^2$ is divisible by three, so $v(r)>0$. In both cases the preceding split cases apply.

At a place above two, normalized to extend $v_2$, equation (1) gives
$$
                      v_2(r)=\frac{v_2(J)-6}{3}\ge3.
$$
Every $1-r$ of this depth is a square, since $v_2(r)>2v_2(2)$. This is Hensel's criterion at $1$. Thus all dyadic places split.

Finally $U$ has one real embedding, and there
$$
                         r^3=1-Y^2<1.
$$
The strict inequality uses $Y\ne0$, since $Y=0$ would give the CM invariant $1728$. Hence $1-r>0$, and the real place splits. This proves (2)–(3).

The same proof after conjugating proves that $P_3/T$ is everywhere unramified. The pure cubic field $U$ is unramified at two, because $3\mid v_2(J)$ and every $2$-adic unit is a cube. Hence $P_3/\mathbf Q$ is unramified at two as well.

## 3. Three-dimensional induced characters with controlled conductor

Let $\varepsilon$ denote the character of $M/\mathbf Q$, and let $\chi$ be the standard three-dimensional character of $S_4$. The stabilizer of a necklace is a dihedral subgroup of order eight and fixes $U$. Let $\eta$ be its quadratic character defining $H/U$. Then
$$
             \operatorname{Ind}_{G_U}^{G_{\mathbf Q}}\eta=\chi.
                                                                  \tag{10}
$$
Indeed the restriction to $V_4$ is the sum of its three nontrivial characters, so the induction is one of the two irreducible three-dimensional characters. Complex conjugation is a transposition. It fixes the real necklace, and $\eta$ has value $1$ there by the real-place splitting in §2. The induced trace is therefore $1$, which selects $\chi$.

Put
$$
                  H'=U\bigl(\sqrt{-3(1-r)}\bigr),\qquad
                     \eta'=\eta\,\varepsilon|_{G_U}.
$$
Its induction is $\varepsilon\chi$. The extension $H/U$ is unramified, and the conductor of $H'/U$ divides $3\mathcal O_U$. The conductor-discriminant and induction formulas give
$$
 \begin{aligned}
  D_H&=D_U^2, &
  |D_{H'}|&\le27d^2,\\
  \mathfrak q(\chi)&=d, &
  \mathfrak q(\varepsilon\chi)&\le27d.
 \end{aligned}                                                     \tag{11}
$$
In particular every actual quartic three-line field has discriminant of absolute value $d$, because its permutation character is $\mathbf1+\chi$.

Neither $H$ nor $H'$ contains a quadratic subfield. There is only one quadratic field in the normal closure $P_3$, namely $M$. If a degree-six field containing $U$ also contained $M$, it would be $T=UM$. Neither $H$ nor $H'$ equals $T$, since $[1-r]$ remains nonzero over $T$.

For later use, Stark's effective residue bound for a field of fixed degree with no quadratic subfield gives
$$
              \operatorname{Res}_{s=1}\zeta_{H'}(s)
                                  \gg\frac1{\log(2d)}.
$$
This is H. M. Stark, *Some Effective Cases of the Brauer-Siegel Theorem* (1974), Theorem 1, equation (3). Louboutin's upper residue bound for a cubic field gives
$$
                    \operatorname{Res}_{s=1}\zeta_U(s)
                                             \ll\log^2(2d).
$$
This is S. Louboutin, *Explicit Upper Bounds for Residues of Dedekind Zeta Functions and Values of L-Functions at s = 1, and Explicit Lower Bounds for Relative Class Numbers of CM-Fields* (2001), Theorem 1(1). Therefore
$$
 L_U(1,\eta')=
 \frac{\operatorname{Res}_{s=1}\zeta_{H'}(s)}
      {\operatorname{Res}_{s=1}\zeta_U(s)}
                                  \gg \log^{-3}(2d).               \tag{12}
$$
These constants are effective and absolute, since the degrees are three and six.

## 4. Euler factors distinguish precisely the required primes

Consider the two degree-four Dirichlet series
$$
 \mathcal A(s)=\zeta_{\mathbf Q}(s)L_U(s,\eta'),\qquad
 \mathcal B(s)=L_{\mathbf Q}(s,\varepsilon)L_U(s,\eta).
                                                                  \tag{13}
$$
The Hecke $L$-functions for the two nontrivial quadratic characters are entire and satisfy their standard functional equations. Thus $\mathcal A$ has a simple pole at one, with positive residue (12), and $\mathcal B$ is entire.

At any unramified prime of even Frobenius sign, the local factors of the two series agree. At a prime of odd sign whose Frobenius is a transposition, the standard representation has eigenvalues
$$
                               1,\ 1,\ -1.
$$
The local eigenvalue multisets for the two degree-four representations in (13) are both
$$
                               \{1,1,-1,-1\}.
$$
Thus these factors agree as well.

At a ramified prime $q\ge5$, inertia in $T/\mathbf Q$ has order three. Since $P_3/T$ is unramified, the same is true in $P_3/\mathbf Q$. The inertia-fixed line of $\chi$ is fixed pointwise by the full normalizer $S_3$ of that three-cycle subgroup. This is immediate in the permutation model of the standard representation. Both local factors in (13) therefore have the same two eigenvalues $\{1,\varepsilon(q)\}$.

Delete the Euler factors at $3$ and $p$ from both series, and call the resulting series $\mathcal A^{(3p)}$ and $\mathcal B^{(3p)}$. The preceding analysis also includes the unramified prime two. Every difference of Dirichlet coefficients of these depleted series is divisible in its index by an unramified prime $q\ne3,p$ with actual Frobenius a $4$-cycle. In particular, if the coefficients differ at an integer $n$, such a prime satisfies $q\le n$.

## 5. A smoothed coefficient comparison

Fix a nonnegative smooth function $w$ supported in $[1,2]$, with Mellin transform satisfying $\widehat w(1)=1$. Put
$$
                    \mathcal L=\log(2pd),\qquad
                    \delta=1/\mathcal L.
$$
Both undepleted products in (13) have degree four, conductor $O(d)$, and real archimedean gamma shifts zero or one.

At $s=-\delta+it$, their functional equations express their values in terms of their dual series at $1+\delta-it$. The latter are bounded by $\zeta(1+\delta)^4\ll\mathcal L^4$, because all finite Euler roots have absolute value at most one. The conductor factor is
$$
                       O(d^{1/2+\delta})=O(\sqrt d),
$$
with an absolute implied constant. Stirling's formula gives a gamma-ratio bound $O((1+|t|)^4)$ uniformly on this line. On a bounded $t$-interval the same estimate follows directly from the gamma and reciprocal-gamma factors. The deleted Euler polynomials at $3,p$ have absolute values at most
$$
                      (1+3^\delta)^4(1+p^\delta)^4=O(1).
$$

Mellin inversion and a shift from a line to the right of one to this line now give, for $X\ge1$,
$$
 \begin{aligned}
  \sum_n a_n w(n/X)
    &=X\,\operatorname{Res}_{s=1}\mathcal A^{(3p)}(s)
                                  +O(\sqrt d\,\mathcal L^4),\\
  \sum_n b_n w(n/X)
    &=O(\sqrt d\,\mathcal L^4).
 \end{aligned}                                                     \tag{14}
$$
Rapid decay of $\widehat w$ justifies the contour shift and the uniform error. There are no other poles of the uncompleted functions in this strip. The factor $X^{-\delta}$ on the new line is at most one.

The omitted factors at one are bounded below in absolute value by
$(1-1/3)^4(1-1/p)^4$, and their real products are positive. Equation (12) therefore bounds the residue in (14) below by an absolute positive multiple of $\mathcal L^{-3}$.

Choose
$$
                         X=C_0\sqrt d\,\mathcal L^7
$$
with a sufficiently large absolute effective $C_0$. The two sums in (14) differ. Some coefficient with $n\le2X$ differs, and §4 supplies a genuine $4$-cycle prime below $2X$. This proves (4).

## 6. Why an actual four-cycle prime is at least p²/4

Let $q$ be the prime supplied above. Its sign is odd, so
$$
                            q\equiv-1\pmod3.
$$
Its projective three-torsion representation is unramified.

Suppose first that $E$ is potentially good at $q$. Since $q\ge5$, the finite inertia action on a good model is an automorphism of an elliptic curve. Its projective action on three-torsion is trivial only for the scalar automorphisms $\{\pm1\}$. For example a nontrivial difference of two such automorphisms has degree less than nine and cannot kill all of $E[3]$. A quadratic twist therefore has good reduction at $q$.

Write $a_q$ for the integer trace of that good twist. The normalizer character of the original mod-$p$ representation is $\varepsilon$, and scalar twisting leaves it unchanged. Since $\varepsilon(q)=-1$, its Frobenius lies outside the nonsplit Cartan and has trace zero modulo $p$. Thus
$$
                              p\mid a_q.
$$
On three-torsion its projective Frobenius has order four. A matrix of trace zero in characteristic three has projective order at most two by Cayley–Hamilton. Hence $a_q\not\equiv0\pmod3$, so $a_q\ne0$. Hasse's bound gives
$$
                              p\le|a_q|\le2\sqrt q.
$$

The potentially multiplicative case is impossible. After a quadratic twist the Tate representation on three-torsion has Frobenius eigenvalues $q,1$. Since $q\equiv-1\pmod3$, these are distinct and the projective Frobenius has order two. This contradicts the required four-cycle. Scalar twists have no effect on this argument.

Thus $q\ge p^2/4$, proving (5).

## 7. The discriminant defect and its limitation

The discriminant of a pure cubic field is tame with exponent two at each prime $q\ge5$ for which $3\nmid v_q(J)$, and is unramified at the other such primes. Its exponent at three is bounded absolutely. The dyadic exponent is zero by §2. Consequently
$$
 \log\sqrt d=
     \sum_{\substack{q\ge5\\3\nmid v_q(J)}}\log q+O(1).              \tag{15}
$$
If $d>p^5$, the desired lower bound $\log\sqrt d\ge2\log p-O(\log\log p)$ is immediate. If $d\le p^5$, take logarithms in (5). In this range $\log\log(2pd)=O(\log\log p)$, giving the same bound.

For integral $J$, separate the term at $p$ in (15) to obtain exactly (6). For nonintegral $J$, the sum in (15) includes denominator primes whose orders are not divisible by three.

The earlier [rectangular determinant](R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction.md), at the cubic automorphism direction, bounds the weighted positive defect away from $6p$ by $O(H/p+\log p/p)$. Its more precise leading constant from that construction is $4+o(1)$. The lower bound (6) consequently gives a height lower bound of order $p\log p$ in the integral case. It does not eliminate the full small-height range left by the ternary-block argument. In particular the contribution at $p$ cannot be absorbed into the bounded error in (15).

The result supplies a uniform constraint on the actual field $U$. No growing-discriminant exclusion table is used.

## Sources

* H. M. Stark, *Some Effective Cases of the Brauer-Siegel Theorem* (1974), Inventiones Mathematicae 23, 135–152, Theorem 1, equation (3). [Published volume](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0023/PPN356556735_0023.pdf#page=142).
* S. Louboutin, *Explicit Upper Bounds for Residues of Dedekind Zeta Functions and Values of L-Functions at s = 1, and Explicit Lower Bounds for Relative Class Numbers of CM-Fields* (2001), Canadian Journal of Mathematics 53, 1194–1222, Theorem 1(1). [Published paper](https://doi.org/10.4153/CJM-2001-045-5).
