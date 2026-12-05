# R28. Two fixed rational kernels and one finite-flat trace for the full original split-prime criterion

**Proved intermediate result.** For every sufficiently large split study prime $p=\pi\alpha$ we give a single fixed-field algebraic trace on the original connected group of order $p$. It decides whether the original $c_p(d)$ has valuation less than four. One optional calibration, independent of the two curves and requiring only precision two, identifies the whole normalized residue modulo $\pi^4$ with no case distinction. Only the first two derivatives of the original fixed Robert function occur. The construction uses neither a primitive-root hypothesis nor a choice of auxiliary primes. An upper bound for the original $\pi$-adic valuation on infinitely many study primes remains to be proved.

Let $I=\mathbf Q(i)$, $E:y^2=x^3-x$, $\omega_E=dx/(2y)$ and $D=d/\omega_E$. Keep [053b R6 (1)–(5)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md), commit 1c4c43efba5ba369a493347f953430250ea39acb. Thus $f_d=D\log R_d$ is the entire original marked Robert derivative for $d=137,219$, $p=\pi\alpha$ with primary connected $\pi$, $\alpha=\bar\pi$, $m=p-1$, $\iota:\widehat{\mathbf G}_m\to\widehat E$ is its actual ordinary isomorphism, $z_E(\iota(X))=\Omega\log(1+X)$, and $T=\iota(\zeta-1)$ for its primitive $p$th root $\zeta$. Use the same Teichmüller character $\omega$, and write
$$
 \mathcal G_j=\sum_{a\ne0}\omega(a)^{-j}\zeta^{-a},\qquad
 M_{j,d}=\frac{\Omega^j\mathcal G_j}{p}
               \sum_{t\ne0}\omega(t)^j(D^j f_d)([t]T)
 \quad (j=1,2).
$$
For the exact normalized original value put $U_{d,p}=-4(\bar\lambda\sqrt d)^p\Omega^{p-1}(p-1)!$ as in that work, with $\lambda=(1+i)^3$. All congruences refer to the designated place with $v_\pi(\pi)=1$.

## One finite-flat trace for each fixed moment

Let $w=-x/y$ and take the two fixed rational functions
$$
 u_1=w,\qquad
 u_2=w\cdot(w\circ[2])/2
      =x(x^2+1)/(x^4-6x^2+1).
$$
The last formula follows from duplication for this Weierstrass equation. The two have respective leading terms $w,w^2$ at $O$. The poles of $u_1$ are simple at the two nonidentity two-torsion points with $x=\pm1$. Those poles cancel in $u_2$ because $w([2]Z)$ has a simple zero there. Its only poles are simple points of exact order four, also seen from the distinct nonzero roots of its denominator, none with $y=0$. In particular their pole orders do not increase with the precision.

For $j=1,2$ define on the genuine $G_0=E[\pi]$ the auxiliary section
$$
 W_j(Z)=\frac1m\sum_{a\ne0}\omega(a)^{-j}u_j([a]Z).
$$
Residues $a$ in the sum act only on the $\pi$-kernel, so an integer representative gives an unambiguous endomorphism there. We have $W_j([t]T)=\omega(t)^j W_j(T)$. Moreover, putting $\varpi=\zeta-1$,
$$
 W_j(T)/\varpi^j\equiv\Omega^j,\qquad
 \mathcal G_j/\varpi^j\equiv m(-1)^j/j! \pmod\varpi .                  \tag{1}
$$
For the first assertion $w([a]T)=a\Omega\varpi+O(\varpi^2)$ and the average of its $j$th leading powers with the chosen weights has coefficient $\Omega^j$ in the residue field. For the second expand $(1+\varpi)^{-a}$ through degree $j$. The lower binomial-polynomial moments vanish modulo $p$ by the nontrivial-character sums, of sufficient order since $j<m$. In degree $j$ only the leading monomial $(-a)^j/j!$ contributes modulo $p$. Thus
$$
 B_j=\Omega^j\mathcal G_j/W_j(T)\in(\mathcal O_\pi^{\rm ur})^\times,
 \quad B_j\equiv m(-1)^j/j!\pmod\pi .                                   \tag{2}
$$
Inertia acts by the same $\omega(t)^j$ on the numerator's Gauss sum and on $W_j(T)$, because $\iota,\Omega$ are defined over the completed unramified base. This justifies the unramified congruence in (2); changing the compatible generator changes the two phases together. Define $H$ on the characteristic-zero kernel by its average $p^{-1}\sum_{Z\in G_0}$. Including the zero point causes no term, and
$$
                     M_{j,d}=B_j H(W_jD^j f_d)                            \tag{3}
$$
is an exact identity at the selected $p$-adic embedding before any digit is truncated.

For $h\ge1$ and a scalar $r\in\mathbf Z_p$ choose Gaussian integers $\lambda_{a,j,h}(r)$ reducing to $r\,m^{-1}\omega(a)^{-j}$ modulo $(\pi^h)$; we use nearest lattice representatives, each of absolute value at most $p^{h/2}/\sqrt2$. Define the algebraic number
$$
 N_{j,h,d}(r)=\frac1p\sum_{Z\in E[\pi]}
          \left(\sum_{a\ne0}\lambda_{a,j,h}(r)u_j([a]Z)\right)
               D^j f_d(Z).
$$
Then
$$
              N_{j,h,d}(r)\equiv rB_j^{-1}M_{j,d}\pmod{\pi^h}.           \tag{4}
$$
Indeed $u_j$ and $D^j f_d$ are integral and regular on the finite flat $\pi$-kernel at the chosen place, where it reduces to $O$ disjoint from the fixed old poles. The Weil pairing identifies its Cartier dual with the finite étale $\alpha$-kernel. After finite unramified extension the $\pi$-kernel is diagonalizable; its Haar map is the integral projection onto the trivial weight, equal on the characteristic-zero fiber to this $1/p$ average. That projection descends and preserves congruences of every depth. Thus the apparent $1/p$ does not lose a digit in (4). This is a one-average application of the finite-flat computation in [R27](R27-original-ordinary-digit-from-a-fixed-unit-and-connected-haar.md), commit 0a1ae25ae4b7e43892ec8b6bd790cbcf250a0cfa; the moments in (3) here are specifically those of 053b R6, not the different tame-residue functional in [421b R68](../../Astra-TwoSha-421b40c0-20261203/results/R68-all-depth-original-ordinary-trace-from-fixed-tame-residues.md).

For $r=1$ the coefficients require no algebraic division-point calculation: with $a\in\{1,\ldots,p-1\}$ one may compute their residues as $m^{-1}a^{-j p^{h-1}}$ in $\mathbf Z[i]/(\pi^h)$. Indeed $a=\omega(a)\langle a\rangle$, with $\langle a\rangle\in1+p\mathbf Z_p$, implies $a^{p^{h-1}}\equiv\omega(a)\bmod p^h$. The averages themselves retain the full genuine kernel.

## The true fourth-divisibility boundary

For the original measure $\mu_d$ and $\ell(x)=\log_p x$ on $\mathbf Z_p^\times$, R6 (5) gives the two exact vanishings of the moments of $1,\ell$. Put
$$
 a_d=\frac12\int_{\mathbf Z_p^\times}\ell^2\,d\mu_d,\qquad
 b_d=\frac16\int_{\mathbf Z_p^\times}\ell^3\,d\mu_d .
$$
They are divisible by $\pi^2,\pi^3$, respectively. For $s=1,2,m$ the terms in $\exp(s\ell)$ of degree at least four vanish modulo $\pi^4$ for $p\ge7$. Hence $M_{j,d}\equiv j^2a_d+j^3b_d$ for $j=1,2$; at $s=m$ the nonunit contribution to R6 (4) is in $p^m$. Since $m=p-1$, this proves
$$
 m^{-2}U_{d,p}c_p(d)\equiv a_d+mb_d
           \equiv 3M_{1,d}-\tfrac12M_{2,d}\pmod{\pi^4},\qquad
 M_{2,d}\equiv4M_{1,d}\pmod{\pi^3}.                                    \tag{5}
$$
In particular, without computing any new unit we have the exact detection equivalence
$$
 v_\pi(c_p(d))<4
 \quad\Longleftrightarrow\quad
          3N_{1,4,d}(1)+\tfrac14N_{2,4,d}(1)\ne0\pmod{\pi^4}.            \tag{6}
$$
If $v_\pi M_{1,d}=2$, (2)–(5) show that both readings in (6), after the unit normalization on the left, are $M_{1,d}$ modulo $\pi^3$ and are nonzero. If $M_{1,d}\in\pi^3$, then $M_{2,d}\in\pi^3$ and replacing $B_1,B_2$ by $1,-1/2$ in (5) is valid modulo $\pi^4$. These cases exhaust the possibilities. Thus (6) does not assert fourth-order termwise equality in the first case.

There is also a uniform four-digit congruence up to one common unit. Put $B=B_1$ and
$$
 \rho=B_1^2/B_2
       =\frac{\mathcal G_1^2}{\mathcal G_2}\frac{W_2(T)}{W_1(T)^2}
       \equiv-2\pmod\pi .
$$
Here $\mathcal G_1^2/\mathcal G_2$ is the Jacobi sum
$\sum_{t\in\mathbf F_p}\omega(t)^{-1}\omega(1-t)^{-1}$, extending nontrivial characters by zero. This follows by grouping the Gauss product by the sum of its arguments; the zero-sum contribution vanishes since $\omega^2$ is nontrivial. The second ratio is independent of the nonzero generator of $E[\pi]$. Every automorphism fixing $I(\mu_m)$ changes that generator by a scalar, so the ratio belongs to $I(\mu_m)$, as does the Jacobi sum. At the selected place this gives $\rho\in\mathbf Z_p^\times$, since $p$ splits in both $I$ and $\mathbf Q(\mu_m)$. No ordinary period or old marked function enters $\rho$.

It suffices to compute $\rho^{-1}$ to precision two. The Jacobi sum uses the Teichmüller residues at that precision only. For $W_j(T)$ such approximations of its coefficients have error in $\pi^2\varpi^j\mathcal O$, not merely in $\pi^2\mathcal O$, because $u_j$ vanishes to order $j$ and $[a]T$ is in the formal disk. Equation (1) therefore permits dividing $W_2(T)$ by $W_1(T)^2$ to that same relative precision. Fix any $r\in\mathbf Z_p$ with $r\equiv\rho^{-1}\bmod\pi^2$ and absorb $r$ in the individual bounded representatives of (4), not in a subsequent multiplication of the complex trace. Put $N=N_{1,4,d}(1)$, $L=N_{2,4,d}(r)$. Since $M_{2,d}\in\pi^2$, (4) gives $M_{1,d}\equiv BN$ and $M_{2,d}\equiv B^2 L$ modulo $\pi^4$. Moreover $B\equiv1$ and $L\equiv4N\bmod\pi^3$. Applying (5) and factoring gives
$$
 \boxed{\qquad
       B\,m^{-2}U_{d,p}c_p(d)\equiv3N_{1,4,d}(1)-\tfrac12N_{2,4,d}(r)
                                      \pmod{\pi^4}.\qquad}                \tag{7}
$$
Indeed $3B^2N-B^3L/2-(3N-L/2)$ equals
$(B-1)\big(3(B+1)N-(B^2+B+1)L/2\big)$. The bracket lies in $\pi^3$ by the displayed congruences and $N,L\in\pi^2$. This proves (7) in both cases of (6). The common $B$ is a unit, and the right side is computed without it. Both terms are one normalized trace on the same group and may be added before applying that trace. Either (6) or (7) uses the original CLS sufficient condition for finiteness, with no change of Selmer local conditions.

## Fixed field, integrality, and the cost of the prescribed traces

For $r$ as above or $r=1$ one has, with one fixed positive integer $c$ for both rows and all $h$,
$$
      c\,\alpha\,N_{j,h,d}(r)/\sqrt d\in\mathbf Z[i]\qquad(j=1,2).        \tag{8}
$$
The full $\pi$-kernel is stable over $I$ and the two kernels and all chosen representatives are defined over $I$. The functions $D^j f_d$ have precisely the quadratic coefficient character of $f_d$: a primary Gaussian Frobenius above a split rational $\ell$ permutes the original marks with sign $(\ell/d)$ as in [053b R11 (2)](../../Astra-ShaPair-053b0974-20261205/results/R11-period-free-etale-formula-for-original-cls-digits.md), and commutes with $D$ over $I$. The same is the action on $\sqrt d$ over $I$ by quadratic reciprocity, also for $d=219$ where one can first use $\sqrt{-219}$. These degree-one Frobenius elements meet every class of the fixed abelian old torsion and quadratic field over $I$. Thus $N_{j,h,d}(r)/\sqrt d\in I$ exactly; the apparent local choice in $r$ only enters the coefficients through Gaussian integers.

At $\pi$ integrality follows from the finite-flat argument. At $\alpha$ the fixed rational evaluations are integral for large $p$: the $\pi$-kernel is étale and none of its $p$-points specializes to a fixed nonidentity pole of order prime to $p$. The only denominator there is the external $1/p$. Away from $p$, at any good place each nonzero $\pi$-division point retains order $p$ and avoids the reductions of all the fixed tame poles. At zero the evaluations are fixed numbers, and there is no pole. This also works at the finitely many primes with old or dyadic denominators after a fixed potential-good extension for $E$ and clearing the vertical denominators of the finitely many fixed functions. Terms with $[a]Z=O$ only concern $Z=O$. The number of operations on individual function values in a summand is bounded, and the coefficients are integral. Clearing fixed constants gives (8).

In every complex embedding the underlying kernel is a Gaussian grid of spacing comparable to $p^{-1/2}$. Its distance to each fixed nonidentity pole of order dividing fixed $N'$ is $\gg_{N'}p^{-1/2}$ since its image by the kernel isogeny is a nonzero $N'$-torsion point. Dyadic annuli with at most $O(1+ps^2)$ nodes within radius $s$ give averages $O(1)$, $O(1+\log p)$, $O(\sqrt p)$ for absolute values with poles of orders one, two and three. For each $Z\ne O$, $[a]Z$ covers the full nonzero grid. Since both $u_j$ have only simple poles, the inner sum in (4) has absolute value $O(p^{1+h/2})$. The two original derivatives have poles of order at most two and three, respectively, so
$$
 \left|c\,\alpha\,N_{1,h,d}(r)/\sqrt d\right|
       \ll p^{h/2+3/2}(1+\log p),\qquad
 \left|c\,\alpha\,N_{2,h,d}(r)/\sqrt d\right|
       \ll p^{h/2+2}.                                                       \tag{9}
$$
The Gaussian integer obtained from either prescribed combined trace at $h=4$, after fixed denominators and the displayed opposite prime have been cleared, is therefore $O(p^4)$. Its possible divisibility by $\pi^4$ remains compatible with this bound. Equations (4), (6) and (7) do not impose higher divisibility from infinitude of the ordinary primary group, nor do they identify this trace with the different all-depth anticyclotomic residue in 421b R68.

## Comparison with the existing finite formulas

The entire first-division moments and their phase are already 053b R6 (2); we use them unchanged. R27 gave the complete first digit using one fixed regular elliptic unit and a connected-group formula on a specified infinite set. The contemporaneous [053b R22](../../Astra-ShaPair-053b0974-20261205/results/R22-fixed-four-variable-coefficients-of-the-complete-original-ordinary-digits.md), commit 06c9a218e7ccad9d910c05da45548ca917593e87, gives the full first digit through a fixed four-variable germ and finite-logarithm multiplication averages. The present result is the lossless arbitrary-precision fixed-field lift (4), the full original fourth-divisibility test (6), the common-unit congruence (7), and their bound (8)–(9) from the two fixed simple-pole kernels. It does not replace the original zero tame branch by a different character.

Nonzero true Teichmüller projections in (3) do not prove that the Gaussian-representative sums in (4) are nonzero in characteristic zero. If one of the cleared Gaussian integers is nonzero and divisible by $\pi^4$, its absolute value is at least $p^2$ up to the fixed normalization. This is fully compatible with the upper bound $O(p^4)$. Thus no infinitude of successful study primes is asserted by this construction.
