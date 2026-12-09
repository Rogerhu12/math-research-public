# The first derivative on the reverse Katz branch as a measure of logarithms of the original Robert function

**已证明的中间结论；两个原目标均未完成。**

Put $K=\mathbb Q(i)$, $\mathcal O=\mathbb Z[i]$, $L=1+i$, $\lambda=L^3$ and $d=137$ or $219$. Let $E_1:y^2=x^3-x$ have lattice $\Gamma=\Omega\mathcal O$ and differential $dz=dx/(2y)$, with the positive real period as in [the original first-division formula](R6-first-division-moment-formula.md). Set $f=d\bar\lambda$. For $b\in\mathcal O/d$ put $t_b=1+\bar\lambda b$, $P_b=\Omega t_b/f\bmod\Gamma$, and $\epsilon_b=(Nt_b/d)$, extended by zero off the units. Define

$$

 g_d(Z)=\prod_{\epsilon_b\ne0}
           \left(\frac{x(Z+P_b)}{x(P_b)}\right)^{\epsilon_b}.

$$

It is an algebraic rational function on this fixed model of $E_1$, defined over the fixed number field of the old marks, with $g_d(O)=1$ and $D\log g_d=f_d$, where $D=d/dz$ and $f_d$ is the actual original row. The points in its divisor have odd part of order greater than one. We use the complex lattice to mark algebraic torsion and a compatible embedding of its algebraic coordinate field in $\mathbb C_p$ throughout.

Let $p>5$ be a sufficiently large prime, $p=\pi\bar\pi$, prime to $2d$, with primary $\pi$ generating the connected prime at the chosen embedding. The conjugate primary $\bar\pi$ is a $p$-adic unit. Let $\delta=(p/d)$ and let $\lambda_I$ be the differential scalar of the integral Igusa isomorphism $\theta:\widehat{\mathbb G}_m\longrightarrow\widehat E_1$, so $\theta^*dz=\lambda_I\,dX/(1+X)$. The period choices on $E_d$ are $\Omega_d=\Omega/\sqrt d$ and $\lambda_{I,d}=\lambda_I/\sqrt d$. Use the branch of $\log_p$ zero on $p$ and on roots of unity. All point evaluations in the construction below are units. Write $W$ for the completed maximal unramified integer ring at the chosen prime, $U=\mathbb Z_p^\times$, and $\langle y\rangle=y/\omega(y)$ for $y\in U$.

The Hecke character $\psi_d$ takes $(t)$, with $t$ primary and prime to $f$, to $(Nt/d)t$. Write $\psi_d^*$ for the conjugate character and its $p$-adic avatar at this embedding. It is the character of $E_d[\bar\pi^\infty]$ under the identification of the conjugate completion with $\mathbb Q_p$. Write $\mathcal K_d$ for the ordinary Katz measure for the connected CM type, at tame modulus $(f)$. We specify the absolute normalization used below by

$$

 \mathcal K_d\!\left(\psi_d^k(\eta\circ\psi_d^*)\right)
 =\left(\frac{\lambda_I}{\Omega}\right)^k(k-1)!
 \left(1-\frac{(\delta\pi)^k\eta(\delta\bar\pi)}p\right)
 L_{(f)\bar{\mathfrak p}}
 \left(\psi_d^{-k}(\eta^{-1}\circ\psi_d^*),0\right).                       \tag{1}

$$

Here $k\ge1$, $\mathfrak p=(\pi)$, $\bar{\mathfrak p}=(\bar\pi)$, and $\eta$ is any finite order character of $U$. Its tame Teichmüller part is included. The ratio of periods in (1) is the usual period notation for the algebraic critical value followed by the chosen $p$-adic embedding. It equals $\lambda_{I,d}/\Omega_d$ in this notation. Formula (1) is the unramified-$\mathfrak p$ case of the Katz interpolation law. In [Bannai–Kobayashi, Theorem 3.11, (39)–(40)](https://arxiv.org/pdf/math/0610163) the Gauss sum and local unramified twist are those at the **first** place. Here $\eta\circ\psi_d^*$ is unramified at that place, with Frobenius value $\eta(\delta\bar\pi)$, so its local conductor exponent is zero and its Gauss factor is $1$. At the second place the Euler factor is omitted in $L_{(f)\bar{\mathfrak p}}$, including for the trivial character. Equivalently one can use Katz's measure with both primes deleted and restore the unramified factor at the first place. The local additive character there has conductor zero. For independent local conductor exponents one can use the separate local factor $L(0,\chi_{\mathfrak p})/(\epsilon(0,\chi_{\mathfrak p})L(1,\chi_{\mathfrak p}^{-1}))$ in [the interpolation formula of Katz–Hida–Tilouine, as recalled by Castella, §2.1, Theorem 2.1.1](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf). At the first place this restores exactly the Euler factor in (1), even when the second local character is ramified. The conventions use the Néron complex period $\Omega_d$. In the ray-generator convention $\mathfrak f\Omega_{\rm ray}=\Omega_d\mathcal O$, one may take $\Omega_{\rm ray}=\Omega_d/f$ and remove $f^k$ on this interpolation family. This is translation by $f^{-1}$ on the first local unit variable, leaving the purely second-variable branch unchanged. In particular it does not alter its order at the origin.

Our sign convention in (1) is explicit. On this family, after the displayed change of ray period, let $\tau_{-1,1}$ be the ray element with first local unit $-1$, second local unit $1$, and trivial old component. Relative to the printed measure in Bannai–Kobayashi, we use $-(\tau_{-1,1})_*$: its factor $-(-1)^k$ cancels their $(-1)^{k-1}$ at $l=0$. On the entire reverse branch this changes the printed Bannai–Kobayashi value by the constant $-1$. All signs below refer to (1); neither the order nor the nonvanishing criterion depends on this constant. This statement concerns the family in (1), without dropping Gauss factors for characters ramified at the first place.

Define the genuine reverse branch by

$$

 B_d(s)=\mathcal K_d\!\left(\psi_d^*\langle\psi_d^*\rangle^{s-1}\right),
 \qquad s\in\mathbb Z_p .

$$

At any finite level set $S_n=\Omega/\bar\pi^n\bmod\Gamma\in E_1[\bar\pi^n]$, with $S_0=O$. There is a bounded $pW$-valued measure on the full additive $\mathbb Z_p$ given by

$$

 \mathcal U_d(a+p^n\mathbb Z_p)=\delta^n\log_p g_d(aS_n).                    \tag{2}

$$

With the above choices the complete branch and its first derivative satisfy

$$

 \begin{split}
 B_d(s)&=\frac{\langle\bar f\rangle^{1-s}}{4\bar f}
 \left(1-\frac{\delta}{\pi}\langle\bar\pi\rangle^{s-1}\right)
 \int_U y^{-1}\langle y\rangle^{1-s}\,d\mathcal U_d(y),\\
 B_d(1)&=0,\qquad
 B_d'(1)=-\frac{1-\delta/\pi}{4d\lambda}
       \int_U\frac{\log_p y}{y}\,d\mathcal U_d(y).                          \tag{3}
 \end{split}

$$

For each of the two original curves,

$$

 \operatorname{ord}_{s=1} B_d(s)
 \ \ge\ 1+\operatorname{corank}_{\mathbb Z_p}
                 \Sha(E_d/\mathbb Q)[p^\infty].                              \tag{4}

$$

Consequently a nonzero value of the integral in (3), at any finite valuation, implies finiteness of the original usual primary group. The two signs and the factor $4$ in (3) use $g_d$ itself. Passing to a square root of this function would change this normalization.

## The unit measure

The zeros and poles of $x$ on $E_1$ give $\operatorname{div}x=2[T_0]-2[O]$, with $T_0=\Omega L/2$. For every marked $P_b$ the point $T_0-P_b$ is another mark of the same weight. Indeed, modulo $\bar\lambda$ its numerator is $1$, since $fL/2\equiv2\bmod\bar\lambda$ for odd $d$, and modulo $d$ its numerator is $-t_b$. This proves $g_d(-Z)=g_d(Z)^{-1}$ by its divisor and its normalization. Multiplication by $\pi$ or $\bar\pi$ permutes the marks and multiplies their weights by $\delta$. Both fix $T_0$. Comparing divisors, then evaluating at $O$ and pairing $V$ with $-V$ in the odd kernel, gives

$$

 \prod_{V\in E_1[\alpha]}g_d(Z+V)=g_d(\alpha Z)^\delta,\qquad
                   \alpha=\pi,\bar\pi.                                       \tag{5}

$$

Every argument $aS_n$ has $p$-power order. It reduces to a point of $p$-power order and stays disjoint from the divisor at all good primes in question. The old torsion extends over the integers: its support, its nonzero values $x(P_b)$ and the fixed coefficients require excluding at most finitely many primes. The étale subgroup $E_1[\bar\pi^n]$ is defined over an unramified local extension. Thus $g_d(aS_n)$ is an unramified local unit and its logarithm belongs to $pW$, uniformly in $n,a$. The $p$ lifts of $a\bmod p^n$ give all the translates of $aS_{n+1}$ by $E_1[\bar\pi]$. Distribution in (5) gives exactly (2), including the coset containing zero and the level-zero total mass. This argument constructs a measure, even when the degree of the unramified field of the evaluations grows with $n$.

## Odd residue classes in the reverse variable

For $n\ge1$ and $r\in(\mathbb Z/p^n)^\times$, write $\Delta_r$ for the function on $U$ given by the indicator of $r^{-1}\bmod p^n$ minus the indicator of $-r^{-1}\bmod p^n$. Put $Z_r=[r/\bar f]S_n$. Here and below $v\in\mathbb Z_p$ acts on $S_n$ by its residue modulo $p^n$. Evaluating $\bar h$ at the chosen embedding is equivalent to evaluating $h$ at the conjugate place and conjugating back; thus multiplication of $Z_r$ by the endomorphism $\pi$ corresponds to multiplication of its integer label by $\bar\pi$ in $\mathbb Z_p$. We show that

$$

 \mathcal K_d(\Delta_r\circ\psi_d^*)=
 \frac{\delta^n}{2}
 \left(\log_p g_d(Z_r)-\frac{\delta}{p}\log_p g_d(\pi Z_r)\right).            \tag{6}

$$

This is a formula for a difference of the two indicated masses. Characters at finite level span all functions on $U/(1+p^n\mathbb Z_p)$ in characteristic zero. Their Fourier coefficients for the first indicator are $\eta(r)$ divided by the order of this finite group. The inverse character in the complex $L$-value in (1) then selects $\bar h\equiv r\bmod\pi^n$, for $h=\psi_d(\mathfrak c)$; the negative indicator similarly selects $-r$. In the term with $\eta(\delta\bar\pi)$ the selected residue is $\delta\bar\pi r$. This uses the full finite unit group, including its tame characters. The finite Fourier identity is used over characteristic zero before taking any limit.

To compute this odd combination, use $k\ge4$ even. Let $S_k(Z)=\sum_{\omega\in\Gamma}(Z+\omega)^{-k}$. These sums converge absolutely. Logarithmically differentiating the divisor of $g_d$, and using the marked involution above, gives

$$

 D^k\log g_d(Z)=2(k-1)!\sum_b\epsilon_b
               \big(S_k(P_b+Z)-S_k(P_b-Z)\big).                              \tag{7}

$$

For example, the derivative of a simple logarithm of order $k$ has sign $(-1)^{k-1}=-1$. The poles of $g_d$ at $-P_b$ therefore enter (7) with positive sign. The identity follows either from the Weierstrass product or by differentiating the partial fraction formula; its constant disappears after the first further derivative.

Every integral ideal prime to $f$ has a unique primary Gaussian generator $t$. As $t$ runs over them, its residue modulo $f$ runs over the primary classes $t_b\bmod f$ with $\epsilon_b\ne0$. The CM generator is $h=\epsilon_b t$. In the odd difference of the two residue conditions and for $k$ even, replacing $h$ by $t$ in $h^{-k}$ replaces the residue-class difference by $\epsilon_b$ times itself. There is no factor from the four choices of Gaussian unit. For fixed $b$, choose $t'_b$ with $\bar\pi^n t'_b\equiv t_b\bmod f$. The solutions to $t\equiv t_b\bmod f$, $\bar t\equiv r\bmod\pi^n$ are

$$

 t=\bar\pi^n t'_b+f a+f\bar\pi^n u,\quad u\in\mathcal O,\qquad
                     a\equiv r/\bar f\bmod p^n,\quad a\in\mathbb Z.

$$

The points $\Omega t'_b/f$ run through precisely the original marked shell, with the weights transported by the factor $\delta^n$. Combining the two congruences, (1) and (7) gives the exact formula

$$

 \mathcal K_d\bigl(\psi_d^k(\Delta_r\circ\psi_d^*)\bigr)=
 \frac{\delta^n}{2}\left(\frac{\lambda_I}{f\bar\pi^n}\right)^k
  \left(D^k\log g_d(Z_r)-
       \frac{\delta\pi^k}{p}D^k\log g_d(\pi Z_r)\right).                      \tag{8}

$$

For the Euler term $\psi_d(\mathfrak p)^k=\pi^k$ and the shift of its residue is $\delta\bar\pi r$. The last factor $\delta$ displayed in (8) follows from the oddness of $D^k\log g_d$ for even $k$. In particular the $1/p$ term in (6) cannot be read off by direct substitution of $k=0$ into (8).

Here is the precise limiting operation. For each fixed $Z$ under consideration, on the connected formal disk write

$$

 H_Z(X)=\log_p g_d(Z+\theta(X)),\qquad \mathcal D=(1+X)d/dX .

$$

The function $H_Z$ is analytic on the open unit disk, and $\mathcal D H_Z$ is a bounded integral power series since $g_d(Z+\theta(X))$ is an integral unit series. Its Amice measure will be denoted by $\mu_Z$. Thus $\lambda_I^kD^k\log g_d(Z)=\int_{\mathbb Z_p} x^{k-1}\,d\mu_Z$ for $k\ge1$. For $k=(p-1)p^j$ the test functions tend uniformly to $\mathbf 1_U(x)/x$. Their integrals are bounded even at $Z=\pi Z_r$. The moment limit at $Z$ is

$$

 H_Z(0)-p^{-1}\sum_{\zeta^p=1} H_Z(\zeta-1)
   =\log_p g_d(Z)-\frac{\delta}{p}\log_p g_d(\pi Z).                         \tag{9}

$$

Indeed subtracting the average over $X\mapsto\zeta(1+X)-1$ is the $U$-projection on the Amice transform. Its application to $H_Z$ is a primitive for the $U$-projection of $\mathcal D H_Z$. It equals the transform of the bounded measure $\mathbf1_U(x)x^{-1}d\mu_Z$, because both primitives have zero average over the same translations and their difference has zero derivative. The image of the $p$ roots under $\theta$ is $E_1[\pi]$, so (5) gives the last equality in (9). Since $f\bar\pi^n\in\mathbb Z_p^\times$, $(f\bar\pi^n)^{-k}\to1$ with $n$ fixed; no such limit of $\lambda_I^k$ is taken separately. The second term of (8), after absorbing the Igusa power into the bounded moment, tends to zero because $v_p(\pi^k/p)=k-1$. On the left, $\psi_d^k$ tends uniformly to $1$ on its compact image in $\mathbb Z_p^\times$. This proves (6) with the local correction surviving precisely through (9).

The test $v\mapsto v\langle v\rangle^{s-1}$ is odd. Its integral at finite depth, followed by the limit, is half the sum of this test at $v=r^{-1}$ times (6). On changing from $r$ to the label $y=r/\bar f$ the test becomes $(\bar f y)^{-1}\langle\bar f y\rangle^{1-s}$. On the second term of (6) the reindexing of the measure by $y\mapsto\bar\pi y$ multiplies the integral by $\bar\pi\langle\bar\pi\rangle^{s-1}$. This proves the first identity of (3) and accounts for both factors of $1/2$. Boundedness permits passage to the limit for any choice of integer representatives and permits differentiation on weight space. Since $1-\delta/\pi\ne0$, the vanishing of $B_d(1)$ in (4) makes the integral of $y^{-1}$ vanish; differentiating therefore gives the second identity of (3).

## Nonvanishing of each finite odd residue

For all sufficiently large split $p$, simultaneously for both fixed $d$, every individual odd difference (6) is nonzero, for all $n\ge1$ and all $r\in(\mathbb Z/p^n)^\times$. Take arithmetic Frobenius $\sigma$ at the connected prime on the unramified local field containing the coordinates. The CM character of $E_1$ is the primary generator character; hence $\sigma$ acts as $[\pi]$ on the old prime-to-$p$ marks and on the entire étale $\bar\pi$-power tower. In particular $\sigma Z_r=[\pi] Z_r$. Because $[\pi]P_b$ permutes the original marks, multiplying their signs by $\delta$, the normalized product defining $g_d$ gives $\sigma(g_d)=g_d^\delta$ as rational functions, including its denominators $x(P_b)$. Thus for the algebraic unit $u=g_d(Z_r)$ the right hand side of (6) is precisely

$$

                  \frac{\delta^n}{2p}\log_p\!\left(\frac{u^p}{\sigma u}\right).       \tag{10}

$$

The local field of the coordinates at this fixed level is finite unramified. If (10) vanishes, $u^p/\sigma u$ is a root of unity, since $u$ is a local unit. In the multiplicative group modulo torsion this says $\sigma[u]=[u]^p$. If $e$ is the local residue degree of a finite unramified field containing these values, $\sigma^e u=u$, whence $[u]^{p^e-1}=1$. It follows that $u$ is a root of unity, also as an algebraic number. The converse follows directly from (10).

Over the fixed number field of definition of $g_d$, take the closed graph in $E_1\times\mathbb G_m$ on its domain of unit values. This is the intersection with $E_1\times\mathbb G_m$ of its projective graph in $E_1\times\mathbb P^1$. The function $g_d$ is nonconstant. For instance the pole at $-P_0$ has coefficient $-2$, and cannot be cancelled by a zero $T_0-P_b$: the latter marks have old numerators congruent to $1$ modulo $\bar\lambda$, whereas the former has numerator congruent to $-1$. A positive-dimensional torsion coset in this irreducible curve would project dominantly to $E_1$. Its connected algebraic subgroup would have dimension one and project onto $E_1$ with finite kernel, hence would be an elliptic curve. Its map to $\mathbb G_m$ is constant. Such a coset is $E_1\times\{\zeta\}$ and cannot be the graph. [Hindry, Inventiones Math. 94 (1988), §4, Theorem 1](https://webusers.imj-prg.fr/~marc.hindry/Conj-Lang.pdf#page=14) consequently gives only finitely many points of this graph for which both coordinates are torsion. The order of $Z_r$ is exactly $p^n$. Excluding the prime divisors of the orders of the first coordinates in the two finite exceptional sets proves the assertion, with a cutoff independent of $n$ and $r$. This controls each signed pair of masses at finite level. The derivative in (3) involves their weighted limit and still requires a separate nonvanishing argument.

## Descent to the usual group

Write $W^*=E_d[\bar\pi^\infty]$ and $K^*_\infty$ for the $\mathbb Z_p$-extension of $K$ unramified outside $\bar{\mathfrak p}$. The restricted Selmer structure on $W^*$ uses the strict condition at $\bar{\mathfrak p}$, the relaxed condition at $\mathfrak p$ and the usual conditions elsewhere. [Agboola, Compositio Math. 143 (2007), (2.6), Proposition 3.2(b), Corollary 3.3 and Remark 3.4](https://web.math.ucsb.edu/~agboola/papers/bisi_compositio_2007.pdf) identifies the order of $B_d$ at $s=1$ with the length at the augmentation prime of the dual restricted Selmer module $X^*$ over $K^*_\infty$. It identifies the coinvariants of $X^*$ with the dual restricted Selmer group over $K$. The choice of a topological generator rescales the derivative parameter by a nonzero number and leaves the order unchanged. Over the augmentation discrete valuation ring, the length bounds below the dimension of the quotient modulo its uniformizer. Hence

$$

 \operatorname{ord}_{s=1} B_d(s)\ge
        \operatorname{corank}\Sigma_{\bar{\mathfrak p}}(K,W^*)
        \ge \operatorname{corank}\operatorname{Sel}(K,W^*)-1 .

$$

For the second bound, the kernel of restriction of the usual Selmer group at $\bar{\mathfrak p}$ lies in the restricted group, and the usual local subgroup at that place has corank one. These inequalities hold before any assumption on the Tate–Shafarevich group or on a regulator.

The general restricted rank comparison and the derived elliptic-unit framework have prior treatments in [the November 12 ordinary Katz and derived-unit source audit](https://api.github.com/repos/Rogerhu12/math-research-public/git/blobs/1afceb3e52c0f79b185c15699072c38dec3f73ca) and [Agboola, On certain special values of the Katz two-variable $p$-adic $L$-function](https://doi.org/10.1007/s40316-026-00273-2), in particular Theorems 7.3 and 9.8 under their stated local hypotheses. The contribution of (2), (3), and (6) here is the explicit inverse-coordinate interpolation on the two specified dyadic-marked functions, including both local factors. The inequality uses the 2007 control result directly. It does not use a nonzero global derived class as a premise.

The $\mathcal O$-rank of $E_d(K)$ is two. Indeed the plus rational part equals $E_d(\mathbb Q)\otimes\mathbb Q$, of rank two, and $i$ interchanges it and the minus part. At odd $p$, restriction identifies $\Sha(E_d/\mathbb Q)[p^\infty]$ with the conjugation invariants over $K$: kernel and cokernel of descent and of its local restriction are killed by $2$. Conjugation interchanges the two Gaussian primary summands, and projection of the invariant part on the $\bar\pi$-summand is an isomorphism. The usual Kummer exact sequence now proves (4). In particular, (3) needs only a first derivative on this branch, in place of the second derivative on the positive branch read by the two original cusp cycles. The first derivative is still a complete weighted limit in the variable $y$. No lower bound for this limit as $p$ varies follows from the nonconstancy of $g_d$, from a single torsion value, or from the injectivity of an ordinary logarithm on an individual algebraic unit.
