# A zero-value test at the two ends of the original Legendre power index

Let $E/\mathbf Q$ be non-CM and $p^a$, $p>37$, an attained nonsplit Cartan-normalizer level. Put $J=j(E)$ and assume $v_pJ>0$, $3\nmid v_pJ$. Let $F$ be a cubic field of one nontrivial two-division abscissa, let $L=\mathbf Q(E[2])$, and assume $L$ is totally real. Write $k$ for its real quadratic resolvent and $\Delta=\operatorname{disc} k>0$. The local computation in the [real resolvent proof](R2119-a-relative-ideal-class-from-the-original-fermat-coordinates-over-the-real-quadratic-resolvent.md) gives $p\equiv2\bmod3$, a tame $S_3$ completion of $L$ at $p$, and $p$ inert and unramified in $k$.

Use the norm-one conjugate marks $w_1,w_2,w_3$ of that proof, $w=w_1\in F$. For this result require that the marks be units at 2. This holds if $v_2J\ge8$ or if $F$ has one place above 2, by the Legendre formulas and the rational norm one. We give a necessary test on $a$ using two specified special values. It requires neither a computation of the ordinary class number or regulator nor a prior choice between the two possibilities $w\in F^{\times p}$ and $w\notin F^{\times p}$.

Let $C_a=L(\mu_{p^a})$, and put

$$
 G_a=\operatorname{Gal}(C_a/k)=
           C_3\times(\mathbf Z/p^a\mathbf Z)^\times .

$$
Indeed the only abelian proper subfield of $L/\mathbf Q$ is $k$, and the $p$-cyclotomic field is totally ramified at $p$ whereas $k$ is unramified there. Let $\mathcal O=\mathbf Z_p[\zeta_3]$ be the unramified quadratic integer ring. Fix either faithful character $\gamma:C_3\to\mu_3\subset\mathcal O^\times$. Evaluate the group ring by

$$
 \xi_a:G_a\longrightarrow(\mathcal O/p^a)^\times,\qquad
          (\sigma,b)\longmapsto \gamma(\sigma)b .

$$
The second coordinate is the arithmetic cyclotomic action, including its principal-unit part at higher depth.

Take $S$ to consist of the infinite and all relatively ramified places of $C_a/k$. Take $T$, disjoint from $S$, consisting of two primes of different residue characteristics with nonidentity Frobenius in $L/k$; these exist by Chebotarev. Form the integral smoothed special value $\Theta^{C_a/k}_{S,T}(0)$. Define

$$
 A_a=\xi_a(\Theta^{C_a/k}_{S,T}(0))\in\mathcal O/p^a,\qquad
 d_A=\max\{0\le j\le a:A_a\in p^j(\mathcal O/p^a)\}.                 \tag{1}

$$
This is evaluation of the integral group-ring element at a character with values in a *finite ring*. In particular it does not ask for an embedding of the full higher cyclotomic action into the complex roots of unity with a chosen reduction of the same order.

There is also a rational-integer sum for each required real-resolvent character. Put $f=p\Delta$. Choose a positive $c$ prime to $f$ with $c\equiv1\bmod p$ and $\chi_k(c)=-1$, possible by the Chinese remainder theorem. For $1\le m\le p-2$ odd set

$$
 B_{m,a}=
 \sum_{\substack{1\le v<f\\(v,f)=1}}
   \chi_k(v)\,[v]^{-m}\left\lfloor\frac{cv}{f}\right\rfloor
                        \ \in\mathbf Z/p^a\mathbf Z,                  \tag{2}

$$
where $[v]$ is the Teichmüller lift modulo $p^a$, for example $v^{p^{a-1}}\bmod p^a$. Use $m=1$, and also every odd $3\le m\le p-2$ for which the integer array $f_0(j)=(1,0,-1,-1,0,1)_{j\bmod6}$, on positive representatives $j=1,\dots,p-1$, has $\sum j^{m-1}f_0(j)\ne0\bmod p$. Denote this nonempty set by $\mathcal M_p$ and define $d_B$ to be the minimum of the truncated valuations of (2) for $m\in\mathcal M_p$. All the weights $\mathcal M_p$ are determined by $p$ alone; §§4–5 of the real-resolvent proof give the lower bound $(1/4+O(1/\log p))p$ for their number.

Then a necessary condition on the original level is

$$
                             a\ \le\ d_A+d_B.                           \tag{3}

$$
At the first layer, nonzero reduction of $A_1$ and of even one active sum $B_{m,1}$ excludes the original prime. If $d_A<a$, the original mark has a global $p^{a-d_A}$-th root in $F$, so the [real pole-mass theorem](R2119-the-denominator-mass-and-common-signs-of-the-original-fermat-phases.md) applies at least to that depth. In particular, if the total weight of all unramified aligned even poles $q\equiv\chi_k(q)=\chi_{K_p}(q)\bmod p^a$ is at most two-thirds of $\log\operatorname{den}J$, then $d_A=a$ is required. Here $K_p$ denotes the genuine quadratic rotation field of $E[p]$, independent of the resolvent notation. The nonzero reduced special values, when used for exclusion, are hypotheses on the prescribed original fields. No assertion of universal mod-$p$ nonvanishing is needed or made.

## 1. What the original unramified Kummer quotient costs

Let $t=\max\{0\le j\le a:w\in F^{\times p^j}\}$. We first prove $a-t\le d_A$. For $t<a$ take the conjugate roots $z_i^{p^t}=w_i$ in $L$. Their product is one and they are permuted by the three labels, since there are no nontrivial $p$-th roots of unity in $L$. A nontrivial class of $z_1$ in $F^\times/F^{\times p}$ stays nontrivial in $C_a$. It stays nontrivial in $L$ by norm and the prime-to-$p$ degree; a nontrivial pure $p$-th root extension of $L$ is nonnormal, while $C_a/L$ is abelian. The relations among the $z_i$ modulo $p$ therefore give the full two-dimensional standard module: the augmentation quotient for $C_3$ is irreducible over $\mathbf F_p$ since $p\equiv2\bmod3$. Kummer duality modulo $p$ and Nakayama applied to the two independent translations give

$$
 \operatorname{Gal}\bigl(C_a(w_i^{1/p^a}:1\le i\le3)/C_a\bigr)
                 \simeq (\mathbf Z/p^{a-t})^2 .

$$
For instance one may take $p^{a-t}$-th roots of the $z_i$, normalizing their product to one. Their full translations mod $p$ are the reduction of the connected tower's translations, giving the stated use of Nakayama. At $p$ the marks are $p^a$-th powers by the exact cubic contact estimate and the local logarithm. Away from $p$ their valuations are divisible by $p^a$, including at dyadic places by the ordinary-unit assumption. At a true pole this follows from its three valuations $d_q/2,d_q/2,-d_q$ up to sign with integral local normalization and odd $p^a\mid d_q$. The remaining unit radicals of order prime to residue characteristic give unramified extensions. Thus this quotient is one of the *ordinary* class group of $C_a$. Here no extra rational radical $2^{1/p^a}$ is needed; splitting all pole primes is not used.

Under $G_a$ the translations are the dual of the cubic permutation augmentation module twisted by the arithmetic cyclotomic character. Restricted to $C_3$ the integral dual is the free rank-one module over the unramified quadratic ring modulo $p^{a-t}$; its two conjugate orientations give $\gamma,\gamma^{-1}$. The cyclotomic factor acts by the actual unit $b\bmod p^{a-t}$. Consequently the group-ring annihilator of the ordinary class group must evaluate to zero in $\mathcal O/p^{a-t}$ under $\xi_a$, for either orientation. For $t=a$ the claimed inequality is immediate.

Since $k$ is totally real and $C_a$ is the compositum of the totally real $L$ with a cyclotomic CM field, $C_a/k$ is an abelian CM extension. The exact published input is Dasgupta–Kakde, *On the Brumer–Stark conjecture*, Ann. of Math. **197** (2023), 289–388, Introduction (1)–(4), Theorem 1.2 ([published paper](https://doi.org/10.4007/annals.2023.197.1.5), [authors' proof](https://sites.math.duke.edu/~dasgupta/papers/Brumer-Stark.pdf#page=4)). The two smoothing places of different residue characteristics ensure their roots-of-unity condition (1), and the element is integral. Their theorem says precisely that this element annihilates the ray class group with squarefree modulus the product of all primes above $T$, after inverting 2. This ray group maps onto the ordinary class group. There is no algebraic quotient deleting primes above $S$ in this use of their Theorem 1.2. The element annihilates the original quotient at our odd $p$, proving $a-t\le d_A$.

For clarity their conventions give $\psi(\Theta_{S,T}(0))=L_{S,T}(\psi^{-1},0)$ at a complex character $\psi$; the smoothing at $\mathfrak l$ is the group-ring factor $1-N\mathfrak l\,\mathrm{Frob}_{\mathfrak l}^{-1}$. On $\xi_a$ it equals $1-\gamma(\mathrm{Frob}_{\mathfrak l})^{-1}$, a unit, because $b=N\mathfrak l\bmod p^a$. Adding another such smoothing prime cannot change the truncated valuation. Comparing two choices by their union proves independence of $d_A$. Away from $p$, relatively ramified places come from genuine cubic inertia, on which $\gamma$ is nontrivial. At $p$, the inertia in the cyclotomic factor contains the nontrivial prime-to-$p$ part of order $p-1$, and $3\nmid p-1$. Even before the principal units are considered the cubic twist cannot cancel this on the residual character. Thus no unramified-character Euler zero at a ramified place has been used as information about the original $p$-class. Outside the ordinary dyadic case a tame ray extension may occur at 2, and the annihilator calculation above is not asserted for it.

## 2. What the complementary global roots cost

For $t>0$ the two Legendre coordinates are $p^t$-th powers in $L$, by the signed cubic ratios of the three conjugate marks. For every $m\in\mathcal M_p$ the real-resolvent theorem gives an ordinary ideal class of order $p^t$ in $K=k(\zeta_p)$ with character $\eta_m=\chi_k\widetilde\omega^m$. We show its order divides each required sum (2) in the sense $t\le v_p(B_{m,a})$, with truncated valuation.

Put $P=\mathbf Q(\mu_f)$, containing $K$; $[P:K]$ may be divisible by $p$. Classical Stickelberger annihilation over the full cyclotomic field says that

$$
 (c-\sigma_c)\Theta_f=\sum_{(v,f)=1}
              \left\lfloor cv/f\right\rfloor\,\sigma_v^{-1}

$$
annihilates $\mathrm{Cl}(P)$; here $1\le v<f$, $\Theta_f=f^{-1}\sum v\sigma_v^{-1}$, and $\sigma_v(\zeta_f)=\zeta_f^v$. See the precise full-field statement in C. Greither, *Fitting ideals in number theory and arithmetic*, Theorem 1 ([published text, p. 160](https://doi.org/10.1365/s13291-021-00233-5)). The coefficient formula follows by reduction of $cv$ to its positive representative modulo $f$.

The norm from $P$ surjects onto the $\eta_m$-summand of the $p$-class group of $K$, after projecting in $K$. To see this, take the unramified class field of that full finite summand, Galois over $\mathbf Q$ by the integral character idempotent. Its intersection with $P$ is just $K$: every quotient of the translation group in the intersection is acted on by complex conjugation both by $-1$ and trivially, the latter because $P/\mathbf Q$ is abelian. Such a $p$-group is zero. By Chebotarev over $K$, an arbitrary element of the summand is represented by a prime completely split in $P/K$. It is consequently the norm of a prime of $P$, as claimed. Taking norms in the cyclotomic annihilation statement proves its restricted group-ring element annihilates the target summand, without dividing by $[P:K]$.

Under $\eta_m$ the integral element has value exactly (2) modulo $p^a$, including the inverse on $[v]$. The smoothing multiplier $c-\eta_m(\sigma_c)$ is $2\bmod p$ by construction; its vanishing cannot account for the test. In particular the same calculation gives, in $\mathbf Z_p$,

$$
        v_p\bigl(B_{1,\chi_k\widetilde\omega^{-m}}\bigr)\ge t,

$$
where the generalized Bernoulli value is defined by the conductor-$f$ sum $f^{-1}\sum_{(v,f)=1}v\chi_k(v)[v]^{-m}$ with the full Teichmüller character. Its integrality here also follows from the unit smoothing factor. Formula (2) avoids division by $p$ in numerical use. Taking the minimum over the required characters gives $t\le d_B$, also when $t=0$. Together with §1 this proves (3).

## 3. An elementary first-layer evaluation at the cubic factor

For $a=1$ let $\Omega$ be the complex Teichmüller character for a fixed embedding of its values in $\overline{\mathbf Q}_p$; in other words $\Omega(b)\bmod p=b$. The unique integral reduction in (1) is the reduction of the actual algebraic Hecke value

$$
 L_k(0,\gamma^{-1}\Omega^{-1})\,
         \prod_{\mathfrak l\in T}
         \left(1-N\mathfrak l\,
             \gamma^{-1}(\mathfrak l)\Omega(N\mathfrak l)^{-1}\right).

$$
There are no missing primitive Euler factors, by the preceding inertia checks. The two smoothing factors are units in the chosen reduction, so their presence has no bearing on whether $d_A=0$. The unsmoothed special value itself is nonzero in characteristic zero since this character is totally odd, primitive on the ramified support, and nontrivial. This does not imply nonzero reduction. Artin induction also gives the optional expression $L_F(0,\Omega_F^{-1})/L_{\mathbf Q}(0,\Omega^{-1})$: $\mathrm{Ind}_{G_F}^{G_{\mathbf Q}}1=1\oplus\mathrm{Ind}_{G_k}^{G_{\mathbf Q}}\gamma^{-1}$, and restriction of $\Omega$ to a field uses the arithmetic norm character. At zero all the completed sign parities match, and the denominator is a nonzero value of an odd primitive Dirichlet character. Thus the test uses an exact special value of the actual non-Galois cubic field or equivalently the cubic Hecke character over the real quadratic resolvent. The dyadic unit condition, the real sign, and the possible simultaneous positive valuations in (3) remain substantive restrictions.

## Scope of the two-end test

The theorem keeps one actual root index $t$ and the same arbitrary attained depth $a$ in a varying totally real $S_3$ two-division field. This differs from [R1402](R1402-original-rational-Heisenberg-second-lift-and-quadratic-Bernoulli-obstruction.md), whose Bernoulli obstruction concerns the second Heisenberg lift over four fixed imaginary quadratic fields and a prescribed scalar. [R1310](R1310-original-Gaussian-full-local-p-divisibility-and-Hurwitz-rank-bound.md) instead concerns the Gaussian point on a Hurwitz Jacobian for $p\equiv1\bmod3$ and five fixed imaginary fields. The [two homogeneous cyclotomic norm theorem](R2114-two-homogeneous-cyclotomic-norms-and-the-first-active-layer.md) uses a 3-primary class condition to force active primes in prescribed endpoint powers; those powers are not arbitrary attained Cartan depths.

No nonvanishing of $A_a$ or $B_{m,a}$ modulo $p$ is asserted uniformly. The new exclusion is the explicit inequality (3), or the ordinary-end special value together with the actual pole-mass failure. It does not provide an unconditional absolute prime bound when both valuations grow.
