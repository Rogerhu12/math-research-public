# R57 supplement. A simultaneous large-factor Cartan packet for the two original curves

**Status.** Proved intermediate result. This transfers the registered private 834/R185 and SA/R2228 argument to the actual two curves and the same explicit field $J=\mathbf Q(\sqrt{-311})$. It supplies full marked characteristic-zero non-torsion and the usual residual comparison. It does not supply the missing original first coefficient digit or horizontal nonvanishing.

## 1. Statement with fixed data

Put $D=-311$, $K=\mathbf Q(i)$ and $E_d:y^2=x^3-d^2x$ for $d=137,219$. Fix independent $P_d,Q_d\in E_d(\mathbf Q)$ from the registered rank certificates, and fix a nontorsion $R_d\in E_d^D(\mathbf Q)$ using [R57](R57-one-explicit-common-negative-rank-one-donor-field.md). None of these choices depends on a study prime.

Let $\psi_d$ be the original CM Hecke character, $\psi_d^-=\psi_d(\epsilon_D\circ N_K)$, $M=1244$ and $a=667/1000$. There exist fixed $\eta,\kappa>0$ such that for every sufficiently large $X$ at least
$$
                      \frac{\kappa X}{\varphi(M)\log X}                 \tag{1}
$$
primes $q$ have all these properties:

- $\eta X\le q\le X$, $q\equiv-1\pmod M$, and $q+1$ has a prime divisor $p>X^a$.
- This $p$ is unique, $v_p(q+1)=1$, and all six fixed points $P_{137},Q_{137},P_{219},Q_{219},R_{137},R_{219}$ have nonzero $p$-projection upon reduction at this same $q$.
- For every nontrivial character $\chi$ of the order-$p$ quotient of $\operatorname{Pic}(\mathcal O_{K,q})$, simultaneously for both $d$,
$$
                         L'(\psi_d\chi,1)\ne0,\qquad
                         L(\psi_d^-\chi,1)\ne0.                        \tag{2}
$$
- On the actual optimal $g_{d,\chi}=\theta(\psi_d\chi)$ quotient of the oriented nonsplit Cartan modular curve at $q$ with original cyclic $N_d=32d^2$ level, the image $Z_{d,\chi,J}$ of the complete $J$-class trace with its rational cusp correction is nontorsion.

The positive modular abelian variety has rational rank equal to its dimension and finite whole usual $\Sha$. Its quadratic companion has rank zero and finite whole usual $\Sha$. These are auxiliary varieties, so this does not assert the required finiteness for the original $E_d$.

No splitting condition on the study prime $p$ in $K$ is imposed. The [R53 inert appendix](R53-supplement-the-inert-study-prime-cartan-coefficient-lattice.md) pays the actual coefficient lattice and the usual Kummer local conditions for an inert study prime.

## 2. Registered sources and the scope of transfer

We use private Astra-Sha2-834295e7-20261202 **R185**, blob b1ac8e151a84fe5e308477228bc5662b8a51112e, and **SA/R2228 §§13–16**, especially (C7)–(C9), blob 88178a2f8f8f06772260aecf49ccc84f743ca50f. The actual rational-Selmer appendix to **R168** has blob 1b562d9f35d148897e2fc405227e3ecf8c4bde6d. The mother **R1082**, blob 4b4b3b2b7c92629ac47264a631c0d4e9a, fixes the original 137 Cartan setting. The fixed-point exclusions below are paid using R185, without assuming a moving Kummer prescription.

The exponent $.667$ uses the verified integral of SA/R2228 and R185:
$$
                  \int_{1/2}^{.667} C(t)\,dt<.49887 .
$$
The published input is P. Xi, *How strong can primes be?*, Acta Arith. 179 (2017), Lemma 3.2 and the ensuing estimates, [original paper](https://www.impan.pl/shop/en/publication/transaction/download/product/92216). It is not a claim that Xi's main theorem directly states this exponent in every prescribed progression.

We replace R185's old forms, old conductor factors and full class trace by the fixed data above. R57 checks every old splitting condition in $J$. This does **not** transfer R186's stronger index formula or its second Gross–Zagier and quartic fixed-curve comparisons. Their old-vector, phase and period calculations require separate proofs for these curves and this field.

## 3. Fixed modulus and the six physical reductions

R185's large-factor sieve works for any fixed modulus divisible by $4$ with residue $-1$. Its total log mass is asymptotic to $X/\varphi(M)$ by PNT in the fixed progression. The small-prime terms cost at most $(1/2+O(\varepsilon)+o(1))X/\varphi(M)$ by the registered Bombieri–Vinogradov calculation and endpoint Brun–Titchmarsh bound. Fixed divisors of $M$ cost $o(X)$. For the intermediate primes $\ell$ use the same almost-all-moduli bound at the actual moduli $M\ell$, with the same residue. Its exceptional-modulus estimate remains sufficient on this fixed-multiple subsequence, by individual Brun–Titchmarsh; away from fixed divisors $\varphi(M\ell)=\varphi(M)(\ell-1)$. Thus the same normalized integral leaves positive log mass. Removing $q<\eta X$ with small fixed $\eta$ and dividing by $O(\log X)$ proves (1) before the further negligible exceptions.

The congruences make $q$ inert in both fields:
$$
              q\equiv-1\pmod4,\qquad
              (D/q)=(q/311)=(-1/311)=-1.
$$
For sufficiently large $X$ all relevant primes avoid the fixed bad set. Since $2a>1$, $p^2>X+1$, proving uniqueness and $v_p(q+1)=1$. Set $h=(q+1)/p\ll X^{.333}$.

At $q$ each of the underlying six curves has $a_q=0$ and hence group order $q+1=ph$. For a fixed nontorsion point $T$, a zero $p$-projection implies that $[h]T$ reduces to $O$. By the canonical-height bound for denominators of multiples, the sum of $\log q$ over such exceptions is bounded by
$$
              \sum_{h\ll X^{.333}} O_T(1+h^2)=O_T(X^{.999}).           \tag{3}
$$
Since $q\ge\eta X$, their number is $o(X/\log X)$. Sum this estimate over the fixed six points. Explicit coordinates of a generator are not needed for this asymptotic argument: the fixed nonzero points supplied by R57 suffice.

After the negative point is transported to $E_d$ over the quadratic residue extension, it lies in the $-1$ Frobenius line of $E_d[p]$. The positive points lie in the $+1$ line. Either positive nonzero projection and the negative one therefore have nontrivial Weil pairing. Two active positive points at one $q$ do not supply two independent local lines.

## 4. The two genuine orbit means

The Gaussian ring class group at $q$ is cyclic of order $(q+1)/2$; its order-$p$ quotient is unique, and every nontrivial character of it has exact conductor $q$. The old signs of $\psi_d,\psi_d^-$ are $+,-$. The local Gauss calculation of R185 reverses both after the conductor-$q$ twist. It is unchanged by these old quadratic twists. The trace-zero projective class at $q$ has order two, so its odd-order character value is one; the old conductor and different are conjugation-invariant and their anticyclotomic unramified multipliers multiply to one.

Put
$$
 A_d=L^{(2d)}(1,\chi_{-4}),\qquad
 A_{137}=\frac{34\pi}{137},\qquad A_{219}=\frac{24\pi}{73}.
$$
Deleting the additional prime $311$ multiplies this positive constant by $312/311$. Outside $o(X/\log X)$ further primes, the simultaneous means are
$$
 \frac1p\sum_{\chi\ne1}L'(\psi_d\chi,1)
       =2A_d\log q+O_d(1),\qquad
 \frac1p\sum_{\chi\ne1}L(\psi_d^-\chi,1)
       =2\frac{312}{311}A_d+o(1).                                  \tag{4}
$$

Here are the full finite-family checks. For a rational ideal $(m)$ prime to the actual old conductor, both fixed Hecke characters take the value $m\chi_{-4}(m)$; the two quadratic twists are trivial on the norm $m^2$. Their diagonal upper-half weights are $2E_1(c_dm^2/q)$ and $2\exp(-c_d^-m^2/q)$ with fixed positive constants. The Mellin transforms $\Gamma(s)/s$ and $\Gamma(s)$ against the corresponding $L^{(S)}(1+2s,\chi_{-4})$ give the two residues in (4). All actual old Euler factors, including $2,3,73$ when present, are retained.

Orthogonality over the genuine quotient, before subtracting the virtual trivial character, retains the projective Gaussian lines
$$
                            (z/\bar z)^h=1\pmod q .
$$
There are at most $h$ such lines. Each line lattice has covolume $q$. With shortest primitive vector $v$, its noncentral rows contribute $O(q^{-1/2}\log q)$ under the actual upper-half weight; its central rational span contributes $O(\log^2q/|v|)$. Sum the noncentral estimate over $h\ll X^{.333}$. For $|v|>X^{1/3}$ the total central estimate is $O(X^{.333-1/3}\log^2X)=o(1)$.

For $0<|v|\le X^{1/3}$ with non-root-of-unity angle, a retained prime divides the nonzero Gaussian norm of $v^h-\bar v^h$. Summing its logarithm for $h\ll X^{.333}$ gives $O(X^{.666}\log X)$ for fixed $v$. The sum of $1/|v|$ over these Gaussian vectors is $O(X^{1/3})$. Averaging over the available $\gg X/\log X$ primes, the short-row absolute error is $O(X^{-1/1500}\log^{O(1)}X)$. Hence it is $o(1)$ outside $o(X/\log X)$ primes. The fixed old weights have modulus at most one, so the same argument applies to all four forms. The root-of-unity angles are axes and diagonals. The diagonals lie over $2$ and are excluded by the true old conductor; the axes give the rational-ideal diagonal once, after division by the four Gaussian units.

The virtual trivial character costs $O(\sqrt q\log q/p)=o(1)$. These estimates prove (4) on the same packet as (3), retaining a positive constant in (1).

## 5. The actual class trace

For fixed $d,q,p$, the forms $g_{d,\chi}$ constitute one coefficient-field Galois orbit. A split-prime coefficient is $z\zeta^j+\bar z\zeta^{-j}$ with the actual Gaussian old value $z$. Automorphisms fixing $i$ and taking $\zeta\mapsto\zeta^u$ run through all nontrivial characters; conjugation of $i$ gives a form in the same orbit by conjugation of ideals. This also holds for the negative companion.

The first mean in (4) gives a simple zero for one conjugate. The Gross–Zagier conjugacy result propagates its exact order one to every conjugate; Shimura's critical-value conjugacy propagates the nonzero companion. These are the same published inputs as in R185: Gross–Zagier V, Corollary 1.3, and the critical-value theorem. This proves (2) for every character individually. Zhang's Theorem A then gives the stated ranks and finiteness of the whole usual Sha groups of both auxiliary rational factors.

For the class trace, retain the original cyclic $N_d$-level and the chosen orientation at $q$. R57 checks that all occurring old primes split in $J$, and $311$ is coprime to $N_d$. At these old primes the admissible order is the original oriented Eichler order with its specified split toric embedding. At inert $q$ it is
$$
                           \mathcal O_{J,q}+qM_2(\mathbf Z_q),
$$
of discriminant $q^2$; its unit group is the actual nonsplit Cartan level. The torus is compact modulo scalars and fixes the actual invariant line, with the multiplicity-one calculation of R168. At all other primes use the maximal order, including the conductor-one toric embedding at $311$.

The mixed Cartan/Eichler Gross–Zagier formula used in R185 now applies to these actual local orders. Its central derivative is
$$
 L'(g_{d,\chi}/J,1)=L'(g_{d,\chi},1)L(g_{d,\chi}\epsilon_D,1)\ne0.
$$
The point in that formula is the complete trace over $\operatorname{Pic}(\mathcal O_J)$. Replacing its rational Hodge correction by the original rational cusp correction does not change the newfactor in characteristic zero: the discriminant modular form gives a cuspidal Hodge class, and cusp differences are torsion. The fixed scalar clearing the degree correction also preserves nontorsion. Thus it proves the assertion for $Z_{d,\chi,J}$, with either orientation. The published formula is Cai–Shu–Tian, Algebra Number Theory 8 (2014), Definitions 1.3–1.4, Theorem 1.5 and §3, [original paper](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf).

This is a characteristic-zero statement. It does not identify its integral point index with that of a quartic fixed-curve fibre for $D=-311$; the second comparison remains to be proved.

## 6. What the usual residual groups still retain

Discard the fixed study primes dividing the negative twists' finite usual Sha groups, point indices, torsion or bad reductions. For either original row let $w_d(p)=\dim_{\mathbf F_p}\Sha(E_d)[p]$. The usual original $p$-Selmer group has dimension $2+w_d(p)$ and maps onto the finite line at $q$, by the active $P_d$. The negative twist has a one-dimensional usual $p$-Selmer group mapping onto that line, by $R_d$.

The actual coefficient lattices have the usual residual conditions away from $q$, and the transverse connecting condition at $q$. For ordinary study $p$ use R53; for inert $p$ use its inert appendix. Global residual absolute irreducibility and the absence of fixed bad-place invariant errors are as in those comparisons.

The finite and transverse local lines pair nondegenerately. The global reciprocity sum against the active old Kummer class forces every modified Selmer class to have zero transverse component: at all other places its pairing is zero by the usual self-orthogonal Kummer condition. Its residual Selmer group is therefore exactly the strict kernel of the original localization. It follows that
$$
 \dim\operatorname{Sel}(A_{d,\chi}[\lambda^\infty])[\lambda]=1+w_d(p),
 \qquad
 \operatorname{Sel}(A_{d,\chi}^{D}[\lambda^\infty])[\lambda]=0.         \tag{5}
$$
The second equality kills its entire primary Selmer group. By (2), the positive factor has coefficient rank one and finite Sha, so its divisible Selmer part contributes one socle dimension. Consequently
$$
                         \dim\Sha(A_{d,\chi})[\lambda]=w_d(p).       \tag{6}
$$
These equalities retain the original obstruction. They do not prove primitivity of the specified point or vanishing of $w_d(p)$.

The forced-split thin middle-range estimate left in R55 is therefore optional for the first target: a genuine simultaneous large-factor packet with the same field and all fixed physical points is already available. The remaining work must give nonvanishing of the actual original horizontal invariant, or an integrally justified original point-index condition, for infinitely many study primes.
