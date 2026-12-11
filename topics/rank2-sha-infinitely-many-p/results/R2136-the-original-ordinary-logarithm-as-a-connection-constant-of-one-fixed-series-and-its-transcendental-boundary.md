# R2136 — The original ordinary logarithm as a connection constant of one fixed series and its transcendental boundary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-original-ordinary-logarithm-as-a-connection-constant-of-one-fixed-series-and-its-transcendental-boundary.md)。以下保留全部证明正文。

# The original ordinary logarithm as a connection constant of one fixed series and its transcendental boundary

Use the fixed degree-$90$ section $C=s_{225}$ on $E_1:y^2=x^3+1$, the Néron differential, and its algebraic Taylor derivatives $u_n=u_n(C)$ from [the marked Hasse family](../notes/2026-12-11-the-ordinary-logarithmic-derivative-on-the-full-marked-hasse-polynomial-family-and-its-transverse-double-zero.md). Set
$$
                  F(Y)=-\sum_{n\ge1}u_n\,Y^n/n.
$$
These are the unscaled algebraic derivatives. Work on the strong ordinary ray of [the physical logarithm](../notes/2026-12-11-the-ordinary-brandt-measure-of-the-repeated-shell-and-the-physical-norm-logarithm-of-the-marked-weight-two-form.md), enlarging the fixed splitting field to include the coefficients and frames if needed. Write $p=\pi\bar\pi$, with $\pi$ connected at the marked place, $q=\pi/\bar\pi$, $e=\eta_C/\bar\pi$, and $L_p=\log_p(1+p)$. Let $\Omega$ be the actual ordinary Igusa period and let $\nu$ be the unit restriction of the actual measure of $C$. Thus $|q|_p=p^{-1}$, $|e|_p=|\Omega|_p=1$, and the exact moment formula of [the second-difference lattice](../notes/2026-12-10-the-exact-second-difference-lattice-and-its-factorial-index-for-the-original-ordinary-jets.md) reads
$$
 \nu(\mathbf Z_p^\times)=0,\qquad
 \int x^n\,d\nu(x)=(1-e q^n)\Omega^n u_n,\qquad
 A_p=\frac{p-1}{L_p}\int\log_p x\,d\nu(x).                           \tag{1}
$$
In particular $u_n$ is integral here for $n\ge1$. The series converges on $|Y|_p<1$.

The Euler difference $F(Y)-eF(qY)$ has a normalized Coleman primitive interpretation: more precisely it is itself the primitive at zero of the Cauchy differential below. The same primitive at infinity has constant
$$
                      H_p=\frac{L_p}{p-1}A_p.                         \tag{2}
$$
Hence, by [the equivalence in both directions](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md), the usual $p$-primary of the fixed rank-two $E_{225}/\mathbf Q$ is finite exactly when this connection constant is nonzero.

## The two ends and the Cauchy differential

In $\mathbf P^{1,\mathrm{an}}_{\mathbf C_p}$ take out the compact set of classical points $S_p=\Omega\mathbf Z_p^\times$. On classical points of its complement use the logarithm with $\log_p p=0$ and put
$$
 V_p(Y)=\int\log_p(1-Yx/\Omega)\,d\nu(x),\qquad
             dV_p(Y)=\int\frac{dY}{Y-\Omega/x}\,d\nu(x).             \tag{3}
$$
The kernel of the derivative is rigid analytic uniformly in $x$ on affinoids separated from $S_p$. To see explicitly the meaning of the primitive, on each such bounded affinoid take a partition of $\mathbf Z_p^\times$ fine enough and choose $x_J$ in each cylinder $J$. The ratio of $1-Yx/\Omega$ to $1-Yx_J/\Omega$ is uniformly $1$ plus a function of norm strictly less than one there. Its ordinary logarithm series and its integrals converge in the affinoid algebra. The remaining terms are the finite sum of $\nu(J)\log_p(1-Yx_J/\Omega)$. This gives locally a rigid analytic function plus the indicated finite Coleman logarithms, with exact agreement under refinements by the multiplicative logarithm law. On an affinoid containing infinity first use the factorization in (4) below. In particular the values in (3) specify the constants on the different residue disks as well as the differential; merely solving $dV_p$ on two disks separately would leave their constant difference undetermined.

At zero use (1) and integrate the convergent logarithm series. At the other end use $1-Yx/\Omega=(-Y/\Omega)x(1-\Omega/(Yx))$. The mass kills the first logarithm. This proves the two exact expansions
$$
 \begin{split}
 |Y|_p<1:\quad &V_p(Y)=F(Y)-eF(qY),\\
 |Y|_p>1:\quad &V_p(Y)=H_p-
    \sum_{n\ge1}\frac{\Omega^n}{nY^n}\int x^{-n}\,d\nu(x).
 \end{split}                                                         \tag{4}
$$
Both distinguished values are thus fixed, including the common normalization in (2). The branch choice for the logarithm of $p$ has no effect on these two constants.

The actual derivative series $F'$ continues as the rigid analytic function
$$
 D_p(Y)=\sum_{j\ge0} e^j q^j\,V'_p(q^jY)
       \quad\text{on }\quad
 U_p=\mathbf A^{1,\mathrm{an}}\setminus\bigcup_{j\ge0}q^{-j}S_p.     \tag{5}
$$
The deleted sets have pairwise distinct radii $p^j$ and are locally finite in the affine line. On any bounded affinoid the tail in (5) converges uniformly by (4), while each of the finitely many initial terms is rigid analytic as in (3). Telescoping on the small disk identifies (5) with $F'$. Likewise $G_p(Y)=\sum_{j\ge0}e^j V_p(q^jY)$ gives a continuation of the primitive $F$ with the stated logarithms: its tail converges since $V_p(0)=0$, and $G_p(Y)-eG_p(qY)=V_p(Y)$. For any algebraic $y\ne0$, the values in this identity are defined, as proved below. At $N$ tending to infinity it gives a formula using two values of the same fixed series with its specified continuation,
$$
          G_p(q^{-N}y)-eG_p(q^{1-N}y)
                         =H_p+O_p(|q^{-N}y|_p^{-1}).                \tag{6}
$$
The error bound is in absolute value for $|q^{-N}y|_p\ge p$, by (4), the bounded measure, and $|1/n|_p\le p^{(n-1)/(p-1)}$. One can in particular take $y=1$ at every prime.

## Frobenius, the support, and every annular residue

Let $\alpha$ be the unit root for $E_1$ and let $\phi$ act on the completion of the maximal unramified extension by arithmetic Frobenius on residues. With $\lambda_{E_1}(\iota(T))=\Omega\log(1+T)$ for the ordinary formal isomorphism, the Frobenius period identity is
$$
                          \phi(\Omega)=\alpha^{-1}\Omega.             \tag{7}
$$
See [Rubin, *Euler systems and modular elliptic curves*, Appendix, (5) and the following identity](https://swc-math.github.io/notes/files/99RubinDur.pdf#page=13), with precisely this direction of the formal isomorphism. The possible change of Igusa generator by $\mathbf Z_p^\times$ preserves (7). The unit root is an algebraic number of complex absolute value $\sqrt p$, hence has infinite multiplicative order. Any algebraic element over $\mathbf Q_p$ in the completed maximal unramified field lies in a finite unramified extension: its finite generated field has integral valuation group in the normalization $v_p(p)=1$, so has ramification index one, and finite extensions of $\mathbf Q_p$ are defectless with separable residue extension. A power of $\phi$ would fix such an element. Equation (7) therefore shows $\Omega\notin\overline{\mathbf Q}_p$. All the nonzero scalar multiples of $\Omega$ by $\mathbf Q_p^\times$ are equally transcendental over $\mathbf Q_p$, including all the deleted points of (5).

For every sufficiently large prime of the ray, **every** unit cylinder has nonzero mass in characteristic zero. Indeed the [opposite-ray Fourier identity](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) gives at every depth $k$ a nonzero scalar times the value of the actual section on a point of exact order $p^k$ of the opposite étale subgroup. On the generic elliptic curve a nonzero section of degree $90$ has a fixed finite divisor of zeros. Exclude the finitely many primes dividing the orders of its torsion zeros; the identity point does not occur at a unit label. Every such value is nonzero. This argument requires no estimate of its valuation.

Fix $x_0\in\mathbf Z_p^\times$, $j\ge0$ and center $y_0=q^{-j}\Omega/x_0$. In the annulus
$$
             p^{j-k}<|Y-y_0|_p<p^{j-k+1}\quad(k\ge1)
$$
the coefficient of $dY/(Y-y_0)$ in $D_p(Y)dY$ is exactly
$$
                           e^j\nu(x_0+p^k\mathbf Z_p).                \tag{8}
$$
Indeed inversion on units is an isometry. For the poles in the enclosed depth-$k$ disk the geometric expansion of $1/(Y-q^{-j}\Omega/x)$ has residue one. For all the other poles on this sphere its inner expansion has residue zero. These series are uniform on closed subannuli, so that integration preserves their coefficients. The other radial spheres give terms analytic throughout the open disk of the larger radius. Thus (8) is nonzero on arbitrarily small annuli about each deleted point. The continuation (5) cannot extend rigid analytically across any of these points.

For clarity, the domains used for uniqueness in this assertion and in the following argument are connected. Berkovich disks and the affine line are uniquely arcwise connected trees. A classical point is an endpoint and cannot be an interior point of an arc between two other points. Removing any closed subset of classical points from one of these trees leaves the arc between every pair of remaining points intact. The subsets removed in (5) are closed as noted there, also after intersection with a small open disk. These complements are open analytic domains. See [Poineau–Turchetti, *Berkovich curves and Schottky uniformization*, §I.6](https://poineau.users.lmno.cnrs.fr/Textes/SchottkyVIASM.pdf). The analytic identity theorem on a connected smooth curve applies.

In fact $F'$ satisfies **no nonzero linear differential equation over $\mathbf C_p(Y)$** under the chosen embedding. Otherwise clear denominators, and choose a deleted center where the leading coefficient does not vanish; it has only finitely many zeros. The relation on the disk of definition of the series holds throughout $U_p$ by the analytic identity theorem. On a sufficiently small ordinary disk about the chosen center the associated first-order system has an invertible analytic fundamental matrix. For instance, Taylor recursion for a system with analytic coefficients on a smaller closed disk bounds the divided solution coefficients by $C^n/|n!|_p$ for a fixed real $C$, giving a positive radius; the solution with identity initial matrix stays invertible after shrinking. Apply the inverse matrix to the jet of $D_p$ on that disk minus its deleted points. It has derivative zero, hence is constant on this connected analytic domain in characteristic zero. Equivalently, a zero derivative gives a constant germ on an ordinary subdisk and the identity theorem then gives the same constant throughout. The fundamental matrix would give an analytic extension across the center. This contradicts (8). A formal solution $F$ of a finite-order scalar linear equation would make its derivative D-finite as well by the finite-dimensional derivative criterion. In particular neither fixed series belongs to a finite linear Picard–Fuchs or G-function system over a number field. This rules out that representation for the present ordinary generating series; it does not exclude another realization of the scalar (2).

## The reduction of the fixed derivative as the prime varies

The same series has the rational reduction
$$
             \overline{F'(Y)}
               =\sum_{a\in\mathbf F_p^\times}
                 \frac{\overline{\nu(a+p\mathbf Z_p)}}{Y-\bar\Omega/a}
                    \quad\text{in }\overline{\mathbf F}_p(Y).         \tag{9}
$$
This identity is first an equality of formal expansions at zero. In (5) only $j=0$ survives reduction there; alternatively differentiate the first line of (4) and use $v_p(q)=1$ and integrality of $F'$. Reduction of the Cauchy kernel then depends only on $x\bmod p$ coefficient by coefficient. The algebraic coefficients in the chosen split frame reduce to $\mathbf F_p$. Thus (9) is a rational function over $\mathbf F_p$.

Put $d_p=\operatorname{ord}_{\mathbf F_p^\times}(a_p(E_1)\bmod p)$, equivalently the order of $\bar\alpha$. For every prime on the ray with $d_p>90$, the exact denominator of (9) in lowest terms, made monic, is
$$
                       Y^{p-1}-\bar\alpha^{-1}.                      \tag{10}
$$
Each irreducible factor has degree exactly $d_p$. In fact at these primes every actual unit-cylinder mass at **every depth** is a unit. To see this, the opposite-ray Fourier proof gives at most $90$ nonunit additive cylinders in the full depth-$k$ fiber, at every depth: the $p^k$ points of the étale subgroup have distinct reductions, the model norm is the norm of the rigidified section at each of them, and the nonzero reduced section has degree $90$. On the unit restriction (1) and (7) give
$$
                  \phi(\nu)=[\alpha^{-1}]_*\nu .
$$
Here $[b]_*$ is pushforward by multiplication of the variable by $b$. Check at each nonnegative monomial, since the algebraic data in (1) are fixed by this Frobenius. The equality follows on continuous tests by polynomial density. Thus the exceptional unit labels at level $k$ must be a union of multiplication orbits of length at least $d_p$. The bound $90$ excludes every such orbit. All summands in (9) consequently have nonzero residue at their distinct poles. Their common denominator is (10) by $\bar\Omega^{p-1}=\bar\alpha^{-1}$, and Frobenius cycles all these poles in orbits of length $d_p$ by (7).

There is an elementary simultaneous quantitative bound. In $[X,2X]$ the number of primes on the ray with $d_p\le D$ is $O(\sqrt X\, D^2)$ for $X\ge 3$ and $D\ge1$. Indeed for one of the integers $a=a_p(E_1)$, $|a|\le2\sqrt{2X}$, some $1\le j\le D$ satisfies $p\mid a^j-1$. The cases $a=0,\pm1$ do not occur: the rational $6$-torsion on $E_1$ and $p\equiv1\bmod6$ give $a\equiv2\bmod6$. For each pair $(a,j)$ the nonzero integer $|a^j-1|$ has $O(j)$ prime factors of size at least $X$, by taking logarithms. Sum over the indicated range. In particular outside $O(X/(\log X)^4)$ primes in each large dyadic interval all the irreducible factors of (10) have degree greater than $X^{1/4}/(\log X)^2$ up to an immaterial endpoint rounding. The polar residue classes then avoid the residue fields of every extension of degree less than $d_p$ simultaneously. This is a horizontal property of the single sequence of algebraic coefficients of $F'$, and holds regardless of the value of $H_p$.

Finally the two ends have very different available local information. The order-six zero of $C$ gives $u_1=\cdots=u_5=0$ and $u_6\ne0$, as a fixed number. Hence $m_6=\int x^6\,d\nu$ is a unit for all sufficiently large primes under consideration. Formula (4) gives $v_p(V_p(Y))=6v_p(Y)$ whenever $v_p(Y)\ge1$: all terms after the sixth have strictly higher valuation since $p>7$ and $m_n$ are integral. At the other end (4) and (6) extract the exact original scalar. Neither this first nonzero moment at zero nor the nonzero residues (8) give a lower bound on the number of primes where its constant at infinity is nonzero.
