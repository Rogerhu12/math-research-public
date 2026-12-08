# Strict fourth-power growth of the original positive cubic support or the first escaping dyadic pole layer

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。完整源blob `b6a35d5af23e5b133fe3ce116eaca8093817c845`；root全文并核R2094二次/三次理想和、实际首脱层和全商合并，独立读Stark原Lemma3小框及Thorner–Zaman显式公式。全部所列常数有效，幂尺寸窗口只在明确排除的唯一Page角色之外使用。

Let $E/\mathbf Q$ be non-CM and let $J=j(E)$. The primes in a level in this note are actual nonsplit-Cartan normalizer primes greater than $37$ of this one curve. Write $P_K$ for the product of their attained normalizer powers with the same actual quadratic quotient $K$. The powers may be truncated. Write $P_{\rm all}$ for the product over all fields. Let $k$ be the quadratic two-division sign field, and $d=|\operatorname{disc}k|$. Unless otherwise indicated, $k$ is a genuine quadratic field, of either signature. Set
$$
 U=\prod_{\substack{q\ge5,\ v_q J>0\\3\nmid v_qJ}}q,\quad
 T_j=\prod_{\substack{q\ge5,\ v_qJ<0\\v_2(-v_qJ)=j}}q,\quad
 D_0(x)=\frac{\log^2(3x)}{(\log\log(30x))^6}.
$$
There are absolute effective $a,c,c_1>0$ with these properties.

* For $K\ne k$ and $P=P_K$, if $d\le D_0(P)$, then $U\ge c_1P^{4+c}$. In particular an attained $p^h$ with $p\mid U$ costs $U/p\ge c_1p^{(4+c)h-1}$. All the primes on the left are **positive** cubic contacts.
* For $K=k$ and $P=P_k$, if $d\le D_0(P)$ and $U\le P^a$, the genuine first dyadic level $2^m$ escaping the nonsplit normalizer has $m=2,3$, or $4$, and $T_{m-1}\ge c_1P^{4+c}$. All poles have $2^{m-1}\mid -v_qJ$. No agreement with the division points of a CM comparison curve is assumed.
* With possibly smaller $a,c,c_1$, suppose $d\le D_0(P_{\rm all})$ and $U\le P_{\rm all}^a$. For sufficiently large $P_{\rm all}$ the field $k$ is an attained imaginary quotient, and its **one actual first layer** satisfies $T_{m-1}\ge c_1 P_{\rm all}^{4+c}$. For the trivial two-division sign the hypotheses with $d=1$ instead bound $P_{\rm all}$ absolutely and effectively.

The bounds hold for every finite attained product in the indicated groups. Thus the first assertion is a single-original-prime obstruction even if the curve has just one exceptional prime, and the third assertion retains every other signed group. For instance, in the second or third assertion the selected shallow pole support cannot, at unbounded levels, be carried by primes of product at most a fixed constant times the fourth power of the level; all more deeply divisible poles remain unrestricted. Under the first assertion the same conclusion concerns the positive cubic numerator alone. A power-sized field-discriminant version with one Landau--Page exception is given in §4.

The fourth-power estimates with an arbitrary loss in the exponent, the inertia calculations and the two Burgess sums used below are [R2094, Theorems A--D and full proofs](../results/R2094-positive-numerator-support-and-the-first-escaping-dyadic-stratum.md). The strict fixed CM comparison in [the original same-CM first-discrepancy theorem](../results/R2118-a-strict-power-improvement-for-the-first-discrepant-pole-layer.md) uses one identified CM module and a scalar discrepancy. Here the long-character conductor in the first result is the actual positive numerator; in the second it is the rotation representation of the actual escaped $S_4$. In each case a *smaller* field controls a positive part of its Euler logarithm. Neither the choice of a new comparison prime nor a second actual exceptional prime enters the argument.

## 1. The positive cubic numerator

Fix $K\ne k$, $P=P_K$. Lemos's exclusion of a rational two-isogeny for an actual exceptional prime implies transitivity on the three nonzero two-torsion points. The nontrivial sign then gives $H=\mathbf Q(E[2])$ with group $S_3$. Take either nontrivial cubic character $\theta$ of $H/k$ and set $\mu=\chi_K\circ N_{k/\mathbf Q}$. Thus $\theta^\iota=\bar\theta$, $\mu^\iota=\mu$, and $\mu$ is a nontrivial quadratic character. At every odd ramified prime of $K$ the two-division field sign is also ramified, by the all-primes inertia theorem. The ramified quadratic extension $k$ cuts the full quadratic tame inertia there, so $\mu$ is unramified at odd primes of $k$. At $q\ge5$ the conductor of $\theta$ consists precisely of all primes over the primes of $U$, each with exponent one: a Tate prime fixes a two-line; geometric inertia of order divisible by three in the potentially good case is detected faithfully on its three-primary part on $E[2]$ and is equivalent to $3\nmid v_qJ$ at positive valuation. The sign field is unramified at these $q$. Thus the variable norm conductor of $\theta$ and $\mu\theta$ is $U^2$, including both components of split primes. At $2,3$ bounded extension degrees give absolute bounds. In particular the rational characters $\chi_k,\chi_K,\chi_k\chi_K$ are nontrivial and distinct, and all three have conductor $\ll d$: the odd supports of the last two are contained in that of the first, and all dyadic exponents are at most three.

Delete the rational primes of $S$ dividing $6dU$ in every Euler product (indicated by $*$). Put
$$
 A(s)=\zeta_k^*(s)L_k^*(s,\mu\theta),\qquad
 B(s)=L_k^*(s,\mu)L_k^*(s,\theta),\qquad \rho=\operatorname{Res}_{s=1}A(s).
$$
For each fixed small $e>0$, the full proof of R2094 A gives, with $H_0=20+U$ and $X=H_0^{1/2+e}$,
$$
 A(X)=\rho X+O_e(XH_0^{-b_e}),\qquad B(X)=O_e(XH_0^{-b_e}),             \tag{1}
$$
where $A(X),B(X)$ denote rationally normed sharp sums and $b_e>0$, provided $d\le H_0^{a_e}$ for sufficiently small effective $a_e$. To be explicit about the two separate estimates, the variable ideal character in the first sum is $\mu\theta$, in the second it is $\theta$. Their long sum beyond $H_0^{1/2+e/8}$ and tail at one save a power. R2094 counts the kernel $\zeta_k^*$ with its actual Euler residue and the nonprincipal kernel $\mu$ with zero linear term. Multiplying out the two hyperbolas gives (1) separately. The narrow inverse class representative has norm $\ll d^{3/2}$; the totally positive unit strip in a real field is subdivided into intervals of log length at most one and balanced by determinant-one diagonal dilation. After balancing, products of two elements use the **squared** dilation, so the nonzero norm separation and divisor energy hold independently of the location of the sector. The number of class-sector pairs and the residue decomposition cost only $d^{O(1)}$. These are the moving-signature estimates of R2094, needed here also for $k$ real. Its effective least-prime argument gives $P\ll(6dU)^C$; this makes $\log H_0\gg\log P$ under $d\le D_0(P)$ as $P$ grows. Bounded $U$ is covered by this same inequality.

Write $A(s)=\sum a(n)n^{-s}$. At a split rational prime $r\notin S$ the coefficient of $r^{-js}/j$ in its logarithm is
$$
       2+2\mu(\mathfrak r)^j\Re\big(\theta(\mathfrak r)^j\big)
       \ \ge\ \tfrac12(1+\mu(\mathfrak r)^j).
                                                                    \tag{2}
$$
If $\mu^j=1$ the left hand side is $4$ or $1$, because a third root has real part $1$ or $-1/2$. If $\mu^j=-1$ it is $0$ or $3$, and the lower bound is zero. At an inert rational prime $\theta((r))=1$ by conjugation and odd order, and $\mu((r))=1$ as its norm is a square. These factors involve only even rational powers. The right hand coefficients in (2) are one quarter of the logarithmic coefficients of $\zeta_{kK}^*=\zeta_k^*L_k^*(\mu)$ at split primes; at inert primes the same quarter inequality holds as well. In particular $0\le a(n)\le d_4(n)$, by exponentiation and the degree-four bound, and $B$ has coefficients $\chi_K(n)a(n)$, since $\mu$ twists the two factors of $A$. If $\chi_K(r)=-1$ and $\theta(\mathfrak r)=1$ at a split prime, its entire positive Euler factor is $(1-r^{-2s})^{-2}$. Thus any $n$ with $a(n)>0,\chi_K(n)=-1$ must have to an odd power a rational prime $r$ split in $k$, inert in $K$, with a nontrivial three-cycle on $E[2]$.

Such an $r$ is not a Tate prime: in residue characteristic at least five the trace on a Tate $E[2]$ is $1+r=0\bmod2$, whereas that of the three-cycle is odd. Retain the specified Frobenius lift in a totally ramified good extension as in R2094 A. The prime-field Hasse trace $a_r$ is odd. It cannot be its own exceptional coefficient, which would be potentially supersingular and have prime-field trace zero. The same $a_r$ is zero modulo each attained prime power belonging to $K$, since the lift is in the outside, trace-zero coset. Consequently $r\ge P^2/4$.

## 2. The first escaping dyadic layer

Suppose now $K=k$ and $P=P_k$. The field $k$ is imaginary. We use the *actual*, not abstract, $S_4$-quotient in R2094 B. The non-CM rational points on level 16 that could delay a first escape have pole valuation 16, incompatible with the original large $p$; therefore the first escape has $m\in\{2,3,4\}$. At the preceding layer all pole valuations are divisible by $2^{m-1}$. The quotient of the permitted reduction lifts by the principal Cartan-unit kernel $1+2\mathcal O$, where $\mathcal O=(\mathbf Z/2^m)[\zeta_3]$ is $V_4\rtimes S_3$, and its actual image, surjective to $S_3$, must be full, since a complement would restore the forbidden normalizer. Denote the resulting full $S_4$ field by $N$, let $\chi=\chi_k$ be its sign, let $\sigma$ be its standard three-dimensional representation and let $\varrho=\sigma\otimes\chi$. Let $\tau$ be the irreducible two-dimensional standard representation of the $S_3$ quotient on $E[2]$. Put $T=T_{m-1}$, $H_0=20+T$. A Frobenius four-cycle outside the deletion set gives either an actual good lift with trace of dyadic valuation $m-1$ and hence $r\ge P^2/4$, or a true Tate pole $r=-1\bmod P$. Indeed the cycle is odd, so the common original Cartan sign is negative, and the trace valuation follows from the first escape (a zero trace modulo $2^m$ would give scalar square). These are the original local facts in R2094 B. Here a four-cycle at a Tate prime is not discarded.

Delete primes over $6dUT$ throughout. The positive and negative series are now
$$
 A(s)=\zeta^*(s)L^*(s,\varrho),\qquad
 B(s)=L^*(s,\chi)L^*(s,\sigma),\qquad \rho=\operatorname{Res}_{s=1}A(s).
$$
The first-escape proof in R2094 expresses $\varrho,\sigma$ as inductions from the two real characters of a partition stabilizer over the genuine cubic two-point field $F$. The two active residue components at every $r\mid T$ give norm $T^2$; the remaining factors over $6dU$ are included in its small modulus. Its class-sector and Burgess estimates over $F$ give (1) for $X=H_0^{1/2+e}$ provided $dU\le H_0^{a_e}$, with the rational fixed kernels now $1,\chi$. The same least-prime proof gives $P\ll(6dUT)^C$. Thus $\log H_0\gg\log P$ and $dU\le H_0^{a_e}$ follow for large $P$ after imposing $d\le D_0(P), U\le P^a$, choosing $a$ after $e$. The estimate is for the first truly escaping index $m$, uniformly in its three possibilities.

The coefficients of $B$ are $\chi(n)a(n)$. For an unramified $g$ the traces of $1\oplus\varrho$ give the logarithmic coefficients of $A$ evaluated at its powers. The complete table at a single group element is
$$
\begin{array}{c|rrrrr}
g&1&(12)&(12)(34)&(123)&(1234)\\ \hline
1+\operatorname{tr}\varrho(g)&4&0&0&1&2\\
1+\chi(g)-\operatorname{tr}\tau(g)&0&0&0&3&0 .
\end{array}
$$
Consequently $0\le a(n)\le d_4(n)$, and its logarithmic coefficients minorize one third of those of $\zeta_k^*(s)/L^*(s,\tau)$. At an odd transposition all odd powers have zero logarithmic coefficient, so the Euler factor is supported only on even exponents. Thus every $n$ with $\chi(n)=-1$ and $a(n)>0$ has a four-cycle prime to an odd power. The ratio in the minorant only uses the old $S_3$ two-division field: $L(s,\tau)=L_k(s,\theta)$, with $\theta$ a nonreal cubic character whose norm conductor is $\ll (6U)^{C}$ for an absolute $C$. The degree of this field and the small moduli above $2,3$ remain bounded. In particular the potentially large conductor $T^2$ of the two real Hecke characters over $F$ does not enter this minorant.

## 3. Normalization of the positive mass and the large-prime tail

We specify the constants because positivity by itself would not yield an exponent strictly exceeding four. In this section $H_0$ is the positive support or pole support appropriate to the assertion; write $s_x=1+1/\log x$, $X=H_0^{1/2+e}$, $z=X^\lambda$, $y=X^{1-\lambda}$ with an absolute $0<\lambda<1/4$ to be fixed. Write $\alpha=1/4$ in §1 and $\alpha=1/3$ in §2. There are absolute effective constants $C_1,C_2$ independent of $e,\lambda$ such that for sufficiently large $H_0$ (the threshold may depend on $\lambda$) and sufficiently small $a$,
$$
 A(s_X)\le C_1\rho\log X,\qquad
 \rho\gg(\log(3H_0))^{-C_2},\qquad
 A(s_z)\le 2\lambda^\alpha A(s_X).                              \tag{3}
$$
These statements apply with $0<e<1/20$; only the admissible power of the small moduli in (1) shrinks with $e$.

First, for each of the rational primitive quadratic characters of conductor $f\ll d$ here, the class number formula gives $L(1,\gamma)\gg f^{-1/2}$ effectively, also for real fields because the regulator of a real quadratic field is bounded below absolutely. Splitting at $f^2$ and using complete periods gives $|L'(\sigma,\gamma)|\ll\log^2(3f)$ on $1\le\sigma\le2$. Thus $L(s_z,\gamma)$ and $L(s_X,\gamma)$ are both $(1+o(1))L(1,\gamma)$ for each fixed $\lambda$, uniformly and effectively if $d\le C D_0(P)$ with fixed $C$, since $\sqrt d\log^2(3d)/\log H_0=o(1)$. This last uniformity allows the fixed constant in changing from $P_{\rm all}$ to $P_k$. Removed Euler factors of any bounded-degree series in the proof have logarithmic derivative $O((\log\log(30H_0))^2)$ on $\sigma\ge1$: the primes removed divide an integer of size $H_0^{O(1)}$, and $\sum_{\ell\mid n}\log\ell/(\ell-1)$ has this bound by splitting at $(\log(3n))^2$. Their product or inverse at one is at most a fixed power of $\log(3H_0)$, and their ratios across the stated interval tend effectively to one.

For a nonreal finite-order Hecke character of a quadratic field, at real $1\le s\le1+A/W$ its real logarithmic derivative is $O_A(W)$, $W=\log(3d N\mathfrak f)$. The bound is effective in both signatures, the archimedean degree and sign parameters being bounded. The proof from the Hecke explicit formula is written out in [the one-original-rotation theorem, §3](../results/R2119-one-original-rotation-character-and-all-other-quotient-field-conductors.md): the nonnegative trigonometric polynomial $3+4\cos t+\cos(2t)$ gives the zero-free region near one since the square character has no pole, then one compares the explicit zero sum to its absolutely convergent evaluation to the right. [Thorner--Zaman, Lemma 2.1](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-p.pdf#page=9). In §1 apply this to $\mu\theta$, of order six; $W\asymp\log H_0$. At $1+1/W$ the Euler product gives $|L_k|\ge1/\zeta_k(1+1/W)\gg W^{-2}$, and the derivative bound on the interval gives $L_k(1)\gg W^{-2}$ and $L_k(s_X)/L_k(1)\ll1$. These values are real positive because the split ideal factors are conjugate, the inert factors positive, and a real character value at a ramified prime contributes a positive factor. This last property also follows by continuity and nonvanishing at one after the deletions.

In §2 the character inducing $\varrho$ is real, so an appeal to the nonreal-character statement would be incorrect. Instead $N/\mathbf Q$ is Galois of degree 24 and $|\operatorname{disc}N|\ll(6dUT)^{C}$: the only moving ramification is tame and at $2,3$ bounded-degree local possibilities have bounded discriminants. In the Artin factorization of $\zeta_N$ the entire $L(s,\varrho)$ occurs to the third power. All other nontrivial factors are entire here: they are a Dirichlet quadratic character, the dihedral induction from the cubic character of the $S_3$ quotient, and the other partition-stabilizer induction. In the standard effective zeta zero-free region near one a possible real zero of $\zeta_N$ is simple, so none of the zeros of $L(s,\varrho)$ lies in that region, including real zeros. This is the high-multiplicity argument already used for this actual $S_4$ field in R2094. For clarity, write $W=\log(3|\operatorname{disc}N|)$. For $1\le s\le1+A/W$ the Hecke explicit formula over the cubic field $F$ gives $|L'/L(s,\varrho)|\ll_A W$. Indeed its conductor-discriminant logarithm is $O(W)$ by its occurrence in $\zeta_N$, its gamma degree is three, and the nonnegative real reciprocal sum of its zeros is $O_A(W)$ by comparison to the corresponding sum at $1+(A+1)/W$. In fact only the box $1-\Re s\le c/W,\ |\Im s|\le c/W$ near the real point is needed. For a zero outside that box, either $s-\Re\beta\gg 1/W$ or $|\Im\beta|\gg1/W$; in either case the kernel $(s-\Re\beta)/|s-\beta|^2$ is at most a constant (depending on $A,c$) times the kernel at $1+(A+1)/W$. Here $\beta$ denotes the complex zero. At the right-hand point absolute convergence bounds its logarithmic derivative by $-3\zeta'/\zeta$. A factor of the imprimitive series can first be restored to the primitive finite-order Hecke series as in R2094. The bound $L(1,\varrho)\gg W^{-3}$ and the ratio $L(s_X,\varrho)/L(1,\varrho)\ll1$ follow by the same Euler comparison. Equivalently one can use $W'=\max(W,\log H_0)$ throughout, which is $\asymp\log H_0$ under the small-modulus condition and keeps all interval constants absolute. The degree-three bounds are valid without assuming any Artin holomorphy conjecture. The effective Dedekind-zeta zero-free region with at most one simple exception appears e.g. in [Stark, *Some effective cases of the Brauer--Siegel theorem*, Invent. Math. 23 (1974), Lemma 3](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0023/PPN356556735_0023.pdf#page=146); the needed statement and the $S_4$ factor's multiplicity are also the inputs in [R2040 §2](../results/R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md).

Since $\zeta(s_X)\sim\log X$, these estimates prove the first two inequalities in (3). For the third, at a prime power with nonnegative logarithmic minorant, termwise subtraction at $s_X<s_z$ preserves the inequality for $\log A(s_X)-\log A(s_z)$. In §1 this gives
$$
   \frac{A(s_z)}{A(s_X)}\le
        \left(\frac{\zeta_{kK}^*(s_z)}{\zeta_{kK}^*(s_X)}\right)^{1/4}
        =\lambda^{1/4}(1+o(1)).
$$
Indeed $\zeta_{kK}=\zeta L(\chi_k)L(\chi_K)L(\chi_k\chi_K)$, with the three distinct nonprincipal characters estimated above. In §2 it gives
$$
   \frac{A(s_z)}{A(s_X)}\le
   \left(\frac{\zeta_k^*(s_z)}{\zeta_k^*(s_X)}
              \frac{L^*(s_X,\tau)}{L^*(s_z,\tau)}\right)^{1/3}.
$$
The first ratio is $\lambda(1+o(1))$. The second is $\le \exp(C(\log(3dU))/(\lambda\log X)+o(1))$, by the nonreal cubic Hecke bound over $k$. Choose $a$ after $\lambda$ so that this contributes less than a factor two after taking the cube root. The finite deletion ratio is $1+o(1)$. This proves (3).

Suppose there is no good-type detector prime through $y$. In §2 first bound the total contribution to $A(X)-B(X)$ from all integers divisible by a detector that is a Tate pole, including small ones. By $a(n)\le d_4(n)$ and $d_4(rn)\le4d_4(n)$, this is
$$
 \ll X\log^3(2X)\sum_{\substack{r\le X\\r=-1\bmod P,\ r>1}}\frac1r
 \ll X\log^4(2X)/P.
$$
Here the first term of the progression, $P-1$, also satisfies the estimate. If $P$ is at most $(\log(3H_0))^{C_2+6}$ the desired lower bound for $T$ already holds effectively after adjusting the constant. Otherwise this error is $o(\rho X)$. In §1 there are no detector poles.

Every remaining $n$ of nonzero negative-sign weight is divisible by a detector prime $r>y$; it occurs exactly once since $y>\sqrt X$. Its coefficient factors as $a(r)a(n/r)$ with $a(r)\le4$. The elementary rational prime upper bound and $n/r\le z$ give
$$
 0\le A(X)-B(X)
 \ \le\ o(\rho X)+\frac{C X}{\log y}
                 \sum_{b\le z}\frac{a(b)}b
 \ \le\ o(\rho X)+\frac{\mathrm e C X}{\log y} A(s_z)
 \ \le\ o(\rho X)+ C'\frac{\lambda^{1/4}}{1-\lambda}\rho X .
$$
The irrelevant first term is absent in §1, and we used the weaker of the two exponents in (3). The constants $C,C'$ are absolute and independent of $\lambda,e$. Choose $\lambda$ so that the last coefficient is less than $1/3$, next $e=\lambda/8$, and then choose the earlier small-modulus exponents. This contradicts (1) and the polylogarithmic lower bound for $\rho$. Therefore a genuine detector gives
$$
  P^2/4\le r\le (20+U\ {\rm or}\ 20+T)^{(1/2+\lambda/8)(1-\lambda)}.
$$
The exponent is strictly smaller than $1/2$; this proves both strict assertions with absolute effective constants. The bounded ranges are absorbed using R2094's effective initialization in each case.

For the total product use R2094 C, $P_{\ne k}\ll(6dU)^{C_0}$, also for trivial or real sign. Under $d\le D_0(P_{\rm all}),U\le P_{\rm all}^a$ it gives $P_k\gg P_{\rm all}^{1-2C_0a}$ for large $P_{\rm all}$, so $k$ must be an attained imaginary quotient. The ratio of $\log P_k$ to $\log P_{\rm all}$ is bounded below, implying $d\le C D_0(P_k)$ for fixed $C$, and we may decrease $a$ to have $U\le P_k^{a_{\rm second}}$. Apply the second result and take $a$ small enough that $(1-2C_0a)(4+c_{\rm second})>4$. This proves the third result and the stated small-range alternative. This step controls the same $T_{m-1}$; no sum over the three candidate layers is substituted for it.

## 4. A single possible exceptional real character on a power-sized discriminant window

Here is an effective extension distinguishing the cause of the discriminant restriction. Fix a scale $L\ge 41$ and a sufficiently small absolute $a'>0$. Among all $d\le L^{a'}$ let $\chi_*$ denote the possible single classical Landau--Page exceptional primitive real character at $Q=1000L^{2a'}$. Its absence imposes no exception. The criterion means that none of the specified primitive characters is this character; it does not require computing a zero of any Hecke $L$-function. Then:

1. For $P_K\ge L,\ K\ne k$, the strict effective lower bound $U\gg P_K^{4+c}$ holds if $\chi_k,\chi_K,\chi_k\chi_K$ all avoid $\chi_*$. Thus when $\chi_k\ne\chi_*$ the only possible missing quotient characters are $\chi_*$ and $\chi_k\chi_*$. If $k$ is imaginary their parities allow at most one of these to be an actual quotient.
2. For $K=k,\ P_k\ge L,\ U\le P_k^{a'}$, only $\chi_k$ must avoid $\chi_*$ for the strict effective bound on $T_{m-1}$.

All three rational conductors in the first assertion are $\ll d$ with absolute factor at most $8$ (their odd radicals divide $d$); the second uses only $\chi_k$. The standard effective Landau--Page zero-free region with at most one real character, at a **common** cutoff $Q$, and the explicit-formula comparison give $|L'/L(s,\gamma)|\ll_A\log Q$ for each nonexceptional listed character and $1\le s\le1+A/\log Q$. To see this, use the common zero-free region of width $\gg1/\log Q$ through height one, then compare the positive real reciprocal sum over zeros with its value at $1+(A+1)/\log Q$, where the Euler product bounds the logarithmic derivative. Hence $L(1,\gamma)\gg1/\log Q$ by the Euler-product lower bound at that right endpoint, and ratios between $1,s_X,s_z$ differ from one by a factor $\exp(O(\log Q/(\lambda\log X)))$. The effective coarse bound gives $\log H_0\gg\log P$ after shrinking $a'$ (and in the second assertion its exponent on $U$); thus $\log Q/\log X=O(a')+o(1)$ **uniformly** in $L\le P$. Decrease $a'$ after choosing $\lambda$ so that (3) still holds, with two replaced, if necessary, by another fixed absolute constant. The proofs of (1), the cubic-Hecke ratio, and removal of true poles are unaffected. [Ford--Maynard--Tao, Lemma 2.1](https://www.ford126.web.illinois.edu/wwwpapers/primegaps_chains.pdf#page=4). No ineffective use of Siegel's lower bound is hidden here; on the smaller $D_0(P)$ window §3 handles all characters including $\chi_*$ directly.