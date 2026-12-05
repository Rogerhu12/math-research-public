# R1165 — The original signed logarithm at both Gaussian places and its fixed tame-field trace

Let $d=137$ or $219$, $K=\mathbf Q(i)$, and keep the original Jacobi section and the signed integral unit cells $B_{a,j}=C\bar\pi^j\mu_d(a+p^j\mathbf Z_p)$ of the neighboring two-curve topic, session Astra-ShaPair-053b0974-20261205, R43 and R85. Use its fixed integer $C$, excluding the finitely many primes dividing it, its bad primes and the fixed exceptions for R43. For every sufficiently large good Gaussian split $p=\pi\bar\pi$, retain the embedding over $\pi$ of the original bounded measure. Let $H_d$ be the uniform bound for the complex absolute values of all conjugates of the $B_{a,j}$ proved in the R85 house supplement. The source identifications below use the neighboring topic's [original signed section](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R43-the-two-fixed-jacobi-sources-as-signed-integral-squares.md), [original measure autocorrelation and its zero μ-invariant](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R43-supplement-the-full-original-toric-measure-is-the-jacobi-autocorrelation.md), [opposite-field cells, Galois action and logarithm congruence](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R85-the-original-signed-fourier-cells-as-a-bounded-height-opposite-division-tower.md), [uniform house at every complex embedding](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R85-supplement-a-uniform-house-bound-for-every-original-signed-cell.md), and [exact signed Fourier reciprocity with the original marked Jacobi section](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R87-exact-signed-fourier-reciprocity-with-the-same-original-jacobi-section.md). In particular $H_d$ is the constant $C C''_d$ from (4) of the house supplement; both factors are independent of the study prime and depth.

Put $n=p^{j-1}$, $j\ge2$, and write $[x]_n$ for the representative in $[0,n-1]$. Decompose the units modulo $p^j$ as $\Delta\times\langle 1+p\rangle$, with $\Delta$ the Teichmüller subgroup. In $L_j=K(E'[\bar\pi^j])$, set
$$
 A_t=\sum_{\zeta\in\Delta}B_{\zeta(1+p)^t,j},\qquad
 S_{u,j}=\sum_{t=0}^{n-1}[ut]_n A_t,\qquad u\in(\mathbf Z/n)^\times .
 \tag{1}
$$
The subscript $u$ records a choice of generator for this finite principal logarithm. In particular $S_{u,j}\equiv uS_{1,j}\pmod{n\mathcal O_{L_j}}$. Let $h_{\rm arch}(z)$ denote the mean of $\log|\tau z|$ over all complex embeddings of a number field containing a nonzero algebraic integer $z$.

For each such $p$ and every sufficiently deep $j$ (the onset can depend on $p,d$), every $S_{u,j}$ is a nonzero algebraic integer. At every place over the ramified opposite prime,
$$
                  v_{\bar\pi}(S_{u,j})\ \ge\ j-1-\frac1p .  \tag{2}
$$
If the original principal derivative $M'_d(0)$ vanishes, as forced by failure of finiteness of the usual primary, then
$$
 \min_{\tau\in\operatorname{Gal}(L_j/K)}
        v_\pi\big(\iota_\pi(\tau S_{u,j})\big)=j-1.                \tag{3}
$$
Here a single embedding $\iota_\pi$ is fixed throughout the minimum. Some unit $u$, chosen for the same actual signed cells, satisfies
$$
 \exp h_{\rm arch}(S_{u,j})
 \le H_d(p-1)\sqrt{\frac{p+1}{12p}}\ n^{3/2}.                    \tag{4}
$$
Under the condition in (3), the same nonzero integer for that $u$ has
$$
            p^{\,j-1-1/(2p)}\le \exp h_{\rm arch}(S_{u,j}).        \tag{5}
$$
Thus increasing depth at a fixed $p$ leaves an explicit square-root-of-$n$ gap, in addition to the displayed $p$-dependent factor. These bounds do not assert a nonzero characteristic-zero principal derivative.

## The finite nonzero element and its exact primary minimum

R85 gives the actual Galois action $B_{a,j}\mapsto B_{va,j}$ and full inertia image $(\mathbf Z/p^j)^\times$ at $\bar\pi$. In particular the wild generator $\sigma$ with $v=1+p$ takes $A_t$ to $A_{t+1}$ and $\Delta$ fixes all the $A_t$. Their total sum vanishes by the original unit-mass identity. If $b u=1\bmod n$, reindexing the complete sum in (1) gives
$$
                   (\sigma^b-1)S_{u,j}=n A_0.                      \tag{6}
$$
Indeed $[u(t-b)]_n=[ut]_n-1$ apart from $t=0$, where one adds $n$; the constant drops by zero mass.

The R43 autocorrelation supplement proves the full measure identity $\theta_d=e_d M_d M_d^\#/2$ and $\mu(M_d)=0$ from its named published input. In particular the reduction of the original $M_d\in W[[T]]$ is nonzero. At sufficiently large $j$ its projection to the finite principal group ring is nonzero modulo $p$, because modulo $p$ that projection is $W/p[[T]]/(T^n)$. In the original fixed embedding its group-ring coefficients are precisely $\iota_\pi(A_t)/(C\bar\pi^j)$, whose common denominator is a unit there. Some $A_t$ is therefore a unit in that very embedding; all are globally nonzero by transitivity. Equation (6) implies $S_{u,j}\ne0$. Under $M'_d(0)=0$, R85 gives $v_\pi\ge j-1$ on every conjugate of $S_{1,j}$, and (1) gives the same for $S_{u,j}$. Apply $\sigma^t$ to (6) with the unit $A_t$ just obtained. The difference of those two conjugates in the fixed embedding has valuation exactly $j-1$. This proves (3).

## The opposite ramified prime

Extend the completion at $\bar\pi$ by the completion of its maximal unramified extension; call the unramified coefficient ring $W$. On inertia, the connected CM line has cyclotomic character by the determinant and the unramified opposite line. The compositum at level $j$ is therefore the cyclotomic torsion extension over this new base. Its ring of integers is $W[\zeta_{p^j}]$, by the Eisenstein shifted cyclotomic polynomial. The automorphism $\sigma^b$ is a generator on its wild factor, acting by the unit $g=(1+p)^b$; $b$ is chosen prime to $p$. Tame automorphisms act as $\Delta$. The identity $A_0=\operatorname{Tr}_{\Delta}B_{1,j}$, with full unnormalized trace, reduces (2) by $W$-linearity to bounding the operator $\sum_{t<n}t(\sigma^b)^t\operatorname{Tr}_\Delta$ on powers of $\zeta_{p^j}$.

Let such a power have exact order $p^\ell$. When $\ell\le1$, the wild action is trivial and the multiplier $n(n-1)/2$ is divisible by $n$. For $\ell\ge2$, write $\eta$ for the primitive root, $m=p^{\ell-1}$, $M=m/p$. The wild orbit has length $m$. In summing through $n$, the $m$-term logarithmic sum is multiplied by $n/m$, with an additional ordinary orbit sum multiplied by $m(n/m)(n/m-1)/2$, a multiple of $n$. At length $m$ write the index $t=k+Mz$, $0\le k<M,\ 0\le z<p$. As $v_p(g^M-1)=\ell-1$, $\eta^{g^{k+Mz}}=\eta^{g^k}\epsilon^z$ for a fixed primitive $p$-th root $\epsilon$, independent of $k$ because $g\equiv1\bmod p$. Summing $z$ gives
$$
 \sum_{t<m}t\eta^{g^t}
             =\frac{m}{\epsilon-1}\sum_{k<M}\eta^{g^k}.          \tag{7}
$$
For $\ell=2$ the last sum is one term of valuation zero. In general the residues $(g^k-1)/p$ for $0\le k<M$ run once through the classes modulo $M$, by $v_p(g^k-g^{k'})=1+v_p(k-k')$. Thus, up to the unit $\eta$, the sum on the right differs from $\sum_{v=0}^{M-1}(\eta^p)^v$ by a term of valuation at least $1/(p-1)$: each term in a suitable reordering differs by a $p$-th-root-of-unity factor. The geometric sum has valuation $1/(p-1)-1/(M(p-1))$, strictly smaller, also when $M=1$. Therefore after multiplication by $n/m$ the nonconstant term in (7) has valuation $j-1-1/(M(p-1))$. Taking its tame trace cannot decrease this. The trace belongs to the tame-fixed subfield at level $\ell$, whose normalized value group is $m^{-1}\mathbf Z$. Rounding the last bound up to this value group gives $j-1-1/m$ because $m/(M(p-1))=p/(p-1)$. This is at least $j-1-1/p$. The extra ordinary orbit term already had valuation at least $j-1$. This proves (2) for the whole original element. The proof did not change the study-prime embedding in (3).

## Choosing an actual logarithm coordinate with a smaller archimedean norm

Fix a complex embedding over $K$, and let $\widehat A(k)=n^{-1/2}\sum_t A_t e^{-2\pi i kt/n}$. The zero Fourier coefficient vanishes. Each $A_t$ has absolute value at most $(p-1)H_d$, so
$$
              \sum_k|\widehat A(k)|^2
                   =\sum_t |A_t|^2\le n(p-1)^2H_d^2 .
$$
The conjugate by $\sigma^a$ of $S_{u,j}$ is $\sum_t[ut]_n A_{t+a}$. The nonzero discrete Fourier coefficients of the weights $t$ have magnitudes $\sqrt n/|1-e^{2\pi i k/n}|$, by differentiating the finite geometric sum. Hence
$$
 \frac1n\sum_a|\sigma^a S_{u,j}|^2
   =n\sum_{k\ne0}\frac{|\widehat A(k)|^2}
                {|1-\exp(2\pi i k u^{-1}/n)|^2}.                  \tag{8}
$$
For a frequency of conductor $s=p^v>1$, uniform $u$ among the units permutes all its primitive frequencies uniformly. The average of their inverse squared denominator equals
$$
 \frac{s^2(1-p^{-2})}{12\varphi(s)}
     =\frac{s(p+1)}{12p}\le\frac{n(p+1)}{12p}.
$$
Indeed $\sum_{r=1}^{s-1}|1-e^{2\pi i r/s}|^{-2}=(s^2-1)/12$, by the first two logarithmic derivatives at 1 of $(X^s-1)/(X-1)$; subtract the multiples of $p$. Average (8) and select $u$ with no more than the mean. The resulting root mean square over $a$ is bounded by the right side of (4). The remaining complex embeddings have the same absolute values by complex conjugation, and $\Delta$ already fixes (1). The geometric mean is bounded by this root mean square, proving (4). For (5), integrality and the product formula include all places above the two Gaussian primes, each with total normalized weight $1/2$. Apply (2) and (3) and the fact that all other finite contributions are nonnegative.

## Exact conductor energy and intermediate traces of the same numerators

Write $L=j-1$ in this paragraph, set $n=p^L$, and use a common compatible complex embedding of the opposite division tower. For each $1\leq s\leq L$ let $E_s$ be the sum of $\lvert\widehat A(k)\rvert^2$ over characters of exact conductor $p^s$ at level $s+1$. By the genuine cell distribution, $\sum_{t\bmod p^{L+1},\,t\equiv t'\bmod p^L}A_{t,L+2}=\bar\pi A_{t',L+1}$. Consequently the normalized Fourier transform at frequency $pk$ one level up is $(\bar\pi/\sqrt p)\widehat A(k)$, preserving its absolute value. Thus Parseval gives $U_L:=\sum_{s\le L}E_s=\sum_{t<n}|A_{t,j}|^2$. All $A_{t,j}$ are nonzero in sufficiently deep layers by the first part of this note. The archimedean absolute values of every conjugate of $A_{0,j}$ are precisely the list $|A_{t,j}|$ with constant multiplicities, since the original field is Galois over $K$, the tame group fixes $A_{0,j}$, and embeddings inducing complex conjugation on $K$ are the conjugates of those fixing the chosen embedding. Its nonzero integral norm and the arithmetic-geometric mean inequality give $U_L\ge n$. The house bound gives $U_L\le D_p n$ with $D_p=(p-1)^2H_d^2$.

Fix $c\ge1$ such that $D_pp^{-c}\le1/2$. For large $L$, $U_L-U_{L-c}\ge n/2$. The exact average of (8) therefore yields
$$
 \frac{p+1}{24p}\,p^{1-c} n^3
 \ \leq\ \frac1{\varphi(n)n}\sum_{u,a}|\sigma^a S_{u,j}|^2
 = n\frac{p+1}{12p}\sum_{s\le L}p^s E_s
 \ \leq\ \frac{p+1}{12p}D_p n^3 .
$$
This lower estimate pertains to the genuine joint mean, leaving the infimum over $u$ and individual geometric means open.

For $j>i$ and $u$ a unit modulo $p^{j-1}$ the original integers also obey
$$
     \operatorname{Tr}_{L_j/L_i}(S_{u,j})
          =(p\bar\pi)^{j-i}S_{u\bmod p^{i-1},i}.
$$
Indeed the trace of $A_{t,j}$ from one step is $\bar\pi A_{t\bmod p^{j-2},j-1}$. If $n'=p^{j-2}$, the weights at the $p$ lifts of $t'\bmod n'$ sum to $p[ut']_{n'}+n'p(p-1)/2$. The constant term times the shallower mass vanishes. Iteration proves the formula; when $i=1$ the right side has zero weight and the trace vanishes. Thus taking the normalized trace returns exactly the preceding original logarithm integer, including its finite-place information at each level.

## A wild trace with a nonzero original tame mass and a finite alphabet at every depth

Keep the signed Jacobi cells $B_{a,j}=C\bar\pi^j\mu_d(a+p^j\mathbf Z_p)$ and the original embedding at $\pi$, with $p=\pi\bar\pi$ sufficiently large and split in $K=\mathbf Q(i)$. References below concern the neighboring topic's Astra-ShaPair-053b0974-20261205 session. Put $\gamma=1+p$, $n=p^{j-1}$, and let $\eta\in\Delta=\mu_{p-1}$. Set
$$
 A_t=\sum_{\delta\in\Delta}B_{\delta\gamma^t,j},\quad
 H_t=B_{\eta\gamma^t,j},\quad S_u=\sum_{t<n}[ut]_n A_t
$$
for integers $u$ prime to $p$; $[\,]_n$ is the least nonnegative residue. Write $L_j=K(E'[\bar\pi^j])$, $\sigma B_a=B_{\gamma a}$. For $r\in\mathbf Z/n$ define the actual algebraic integers
$$
 Z_{u,r,j}=\operatorname{Tr}_{L_j/L_1}(S_u H_r),\qquad
 C_{r,j}=\operatorname{Tr}_{L_j/L_1}(A_0 H_r).
$$
Thus their field $L_1$ is fixed as $j$ varies. For every $j\ge2$,
$$
 \bar\pi^{1-2j}Z_{u,r,j}
       \equiv u C B_{\eta,1} M'_{d,p}(0)\pmod{\pi^{j-1}} .       \tag{1}
$$
The factor $B_{\eta,1}$ never vanishes. Moreover all $\bar\pi^{-j} C_{r,j}$, for a fixed $p,d$ and all $r,j,\eta$, lie in a single finite subset of $L_1$, and
$$
  Z_{u,r-u^{-1},j}-Z_{u,r,j}= n C_{r,j}.                         \tag{2}
$$
At all sufficiently deep levels (for fixed $p,d,\eta$), for each $u$ some $r$ has $Z_{u,r,j}\ne0$. In particular a failure of the original derivative supplies arbitrary-depth divisibility in the fixed tame field for genuinely nonzero weighted sums. Formula (1) reads back the exact derivative from any fixed $u$ and arbitrary $r=r_j$ by taking the limit at the selected embedding. These statements do not establish a sufficiently small archimedean height for the $Z$.

**The exact trace.** By [R85](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R85-the-original-signed-fourier-cells-as-a-bounded-height-opposite-division-tower.md) the wild group is the full cyclic group of order $n$. The congruence for $S_u$ is $S_u\equiv u C\bar\pi^j M'(0)\bmod\pi^{j-1}$. Shifting the weights by any principal element subtracts a constant modulo $n$; this does not change the congruence because $\sum_t A_t=0$. Hence all $\sigma^t S_u$ have the same residue at the fixed embedding. The actual tower distribution gives $\sum_t H_{t+r}=\bar\pi^{j-1}B_{\eta,1}$. Multiplying and summing proves (1). By [R87](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R87-exact-signed-fourier-reciprocity-with-the-same-original-jacobi-section.md) the tame base cell is a nonzero scalar times the original Jacobi section at nonzero opposite $p$-torsion; nonvanishing follows from the unit first coefficient and order four of its integral ordinary germ there. The relation $\sigma^{u^{-1}} S_u-S_u=n A_0$ follows directly by shifting the weights and using zero total mass. Apply the wild trace after multiplication by $H_r$; its Galois invariance gives (2).

**The actual refined ray.** Let $\nu=\mu_U\boxtimes\mu_U$ be the product of the reference measures of the [R43 autocorrelation supplement](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R43-supplement-the-full-original-toric-measure-is-the-jacobi-autocorrelation.md). A primitive ray of depth $j$ has vectors $t b\bmod p^j,\ t$ a unit, for a chosen primitive lift $b$. Refine it by prescribing $t\bmod p$. Changing $b$ simply permutes the $p-1$ scalar labels. At $j\ge2$ the inverse image under the unique primary norm-$p$ letter with the prescribed first direction is a single depth-$(j-1)$ primitive ray, after restriction to primitive inputs, by R43 (2)-(3). The unique scalar label there is determined by $t\bmod p$: on that source direction reduction modulo $p$ of the letter sends a chosen vector to a nonzero scalar multiple of the chosen target vector. In the Smith basis $\operatorname{diag}(1,p)$ this is also immediate since a permitted input has unit first coordinate. Nonprimitive inputs cannot map to primitive vectors under an integral matrix. The other norm-$p$ letters have no preimage. On the right side of R43 (2) the $\pi$ branch vanishes and $[\bar\pi]$ permutes these labels by a scalar. Consequently each refined mass of $\nu$ at depth $j$, multiplied by $\bar\pi^{j-1}$, equals up to sign one of the finitely many depth-one refined masses, with no sum over unresolved labels.

The exact identity of the old section gives $e_d(\mu_d\boxtimes\mu_d)=\sum_y v_d(y)W_d(y)(g_y)_*\nu$ as measures, before testing any particular ray. Each $g_y$ is an integral automorphism at $p$ and takes a refined ray to a refined ray with a permuted scalar label. Its finite coefficients and the finite set of base masses therefore give a single finite alphabet for $\bar\pi^{j-1}$ times the $(\mu_d\boxtimes\mu_d)$-mass of any depth-$j$ refined ray. For fixed $\delta$, the pairs $(\delta\gamma^t,\eta\gamma^{t+r})$ as $t$ varies exhaust exactly the refined slope $(\delta\eta^{-1}\gamma^{-r}:1)$ with second scalar label $\eta\bmod p$. After multiplying their mass by $C^2\bar\pi^{2j}$ and summing over the fixed $p-1$ values of $\delta$, this is exactly $C_{r,j}$. Multiplication by $\bar\pi^{-j}$ leaves the constant $C^2\bar\pi$ times the finite alphabet just described. Since all $C_{r,j}$ belong to $L_1$, their scaled set lies there as well.

**Nonvanishing in the fixed field.** The bounded original branch measures on $\Gamma=1+p\mathbf Z_p$ with masses $A_t/(C\bar\pi^j)$ and $H_t/(C\bar\pi^j)$ are both nonzero. The former is the original $M_d$ of R43 with $\mu=0$; the latter has augmentation $B_{\eta,1}/(C\bar\pi)\ne0$. For a fixed nonzero series in $W[[T]]$ with $W=W(\overline{\mathbf F}_p)$, all sufficiently deep primitive character values are nonzero: divide out the smallest coefficient valuation, let $\lambda$ be the first index with unit coefficient, and evaluate at $T=\zeta_{p^k}-1$. When $\lambda v_p(T)<1$, the term of index $\lambda$ has strictly smaller valuation than all other terms. The finite Fourier transform of the true correlation vector $C_{r,j}=\sum_t A_t H_{t+r}$ is proportional to the product of the first branch at a character with the second branch at its inverse, up to the nonzero normalization and a possible simultaneous inversion of this convention. Both factors are nonzero at all sufficiently deep primitive characters. Hence the $C_{r,j}$ cannot all vanish there. Equation (2) proves the claimed nonvanishing of some $Z_{u,r,j}$.

## Centering in the finite alphabet at both finite places

Put $L=j-1$, $n=p^L$, $e_r=C_{r,j}/\bar\pi^L$, $Y_r=Z_{u,r,j}/\bar\pi^L$. All $e_r$ lie in a finite set $\mathcal B_{p,d}$ of algebraic integers of $L_1$. Indeed the only potential denominator is at $\bar\pi$. After an unramified base extension the local tower there is the cyclotomic tower: the étale complementary character is unramified, and the product of the two characters on $p^j$-torsion is cyclotomic. In $W[\zeta_{p^j}]/W[\zeta_p]$ the relative different has normalized valuation $L$, since the monic relative polynomial $X^{p^{j-1}}-\zeta_p$ is Eisenstein after replacing $X$ by $1+X$ over the tame layer, and its derivative has valuation $j-1$. Differents and the ideal-trace bound are unchanged by the unramified base extension. For every local $x$,
$$
 v_{\bar\pi}(\operatorname{Tr}_{j/1}x)
 \ \ge\frac1{p-1}\left\lfloor (p-1)(v_{\bar\pi}(x)+L)\right\rfloor .
                                                               \tag{3}
$$
Indeed if the integer on the right before division by $p-1$ is $k$, multiplication of $x$ by a tame uniformizer to the power $-k$ puts it in the relative inverse different. Apply this to the integral product $A_0 H_r$. The resulting $e_r$ are integral, so the preceding finite-alphabet assertion gives their claimed fixed finite set. The same argument applies to $Y_r$. More precisely the original integral signed logarithm satisfies $v_{\bar\pi}S_u\ge L-1/p$, by the two-place signed-logarithm theorem. Hence (3) gives $v_{\bar\pi}Y_r\ge L-1/(p-1)$. The subgroup $\mu_4$ acts trivially on all original $B_{a,j}$ by the R85 multiplication identity $R_i^P=1$, since $P(iz)=P(z)$. The fixed subfield of $L_1$ therefore has local value group $4\mathbf Z/(p-1)$; here this notation means $(4/(p-1))\mathbf Z$. Rounding gives
$$
            v_{\bar\pi}Y_r\ge L, \qquad
 M'_{d,p}(0)=0\ \Longrightarrow\ v_\pi Y_r\ge L
       \quad\hbox{at every prime over $\pi$}.                 \tag{4}
$$
The latter follows before taking the trace since the signed logarithm is divisible above $\pi$ everywhere under this condition.

Expand the genuine integers as
$$
 Y_r=\sum_{s<n}[us]_n e_{r-s},\qquad Y_{r-u^{-1}}-Y_r=n e_r.
$$
At each sufficiently deep level choose $r$ with $e_r\ne0$ by the previous Fourier argument. For $E\in\mathcal B_{p,d}$ let $W_E$ be the sum of the integer weights in the first expression at this $r$ belonging to the letter $E$. Write $W_E=n k_E+R_E$ with the centered residue $|R_E|\le n/2$. Use the **same** element $n\sum_E k_E E$ to adjust both $Y_r$ and $Y_{r-u^{-1}}$. This is permitted by changing the integer logarithm representatives by multiples of $n$: every occurring letter occurs in the same cyclic list at either shift, so changes by $n k_E$ can be put on an occurrence of $E$. Denote the resulting two algebraic integers by $\widetilde Y_0,\widetilde Y_1$. Their difference is the genuine $n e_r\ne0$, so at least one is nonzero. Both retain (4). At every complex embedding both have absolute value at most
$$
  n\,K_{p,d},\qquad K_{p,d}=
     \tfrac12\sum_{E\in\mathcal B_{p,d}}\operatorname{house}(E)
            +\max_{E\in\mathcal B_{p,d}}\operatorname{house}(E).
$$
This holds for any $u$. In particular under derivative failure both $\widetilde Y_i/n$ are global algebraic integers of the single field $L_1^{\mu_4}$, of house at most $K_{p,d}$, and form a nonconstant pair. They belong to a fixed finite set independent of depth. This removes the square-root loss in depth for the genuine simultaneous bounds. The constant and field can depend on the study prime.

There is a version with a strictly stronger opposite-place valuation. Choose a generator $\delta$ of $\Delta$, and replace $H_t$ throughout by $B_{\delta\eta\gamma^t,j}-B_{\eta\gamma^t,j}$. The tame calibration is still nonzero for $p>5$: at the opposite tame torsion point, the integral formal expansion of $P$ starts with a unit times the fourth power, and multiplying the parameter by the integer representative of $\delta$ multiplies its leading coefficient by $\delta^4\not\equiv1\bmod p$. By R87 the scalar in front is a common unit for $p$ sufficiently large. Its valuation is thus $4/(p-1)$. All new letters and new raw $Y_r$ are obtained by applying $\sigma_\delta-1$ to the old ones. This automorphism acts trivially on the residue field at the totally ramified opposite prime. Applied to $Y_r/\bar\pi^L$ or an integral $e_r$, it raises a nonnegative valuation to at least $4/(p-1)$ because these elements lie in the $\mu_4$-fixed tame field. The new centering modifies $Y$ by $n$ times these new letters and preserves this gain. The nonvanishing argument still applies because the new tame base mass is nonzero. Under derivative failure the nonzero member now has
$$
 n\,p^{2/(p-1)}
      \ \le\ \exp\left(\operatorname{mean}_{\tau}\log|\tau\widetilde Y_i|\right)
      \ \le\ n K'_{p,d}.
$$
The lower bound uses the product formula and the total weight one half over $\bar\pi$. This extra opposite-place divisibility uses the actual quartic symmetry and the genuine nonprincipal tame calibration.

Finally, the loss of compatibility on centering is explicit. If level $j$ and shift $r$ are fixed, changing integer lifts alters $Y_r$ by $n$ times the integral span of its finite list of letters. Centering fixes that arbitrary choice by the stated weighted counts, with the correction identical on the neighboring pair. Thus (1) and its congruence at each depth survive centering. They do not assert a trace relation between the centered representatives at different depths.

## The canonical classes, their exact interlevel relation, and projection

Fix $p,d,\eta$, including the chosen tame-difference version if desired. Write $\mathcal L$ for the additive subgroup generated over $\mathbf Z$ by every native letter $e_{r,j}$ at every level. This is a finite-rank integral lattice in $\mathcal O_{L_1}$ by the finite alphabet. The actual tower distribution in each of the two measures gives
$$
 \sum_{r'\mapsto r}C_{r',j+1}=\bar\pi^2 C_{r,j},\qquad
 \sum_{r'\mapsto r}e_{r',j+1}=\bar\pi e_{r,j}.
$$
For the first identity, first sum the $p$ children of $H_{t+r}$, then sum the $p$ lifts of $A_t$. Therefore $\mathcal L$ is stable under $\bar\pi$, and also under $\pi=\operatorname{Tr}_{K/\mathbf Q}(\bar\pi)-\bar\pi$. Put $X_{u,r,j}=Y_{u,r,j}/p^{j-1}$. Summing the logarithm weights over the $p$ lifts of each residue gives $p[ut]_n+n p(p-1)/2$, and the latter term times $\sum_r e_{r,j}$ vanishes by the zero mass of the first branch. This proves the exact, uncentered identity
$$
       \sum_{r'\mapsto r} X_{u,r',j+1}=\bar\pi X_{u,r,j}.
$$
In $\mathcal L[1/p]/\mathcal L$ the class of $X_{u,r,j}$ is independent of $r$, by (2), and is $u x_j$, where $x_j$ is the class for $u=1$. Replacing $u$ by a congruent residue modulo $p^{j-1}$ changes nothing here. The properly centered pair gives exactly the same classes. The interlevel formula now reads
$$
              p x_{j+1}=\bar\pi x_j,\qquad x_1=0.               \tag{5}
$$
This quotient, equivalently $\mathcal L\otimes(\mathbf Q_p/\mathbf Z_p)$, decomposes into the two components at $\pi,\bar\pi$: indeed $\mathbf Z_p[\bar\pi]=\mathbf Z_p[i]$, as the imaginary part of a Gaussian prime of norm $p$ is prime to $p$. In the component at $\bar\pi$ the relation gives $p(x_{j+1}-\pi^{-1}x_j)=0$, so $p x_j^{(\bar\pi)}=0$ at every level. Under $M'(0)=0$ the $X_{u,r,j}$ are globally integral by (4), and hence $x_j$ lie in the fixed finite group
$$
 ((\mathbf Q\mathcal L)\cap\mathcal O_{L_1})/\mathcal L .
$$
Its $p$-primary part has finite exponent. In the $\pi$-component $\bar\pi$ is a unit and $x_j^{(\pi)}=\bar\pi^{-k}p^k x_{j+k}^{(\pi)}$, giving $x_j^{(\pi)}=0$ for every $j$. In particular $pX_{u,r,j}\in\mathcal L$ for every $r,j,u$ under derivative failure. Conversely, if all $x_j^{(\pi)}=0$, then at each place over $\pi$ the $X_{1,r,j}$ belong to the integral completion of the lattice. Formula (1) and the nonzero fixed tame base mass force $M'(0)=0$.

There is also an exact limit in the fixed lattice $\mathcal L_\pi=(\mathcal L\otimes\mathbf Z_p)^{(\pi)}$. Indeed (5) says that successive terms $\bar\pi^{-j}Y_{1,0,j}^{(\pi)}$ differ by a member of $p^{j-1}\mathcal L_\pi$. They converge in $\mathcal L_\pi$, and at the original embedding their limit is precisely $C B_{\eta,1}M'_{d,p}(0)$, by (1). For the tame difference use the corresponding nonzero difference of base masses. This compatibility concerns a new fixed lattice at each study prime.

The target field can be reduced to $K$ at the cost of fixed denominators depending on $p$. Let $b$ be the true nonzero tame base mass in the chosen version. There exists $\beta\in\mathcal O_{L_1}$, $\beta\equiv1\bmod p$, with $\operatorname{Tr}(\beta E/b)\ne0$ for all nonzero letters $E$ in the finite actual alphabet, where the trace is from $L_1$ to $K$. Each pairing is a nonzero linear form by nondegeneracy of the field trace, and a full affine lattice cannot be covered by finitely many proper linear hyperplanes over an infinite field. The trace of $\beta$ is a $p$-unit since $[L_1:K]=p-1$. The functional $\lambda(v)=\operatorname{Tr}(\beta v/b)/\operatorname{Tr}(\beta)$ sends $b$ to one and detects every nonzero letter. The same logarithm congruence at all tame conjugates uses the original fixed embedding throughout: the tame action fixes $S_u$, permutes $b$ together with its matching second branch, and the original derivative is independent of that permutation. Consequently $\bar\pi^{-j}\lambda(Y_{u,r,j})\equiv u C M'_{d,p}(0)\bmod\pi^{j-1-O_p(1)}$. Under failure the two finite-place estimates and nonzero neighboring difference persist in $K$ after a single integer denominator independent of $j$, chosen to clear the fixed functional on $\mathcal O_{L_1}$. This provides the same target field at all primes but does not identify the resulting numbers at different primes.

## Complex correlations of the original signed division cells for a fixed Gaussian dilation

Use $K=\mathbf Q(i)$, the two original rows $d=137,219$, and a fixed sufficiently large split prime $p=\pi\bar\pi$. The original signed cells of [R85](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R85-the-original-signed-fourier-cells-as-a-bounded-height-opposite-division-tower.md) are $B_{a,j}=C\bar\pi^j\mu_d(a+p^j\mathbf Z_p)$. Put $A_j(a)=\sum_{\delta\in\Delta}B_{\delta a,j}$ on the units modulo $q=p^j$, with $\Delta=\mu_{p-1}$. Write $z$ in doubled period units, $D=4d$, and $F(z)=P_d(2\Omega z)$. Equip this genuine section with the norm $|f(z)|=|e^{-\pi D|z|^2/2}F(z)|$ and put $I_d=\int_{\mathbf C/\mathbf Z[i]} |f(z)|^2\,dz>0$, using probability area. Nonvanishing and invariance under $i$ are proved in the [original signed-section theorem](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R43-the-two-fixed-jacobi-sources-as-signed-integral-squares.md).

Let $g\in K^\times$ be a unit at $\bar\pi$ with $Ng\ne1$. It acts on the indices via its image in $K_{\bar\pi}=\mathbf Q_p$, including for a fixed rational generator $g=1+p$. Then at every fixed complex embedding and for each integer $h$,
$$
 \lim_{j\to\infty}\frac1{\varphi(p^j)}\sum_{a\ {\rm unit}}
     A_j(g^h a)\overline{A_j(a)}
      = 4(p-1)C^2 I_d\,{\boldsymbol1}_{h=0}.                     \tag{1}
$$
For every fixed $m$ this proves
$$
 \lim_{j\to\infty}\frac1{\varphi(p^j)}\sum_{a\ {\rm unit}}
        \left|\sum_{h=0}^{m-1}A_j(g^h a)\right|^2
        =4m(p-1)C^2 I_d.                                         \tag{2}
$$
In particular there are no complex functions $V_j$ on these finite groups with $A_j(a)=V_j(ga)-V_j(a)$ and uniformly bounded normalized $L^2$ norm as $j\to\infty$. For a generator $g$ of the wild units, with the corresponding fixed logarithm coordinate $u$ satisfying $g=(1+p)^{u^{-1}}$, the normalized $L^2$ norm over conjugates of $S_{u,j}/p^{j-1}$ tends to infinity by its exact difference formula. An archimedean geometric mean need not obey this conclusion.

## A fixed nilmanifold for the actual arithmetic phases

Use $e(t)=\exp(2\pi i t)$. Let $G=\mathbf C\times\mathbf R$ with multiplication
$$
  (w,s)(z,t)=(w+z,s+t-\tfrac D2\Im(\bar w z)).
$$
The integral points $\Gamma=\mathbf Z[i]\times\mathbf Z$ form a cocompact lattice since $D$ is even. The arithmetic theta multiplier gives $f(w+h)=e(D\Im(\bar h w)/2)f(w)$ for $h\in\mathbf Z[i]$, so $\Phi(\Gamma(w,s))=e(s)f(w)$ is a fixed smooth function on the compact manifold $\Gamma\backslash G$. Its central character has frequency one. A Gaussian integer $b\ne0$ gives a well-defined endomorphism $[b](w,s)=(bw,Nb\,s)$.

The exact [R87 reciprocity theorem](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R87-exact-signed-fourier-reciprocity-with-the-same-original-jacobi-section.md) identifies every $B_{a,j}$ with $Cc_j$ times the original arithmetic point value at $aS_j$, with $|c_j|=1$. The unit used to choose the cyclic generator can be absorbed by changing the variable $a$ throughout a complete unit average. We can therefore take $S_j$ to be represented by $v_j=1/\bar\pi^j$. The [genuine chirp formula in the R85 house supplement](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R85-supplement-a-uniform-house-bound-for-every-original-signed-cell.md), applied at the opposite marking, identifies
$$
 B_{a,j}=Cc_j\Phi(x_j(a)),\qquad
    x_j(a)=\Gamma(av_j,c'_j a^2/q)
$$
in this reindexing, for an integer $c'_j$. Indeed the root-of-unity phase for $v_j$ is $e(c'_j/q)$, and multiplication by the ordinary integer $a$ raises this phase to the power $a^2$. This orbit is periodic modulo $q$: the horizontal change for $a+q$ is the lattice element $qv_j$, its pairing with $av_j$ is zero, and the central change is integral. It is a one-parameter polynomial sequence of degree at most two in the lower central filtration. For every fixed Gaussian integer $b$ that is a unit at the study place there is the equality of values
$$
             B_{ba,j}=Cc_j\Phi([b]x_j(a)).
$$
In fact the genuine ratio $R_b^P(z)=F(bz)/F(z)^{Nb}$ is evaluated by R85's Gaussian multiplication identity. Its Gaussian factors cancel since $|bz|^2=Nb\,|z|^2$. This also gives $B_{ia,j}=B_{a,j}$, since $P_d(iz)=P_d(z)$ and $Ni=1$.

## Equidistribution on the complete periodic orbits

We use the one-parameter quantitative Leibman theorem of [Green and Tao, Annals of Mathematics 175 (2012), Theorem 2.9](https://annals.math.princeton.edu/2012/175-2/p02). For clarity, the following consequence only uses it on a fixed rational nilmanifold and with a fixed test-function error. If $x_j(n)$ are periodic one-parameter polynomial orbits and they fail to tend to Haar measure there, a subsequence admits a fixed nonzero integral horizontal character which is constant on the entire projected orbit. Indeed choose a fixed error, repeat each period an arbitrarily large number of times, and apply Theorem 2.9. The possible obstructing horizontal characters belong to a fixed finite set. An infinite subsequence of period repetitions for each $j$ has the same character; the smoothness-norm bound as the repetition lengths tend to infinity forces the coefficients of the projected positive-degree polynomial to vanish modulo one (in our application these projections are linear). Pass to a subsequence of $j$ to fix the character. Left quotients can be converted to right quotients by inversion.

For $x_j(a)$ alone such a character would be given by a fixed nonzero $k\in\mathbf Z[i]$ with $\Re(k v_j)\in\mathbf Z$ at infinitely many $j$. This forces $\bar\pi^j\mid k$: writing $\alpha=\bar\pi^j$, the congruence $q\mid \Re(k\bar\alpha)$ forces $\alpha\mid k$ after multiplication by 2 and reduction modulo $\alpha$, since $\alpha,\bar\alpha$ are coprime and $p$ is odd. This is impossible. For the product $(x_j(a),x_j(r_j a))$, where $r_j$ is an integer representative of a fixed $p$-adic unit $r\bmod p^j$, failure of Haar equidistribution would instead give $\bar\pi^j\mid k_1+r_j k_2$ for a fixed pair of Gaussian integers, not both zero. Passing to the limit gives $k_1+r k_2=0$ in $K_{\bar\pi}$. This is impossible when $r\notin K$. The conclusions for both orbits also hold when $a$ is restricted to units: use the difference between the full period average and its restriction to $a=pb$. On that latter orbit the horizontal coefficient acquires a single factor $p$, leaving the preceding contradiction valid as $j$ tends to infinity.

## The actual pairings

Expanding the two tame sums and reindexing gives the normalized correlation as $p-1$ times the sum over $\delta\in\Delta$ of the normalized unit averages of $B_{\delta g^h a,j}\overline{B_{a,j}}$. For $\delta\notin K$, the multiplier $\delta g^h\notin K$. The product orbit equidistributes on two copies of the manifold and the integrals of $\Phi$ and $\bar\Phi$ vanish by their central characters. Every such term tends to zero.

The intersection $\Delta\cap K$ is $\mu_4$, and each of its four elements acts trivially on these original signed values. If $h=0$, the single-orbit Haar result gives $C^2 I_d$ for each of the four terms. For $h\ne0$, write $g^h=b/c$ with Gaussian integers $b,c$ that are units at $\bar\pi$. Replace the unit variable by $ca$. The average now tends to $C^2\int\Phi([b]x)\overline{\Phi([c]x)}\,dx$ by the single-orbit result. The integrand has central frequency $Nb-Nc\ne0$, and its integral vanishes. This proves (1). Expanding the square and shifting the variable by the unit $g^h$ gives (2). A coboundary with $L^2$ norms at most $H$ along any unbounded subsequence would bound the left side before the limit in (2) by $4H^2$ for every $m$, contradicting (2). The difference relation for the normalized logarithm integer identifies it with such a primitive on the wild cyclic orbit, and the tame group acts trivially, proving the assertion about $S_{u,j}$.
