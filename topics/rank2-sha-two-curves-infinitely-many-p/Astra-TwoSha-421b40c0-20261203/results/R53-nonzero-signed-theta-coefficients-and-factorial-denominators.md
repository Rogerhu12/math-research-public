# R53. Nonzero signed theta coefficients and their factorial denominators

**已证明。** For either original signed row let
$g(X)=B(t(X))F_\theta(t(X))=\sum_{m\ge1}\kappa_m X^m$ in the fixed number field $K$. Use $v(p)=1$, $w_v=[K_v:\mathbf Q_p]/[K:\mathbf Q]$, and $\mathcal S_n=\{(n+1)/2<m\le n:4\mid m\}$. All sufficiently large elements of $4\mathbf Z_{>0}$ have $\kappa_m\ne0$. There are constants depending only on the original row such that
$$
  \sum_{m\in\mathcal S_n}\ \sum_{p>n}\ \sum_{v\mid p}
                  w_v v(\kappa_m)\log p
     \ \le\ \frac{3}{32}n^2\log n+O(n^2)                                \tag{1}
$$
for all sufficiently large $n$; every summand is nonnegative. In contrast the denominator contribution from rational primes at most $n$ obeys
$$
  \lim_{n\to\infty}\frac{1}{n^2}
   \sum_{m\in\mathcal S_n}\ \sum_{p\le n}\ \sum_{v\mid p}
           w_v\max(0,-v(\kappa_m))\log p=+\infty.                       \tag{2}
$$
In particular the sum of the ordinary logarithmic Weil heights $h(\kappa_m)$ over this block is superquadratic. Formula (2) concerns negative valuations at small primes. Formula (1) concerns positive valuations at large primes. The former does not give a lower bound on the latter.

**Nonvanishing with the correct quantifiers.** Greenberg, *On the critical values of Hecke L-functions for imaginary quadratic fields*, Invent. Math. 79 (1985), 79–94, Theorem 1 on pp. 79–80, considers algebraic Hecke characters of infinity type $(k,0)$, $k>0$, with $|D_K|N\mathfrak f$ bounded. Among their critical values only finitely many vanish, apart from central zeros forced by the negative self-dual sign. Take $I=\mathbf Q(i)$ and powers $\psi_a^{2m+1}$, $a=1,3,137,219$, conjugating ideals to pass between $\psi_a,\bar\psi_a$ in the $L$-series. Their conductors divide the corresponding fixed conductor, and the positive infinity weights $2m+1$ distinguish all $m$. The integer $m+1$ is central critical.

For $4\mid m$ the signs are positive for *every* $m$. The sign calculation for the target rows in [#17 R1](../../Astra-ShaPair-4ec5e805-20261203/results/R1-greenberg-nonvanishing-of-the-four-fixed-central-values.md) applies verbatim to the reference rows $a=1,3$: start with the induction of $\psi_1^{2m+1}$. At 2 the fourth-root unit type and the eighth-root unitary value on $1+i$ are unchanged, since $2m+1\equiv1\bmod8$. The odd quadratic norm twist is unchanged upon taking the odd power. At the ramified odd places of the quadratic twist, the unramified twists of the two constituents of the original induction are inverse to each other in unitary normalization; the two uniformizer factors of the local epsilon constants cancel. At infinity $i^{2m+2}=-1$, as in weight two. Thus the sign equals that of $E_a$; it is $+1$ for odd squarefree $a\equiv1,3\bmod8$, which includes all four $a$. Greenberg gives only finitely many exceptional $m\in4\mathbf Z_{>0}$ for their union. The original R23/R25 coefficient identity is
$\kappa_{\theta,m}^2=D_0D_1^m\kappa_{b,m}\kappa_{d,m}$ with fixed nonzero algebraic $D_0,D_1$, and each right-hand coefficient is a nonzero period and tangent multiple of the respective $L$-value. Hence $\kappa_m\ne0$ at every sufficiently large supported degree. This does not give a uniform numerical archimedean or modular lower bound for its value.

**Factorial integrality and numerator upper bound.** There is a fixed positive integer $A$ such that $A^{m+1}m!\kappa_m\in\mathcal O_K$ for every $m$. Here are details of the normalization. The algebraic regular branch $F_\theta(t)$ satisfies Eisenstein's denominator theorem for algebraic power series: $A F_\theta(At)$ has ordinary integral coefficients after enlarging $A$. Equivalently in this smooth chart write its local algebraic functions using étale coordinates over $K[t]$. Clearing their finitely many defining coefficients and the inverse Jacobian at zero gives an implicit system $Y=tP(t,Y)$ after a linear change and shifting the known first jet, with integral coefficients after rescaling $t,Y$ by fixed integers; recursive substitution makes the rescaled coefficients integral. The ordinary integrality also follows directly from Eisenstein's theorem.

Use exponential generating functions $\sum u_m t^m/m!$, $u_m\in\mathcal O_K$. Their integral coefficient property is stable under multiplication, and under composition with an inner series with constant term zero. For composition, the $m$th derivative at zero is a sum indexed by partitions of an $m$-element set, with one outer derivative indexed by the number of blocks and one inner derivative for the size of each block. The coefficients are integers. Reciprocals of series with constant term one use the same product recursion. Compositional inversion of a series with constant term zero and first derivative one is integral because at degree $m>1$ the unknown top derivative of its inverse has coefficient one in the composition, all other terms being lower derivatives. The two explicit Gauss–Manin factorial formulas in the arithmetic-size result show that $B(At)$ and $T(At)/A$ are integral in this exponential generating sense upon enlarging $A$. Thus $X_A(t)=X(At)/A$ and its compositional inverse are integral in it as well. The composition of $A B(At)F_\theta(At)$ with $X_A^{-1}$ is $A g(AX)$. This proves the assertion.

For each of the finitely many embeddings of $K$ into $\mathbf C$ the actual angular theta germ has positive radius, hence its coefficients have absolute values $\ll C^{m+1}$ for a single fixed $C$. The norm of the nonzero integer $A^{m+1}m!\kappa_m$ therefore has logarithm at most $[K:\mathbf Q](\log(m!)+O(m+1))$. When $p>n\ge m$ and $n$ exceeds the fixed exceptional primes, $v_p(A^{m+1}m!)=0$. The indicated positive valuations outside $n$ are part of this nonzero integer norm, yielding a bound $\log(m!)+O(m+1)$ at each degree. Summation over the block, with $\sum_{m\in\mathcal S_n}m=3n^2/32+O(n)$ and $\log m=\log n+O(1)$ there, gives (1). It is the same numerator bound for every choice of Gaussian multiplier.

**Divergence of the true aggregate denominator.** We give the argument using the ordinary theta measure and genuine Hecke pull–push of R49–R50. Take a fixed finite set $\mathcal P$ of sufficiently large rational primes splitting completely in the normal closure of the compositum of $K$ with the full Gaussian ray field of the common fine marking. Exclude the fixed finite bad primes. Such primes have positive density by Chebotarev; the corresponding $\sum_p\log p/(p-1)$ diverges. For $p\in\mathcal P$ choose one corresponding place $v\mid p$, so $w_v=1/[K:\mathbf Q]$, and use the R49 ordinary embedding and a good Igusa frame. In the notation of R49,
$$
 d_m=\int_{\mathbf Z_p}x^m\,d\mu(x)=m!\,C_p^m\kappa_m,\qquad C_p\in W^\times .
$$
Let $\pi\bar\pi=p$, $v(\pi)=1$, $r=\pi/\bar\pi$, both generators respecting the fine marking. For the integral Amice transform $G(Q)$ of this measure the actual R50 equation for the original classical $F_\theta$ is
$$
 p a_pG(Q)=\pi G(Q^r)+\bar\pi\sum_{Y^p=Q^{\bar\pi^2}}G(Y).
$$
Substitute $Q\mapsto Q^r$, use $r\bar\pi^2=p$, and subtract $p^{-1}\sum_{\zeta^p=1}G(\zeta Q)$ from $G(Q)$. The simple character sum $\sum\zeta^x/p=\mathbf1_{p\mathbf Z_p}(x)$ identifies this subtraction with restricting $\mu$ to the units. Taking the $m$th logarithmic derivative at one gives
$$
 d_m^\times=\int_{\mathbf Z_p^\times}x^m\,d\mu(x)
 =d_m\left(1-\frac{a_p}{\bar\pi}r^m+\frac{1}{\bar\pi^2}r^{2m}\right).
$$
For each $m>0$ the parenthesis is a unit by $v(r)=1$, $v(\bar\pi)=0$ and integrality of $a_p$. It follows in particular that $d_m^\times\ne0$ for every sufficiently large $4\mid m$, and $v(d_m)=v(d_m^\times)$.

For each $r_0\in\mathbf Z/(p-1)\mathbf Z$ with $4\mid r_0$, the function
$$
    H_{p,r_0}(z)=\int_{\mathbf Z_p^\times}
                 \omega(x)^{r_0}\exp\bigl(z\log\langle x\rangle\bigr)\,d\mu(x)
                       \qquad(z\in\mathbf Z_p)
$$
is analytic on a disk strictly larger than $\mathbf Z_p$: the coefficients of the exponent contain $\log\langle x\rangle\in p\mathbf Z_p$, and the measure is bounded. It equals $d_m^\times$ at integers $m\equiv r_0\bmod p-1$, so is not identically zero. It has only finitely many zeros on this compact disk of radius one, by the power-series identity theorem. Outside a union of arbitrarily small residue disks about its zeros in $\mathbf Z_p$, $v(H_{p,r_0})$ is bounded above by compactness. The finite collection of these exceptional residue disks for every $p\in\mathcal P,r_0$ can be chosen so that their union removes less than one half of the natural density within $4\mathbf Z$. Indeed within each tame class the integers are equidistributed modulo any fixed $p$-power since $p\nmid p-1$; the union bound for finitely many choices suffices. The retained set is periodic and has at least $n/16+O_{\mathcal P}(1)$ members of $\mathcal S_n$. For them
$$
             -v(\kappa_m)=v_p(m!)-v(d_m^\times)
                   \ \ge\ \frac{m}{p-1}-O_{\mathcal P}(\log(n+2))
                 \qquad(p\in\mathcal P)
$$
by Legendre's formula. Summing $w_v\log p$ times these bounds gives a $\liminf$ in (2) at least
$\frac1{32[K:\mathbf Q]}\sum_{p\in\mathcal P}\log p/(p-1)$. The set $\mathcal P$ was arbitrary finite. This proves (2).

For every fixed finite list of multipliers the required cyclotomic numerator weight in the companion result has order a constant times $n^2$. Making that fixed constant as large as desired does not overcome the $n^2\log n$ on the right of (1) as $n\to\infty$. No uniform tail estimate for a list growing with $n$ follows. Even at the fixed nonzero coefficient $\kappa_4$ there is no uniformity in the choice of all marked $\alpha$: at any sufficiently large good $p$ one may take $\alpha\equiv1+i \pmod{p^a}$ while keeping $\alpha\equiv1$ modulo the tame marking, using CRT and split degree-one primes in a fixed ray class of $\mathbf Q(i)$. Then $(\alpha/\bar\alpha)^4\equiv1\bmod p^a$, yet $\kappa_4$ is a unit, and $a$ can be arbitrarily large when the generator is allowed to change. A proof using a finite family still needs a comparison of the actual numerators with its noncentral primitive factors, or a direct transfer of simultaneous usual infinity to them.

Primary sources: R. Greenberg, Theorem 1, [journal DOI](https://doi.org/10.1007/BF01388657), [original article text, pp.79–80](https://www.academia.edu/56005951/On_the_critical_values_of_Hecke_L_functions_for_imaginary_quadratic_fields). Ye Tian, sign formula recalled in the introduction, https://doi.org/10.1073/pnas.1216991109 . The references for the ordinary comparison and the integral marked parameters are those in R49–R50.