# R2042 — Separation of the two primitive central value distributions in every sufficiently deep wild layer

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-separation-of-the-two-primitive-central-value-distributions-in-every-sufficiently-deep-wild-layer.md)。以下保留全部证明正文。

# Separation of the two primitive central value distributions in every sufficiently deep wild layer

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $A:y^2=x^3+225$, and $C:y^2=x^3+25$. Write $\psi_D$ for the arithmetic CM character of $D=A,C$. At a sufficiently large inert prime $p$, let $\mathcal X_{p,n}$ consist of the characters of exact order $p^n$ of the anticyclotomic $\mathbf Z_p$-extension. Use an odd positive $n$; the exact conductor at $p$ is $p^k$, $k=n+1$. Put $L_D(\chi)=L_K(\psi_D\chi,1)$ and use the real complex absolute value on the algebraic specializations of the original marked point quotient. With the same positive constant $D_0$ for all $p,n$, the established comparison is
$$
              |\Theta_p(\chi)|^2 L_C(\chi)=D_0 L_A(\chi).             \tag{1}
$$
It uses the exchanged maps to $E_{2025}$, the fixed three bad-place tests, and the two new spherical local factors at $p$. Those local factors agree in the two curves at exact conductor and have already canceled in (1). On these layers the reference character components are nonzero and the ratio is defined. [The original primitive comparison](../notes/2026-12-11-the-integral-wild-companion-quotient-and-its-exact-norm-at-every-odd-layer.md)

Give $\mathcal X_{p,n}$ the two probability measures
$$
         \nu_D(\chi)=L_D(\chi)\big/\sum_{\eta\in\mathcal X_{p,n}}L_D(\eta).
$$
We prove
$$
     \sum_{\chi\in\mathcal X_{p,n}}\sqrt{\nu_A(\chi)\nu_C(\chi)}
               \longrightarrow 0.                                  \tag{2}
$$
For each fixed retained $p$ the limit is through **all** odd $n\to\infty$. There is a second, simultaneous assertion. For each fixed $\epsilon>0$, (2) holds uniformly as $p\to\infty$ through retained inert primes and $n$ ranges over all odd $n\ge(1+\epsilon)p$.

In either limit $|\Theta_p|\to0$ in $\nu_C$-probability and $|\Theta_p|\to\infty$ in $\nu_A$-probability, although $\mathbb E_{\nu_C}|\Theta_p|^2\to D_0$. In particular the maximum tends to infinity and the minimum to zero in the indicated layers. No expression as a linear combination of translates of the actual reference vector, with bounded sum of the complex absolute values of its coefficients, can realize the original marked vector through these layers. The translates are allowed to vary with the layer. The same conclusion holds for every fixed-order canonical trace-zero inverse of the marked vector.

## The primitive Fourier mean with its old Euler factors

Fix a finite list of different rational primes splitting in $K$ away from $30p$, and choose one prime ideal $\mathfrak l$ over each. For an integer vector $(e_\ell)$ form the primitive integral ideal
$$
  \mathfrak a=\prod_{e_\ell>0}\mathfrak l^{e_\ell}
                    \prod_{e_\ell<0}\overline{\mathfrak l}^{-e_\ell}.
$$
In $\mathcal O_K$ choose a generator $a$, primitive in the underlying rational rank-two lattice. This is possible since the two conjugate primes over any $\ell$ never both occur. For the empty vector take $a=1$. Use arithmetic Frobenius and evaluate $\chi(\mathfrak a)^{-1}$. With the uniform counting measure on the primitive characters, we claim
$$
 \mathbb E_{\rm unif}\,\chi(\mathfrak a)^{-1}L_D(\chi)
     = c_p\,\frac{\psi_D(\mathfrak a)}{N\mathfrak a}+o(1),\qquad
 c_p=2 L(1,\chi_{-3})\prod_{s\mid30p}
                         \left(1-\frac{\chi_{-3}(s)}s\right)>0 .     \tag{3}
$$
This is simultaneous in the two limits above for each fixed test $\mathfrak a$. Conjugating the Fourier convention conjugates the displayed moment.

Here is the conductor check. Both Weierstrass equations have discriminant $-432D^2$, where $D$ here denotes the coefficient $225$ or $25$. Over $K$ its valuations at 2 and 5 are respectively 4 and 4; at $\delta$ they are respectively 14 and 6 for $A,C$. None is divisible by 12, so no integral change to any minimal model can give good reduction there. All other places away from $p$ are good. The $K$-CM character and its conjugate have the same fixed set of bad prime ideals: the three primes here are individually stable under conjugation and the two-dimensional representation is their sum. At $p$ the unramified CM character acquires conductor exactly $p^k$. Twisting by $\chi$ does not change the old ramification. Thus precisely ideals prime to $30p$ occur. We need only the support to agree: the fixed old conductor exponents can differ. On a positive rational integer $m$ prime to $30p$ one has $\psi_D((m))=\chi_{-3}(m)m$; this is the trivial central character of the CM newform, including the fact that arithmetic square Frobenius at good inert $\ell$ equals $[-\ell]$. In particular the rational factor at 3 in $c_p$ equals one.

For completeness the $L_D(\chi)$ are individually nonnegative. In unitary normalization the automorphic induction of $\psi_D\chi$ to $\mathrm{GL}_2/\mathbf Q$ is cuspidal (its infinity types at the two complex embeddings differ), self-dual and has trivial central character. Indeed $\chi$ is anticyclotomic and trivial on the diagonal rational ideles, including at ramified $p$. The exterior-square $L$-function has a pole at 1. The nonnegativity theorem of Lapid and Rallis, Theorem 1, therefore applies to its central value. The sign on the odd $n$ branch is $+1$ for both curves, as in the signed primitive comparison. The ratio (1) alone would identify the signs only pairwise. [Lapid and Rallis, Annals of Mathematics](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n3-p05.pdf)

Let $\mathcal N_{D,k}$ be the conductor over $\mathbf Q$ of this induced form. Its square root is $b_D p^k$, where $b_D>0$ is fixed (conductor-discriminant formula, $N_K((p)^k)=p^{2k}$). The gamma factor of the weight-two newform gives the exact folded central identity
$$
         L_D(\chi)=2\sum_{(\mathfrak b,30p)=1}
             {\psi_D(\mathfrak b)\chi(\mathfrak b)\over N\mathfrak b}
             \exp\!\left(-{2\pi N\mathfrak b\over b_Dp^k}\right).  \tag{4}
$$
Indeed split its weight-two Mellin integral at the Fricke fixed point $y=1/\sqrt{\mathcal N_{D,k}}$; the two pieces agree by the positive sign, and the upper half is the integral of the convergent Fourier expansion. The exponential in (4) is always that for conductor $p^k$, also when subtracting lower-level character sums.

For an ideal $(z)$ in (4), write $r=z\bar a/(\bar z a)$ at $p$. For $j\ge1$ denote by $I_j$ the condition $r\bmod p^j$ belongs to the norm-one Teichmüller subgroup of order $p+1$. Class number one and the ring class description give, exactly,
$$
 \mathbb E_{\rm unif}\chi((z)/\mathfrak a)
          ={p\over p-1}\mathbf1_{I_k}-{1\over p-1}\mathbf1_{I_{k-1}}.
                                                                    \tag{5}
$$
Indeed the full $p$-group quotient at modulus $p^j$ has order $p^{j-1}$: scalar rational units are killed by $z\mapsto z/\bar z$, and the remaining prime-to-$p$ norm-one part is divided out. The global units are already in that part. Subtract the full orthogonality sums at $k,k-1$ and divide by their difference. Each $I_j$, on vectors prime to $p$, consists of precisely $p+1$ projective lattice directions modulo $p^j$, each a sublattice of additive index $p^j$. Lifting one direction is a single linear congruence in two coordinates: equality of $z/\bar z$ for two $p$-units is exactly equality of their projective scalar classes. Each direction at $j-1$ with nonzero summand in (5) is kept with its own index. Thus (5) concerns the pure wild orbit, with no character of nontrivial tame type inserted.
## Primitive directions and a uniform error estimate

In the sum over nonzero $z\in\mathcal O_K$, divide by the six units to count ideals, and write $z=m z_0$, $m\ge1$ rational and $z_0$ a primitive lattice vector. Exclude $z_0$ meeting any of $2,3,5,p$; then the allowed $m$ are exactly those prime to $30p$. The condition $I_j$ is unchanged along each such rational ray. The sum along it is
$$
 {\psi_D((z_0))\over |z_0|^2}
 \sum_{\substack{m\ge1,\ (m,30p)=1}}
       {\chi_{-3}(m)\over m}
       \exp(-c_D m^2|z_0|^2/p^k),\qquad c_D=2\pi/b_D .             \tag{6}
$$
The inner Dirichlet sum has absolute value $O(\exp(-c_D|z_0|^2/p^k))$, uniformly in $p$: by inclusion–exclusion over $2,5,p$ its coefficient sequence has uniformly bounded partial sums, and the positive function $e^{-tm^2}/m$ decreases. Thus the cost of this **entire** primitive direction is $O(|z_0|^{-1}e^{-c_D|z_0|^2/p^k})$. Combining all multiples before estimating is essential. For fixed $z_0$ the sum approaches $L(1,\chi_{-3})\prod_{s\mid30p}(1-\chi_{-3}(s)/s)$, with uniform error tending to zero as $p^k\to\infty$; truncate the uniformly bounded-tail Dirichlet sum before letting $p^k$ grow.

The exact rational directions have $r^{p+1}=1$ in $K$; its only roots of unity are $\mu_6$. Since $6\mid p+1$, the possible ratios $z/a$ on these rays are precisely $\mu_6\mathbf Q^\times$ or $\delta\mu_6\mathbf Q^\times$. To see this, the map $u\mapsto u/\bar u$ on $\mu_6$ has image $\mu_3$, and $\delta/\bar\delta=-1$. The second family has odd valuation at $\delta$, because $a$ is a unit there and rational valuations are even there. An integral representative is consequently excluded by the actual bad factor at 3. In the first family primitiveness of $a$ leaves exactly its six unit translates as primitive vectors. Equations (4) and (6) on them give the main term in (3). These exact directions satisfy both conditions in (5).

Here are bounds for all other primitive vectors. In any of the $p+1$ additive sublattices for $I_j$, the number of primitive $\mathcal O_K$-lattice vectors with $|z|\le R$ is $O(1+R^2/p^j)$. If the second successive minimum exceeds $R$, there is only one rational line and it contains at most two primitive vectors. Otherwise the usual two-dimensional reduced lattice basis bound is $O(R^2/(\lambda_1\lambda_2))=O(R^2/p^j)$, since $R\ge\lambda_2$ and $\lambda_1\lambda_2$ is comparable to the covolume. All constants are absolute for our fixed planar metric.

For any vector retained after removing the exact rational directions the nonzero algebraic integer
$$
          (z\bar a)^{p+1}-(\bar z a)^{p+1}
$$
is divisible by $p^j$ in $\mathcal O_K$. Its complex absolute value is at least $p^j$, since the absolute value of a nonzero algebraic integer in this imaginary quadratic field is at least one. Thus $|z|\ge (p^j/2)^{1/(p+1)}/|a|$. Integrating the preceding count against the decreasing weight $R^{-1}e^{-c_D R^2/p^k}$ bounds all remaining contributions for $I_j$ by
$$
       O_{D,a}\!\left((p+1)p^{-j/(p+1)}+(p+1)p^{k/2-j}\right).
                                                                    \tag{7}
$$
Indeed the constant part of the count starts only at this lower length, and the area part contributes $O(p^{k/2-j})$ per sublattice. This also handles primitive vectors very close to a rational direction in the $p$-adic topology without treating them as exactly rational. Apply (7) with $j=k,k-1$ and (5). It tends to zero for fixed $p$ and $k\to\infty$. Uniformly for $n=k-1\ge(1+\epsilon)p$, $p^{1-n/(p+1)}\to0$ and $p^{2-k/2}\to0$. This proves (3).

## Independent Poisson factors and the actual marked quotient

For a fixed finite list $S$ of splitting rational primes as above, let $z_\ell(\chi)=\chi(\mathfrak l)$. By (3), after normalizing by its case $\mathfrak a=(1)$, the image of $\nu_D$ under $\chi\mapsto(z_\ell)_{\ell\in S}$ converges weakly to the product of the Poisson measures whose moments are
$$
   \int z_\ell^{-e}\,dP_{D,\ell}
      =\begin{cases}
        (\psi_D(\mathfrak l)/\ell)^e,&e\ge0,\\
        \overline{(\psi_D(\mathfrak l)/\ell)}^{\, -e},&e<0 .
       \end{cases}                                                   \tag{8}
$$
In fact the Fourier coefficients of the asserted product are (3) for all integral vectors, and trigonometric polynomials are dense among continuous functions of these finitely many unit-circle variables. The same proof gives the uniform limit in the specified depth range. The density on each circle is strictly positive and continuous, since its Poisson parameter has modulus $\ell^{-1/2}<1$.

The curves are the two cubic twists with coefficient ratio $225/25=3^2$: over $K(\sqrt[3]3)$ the isomorphism is $(x,y)\mapsto((\sqrt[3]3)^2x,3y)$. Thus the two parameters in (8) differ by a primitive cube root of unity whenever $\ell$ splits in $K$ and its Frobenius in $K(\sqrt[3]3)/K$ is nontrivial. These rational primes have positive density by Chebotarev (the two order-three elements of the Galois closure); their reciprocal sum diverges. The extension is genuinely cubic because $v_\delta(3)=2$. For each such prime the absolute difference of the two first Fourier moments is $\sqrt{3/\ell}$. If $H_\ell=\int\sqrt{dP_{A,\ell}\,dP_{C,\ell}}$, the factorization of the difference of densities into the difference and sum of their square roots, followed by Cauchy–Schwarz and $|z|=1$, gives
$$
        {3\over\ell}\le 4(1-H_\ell^2)\le 8(1-H_\ell).
                                                                    \tag{9}
$$

For any finite rectangular partition of the torus by continuity sets, Cauchy–Schwarz on the preimage of each cell $D$ gives
$$
  \sum_{\chi}\sqrt{\nu_A(\chi)\nu_C(\chi)}
       \ \le\ \sum_D\sqrt{\nu_A(z^{-1}D)\nu_C(z^{-1}D)}.
$$
Take the limit superior using weak convergence, then refine the partition. The continuous limiting densities make the right side converge to the integral of their geometric mean, which is exactly $\prod_{\ell\in S}H_\ell$. Let $S$ grow among the primes in (9). Its product tends to zero, proving (2) for both limits.

In particular (1) gives the exact identities
$$
 \mathbb E_{\nu_C}|\Theta_p|^2=D_0{\sum L_A\over\sum L_C},\qquad
 \mathbb E_{\nu_C}|\Theta_p|
       =\left(D_0{\sum L_A\over\sum L_C}\right)^{1/2}
                       \sum_{\chi}\sqrt{\nu_A(\chi)\nu_C(\chi)}.     \tag{10}
$$
The ratio of the unweighted sums tends to one by (3). Hence the first absolute moment tends to zero and the second moment tends to $D_0>0$. For a fixed $M>0$ use (10) and Markov's inequality under $\nu_C$; under $\nu_A$ the mass of $|\Theta_p|\le M$ is at most $M\,\mathbb E_{\nu_C}|\Theta_p|/\mathbb E_{\nu_C}|\Theta_p|^2$. This proves the stated concentration. In fact for each fixed finite open box of Artin phases the same extremal conclusions hold inside that box: it has positive limiting mass under both projected distributions, while the respective exceptional sets have mass tending to zero.

If the actual marked point $U_n$ equals a sum $\sum_i a_i\sigma_i U'_n$ in the rational point lattice with $a_i\in K$, its $\chi$-component is $\Theta_p(\chi)=\sum_i a_i\chi(\sigma_i)$ at every primitive character. Thus its supremum is at most $\sum_i|a_i|$. The reference component is nonzero here by the actual point comparison. For its $j$-th canonical inverse the component is $\Theta_p(\chi)/(\chi(\gamma)-1)^j$, whose absolute value is at least $2^{-j}|\Theta_p(\chi)|$. This proves the claimed unboundedness for each fixed $j$, regardless of the chosen Galois translates or a fixed old clearing. A prescribed fixed finite alphabet and a bounded number of terms are excluded as a special case. Full Mordell–Weil integrality only bounds the denominators of the point. It does not supply such a bound on the coefficients of its expressions in translates. Thus (2) distinguishes the original primitive numerator from all uniformly bounded combinations, while the question whether the first canonical inverse is nonintegral for infinitely many study primes remains open. [The exact integral lattice and its first canonical denominator](../notes/2026-12-11-canonical-integral-differences-in-the-full-odd-ring-class-point-lattice-and-their-first-unbounded-denominator.md)

## A uniform bound on the cost of representing the original points

There are positive absolute constants $c_1,c_2$, depending at most on the fixed curves and embeddings, with the following consequence. Set
$$
        E=\left({n\over p+1}-1\right)\log p.
$$
For all sufficiently large $E$,
$$
 \begin{split}
   \sum_\chi\sqrt{\nu_A(\chi)\nu_C(\chi)}
      &\le(\log E)^{-1/4+o(1)},\\
   \max_\chi|\Theta_p(\chi)|,\quad
   \max_{\chi}|\Theta_p(\chi)|^{-1}
      &\ge \exp(c_1\sqrt E/\log E).
 \end{split}                                                       \tag{11}
$$
The reciprocal maximum allows $+\infty$ for a zero; the reference $C$ has already been retained throughout. In particular every representation of the $j$-th canonical inverse as in the preceding paragraph has coefficient sum at least $2^{-j}\exp(c_1\sqrt E/\log E)$. For fixed $p$ this excludes any fixed polynomial in the layer index $n$ as an upper bound for that sum. The variable in this last comparison is $n$, while the extension degree is $p^n$.

We record the dependence of (3) on the test. Before normalizing by the empty test, its absolute error is
$$
 O\!\left(|a|e^{-E}+p^{\,2-k/2}+p^{-k/2}\right),                  \tag{12}
$$
with constant independent of $a,p,n$ on the displayed support. The only $a$-dependence in (7) is the factor $|a|$ from its lower length. On an exact rational ray the error in the inner sum of (6) is $O(|a|p^{-k/2})$: partial summation with the bounded sums of $\chi_{-3}(m)\mathbf1_{(m,30p)=1}$ uses the test $(1-e^{-tm^2})/m$ of total variation $O(\sqrt t)$, as follows by rescaling its fixed differentiable profile. Multiplication by $|\psi_D((a))|/|a|^2=1/|a|$ proves (12). The same bound holds after normalization because $c_p$ stays bounded away from zero.

Take $X=c_2E$ for a sufficiently small fixed $c_2$, and use all the splitting nontrivial-cubic primes $\ell\le X$ away from $30$. Write $a_\ell=\psi_A(\mathfrak l)/\ell$, $c_\ell=\psi_C(\mathfrak l)/\ell$. Any product of the degree-at-most-two trigonometric tests below uses $|a|\le\prod_{\ell\le X}\ell\le\exp(O(X))$ for every Fourier monomial, and its Fourier coefficient sum is at most $\exp(O(X))$. This follows from the elementary Chebyshev bound and the uniform bounds on the single-factor coefficients. Consequently (12) replaces the weighted average of each entire test by its product of Poisson integrals with absolute error $O(e^{-E/2})$, decreasing $c_2$ if necessary. Here the other two powers of $p$ in (12) are also $O(e^{-E})$ for $E$ large.

For the first estimate set $h_\ell(z)=\operatorname{Re}((a_\ell-c_\ell)z)$. The polynomials $1\mp h_\ell+h_\ell^2/2$ are positive, and their product when evaluated at the same $z$ equals $1+h_\ell^4/4$. Under the two measures use respectively the minus and the plus sign. Equation (8) gives the respective means of $h_\ell$ as $3/(2\ell),-3/(2\ell)$ and, for both, the mean of $h_\ell^2$ as $3/(2\ell)+O(\ell^{-2})$. Thus each signed factor has its appropriate mean $1-3/(4\ell)+O(\ell^{-2})$. Apply Cauchy–Schwarz to the two products on the finite character set. Because their product is at least one pointwise, the affinity is bounded by the geometric mean of their two weighted averages. The rational primes in the nontrivial order-three Frobenius class have density $1/3$, so partial summation of Chebotarev gives
$\sum_{\ell\le X}1/\ell=(1/3+o(1))\log\log X$ on this set. This gives the first line of (11).

For the extreme values use the single test
$$
          G(z)=\prod_{\ell\le X}
            \left(1+\operatorname{Re}((a_\ell/|a_\ell|)z_\ell)\right)
                 \ge0
$$
over the same set. Its two product means are $\prod_\ell(1+\ell^{-1/2})$ and $\prod_\ell(1-\ell^{-1/2}/2)$. The latter is at least $\exp(-O(\sqrt X))$, so the absolute approximate-moment error just proved is negligible relative to each product. The ratio of these two weighted averages gives a lower bound for $\max_\chi \nu_A(\chi)/\nu_C(\chi)$. On this fixed Chebotarev set, partial summation gives $\sum_{\ell\le X}\ell^{-1/2}\sim(2/3)\sqrt X/\log X$. Hence the ratio is at least $\exp((1+o(1))\sqrt X/\log X)$. Interchanging $A,C$ gives the reciprocal bound; alternatively use the pointwise inequality with (1), which also covers numerator zeros. Equation (10) keeps the two total masses comparable. Taking square roots and reducing $c_1>0$ proves (11). The estimates use the original positive distributions and no lower bound for any individual reference central value.
