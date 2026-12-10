# Primitive dihedral characters of the original isogeny fibre in the fixed Jacobian of $X_0(p)$

Let $E/\mathbf Q$ be non-CM, $p>37$, with full nonsplit Cartan normalizer on $E[p]$. Put $n=p+1$, $F=\mathbf Q(\mathbf P E[p])$ and $K=F^{R}$, where $R=\langle r\rangle$ is the cyclic rotation subgroup of order $n$ in $\operatorname{Gal}(F/\mathbf Q)$. The elements of $\mathbf P E[p]$ are the lines in $E[p]$. For a line $A$ put $P_A=(E,A)\in X_0(p)(F)$. These $n$ points are distinct: every geometric automorphism of the non-CM $E$ is a sign and fixes every line. They form a regular $R$-orbit.

Write $\omega(d)$ for the number of distinct prime divisors. Define

$$
 \mathcal D(n)=\{d\mid n:\ d>(1600/7)\,2^{\omega(d)}\}.

$$
For every $d\in\mathcal D(n)$, the rational Mordell–Weil span of the original divisors $P_{r^i A}-P_A$ in $J_0(p)(F)$ contains the full rational $R$-character of exact order $d$, of dimension $\varphi(d)$. It is represented by the explicit point

$$
 D_{A,d}=\prod_{\ell\mid d,\ \ell\ {\rm prime}}(1-r^{d/\ell})
           \sum_{v=0}^{n/d-1}[P_{r^{dv}A}].

$$
This divisor has degree zero; its class has infinite order and lies in $J_0(p)(F^{\langle r^d\rangle})$. Its trace to every subextension corresponding to a proper divisor of $d$ vanishes. If $\tau_A$ is the reflection stabilizing $A$, the subfield $F^{\langle r^d,\tau_A\rangle}$ has degree $d$ over $\mathbf Q$, and the span above contributes $\varphi(d)/2$ to its rank. In particular

$$
 \operatorname{rank}J_0(p)(F)\ge \sum_{d\in\mathcal D(n)}\varphi(d),
 \qquad
 \operatorname{rank}J_0(p)(\mathbf Q(P_A))\ge
           \tfrac12\sum_{d\in\mathcal D(n)}\varphi(d).

$$
This conclusion has no auxiliary-prime, height, discriminant, class-number or denominator condition. All $d\ge7320$ satisfy the numerical inequality. The first lower bound is therefore $p+1-O(1)$, with an absolute implied constant.

## 1. A single actual inertia element acts quadratically on all torsion

Fix inertia $I_p$ in $G_{\mathbf Q_p}$ and let $\chi$ be its $p$-adic cyclotomic character. For the original residual representation, inertia lies in the nonsplit Cartan with index $1$ or $3$. This is the local conclusion in Le Fourn–Lemos, *Residual Galois representations of elliptic curves with image contained in the normaliser of a nonsplit Cartan*, Appendix B, proof of Proposition 1.4, pp. 769–770 ([paper](https://doi.org/10.2140/ant.2021.15.747)). Thus its projective image is $R^c$ for $c\mid3$. The quotient of $R^c$ by the image of $I_p\cap\ker\chi$ is simultaneously a quotient of this cyclic group and of a subgroup of $\mathbf Z_p^\times$ arising as the cyclotomic image of inertia. The latter is all $\mathbf Z_p^\times$, whose prime-to-$p$ finite quotients have order dividing $p-1$. Therefore the quotient order divides $\gcd(n/c,p-1)\le2$. The image of $I_p\cap\ker\chi$ is $R^a$, where $a\in\{1,2,3,6\}$. Choose $s\in I_p\cap\ker\chi$ projecting to $r^a$.

For each finite torsion level $N$, the inertia module $J_0(p)[N]$ has a filtration with inertia cyclotomic on the submodule and trivial on the quotient. Indeed $J_0(p)$ at $p$ has purely toric reduction. Baker–Ribet, *Galois theory and torsion points on curves*, Theorem 3.2(2), Definition 3 and Section 5, Fact 1 give precisely this assertion for every $N$, including its $p$-primary part ([paper](https://jtnb.centre-mersenne.org/item/JTNB_2003__15_1_11_0.pdf)). Inertia fixes all prime-to-$p$ roots of unity, and $s$ fixes all $p$-power roots of unity. Thus $s-1$ maps the whole module into the submodule and kills that submodule. In particular

$$
                        (s-1)^2 J_0(p)(\overline{\mathbf Q})_{\rm tors}=0.

$$

## 2. A sparse divisor supported on the specified fibre

Write $S=\sum_{v=0}^{n/d-1}r^{dv}P_A$, so $r^d S=S$. The $d$ translates $r^i S$, $0\le i<d$, have disjoint supports. In applying the product defining $D_{A,d}$, the subset sums of the exponents $d/\ell$ are distinct modulo $d$: to distinguish two subsets, choose a prime $\ell$ in their symmetric difference and reduce modulo $\ell^{v_\ell(d)}$. Every other summand vanishes modulo that prime power. Hence the coefficients on the resulting cosets are $+1$ and $-1$, half of each. The positive and negative parts each have degree $2^{\omega(d)-1}n/d$.

In the rational permutation module of this fibre the $R$-span of $D_{A,d}$ is the rational simple constituent $\mathbf Q(\zeta_d)$. The sum producing $S$ keeps the characters of order dividing $d$. The factor $1-r^{d/\ell}$ removes precisely those of order dividing $d/\ell$ within this group. Thus exactly the primitive $d$-characters remain, each once in the regular permutation module. In particular $(s-1)^2D_{A,d}$ is a nonzero divisor: on a primitive character $s$ acts as $\zeta_d^a$ up to a power prime to $d$, and $d>a$.

If the divisor class of $D_{A,d}$ were torsion, Section 1 would make $(s-1)^2D_{A,d}$ principal. Its positive part has degree at most

$$
       4\cdot 2^{\omega(d)-1}n/d=2^{\omega(d)+1}n/d.

$$
A nonzero principal divisor gives a nonconstant rational function of that degree or smaller. Abramovich's complex gonality bound is $\operatorname{gon}_{\mathbf C}X_0(p)\ge 7n/800$, by Theorem 0.1 with index $p+1$ ([paper](https://arxiv.org/pdf/alg-geom/9609012)). The defining strict inequality for $\mathcal D(n)$ gives the contradiction. Consequently the image of the simple rational module in $J_0(p)(F)\otimes\mathbf Q$ is nonzero and hence injective. The norm for every proper quotient of the cyclic character group kills the divisor already in the group ring modulo $r^d-1$, proving the trace assertion.

The group-ring projector of exact order $d$ is invariant under inversion, and $\tau_A P_A=P_A$. Thus $\tau_A$ preserves the rational simple summand and acts semilinearly by conjugation on its $\mathbf Q(\zeta_d)$-scalars. Since $d>2$, $r-r^{-1}$ is invertible on this summand and exchanges the two signs; each has dimension $\varphi(d)/2$. Taking fixed vectors after tensoring with $\mathbf Q$ is the same as tensoring the group of fixed points with $\mathbf Q$, by the finite-group norm. Distinct orders give independent summands. For the numerical cutoff, when $\omega(d)\le5$ use $2^{\omega(d)}\le32$. If $\omega(d)\ge6$, the ratio $d/2^{\omega(d)}$ is at least $2\cdot3\cdot5\cdot7\cdot11\cdot13/64>1600/7$; further distinct primes and additional powers only increase it. This proves the claimed cutoff. The identity $\sum_{d\mid n}\varphi(d)=n$ gives the asserted absolute error, for instance at most $\sum_{d<7320}\varphi(d)$.

## 3. Consequence on the original full-level twist

Put $b=n/2$, $H=C^1/\{\pm I\}$ and $X=X_E(p)$, the symplectic full-level twist with $P=(E,\mathrm{id})\in X(\mathbf Q)$. The cyclic group $H$ of order $b$ acts over $K$ by precomposition of markings; projectively it is $R^2$. Choose a generator $h$ corresponding to $r^2$; either inverse convention gives the same character orders. Put $Z=[hP]-[P]$ and $J=\operatorname{Jac}(X)$. For $m\mid b$, write $f_m=b e_m$ for the integral group-ring multiple of the rational projector onto exact $H$-order $m$. It is rational over $\mathbf Q$, since the two Galois actions on $H$ are identity and inversion and $e_m$ is inversion-invariant. Its integrality follows by Möbius inversion of the subgroup averages.

Let $\mathcal H=\{m\mid b:2m\in\mathcal D(n)\}$. For every $m\in\mathcal H$, $Z_m=f_m Z$ has infinite order in $J(K)$. Indeed the actual map $\pi_A:X\to X_0(p)$, taking a marking $\phi:E[p]\to E'[p]$ to $(E',\phi(A))$, is defined over $\mathbf Q(P_A)\subset F$. It takes the orbit of $P$ under $h$ to $P_{r^{\pm2i}A}$. Work in degree zero by subtracting the fixed rational cusp $\infty$ from the individual $P_{r^iA}$. The exact-$2m$ component established in Section 2 is nonzero in the cyclic span of $P_A-\infty$; it is therefore nonzero on this cyclic generator. On it the restriction to $r^2$ has exact order $m$, so the operator representing $\pi_{A,*}Z_m$ has scalar factors $b$ and $\zeta_m^{\pm u}-1$, with $(u,m)=1$. Both are nonzero. Thus its source $Z_m$ also has infinite order. The same proof for any specified $g=h^v$, including the signed CM element of order two or three, gives a nonzero class $f_m([gP]-[P])$ for every such $m$ with $m\nmid v$.

For completeness the resulting rank bounds are

$$
 \min\{\operatorname{rank}J(\mathbf Q),
             \operatorname{rank}J^{(K)}(\mathbf Q)\}
       \ \ge\ \tfrac12\sum_{m\in\mathcal H}\varphi(m),\qquad
 \operatorname{rank}J(F)\ \ge\ (p-1)\sum_{m\in\mathcal H}\varphi(m),

$$
where $J^{(K)}$ is the quadratic twist by the sign automorphism. Each $Z_m$ generates a copy of $\mathbf Q(\zeta_m)$ under $H$ inside $J(K)\otimes\mathbf Q$. The nontrivial conjugation of $K$ sends $Z_m$ to $-h^{-1}Z_m$; the $H$-span is stable and $h-h^{-1}$ exchanges its two signs invertibly. Distinct $H$-orders are independent. This proves the first bound and gives the separate rank $\varphi(m)/2$ on each of the two signs of the rational abelian subvariety $f_m J$.

For the second bound the full deck group $G=\operatorname{PSL}_2(\mathbf F_p)$ acts on $J(F)$. Arithmetic Galois acts on deck transformations by conjugation by its projective matrix. For $k\in H$ let $\tau_k\in\operatorname{Gal}(F/K)$ have projective class $k$, and let $R_k=k^{-1}\tau_k$ on $J(F)\otimes\mathbf Q$. These operators form a commuting right $H$-action centralizing $G$. On the $K$-rational $H$-orbit of $Z_m$, $R_k$ is $k^{-1}$. Thus the $G$-span $W_m$ of $Z_m$ is killed by $\Phi_m(R_h)$, and is a vector space over $\mathbf Q(\zeta_m)$ with linear $G$-action. This action is nontrivial: $1+h+\cdots+h^{b-1}$ kills $Z_m$ and a trivial action would give $bZ_m=0$. Since the elementary unipotents generate $G$, an element of order $p$ acts nontrivially on $W_m$. Its rational cyclotomic factor $\Phi_p$ remains irreducible over $\mathbf Q(\zeta_m)$, as $(m,p)=1$, and hence $\dim_{\mathbf Q}W_m\ge(p-1)\varphi(m)$. For different $m$ the $W_m$ lie in the distinct exact-order eigensummands of the **right** $H$-action. This gives the sum. Since every $m\ge3660$ is admitted, that sum is $b-O(1)$.

These statements force free points on specified original fibres and rational character components. They do not assert indivisibility modulo $p$. The cuspidal Tate pairing in the separate good-fibre result detects such indivisibility for its weights and in particular supplies its independent finite $p=131$ conclusion. No upper bound for the Mordell–Weil ranks occurring here is known from this argument.


## 4. Isogeny of the two rational sign factors and comparison with older Hecke arguments

For every $m>2$, on the entire abelian variety $A_m=f_mJ$, the $K$-endomorphism $h-h^{-1}$ is an isogeny: $X-X^{-1}$ is coprime to $\Phi_m(X)$, so it is invertible in $\operatorname{End}^0(A_m)$. The nontrivial automorphism of $K/\mathbf Q$ negates this endomorphism. By quadratic twisting it descends to a $\mathbf Q$-isogeny $A_m\to A_m^{(K)}$. In particular their rational ranks are equal. The two eigenspaces inside $A_m(K)$ are distinct rational vector spaces, but their lower bounds are linked by this isogeny; they are not independent nonvanishing requirements on unrelated abelian varieties. The same clarification applies to the [cuspidal Tate-pairing rank theorem](R2119-a-cuspidal-tate-pairing-and-mordell-weil-ranks-on-the-actual-full-level-twist.md).

The comparison with fixed-level Hecke orbits has to retain its hypotheses. Those results vary a good Hecke prime $\ell$ on one fixed modular curve and a fixed point. Here the varying prime $p$ is itself the level, and the divisors consist of different cyclic subgroups on the same original elliptic curve. We used the explicit character projector, inertia at that level, and gonality, without invoking a general independence assertion for Hecke neighbors. In particular Poonen's correction, *Spans of Hecke points on modular curves*, Math. Res. Lett. 8 (2001), pp. 767–768, makes the fixed-level rank alternative depend on whether the Hecke image $\tau_\ell x$ is torsion, rather than whether $x$ is torsion ([primary paper](https://www.intlpress.com/site/pub/files/_fulltext/journals/mrl/2001/0008/0006/MRL-2001-0008-0006-a006.pdf)). None of the ranks above relies on the uncorrected alternative.
