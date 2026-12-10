# R1802 — A large prime-order one-sided orbit with simultaneous central nonvanishing and a bound for its integral order

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-large-prime-order-one-sided-orbit-with-simultaneous-central-nonvanishing-and-a-bound-for-its-integral-order.md)。以下保留全部证明正文。

# A large prime-order one-sided orbit with simultaneous central nonvanishing and a bound for its integral order

Let $K=\mathbf Q(\sqrt{-3})$, $f=90$, $C=225$, and $R=5625$. Use the primitive characters of $E_W:y^2=x^3+W$ over $K$ with $\psi_W((a))=\epsilon_W(a)a$. Both old conductors are $(f)$ and both untwisted signs are positive. Fix $2/3<b<0.6759$. For a positive lower proportion of rational primes $q$, one has $q\equiv1\bmod3$ and $p=P^+(q-1)>q^b$. At both primes $(\lambda)$ of $K$ over each sufficiently large such $q$, the following conclusions hold for all nontrivial characters $\theta$ of the order-$p$ quotient of $(\mathcal O_K/\lambda)^\times/\mu_6$:
$$
             L(\bar\psi_C\theta,1)L(\bar\psi_R\theta^{-1},1)\ne0 .
                                                                    \tag{1}
$$
The integral marked orbit $d_C$ with only the newly ramified Euler at $\lambda$ removed has
$$
  v_{\zeta_p-1}\big(\theta(d_C)\big)
       \ \le\ \left(\frac1{4b}+o(1)\right)(p-1)
       \ <\ \frac38(p-1).                                             \tag{2}
$$
The valuation is taken after formation of the fixed-field orbit or transfer to its integral marked ideal as explained below. The mixed integral correlation has the bound $(1/(2b)+o(1))(p-1)$, at every place over $p$, normalized by $v_{\zeta_p-1}(\zeta_p-1)=1$. The coefficient at the identity in its order-$p$ projected integral correlation is a unit at **every** place over $p$. Its group-ring image on the order-$p$ quotient is in particular nonzero modulo $p$. In fact the study primes admitting such a witness have positive lower logarithmic density relative to all primes, as shown at the end. The bound in (2) grows with the study prime; it leaves open the nondivisibility of either of the two original low moments.

## The quotient, the conductor and the two weighted means

Take a degree-one prime ideal $(\lambda)$ of norm $q$ and write $G_\lambda=(\mathcal O_K/\lambda)^\times/\mu_6$. Since $p>3$ and $p\mid q-1$, the characters of the order-$p$ quotient constitute a group $\mathcal D$ of size $p$. We extend its characters to ideals prime to $\lambda$ using generators; they are unchanged by $\mu_6$. Let $H$ denote the kernel in $(\mathcal O_K/\lambda)^\times$, of order $k=(q-1)/p$. Put $\nu_W=\bar\psi_W/N^{1/2}$ and $t_W(h)=\bar\epsilon_W(h)$. Choose $h_0=1+90\sqrt{-3}$, which is nonreal and prime to $f$. For $h=1,h_0$ consider the means
$$
 M_h=\frac1p\sum_{\theta\in\mathcal D,\ \theta\ne1}
 \theta(h)^{-1} L(\nu_C\theta,1/2)L(\nu_R\theta^{-1},1/2).
$$
At the finitely many primes dividing $h_0$ omit this definition. Define
$$
 D=L^{(f)}(\bar\psi_C\bar\psi_R,2).
$$
It is nonzero. The unitary twist $\bar\psi_C\bar\psi_R/N$ has infinity weight $-2$, as does the argument of the fixed boundary value in [the two explicit cusp loops](../notes/2026-12-10-two-explicit-cusp-loops-splitting-the-integral-marked-period-at-all-large-study-primes.md). That proof applies the nonnegative Euler-product combination for $3+4\cos t+\cos(2t)$ at $s=1$. The superscript omits every prime dividing $f$, including any at which ramification cancels in the product.

For dyadic intervals $X<q\le2X$ and $p> X^b$, there is $\eta=\eta(b)>0$ such that, outside $O_{b,f}(X^{1-\eta})$ prime ideals, one has
$$
 M_h=\frac{t_C(h)}{h}D+
         w_\lambda\,\overline{\frac{t_R(h)}{h}D}+o(1),\qquad
 |w_\lambda|=1.                                                       \tag{3}
$$
The errors tend to zero uniformly in the indicated primes. The unit-modulus root $w_\lambda$ is the *same* for these two columns and every nontrivial $\theta\in\mathcal D$. In fact $w_\lambda=t_R(\lambda)t_C(\lambda)\bar\lambda/\lambda$ in the fixed primitive Gauss convention. At the old primes the opposite twists contribute opposite powers of the same conductor and different. The local Gauss sums at the one new prime multiply to $q\theta(-1)=q$. The remaining fixed untwisted signs and linear CM factors give the displayed root. The detailed normalized functional equation is [equation (1) of the integral reconstruction](../notes/2026-12-10-the-tame-fourier-reconstruction-and-the-fixed-index-columns-of-the-one-sided-integral-orbit.md). Since the two characters both acquire conductor $\lambda$, the length scale of the central approximate functional equation for their product is a fixed constant times $q$.

Both $t_W(h_0)$ equal one. Subtracting $\bar h_0^{-1}M_1$ from $M_{h_0}$ cancels the dual term exactly. The result tends to $(h_0^{-1}-\bar h_0^{-1})D\ne0$. Thus one orbit member has nonzero product, with an explicit lower bound on the larger of the absolute values of the two means.

## The estimate for nondiagonal slopes

We give the bounds yielding (3), including the sparse exceptional set. For the above product the usual symmetric approximate functional equation has a direct sum and $w_\lambda$ times a dual sum. Their weights are smooth functions $V(N\mathfrak a N\mathfrak b/(c q))$ with $c>0$ fixed. They are bounded at zero, have value one at zero, and decrease faster than any fixed power at infinity. These properties follow directly by integrating the completed product at $1/2+s$ against $e^{s^2}/s$, dividing by its gamma factors at the center, shifting the contour to the left and applying the primitive functional equation. The gamma types of the two slots are fixed, and the conductors of every nontrivial $\theta$ in the group are the same. On the direct side the absolute coefficient bound is $(N\mathfrak a N\mathfrak b)^{-1/2}$, with the same bound on the dual side. The ideals in both sums are prime to $f\lambda$.

In each of these two weighted sums extend the character average formally to include the trivial character, still using the *same kernels and lengths*. Its individual artificially included contribution after division by $p$ is $O(q^{1/2+o(1)}/p)=o(1)$, by summing the absolute coefficient bound. No functional equation with new conductor is applied to the trivial character.

In the direct sum full orthogonality leaves the condition $\mathfrak a/\mathfrak b=h\bmod H$. Write $\mathfrak a=(cr),\mathfrak b=(cs)$ with $r,s$ relatively prime, treating associated generators only once for each ideal. Their class in $K^\times/\mu_6$ and the condition $r/s\in hH\bmod\lambda$ are well defined. Put $U=|rs|$. Summation over the common ideal $(c)$ costs $O(\log X)$ times $1/U$ if $U\le X^{1/2+\varepsilon}$. The discarded terms $N\mathfrak a N\mathfrak b>X^{1+2\varepsilon}$ contribute $O(X^{-10})$ for a sufficiently large decay exponent in the kernel. The dual condition exchanges the two slots and gives the same bound. The following two estimates apply to either orientation and to $h=1,h_0$.

Choose $1-b<d<2b-1$. For $U>X^d$ split $Nr,Ns$ into dyadic blocks $[A,2A),[B,2B)$. For a given residue of $r/s\bmod\lambda$, distinct slopes have $rs'-r's\in(\lambda)\setminus\{0\}$. Its complex absolute value is at least $\sqrt q$. After dividing the slopes by $\sqrt{A/B}$ they lie in a bounded annulus with spacing $\gg\sqrt{q/(AB)}$. Hence there are $\ll1+AB/q$ of them, up to the harmless bounded unit ambiguity. There are $k\ll X^{1-b}$ residues in a coset. After weighting and summing the dyadic blocks the large-slope contribution is
$$
             \ll X^{o(1)}\left(X^{1-b-d}+X^{1/2-b+\varepsilon}\right).
                                                                    \tag{4}
$$
Choose $\varepsilon<b-1/2$.

For $U\le X^d$ and $r/s\notin h\mu_6$, the algebraic integer
$$
            \prod_{1\le l\le (2X)^{1-b} \, 3}(r^l-(hs)^l)
$$
is nonzero. Membership in the residue coset implies that $\lambda$ divides this product: its factor with $l=k$ already vanishes modulo $\lambda$. Its logarithmic absolute norm is $\ll_h X^{2(1-b)}\log(2U)$, bounding nonpositive logarithms from above if individual factors have norm one. Thus at most $O_h(X^{2(1-b)}\log(2U)/\log X)$ prime ideals in the dyadic interval need be counted for that slope. The planar ideal count gives $\sum_{|rs|\le X^d}|rs|^{-1}\ll X^d\log(2X)$, even before removing common factors. The sum over prime ideals of the absolute nondiagonal small-slope error is therefore $\ll X^{d+2(1-b)+o(1)}$. The exponent is strictly below one. Markov's inequality makes that error $o(1)$ outside $O(X^{1-\eta})$ primes for a suitable fixed $\eta>0$. This bound holds simultaneously for the two columns, the two orientations, and either of the finitely many pairs of characters used below.

On the exact diagonal $\mathfrak a=(h)\mathfrak b$ one obtains $t_C(h)/h$ times a sum with terms $\nu_C(\mathfrak b)\nu_R(\mathfrak b)/N\mathfrak b$ and weight $V(Nh(N\mathfrak b)^2/(cq))$. Its limit is $D$. For example, Mellin inversion shifts past the pole of the kernel at zero to a small fixed negative real part. The relevant $L$-function is that of a fixed nontrivial unitary Hecke character, holomorphic at $1$, with polynomial vertical growth in this strip. The removed $\lambda$ terms have $N\mathfrak b\ge q$ and are negligible by the decay of the weight. The opposite orientation gives $\overline{t_R(h)D/h}$. This proves (3).

## A splitting population from an estimate for almost all moduli

For completeness the large prime divisor of $q-1$ and the splitting condition on $q$ are imposed together. Put $d_0=3$, or any fixed positive multiple of $3$, and require $q\equiv1\bmod d_0$. The fixed residue in every Brun–Titchmarsh estimate used here is $1$. In the proved almost-all-moduli upper bound (3.7) of Konyagin–Pomerance–Shparlinski there is a function $C_0(u)$ such that
$$
          \int_{1/2}^{0.6759}C_0(u)\,du<\frac12 .
$$
See the proof of Lemma 3.3, especially the integral following the table on pp. 588–589, in [On the distribution of pseudopowers](https://doi.org/10.4153/CJM-2010-020-4). The exceptional moduli in any dyadic block of size $Q$ number $O_A(Q/(\log Q)^A)$, with arbitrary fixed $A$. The upper bound on $\pi(x;k,1)$ is $(C_0(u)+o(1))x/(\varphi(k)\log x)$ for the good moduli of exponent $u$. These are bounds on integer moduli and apply to the actual moduli $d_0 l$ for primes $l\nmid d_0$.

Indeed $\sum_{q\le x,\ q\equiv1(d_0)}\log(q-1)\sim x/\varphi(d_0)$. Expanded into prime powers $l^v\mid q-1$, those with $v\ge2$ in aggregate contribute $o(x)$. For $l^v\le\sqrt x$ apply the ordinary Brun–Titchmarsh bound and $\sum_{l,v\ge2}\log l/\varphi(l^v)<\infty$, and for $l^v>\sqrt x$ use $x/l^v+1$ and the elementary tail of the squareful prime-power series. Fixed primes dividing $d_0$ contribute $o(x)$ as well. For prime divisors $l\le\sqrt x$ the Bombieri–Vinogradov theorem up to $\sqrt x/(\log x)^B$, followed by Brun–Titchmarsh in the remaining logarithmic interval, gives total $(1/2+o(1))x/\varphi(d_0)$. This uses $\sum_{l\le z}\log l/(l-1)=\log z+O(1)$. For $\sqrt x<l\le x^b$, apply the almost-all bound to $k=d_0 l$ in dyadic blocks. Since $d_0$ is fixed, replacing $\log l/\log x$ by $\log(d_0l)/\log x$ changes the integral by $o(1)$, using monotonicity on the fixed interval. Exceptional moduli give $o(x)$ in total by the trivial bound $x/k+1$ and the arbitrary logarithmic saving. The contribution up to $x^b$ from this range is at most
$$
         \frac{x}{\varphi(d_0)}
             \left(\int_{1/2}^{b} C_0(u)\,du+o(1)\right).
$$
This leaves $\gg_b x$ logarithmic mass with $l>x^b$. Since each $q$ contributes at most $\log x$, there are $\gg_{b,d_0}x/\log x$ primes $q\equiv1\bmod d_0$ with $p=P^+(q-1)>x^b$. In particular $q$ splits in $K$. The exceptional dyadic prime ideals in (3) remove $o(x/\log x)$ from this population, even if both primes over a rational $q$ are required to work. No restriction to a subprogression of an unrestricted large-prime-factor conclusion is needed.

## A single nonzero coefficient at the identity of the projected group

There is also a simultaneous unit test in one fixed column of the actual quotient. All errors in (3) are $O(X^{-\eta_1})$ for some $\eta_1>0$ after reducing the saving if necessary: on the mixed diagonal shift the Mellin contour a fixed distance, and on the nondiagonal use the strict inequalities in (4) and in the small-slope count. At $h=1$, the main term is $D+t_R(\lambda)t_C(\lambda)(\bar\lambda/\lambda)\bar D$. It can vanish only in a fixed finite set of angular directions because $D\ne0$ and the old phases lie in $\mu_6$. Remove angular sectors of width $X^{-\eta_2}$ about these directions, with $0<\eta_2<\min(\eta_1,1/4)$. A planar lattice annulus of radius $O(\sqrt X)$ in such sectors contains $O(X^{1-\eta_2}+\sqrt X)$ points, by covering it with unit lattice cells, or summing along lines parallel to the nearest coordinate axis. Every remaining $\lambda$ has $|M_1|\gg X^{-\eta_2}$ and $|M_1|\ll 1$. The additional exclusions retain the prime population.

Let $j_0$ be the coefficient at the identity after pushing $J=\lambda d_R^\iota d_C/c_R$ to $C_p$. Since its augmentation is zero, Fourier inversion gives $j_0=\lambda M_1/(c_R\Omega_R\Omega_C)$. Thus $0<|j_0|\ll\sqrt q$. Moreover $j_0=(u_Ru_C e_C)\bar j_0$ by the Hermitian equation; for the finitely many old phases these are fixed rational lines in $K$. After a single fixed denominator is cleared the intersection of each line with $\mathcal O_K$ is a rank-one $\mathbf Z$-lattice. We can thus write $j_0$ as a fixed nonzero scalar from a finite list times an ordinary nonzero integer of size $O(\sqrt q)$. Since $p>q^b$ and $b>1/2$, this integer is a $p$-unit for all sufficiently large $q$. This argument also treats the two primes above a split study prime separately. Here the identity coefficient sums over the *whole* cofactor subgroup; no selected representative of its fiber has been substituted for that sum.

## The integral bound

The values of the primitive marked character orbit satisfy $\theta(d_W)=L^{(\lambda)}(\bar\psi_W\theta,1)/\Omega_W$. At the nontrivial characters considered here the superscript omits no nontrivial Euler factor. Put $J=\lambda d_R^\iota d_C/c_R$ with $c_R=L(\bar\psi_R,1)/\Omega_R\ne0$. The coefficients of $J$ are in $K$ and have a fixed denominator independent of $q$ by the integral reconstruction. The group-ring specialization $\theta(J)$ therefore belongs to $K(\zeta_p)$. Since $K\cap\mathbf Q(\zeta_p)=\mathbf Q$, nonvanishing at one nontrivial character from (3) implies nonvanishing at every such character by Galois conjugation. This proves (1).

Apply the same approximate-functional-equation estimates to
$L(\nu_W\theta,1/2)L(\bar\nu_W\theta^{-1},1/2)=|L(\nu_W\theta,1/2)|^2$
for $W=C,R$, using only $h=1$. Each diagonal is now bounded by $O(\log q)$ by the harmonic sum over ideals; both coefficient sequences have absolute value one on good ideals. Thus
$$
            p^{-1}\sum_{\theta\ne1}|L(\nu_W\theta,1/2)|^2\ll\log q .
$$
Cauchy–Schwarz and the arithmetic-geometric mean inequality show that the geometric mean of $|\theta(J)|$ over the $p-1$ nontrivial characters is at most $O(\sqrt q\log q)$, including the fixed periods and $c_R$ in the constant. The same holds after any fixed integer denominator is cleared. Complex conjugation gives the same absolute-value product for the other embedding of $K$.

At a prime of $K$ over $p$ the cyclotomic extension $K(\zeta_p)/K$ is totally ramified of degree $p-1$. The order of $\theta(J)$ at its uniformizer $\zeta_p-1$ is independent of the chosen nontrivial $\theta$. When $p$ splits, the two places give the same order: the exact identity $J=(u_R u_C e_C)J^\dagger$, where $u_W=t_W(\lambda)$, interchanges them and the factor is a unit. In the inert case the residue degree is two and there is only one place. Consequently, writing $s$ for this order and taking the full absolute norm of the denominator-cleared algebraic integer gives
$$
                p^{2s}\le (O(\sqrt q\log q))^{2(p-1)} .
$$
This proves the mixed-correlation bound for $J$. Its group-ring projection cannot belong to $p\mathcal O_{K,p}[C_p]$ at either place, since $v_{\zeta_p-1}(p)=p-1$.

Finally, both original admissibility and the comparison with the orbit of $C$ hold on this population. Since $q\equiv1\bmod p$, divisibility of $N(1-\psi_W(\lambda))$ by $p$ would imply $\psi_W(\lambda)\equiv1\bmod p\mathcal O_K$: in the split case the two components of this norm-one residue are inverse to one another. In the inert case reduction is a field. But $0<N(1-\psi_W(\lambda))\le(\sqrt q+1)^2<p^2$. A nonzero element divisible by $p\mathcal O_K$ has norm at least $p^2$. Hence neither curve is anomalous. The multiplier $\lambda d_R^\iota/c_R$ has augmentation $\lambda-u_R$, a unit at both places. The extra Euler for $C$ on restoring the opposite place also has unit augmentation. By the local group-ring unit criterion on $C_p$ the comparison with the marked $C$ ideal loses no $\zeta_p-1$ order. Where the original $d_W$ are written over their coefficient ray field, take any place above the marked place of $K$; their coefficients are $p$-integral up to a fixed denominator and the comparison there with $J$ is by the same unit. This transfers the mixed bound to the original orbit. A self-correlation improves the bound by a factor of two.


## Removing the reference from the integral norm estimate

Use the self-correlation $S=\lambda d_C^\iota d_C$, with no division by the zero central value of $C$. It has coefficients in $K$ by the same Galois permutation of the two orbit indices. After one fixed denominator is cleared it is integral everywhere. In detail, $\lambda d_{C,g}$ is integral away from fixed old denominators, and at the primes over $\lambda$ it is in the maximal ideal: the $\lambda$-torsion reduces to the origin and the fixed old function has $F_{C,\lambda}(0)=0$. In the finite sum giving $\lambda S(h)$ each term has positive valuation at $\lambda$, and their sum lies in $K$, where this valuation is integral. It is therefore divisible by $\lambda$. The factors are integral at the remaining primes away from the fixed set.

The primitive Gauss calculation above before division by $c_R$ gives
$$
                     S=e_C^2 u_C^2 S^\dagger .
$$
Indeed the two periods now both equal $\Omega_C$, the two old conductors are equal, the untwisted signs square to one, and the two new Gauss factors multiply to $q$. Also $S=S^\iota$ simply by commutative multiplication, so its individual coefficients lie on the same rational line in $K$. At the nontrivial characters its geometric mean in absolute value is at most $O(\sqrt q\log q)$ by the single $C$ second moment, and every specialization is nonzero by (1). Its $\zeta_p-1$ order has the same bound obtained for $J$ from the absolute norm, with both split places giving the same order.

Fix any place over $p$ of the coefficient field of the $d_{C,g}$. This field embeds in the extension generated by the fixed old torsion coordinates, old constants and the $\lambda$-torsion points. Away from finitely many old primes and $q$ it is unramified by good reduction and the prime-to-$p$ torsion criterion (use the $\lambda$-torsion as a subgroup of $E[q]$). Thus the totally ramified cyclotomic extension has its full local group over these coefficients. The automorphism $\zeta_p\mapsto\zeta_p^{-1}$ fixes each $d_{C,g}$ and preserves the selected valuation, giving
$$
                 v_{\zeta_p-1}(\theta(S))
                      =2v_{\zeta_p-1}(\theta(d_C)).
$$
Here $\lambda$ is a unit at $p$. Since $v_{\zeta_p-1}(\theta(S))\le (1/(2b)+o(1))(p-1)$, (2) follows. This applies to each extension of the marked place; in particular it uses neither a semisimplicity assumption modulo $p$ nor a choice of an arithmetic square root of a self-pairing.

In the original order-$p$ group ring choose a generator $X$ and write the projected $d_C$ uniquely as $\sum_{i=0}^{p-1}a_i(X-1)^i$. Each $a_i$ is the corresponding integral binomial moment of the original marked coefficients, and the local coefficient field before adjoining $\zeta_p$ is unramified. For $i<p-1$, a nonunit coefficient contributes order at least $p-1+i$ at $X=\zeta_p$, whereas a unit contributes exactly $i$. Thus when the specialization has order $s<p-1$, the *first nonzero reduced binomial moment is exactly at $i=s$*. Restoring an Euler factor of unit augmentation or changing the generator of $C_p$ preserves this first index. In particular (2) concerns the actual augmentation filtration. The estimate permits its first nonzero index to exceed three. Indeed even the symmetric integral row $X^{-2}(X-1)^4$ has identity coefficient $6$ and first nonzero index $4$ for every $p>5$. An identity coefficient that is a unit and a bound growing linearly with $p$ leave this distinction intact.

## A lower logarithmic density for the study primes

Let $\mathcal P$ be the study primes with a witness satisfying (1), (2) and the nonanomalous conditions. For each sufficiently large $x$, the population argument gives at least $\delta x/\log x$ such auxiliary primes $q\le x$ with $p>x^b$, for a fixed $\delta>0$. To keep $p$ away from the upper endpoint, take a small fixed $\epsilon>0$. The number with $p>x^{1-\epsilon}$ is $O(\epsilon x/\log x)+o(x/\log x)$, with an absolute implied constant for $0<\epsilon<1/4$. Indeed write $q=kp+1$, with $k<x^\epsilon$. For each even $k$ the upper-bound sieve for the two linear forms $n,kn+1$ gives
$$
       \#\{n\le y:n,kn+1\text{ prime}\}
          \ll (k/\varphi(k))^2\,y/(\log y)^2+O(y^{1/4}),\quad y=x/k .
$$
Odd $k$ produces no such large primes. To see uniformity, sieve to $z=y^{1/4}$, omitting the primes dividing $2k$. At every remaining prime there are two excluded residues. The elementary large-sieve upper bound has numerator $y+z^2$ and denominator the sum over squarefree $d\le z$ of $\prod_{l\mid d}2/(l-2)$, restricted to $(d,2k)=1$. In the Euler product over $l\le z^{1/10}$, give a selected prime $l$ weight $2/(l-2)$ and an unselected prime weight one. After normalization the expected logarithm of the resulting divisor is $\sum_{l\le z^{1/10},\,l\nmid 2k}2\log(l)/l<(\log z)/2$ for large $z$. At least half its total mass is supported on $d\le z$. Mertens' product theorem gives a lower bound $\gg(\varphi(k)/k)^2(\log z)^2$ for this mass; the loss from primes $l\mid k$ is bounded by a constant times $(\varphi(k)/k)^2$ since $\prod_{l>2}(1-2/l)/(1-1/l)^2>0$. Cases when one of the two prime values is at most $z$ add $O(z)$. Finally $\sum_{k\le u}(k/\varphi(k))^2/k\ll \log(2u)$, by expanding the multiplicative correction as a divisor sum with Euler increments $O(1/l)$ at primes. This proves the asserted tail.

Choose $\epsilon$ so small that this removes less than half the population. One can also discard all $p\le x^{1-\epsilon}$ having fewer than $x^{\epsilon/2}$ distinct witnessing rational auxiliary primes up to $x$: together they account for at most $O(x^{1-\epsilon/2})$ of the counted $q$, since each surviving $q$ has a unique prime divisor $p>x^b$ of $q-1$. Thus the set $\mathcal P$ below can even require that a study prime $p$ have at least $p^{\epsilon/2}$ distinct witnesses $q\le p^{1/b}$. For $p\le x^{1-\epsilon}$ the elementary Brun–Titchmarsh bound gives $\pi(x;p,1)\ll_\epsilon x/(p\log x)$. Therefore for each sufficiently large $x$,
$$
          \sum_{\substack{x^b<p\le x^{1-\epsilon}\\p\in\mathcal P}}
                  \frac1p\gg_{b,\epsilon}1 .
$$
Partition logarithmic scales by $x_{i+1}=x_i^{1/b}$. The displayed intervals are disjoint, and there are $\gg_b\log\log T$ of them below $T$. It follows that $\liminf_{T\to\infty}(\log\log T)^{-1}\sum_{p\le T,\ p\in\mathcal P}1/p>0$. This density concerns nonvanishing and the integral order bound on an auxiliary order-$p$ orbit. It does not give a density estimate for nonvanishing of either original low moment.
