# A unit for every fixed opposite tautological derivative in its first visible class and the exact sixth digit of the true diagonal logarithm

Let $G$ be the genuine conductor-ninety function on $E:y^2=x^3+225$. Fix $k\ge5$, $k\equiv5\bmod6$. For every sufficiently large ordinary marked prime $\pi$ above $p$, every generator $T$ of the opposite étale first layer $E[\bar\pi]$, and $\theta$ the Teichmüller character tautological at the marked place,
$$
                    \sum_{j\in\mathbf F_p^\times}
                            \theta(j)\partial^kG([j]T)
                                       \in\mathcal O^\times.            \tag{1}
$$
There is a single nonzero algebraic coefficient for each $k$ giving its first digit at all these primes, with the explicit phase below. On the fixed old-trivial ray, the [genuine diagonal old logarithm](2026-12-13-complete-nonconstant-angular-logarithm-support-at-each-genuine-old-point-and-the-exact-six-unit-support-after-the-original-residue-trace.md) with angular character $\theta$ has a nonzero constant term, second derivative exactly the marked connected first angular derivative times a unit, and sixth derivative of valuation exactly six.

## The first additive moment in the special fiber

Write $r_P$ for the residue at $-P$ and $t(d)$ for the old finite character, $r_{aP}=t(a)r_P$. Define the fixed meromorphic elliptic function
$$
                  C(X)=\sum_P r_P E_1^*(P) E_1^*(X+P).                 \tag{2}
$$
The coefficient sum is $G(O)=0$. The old completed zeta values are algebraic by the fixed division-polynomial formula, and $C$ has six-unit weight $-1$. Thus $C$ is the algebraic elliptic function with the indicated residues and this weight. Both $G$ and $C$ have good integral models away from a fixed finite set.

In characteristic $p$ let $A$ be the reduction of $\partial\log(\Psi_\pi/\Psi_{\bar\pi})$. The connected division polynomial has constant nonzero reduction, by its product over the strictly negative-valuation connected $x$ coordinates and the unit Gauss normalization. Hence $A=-\partial\log\widetilde\Psi_{\bar\pi}$. Its only poles are simple poles at all the opposite points, including $O$, each of residue $-1$. Translation by $T$ gives $A(X+T)-A(X)=c$ for a nonzero constant $c$. Indeed the difference is regular, and if it were zero the quotient elliptic curve would admit the descended function with just one simple pole. This is also the first digit of the [absolute opposite index](2026-12-13-the-exact-weil-pairing-and-the-absolute-opposite-zeta-index-from-the-same-division-quotient-that-recovers-the-native-unit-measure.md).

Put $Ih(Y)=\sum_{[\bar\pi]Z=Y} h(Z)$ on the special fiber. The original distribution gives $IG=\bar\pi\,t(\bar\pi)^{-1}G$. At $-P$ the value of $A$ is $\bar\pi E_1^*([\bar\pi]P)$ on reduction: the contribution $\pi E_1^*([\pi]P)$ vanishes. At $Y=O$ the possible residues of $I(AG)$ cancel since their sum is $-\bar\pi\sum_{j}G([j]T)=0$. All remaining poles of $I(AG)$ are simple. Relabeling by $P\mapsto[\bar\pi]P$ gives the same residues as $\bar\pi^2t(\bar\pi)^{-1}C$. Both functions have weight $-1$, eliminating the constant. Therefore
$$
 c\sum_{j\in\mathbf F_p} jG(X+[j]T)
   =\frac{\bar\pi^2}{t(\bar\pi)}C([\bar\pi]X)
                 -A(X)\frac{\bar\pi}{t(\bar\pi)}G([\bar\pi]X).         \tag{3}
$$
All equalities in this paragraph concern rational functions in the special fiber.

For any fixed finite Taylor order, the additive parameter $z$ and all regularized zeta series needed to that order have integral coefficients for sufficiently large $p$. This follows by fixed-order expansion of the fixed formal group and its logarithm. The characteristic-zero germ $-\partial\log\Psi_{\bar\pi}$ equals $-\bar\pi\zeta(\bar\pi z)+p\zeta(z)$; this uses the holomorphic zeta and the balanced Gaussian contributions. Its Laurent coefficients through the needed fixed order reduce to those of $-\bar\pi\zeta(\bar\pi z)$. The leading exponent is $-1$ with unit coefficient after reduction. Equivalently factor the unit leading coefficient and pole of the étale division polynomial at $O$ before taking its logarithmic derivative. Taking the $z^k$ coefficient in (3) now gives
$$
    \frac c{k!}\sum_j j\partial^kG([j]T)
       =\frac{\bar\pi^{k+2}}{t(\bar\pi)}
                         [z^k]\big(C(z)+\zeta(z)G(z)\big)\pmod\pi.     \tag{4}
$$
This derivation does not assume $\pi\equiv1\bmod90$.

## The fixed coefficient is nonzero

In the fixed complex lattice $\Lambda$, set $A_\Lambda=\operatorname{area}(\mathbf C/\Lambda)/\pi_{\rm real}$. At a pole $z=-v$, $v=P+\lambda$ for a primitive translation label and $\lambda\in\Lambda$, the residue of $C+\zeta G$ is
$$
         r_P(E_1^*(P)+\zeta(-v))=-r_P\bar v/A_\Lambda.
$$
The other possible poles, those of $\zeta$ at $\Lambda$, are canceled by the original zeros of $G$. The quasiperiod formula for $\zeta$ shows that $C+\zeta G$ is $O(1+|z|)$ on expanding parallelogram contours uniformly separated from the finite translates of $\Lambda$ forming its poles and the poles of $\zeta$. Such contours are obtained by translating the four fixed sides by integral periods. The large contour in the Taylor coefficient formula tends to zero for $k>1$. The residue sum is absolutely convergent for $k>2$, and gives
$$
       [z^k](C+\zeta G)=\frac{(-1)^{k+1}}{A_\Lambda}
                            \sum_v r_P\,\frac{\bar v}{v^{k+1}}.        \tag{5}
$$
After removing the common scale, the six unit numerators of the conductor-ninety Eisenstein lattice each contribute the same nonzero phase of magnitude one. This uses $r_{uP}=ur_P$ and $6\mid k+1$. All other allowed numerators have norm at least seven. Their total absolute cost for $k\ge5$ is at most $6\sum_{n\ge7}d(n)n^{-5/2}\le12\sum_{n\ge7} n^{-2}\le2$. Thus (5) is nonzero. It is algebraic by the left side. Formula (4), the equality $\theta(j)\equiv j$ and omission of the finitely many primes dividing this fixed coefficient prove (1).

## Constant, native curvature and sixth derivative in the same logarithm

Now take $\pi\equiv1\bmod2\cdot90^2$, $S$ a connected generator, $T$ as above, $B=\Psi_\pi/\Psi_{\bar\pi}$ and the actual analytic germ
$$
 \mathcal L(X)=\sum_{P,j}r_P\theta(j)\log_p B(P+X+j(S+T)),
                 \qquad j\in\mathbf F_p^\times .
$$
The mixed pairing formula separates the two single axes in this logarithm, since $\sum_j\theta(j)=0$. In the connected axis the free variable has six-unit weight two, because the connected unit marking is tautological; on the opposite axis the free variable is invariant. Indeed reindexing gives the multiplier $u\theta(\iota_{\rm ax}(u))$ on an axis with marking $\iota_{\rm ax}$. The constant term is the nonzero opposite-axis logarithm by the linked support theorem. For $n\ge1$ the $n$th derivative of the original weighted log row is obtained from $\pi^n(\partial^{n-1}G)([\pi]X)-\bar\pi^n(\partial^{n-1}G)([\bar\pi]X)$. Evaluate it on the complete mixed layer to get
$$
 \begin{split}
 \mathcal L''(O)&=-\bar\pi^2\theta(\bar\pi\bmod\pi)^{-1}
                    \sum_j\theta(j)\partial G([j]S),\\
 \mathcal L^{(6)}(O)&=\pi^6\theta(\pi\bmod\bar\pi)^{-1}
                    \sum_j\theta(j)\partial^5G([j]T).
 \end{split}
$$
The omitted axis in each equality is identically zero by the six-unit action. Formula (1) gives valuation exactly six in the second line. The first line is the genuine connected reading, with its complete marked depth still undetermined by the sixth derivative.
