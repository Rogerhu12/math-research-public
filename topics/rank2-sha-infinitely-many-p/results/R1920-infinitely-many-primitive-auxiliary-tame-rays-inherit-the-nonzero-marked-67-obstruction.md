# R1920 — Infinitely many primitive auxiliary tame rays inherit the nonzero marked 67 obstruction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-infinitely-many-primitive-auxiliary-tame-rays-inherit-the-nonzero-marked-67-obstruction.md)。以下保留全部证明正文。

# Infinitely many primitive auxiliary tame rays inherit the nonzero marked 67 obstruction

Put $q=67$, fix its split study axis and keep the original conductor-$90$ orbit of the coefficient-$225$ curve. Let $K=\mathbf Q(\sqrt{-3})$. There is a positive-density set of split auxiliary rational primes $\ell$ with a CM generator $\pi_\ell$ satisfying
$$
             \pi_\ell\equiv1\pmod{90\mathcal O_K},\qquad
             \pi_\ell\equiv-1\pmod{67^2\mathcal O_K}.
                                                                    \tag{1}
$$
Indeed the Chinese remainder theorem specifies an invertible class modulo $90\cdot67^2$, and the prime ideal theorem in ray classes supplies positive density over $K$. Degree-two prime ideals have density zero. The congruences respect conjugation and the units do not introduce any ambiguity in the generator congruent to one modulo $90$. In particular $\ell\equiv1\bmod67^2$ and the residue multiplicative group on the axis $E[\pi_\ell]$ has characters of exact order $67$. Each such character is primitive at $\ell$ and trivial on the six rotations.

Choose any finite set of distinct auxiliary primes satisfying (1), a generator $Q_\ell$ of each indicated axis, and any character $\eta_\ell$ of exact order $67$ there. Define the actual marked sums
$$
  G_{\boldsymbol\eta}(P)
     =\sum_{(x_\ell)\in\prod_\ell(\mathcal O_K/\pi_\ell)^\times}
              \prod_\ell\eta_\ell(x_\ell)\,
                 G\left(P+\sum_\ell[x_\ell]Q_\ell\right),
                                                                    \tag{2}
$$
where $G$ is the original six-unit-invariant rational function with its complete old divisor. Sum (2) along the primitive order-$\lambda^{m+1}$ study shell against a character $\chi$ of exact wild order $67^m$ and trivial tame part, and denote the sum by $g_m(\chi,\boldsymbol\eta)$. A factor of six from using representatives for the six rotations can be fixed once throughout. For every finite set of rational primes $S$, every sufficiently high $m$ has a positive valuation of $g_m(\chi,\boldsymbol\eta)$ at a prime outside $S$, for at least one primitive $\chi$ and one embedding. More precisely this holds on every simultaneous cyclotomic conjugacy orbit of the characters obtained by replacing all $\eta_\ell$ by $\eta_\ell^c$ for $c\in\mathbf F_{67}^\times$, as one lets $\chi$ vary. The growing exponent here is at $67$. Each auxiliary character occurs already at its primitive conductor $\ell$.

## Reduction of the whole auxiliary array

For an endomorphism $[d]$ prime to $90$ which permutes the marked old orbit as a set, one has
$$
                 \sum_{T\in E[d]}G(P+T)=d\,G([d]P).
                                                                    \tag{3}
$$
The embedding in the scalar on the right is the one acting on the invariant differential. To check the formula, use the original sum of translated reduced zeta functions and its six-unit projection. For a single reduced zeta function the two sides have the same simple residues and the same antiholomorphic term, since $d\bar d=\#E[d]$. Their difference is a constant elliptic function, zero by oddness after summing over the kernel. Multiplication by $d$ permutes the complete set of old translates and commutes with the six rotations. This proves (3), with the same overall scalar for both sides. In particular (1) suffices.

At the chosen opposite study place, reduce a $67$th root of unity to one. On the complete level-$67^2$ étale grid, inclusion and exclusion of $x_\ell=0$ now turns (2) into
$$
     \left(\prod_{\ell}(\pi_\ell[\pi_\ell]^*-1)\right)G(P)
                  \equiv(-2)^{\#\{\ell\}}G(P)\pmod{\mathfrak m}.
                                                                    \tag{4}
$$
Here each $[\pi_\ell]$ acts as $[-1]$ on this grid, and $G$ is even. The congruence at both study primes in (1) avoids a choice of split embedding in its application to (4). All points in the calculation are disjoint from the old poles: their prime-to-$67$ auxiliary parts have orders coprime to $90$, and their étale study part is nonzero. Reduction is taken in the unramified field of the étale study torsion, enlarged by the auxiliary character values. In particular (4) is a congruence on the *whole* group ring of the second layer, not only a norm congruence.

Write $b$ for the chosen generator of the study isogeny adjusted by its old sixth-root character, so it preserves the complete marking. At the opposite place $b$ is a unit. Choose compatible study points under $[b]$. Applying (3) before summing the auxiliary variables gives the exact distribution
$$
 \sum_{T\in E[b]}G_{\boldsymbol\eta}(P+T)
      = b\left(\prod_\ell\eta_\ell(b)^{-1}\right)
                            G_{\boldsymbol\eta}([b]P).
                                                                    \tag{5}
$$
Together with the primitive wild marking and tame summation this constructs a bounded opposite study measure $F^-_{\boldsymbol\eta}$: after choosing the base-level unit its coefficients at shell $m$ are scaled by $(b\prod_\ell\eta_\ell(b)^{-1})^{-m}$. The primitive shell is stable under these fibres. Changing a base mark replaces this measure by a common nonzero constant and the study marking phase, without changing its derivative of order $58$. The phase is a power of $X$, with $X=1+T$.

For each $c\in\mathbf F_{67}^\times$ use (5) for the tuple $\boldsymbol\eta^c$, and form the product
$$
                    H(T)=\prod_{c=1}^{66} F^-_{\boldsymbol\eta^c}(T).
$$
Choose the level-zero normalization from (5) without additional character scalars. The tame character coefficients are now unramified because the conjugates of $\zeta_{67}$ permute the factors of $H$. The factors $\prod_c\eta_\ell(b)^c$ cancel. Frobenius of the unramified field acts on the auxiliary points by unit multiplications and on their product of characters by the same cancellation. On the study measure the remaining Frobenius acts by a marking phase $X^{c_0}$ for a fixed $c_0\in\mathbf Z_{67}$. The normalization uses the same $K$-rational $G$ as for the original opposite ray, up to a fixed global scalar; choose that original normalization when taking the unramified Frobenius.

Write $H=P_HU_H$ in distinguished-polynomial times unit form. By (4) and (5), the reduction of each *individual* factor modulo $T^{67}$ is a nonzero scalar times the original $F^-$, with the same choice of phase or, equivalently, up to a monomial $X^{c'}$. The [original marked computation](../notes/2026-12-11-an-explicit-nonzero-annular-derivative-and-infinitely-many-exterior-primes-on-the-marked-67-ray.md) gives order two and its logarithmic derivative through index $2+58<67$. Multiplying the individual reductions in the full power-series ring shows that $\deg P_H=132$ and
$$
 \left.(X\partial_X)^{58}\log\overline{U_H}(X-1)\right|_{X=1}
                  =66\cdot57\ne0\quad\text{in }\mathbf F_{67}.       \tag{6}
$$
This argument uses degree $60$ in each original factor. Truncating their product to the second layer would lose the required information.

## Finite support would put its annular reading in the same global unit ideal

Let $F_m=\mathbf Q(\zeta_{67^m})^+$, $L_m=KF_m$, and choose a primitive wild character $\chi_m$ compatibly at each level. After removing the explicit common $b$-powers in (5), take the product
$$
                    Z_m=H(\zeta_{67^m}-1)H(\zeta_{67^m}^{-1}-1)
                            \in L_m .
$$
Indeed a change of a primitive study marking cancels in the inverse-character pair. Every auxiliary marking phase cancels in the product over $c$. Galois over the cyclotomic field therefore fixes the product over $K$, and cyclotomic inversion interchanges the study readings and permutes the auxiliary characters. All factors are algebraic at finite levels. The distinguished factor of $H$ has only finitely many roots, so the high $Z_m$ are nonzero. Outside the fixed bad primes, the study prime and the auxiliary primes, the original sums are integral: the division orders are invertible and the torsion grid stays disjoint from the marked polar divisor. All fixed scalars and the $b$-powers can be included in the finite exceptional set.

Assume for a contradiction that an unbounded sequence of $m$ has no outside positive valuation for these products after adjoining any prescribed finite set to the exceptions. Then those $Z_m$ are actual $S$-units for one fixed finite rational set $S$ containing $67$. For every fixed $s$ take $\mathrm N_{L_m/L_s}Z_m$. Use a single diagonal subsequence and compactness of each finitely generated $S$-unit group's pro-$67$ completion to obtain compatible limits in all $L_s$. Their component for the nontrivial tame character $\psi=\omega^8$ belongs to the inverse limit of **ordinary** completed global units. For a place over $67$ the tame character kills its valuation, since the two places above $67$ of $K$ are totally ramified in the cyclotomic real tower and individually fixed by its Galois group. At every fixed rational prime $l\ne67$ the cyclotomic decomposition group is open: a positive power of $l$ maps nontrivially to $1+67\mathbf Z_{67}$. Thus after a finite initial stage there are no additional primes over a chosen place and the residue degrees grow by $67$ at each step. Norm compatibility makes the valuation at a fixed base divisible by arbitrarily high powers of $67$. It is zero. Exactness of the valuation sequence after tensoring with $\mathbf Z_{67}$ gives the assertion on global units.

The completed global unit group of $L_s$ equals that of $F_s$. Indeed $L_s/F_s$ is CM quadratic, so the quotient of a unit by its conjugate is a root of unity, by its absolute values at all embeddings. There is no $67$-power torsion in $L_s$, since the unique quadratic subfield of the full $67$-power cyclotomic tower is $\mathbf Q(\sqrt{-67})$, and $K$ is disjoint from that tower. As $2$ is a $67$-adic unit, norm to $F_s$ followed by division by two gives descent on completed units. We may therefore use the explicit cyclotomic generator of the full real $\psi$ component from [the global annular divisibility proof](../notes/2026-12-11-an-explicit-cyclotomic-factor-of-the-annular-sum-forced-by-infinitely-many-unit-layers-of-the-original-determinant.md).

For clarity, on the chosen local embedding the polynomial part of $\mathrm N_{L_m/L_s} Z_m$ converges to $d_s^{132}$, $d_s=(1-\zeta_{67^s})(1-\zeta_{67^s}^{-1})$. For each root $\alpha$ of $P_H$, the two conjugate fibres give $((1+\alpha)^{67^{m-s}}-\zeta_{67^s})((1+\alpha)^{67^{m-s}}-\zeta_{67^s}^{-1})$; the asserted limit follows. Its $(\sigma_a-1)$-translate is the real circular unit used in the annular divisibility proof, and $\sigma_a-1$ is invertible on the $\psi$ component for $\psi(a)\ne1$. Subtracting this explicit contribution preserves that integral circular-unit module. For the remaining unit $U_H$ take the integral Dwork logarithm
$$
           D_H=67^{-1}\log(U_H(X-1)^{67}/(\varphi U_H)(X^{67}-1)).
$$
Its fibre sums, after pairing inverse study exponents, give on every primitive $\theta=\psi\nu$ the evaluation $\tau(\theta)\mathcal M_{H,\psi}(\nu)$, where $\mathcal M_H(B)=\sum_{j\ge0}67^jD_H(67^j B)$. This follows by summing the Dwork identity on successive $67$-root fibres: the lower-layer term is killed by primitivity at the first conductor, and on the $j$th next layer the surviving integral has the coefficient $67^j$. The remaining Frobenius marking phase has zero logarithm. Applied to the specified circular unit the same fibre calculation gives $\tau(\theta)\mathcal C_\psi(\nu)$. The compatible global units thus force $\mathcal M_{H,\psi}\in\mathcal C_\psi\mathbf Z_{67}[[1+67\mathbf Z_{67}]]$. The right side vanishes modulo $67$ at wild augmentation, whereas the left is (6). This contradiction proves the exterior assertion for the whole product.

Finally a simultaneous power $c$ of the auxiliary characters is realized by a cyclotomic automorphism that raises the study character to the same power. The automorphism sends marks to unit multiples and hence only changes individual factors by roots of unity. Since the study characters range over their complete primitive orbit and the excluded set is rational, the assertion transfers to each specified tuple of auxiliary characters. The argument propagates the concrete obstruction through arbitrarily many auxiliary primes, while retaining $67$ as the prime at which the obstruction was measured.


## The density among varying auxiliary primes and the exceptional angular coordinates

For a single auxiliary prime the congruence (1) can be relaxed. Consider the split rational primes $\ell\equiv1\bmod67$ away from the fixed bad set. At an oriented prime above $\ell$ take its arithmetic CM generator $b_\ell$, whose multiplication permutes the old orbit by definition. Set $A\in\mathbf F_{67}^\times$ equal to its differential scalar at the chosen study place, and $e\in\mathbf Z_{67}$ equal to its wild exponent on the étale study axis relative to $1+67$. The endomorphism acts on this axis through the other split embedding. Under the full modular character reduction $\eta\equiv1$, (3) gives for the full opposite series
$$
       \overline{F^-_{\eta}}(T)
            =(AX^{-e}-1)\overline{F^-}(T)
                                                                    \tag{7}
$$
up to a nonzero constant and a marking phase. Indeed the shell distribution is (5), whose added root of unity reduces to one; changing the index of the study point by multiplication by $b_\ell$ changes its wild exponent by $e$. The sign convention in (7) is immaterial to the even derivative below.

For $A\ne1$ the new factor is a unit and its derivative is $e^{58}C(A)$, with
$$
 C(A)=\left.D^{58}\log(1-AX)\right|_{X=1}
       =-\frac{\sum_{j=1}^{66}j^{57}A^j}{1-A},\qquad D=X\partial_X .
$$
To verify the rational identity, expand the logarithmic derivative at $AX=0$ and group the coefficients of $D^{58}\log(1-AX)=-\sum_{k\ge1} k^{57}(AX)^k$ by $k\bmod67$. Thus the complete obstruction before the common factor $66$ is $57+e^{58}C(A)$. There are at most two exceptional residues of $e\bmod67$ at each $A$ since $\gcd(58,66)=2$.

For $A=1$, the exponent $e$ cannot be zero in $\mathbf Z_{67}$, as this would make the CM generator an actual root of unity by the injectivity of the split embedding, in contradiction to its norm $\ell$. Write $e=67^s v$ with $v\in\mathbf Z_{67}^\times$. After removing the distinguished zero of order $67^s$ from the reduced factor $X^{-e}-1$, the remaining unit is, up to its scalar, $((X^{-v}-1)/(X-1))^{67^s}$ in characteristic $67$. If $s>0$ its positive logarithmic derivatives vanish. For $s=0$ the derivative of order $58$ is $(v^{58}-1)B_{58}/58=0$. The formal power series identity for $v\in\mathbf Z_{67}^\times$ follows from the integer identity by coefficientwise continuity; it requires only degrees through $59<67$. In particular (6) remains valid in this case with $\deg P_H=66(2+67^s)$.

In fact there are no forbidden angular exponents at any $A\in\mu_6$. Besides the case $A=1$ above, use $C(A^{-1})=C(A)$, since the even logarithmic derivative is unchanged by inversion and kills constants and powers of $X$. For $d=2,3,6$ the sum of $C(A)$ over all nonidentity $d$th roots is $(d^{58}-1)B_{58}/58=0$, by the factorization of $(X^d-1)/(X-1)$. Removing the smaller orders in succession leaves either one value or two equal values. This proves the assertion.

The conditional Chebotarev distribution here can be taken over fixed finite ray class fields. For prime ideals of $K$, the arithmetic generator is uniform on $(\mathcal O_K/67^2)^\times$ independently of the old marking. To see this, first fix an allowed arithmetic residue modulo $90$, which cuts out a complement to the six units. The ray class description in class number one together with the Chinese remainder theorem then permits each $67^2$ residue exactly once over that fixed old coordinate. The rational condition $\ell\equiv1\bmod67$ makes the two residue coordinates inverses modulo $67$. It imposes no relation on the two principal coordinates modulo $67^2$, which are therefore independently uniform in $\mathbf F_{67}$. The two orientations interchange the split embeddings. Each has at most two excluded principal residues at each residue coordinate outside $\mu_6$, and has none inside. It follows that, among split rational primes $\ell\equiv1\bmod67$, the lower proportions for which at least one, or respectively both, orientations have the stated exterior conclusion are
$$
  1-\frac{60}{66}\frac{4}{67^2},\qquad
  1-\frac{60}{66}\left(1-\left(\frac{65}{67}\right)^2\right).
$$
The events used for these bounds are unions of ray classes stable under interchanging the two orientations, so passing from degree-one prime ideals to rational primes preserves their proportions. These are sufficient sets; no converse is asserted at an excluded principal residue.

Finally, one can prescribe $A=1$ and $v_{67}(e)=s$ for each chosen $s\ge0$ on a positive-density ray-class set of auxiliary prime ideals modulo $90\cdot67^{s+2}$. In that family each individual mixed transform has exact reduced order $2+67^s$ and the same unit derivative $57$. Thus the marked auxiliary family has unbounded distinguished degree even subject to this fixed nonzero obstruction.


The common kernel across orientations can also be tested when the auxiliary primes vary independently. Let $V=\{A\in\mathbf F_{67}^\times\setminus\{1\}:C(A)\ne0\}$ and set $t=|V|/66$. For a tuple of $k$ primes, write $e_i,e_i'$ for the two independently uniform principal coordinates at its $i$th prime. The total test is $57$ plus the sum of the selected local corrections; for a coordinate in $V$ the two options are $C(A_i)e_i^{58}$ and $C(A_i)(e_i')^{58}$, since $C(A_i^{-1})=C(A_i)$. For a coordinate outside $V$ both corrections vanish. Hence failure in *all* $2^k$ orientations is equivalent to
$$
  e_i^{58}=(e_i')^{58}\text{ for every }A_i\in V,\qquad
  57+\sum_{A_i\in V} C(A_i)e_i^{58}=0.
$$
A single active equality has probability $133/67^2$, since there is one pair above zero and four pairs above each of the $33$ nonzero squares. Also $|V|\ge10$ without an additional computation: the degree-$66$ polynomial $\sum j^{57}A^j$ has a root at zero and a root of exact order nine at one. Its Euler derivatives at one through order eight are zero by summing powers in $\mathbf F_{67}^\times$, and the ninth is $-1$. Consequently at least nine of the other $65$ nonzero-field points give nonzero values, and these occur in inverse pairs, since $-1$ was among the vanishing cases. Dropping only the last displayed sum condition bounds the full failure proportion above by
$$
                    (1-t+t\,133/67^2)^k .
$$
The proportion is for ordered distinct split rational auxiliary primes congruent to one modulo $67$, each varying up to a common bound tending to infinity with fixed $k$. Finite ray-class equidistribution gives the independent product limit; removing the diagonals has density zero. Therefore the lower proportion with at least one orientation giving exterior primes at all high study levels tends to one exponentially as the number of auxiliary prime factors increases. The condition treats the two coordinates at each auxiliary prime as actual conjugate orientations of the old marked lattice.
