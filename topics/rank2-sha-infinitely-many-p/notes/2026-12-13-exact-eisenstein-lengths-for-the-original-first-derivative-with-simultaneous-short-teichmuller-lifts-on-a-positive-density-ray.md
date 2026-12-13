# Exact Eisenstein lengths for the original first derivative with simultaneous short Teichmüller lifts on a positive-density ray

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$. On the fixed positive-density ray in the [interpolation theorem for actual columns](2026-12-13-prescribing-arbitrary-fixed-entries-of-the-true-tame-table-independently-of-its-formal-jet.md), choose one fixed dual function $J$ with unit linear coefficient at the origin and the three unscaled columns
$$
 U_1=1,\qquad U_2=\pi,\qquad U_3=\bar\pi,\qquad
 U_a=\pi^{-1}\sum_{T\in A[\pi]\setminus\{O\}}J(T)(\partial G)([a]T).
$$
Here $G$ is the original marked function of conductor $f=90$, $p=\pi\bar\pi$ is a split ordinary study prime, and $a$ runs through $\mathbf F_p^\times$. Each $U_a$ belongs to $b^{-1}\mathcal O$ for one fixed integer $b$. Write $\omega$ for the marked Teichmüller lift and $C_p$ for the [original characteristic-series comparison](2026-12-13-a-nonzero-first-derivative-reading-of-the-original-primary-obstruction-over-the-eisenstein-integers.md).

Outside a subset of relative density zero on this ray, for **every** $m\ge1$ there are Eisenstein integers $\beta_a\equiv\omega(a)\bmod\pi^m$, with $b\mid\beta_a$ except possibly at $1,2,3$, such that
$$
 H_m=\sum_a\beta_a U_a\in\mathcal O,\quad H_m\ne0,\qquad
 \begin{cases}
  0<|H_m|\le p^{m/2}/\sqrt3,&v_\pi C_p(p)<m,\\
  |H_m|=p^{m/2},&v_\pi C_p(p)\ge m .
 \end{cases}                                                        \tag{1}
$$
In fact $H_m$ has the *least nonzero absolute value* among all Eisenstein integers representing the original row residue. Simultaneously
$$
 |\beta_a|\ll p^{m/2}\quad(a\notin\{1,2,3\}),\qquad
 \max_a|\beta_a|\ll p^{m/2+1/4}(1+\log p)^{12}.                     \tag{2}
$$
The constants do not depend on $m$. For $m=4$ the strict length alternative implies finiteness of the entire usual $p$-primary of $A/\mathbf Q$. The comparison (1) does not establish how often this strict alternative occurs. The analytic input from the separate two-curve topic is its [additive Fourier estimate at the first derivative and balancing of full rows](../../rank2-sha-two-curves-infinitely-many-p/ShaPair-7e39c16b-20261205/results/R1-separated-fourier-probes-and-balanced-full-depth-lifts.md). We give the one-row argument for the actual Eisenstein lattice.

## Many controlled columns

Only the component of $J$ transforming by $J(uz)=uJ(z)$ for $u\in\mu_6$ contributes, since $\partial G(uz)=u^{-1}\partial G(z)$. Projecting $J$ to this component preserves both all $U_a$ and the linear coefficient. We use this component below. At the chosen complex embedding write $\Lambda=\Omega\mathcal O$, and put $J_0(z)=J(\Omega z)$ on $\mathbf C/\mathcal O$. From the simple torsion poles of $J$ and the double poles of $\partial G$, the dyadic grid estimate in the original comparison gives
$$
 \sum_a|U_a|^2\ll p^2(1+\log p)^3.                                   \tag{3}
$$
We claim that $\sum_a |U_a|\gg p^{3/2}$. The simple-pole function $J_0$ is integrable and nonconstant. Take a nonzero dual lattice frequency $h$ of smallest norm with $\widehat J_0(h)\ne0$, using normalized Haar measure. Reindex the nonzero grid by $z=f^{-1}a^{-1}/\pi\bmod\mathcal O$, using inverses modulo $\pi$. The partial fraction expansion of the marked $\partial G$ in the original comparison gives
$$
 U_a=c_\pi\pi\lim_{R\to\infty}
 \sum_{\substack{0<|n|\le R\\(n,f\pi)=1}}
            \frac{t(n)}{n^2}J_0(nz),                                \tag{4}
$$
where $|c_\pi|$ is a fixed positive constant and $t$ is the finite mark, $t(u)=u$ on $\mu_6$. Indeed the grid index $s$ of $\partial G(s\Omega/\pi)$ and the old pole $d/f$ correspond to $n\equiv fs\bmod\pi$ and $n\equiv\pi d\bmod f$. The complete Kronecker sum for the derivative has numerator $t(d)$, denominator $(\Omega n/(f\pi))^2$, and the row contributes $1/\pi$. The radial sum may equivalently be taken by Abel limits as in the original comparison. Add the index $z=0$ with value zero.

For clarity, the $h$th discrete Fourier coefficient of (4) divided by $c_\pi\pi$ tends to
$$
 \sum_{\substack{(n,f)=1\\h/\bar n\ \mathrm{in\ the\ dual\ lattice}}}
      \frac{t(n)}{n^2}\widehat J_0(h/\bar n)=6\widehat J_0(h).        \tag{5}
$$
For fixed $n$ this follows from Riemann sums and Haar invariance under multiplication by $n$. The dual lattice for the real dot product is a fixed complex multiple of $\mathcal O$. The radial shells in (4) are justified as follows. Simple poles imply $|\widehat J_0(v)|\ll(1+|v|)^{-1}$ by applying $\bar\partial$ as a distribution. The analogous discrete bound at a least representative $v$ modulo the grid annihilator is $O((1+|v|)^{-1}+p^{-1/2})$. Indeed smoothing by a radial mass-one bump at scale $p^{-1/2}$ changes the grid average by $O(p^{-1/2})$ in absolute $L^1$: the mean value property gives equality off the pole disks, and only boundedly many samples of size $O(\sqrt p)$ lie inside them. Each fixed nonzero torsion pole has distance $\gg p^{-1/2}$ from the grid by multiplying by its order and by $\pi$. Fourier aliasing of the smoothed coefficients contributes $O(p^{-1/2})$ from the nonzero translates of the annihilator lattice, by rapid decay past $\sqrt p$.

On $R<|n|\le2R$, $1\le R\le\sqrt p$, the discrete frequencies $h/\bar n\bmod\bar\pi$ are distinct for distinct residues and each occurs $O(1)$ times. Their bounds sum to $O(R)$ by planar lattice counting, giving $O(1/R)$ after the factor $|n|^{-2}$. For $\sqrt p<R\le p$ each residue occurs $O(R^2/p)$ times, yielding $O(p^{-1/2})$ per shell. Above $R=p$, the coefficients after removing $n^{-2}$ are periodic modulo $f\pi$ and uniformly bounded. In each residue class the sum of $\exp(-2i\arg n)$ in a disk of radius $V$ is $O(1+V/\sqrt p)$ by comparing with its zero disk integral on lattice cells; the boundary and the integral of the $O(1/|n|)$ gradient give this bound. Partial summation over the $O(p)$ classes gives a tail $O(p^{-1/2})$. This proves (5), since nonunit divisors have smaller frequency and the six unit terms coincide. The claimed lower bound now follows from the fixed nonzero Fourier coefficient. Combining it with (3), for $T=\sqrt p(1+\log p)^4$ one obtains
$$
       \sum_{\substack{a\ne1,2,3\\|U_a|\le T}} |U_a|\gg p^{3/2}.    \tag{6}
$$
Indeed the sum discarded by the size cutoff is at most $T^{-1}\sum_a|U_a|^2$, and the three exceptional columns cost only $O(\sqrt p)$.

## Balancing the residues simultaneously

For an uncontrolled index require $\beta_a\in b\mathcal O$ and $\beta_a\equiv\omega(a)\bmod\pi^m$, which specifies a coset of $b\pi^m\mathcal O$ for $p\nmid b$. At the three control indices use their prescribed cosets of $\pi^m\mathcal O$. After division by $\pi^m$ each of these cosets has representatives in a fixed size parallelogram whose convex hull contains a fixed disk about zero. For example use the corners of a sufficiently enlarged lattice parallelogram in that coset. On the complement of the sum (6), choose these normalized representatives independently with mean zero. By (3) there is a choice for which the sum multiplied by $U_a$ has absolute value $O(p(1+\log p)^{3/2})$. For the remaining indices the Minkowski sum of the corresponding continuous parallelograms multiplied by $U_a$ contains a disk of radius $\gg\sum |U_a|$. By (6) these choices can cancel the previous sum exactly before rounding. In the bounded product of coefficient intervals with this complex sum imposed, take an extreme point. At most two real coordinates are interior to their intervals, since there are only two real linear equations. Rounding these at the two affected entries to endpoints costs $O(T)$ in the normalized sum. This gives actual initial $\beta_a$ all of size $O(p^{m/2})$ and an integral sum $H^{(0)}$ of size $O(p^{m/2}T)$.

## The two conjugate controls

For $p$ in a dyadic block $X\le p<2X$ consider the real rank-four lattice
$$
 \mathcal L_\pi=\{(w,v)\in\mathcal O^2:\ v\equiv w\bar\pi\bmod\pi\},
$$
of covolume a fixed constant times $p$. Outside $O(X/(1+\log X)^5)$ prime generators its shortest nonzero length is $\gg R=X^{1/4}/(1+\log X)^4$. Indeed a shorter vector gives $v=w\bar\pi-u\pi$ with $|u|,|w|\ll R$. Here $w\ne0$, as a nonzero $v$ divisible by $\pi$ already has size at least $\sqrt p$. Taking lengths shows $|Nw-Nu|\ll R^2/\sqrt X<1$, so $Nw=Nu$. For each such pair the possible $\pi$ lie in a strip of length $O(\sqrt X)$ and width $O(R/|w|)$ inside the disk of that radius: the real-linear map $z\mapsto w\bar z-uz$ has rank one and nonzero singular value $2|w|$. The number of lattice points in this strip is $O(\sqrt X(1+R/|w|))$, by disjoint unit-scale disks. The number of equal-norm pairs with $|w|\le V$ is $O(V^2(1+\log V)^3)$, since the number of Eisenstein integers of norm $n$ is at most $6d(n)$ and $d(n)^2\le d_4(n)$. Summing the strip bounds dyadically gives $O(\sqrt X R^2(1+\log X)^3)$, as asserted. This bound counts all eligible Eisenstein integers, so the exceptional primes have relative density zero even on the fixed positive-density ray.

By Minkowski's successive minima theorem the four-dimensional covering radius is $O(p^{1/4}(1+\log p)^{12})$ at every remaining prime. Indeed the largest successive minimum is at most a constant times $p/R^3$ and the parallelepiped of four independent vectors bounds the covering radius. For any $z\in\mathcal O$ with $|z|\ll\sqrt p(1+\log p)^4$, approximate $(0,z)$ by a lattice point $(w,v)$ to this accuracy. Set $e=z-v$ and $a=(v-w\bar\pi)/\pi$. Then
$$
 z=e+a\pi+w\bar\pi,\qquad
 \max(|e|,|a|,|w|)\ll p^{1/4}(1+\log p)^{12}.
$$
For arbitrary residue targets the power $1/4$ for the three prescribed columns cannot be reduced uniformly: modulo $\pi$ the independent pairs $(e,w)$ of size $R$ produce at most $O((1+R)^4)$ residues.

Choose $H_m$ of least nonzero absolute value congruent to $H^{(0)}$ modulo $\pi^m$. If that residue is nonzero, the covering radius of $\mathcal O$ is $1/\sqrt3$, giving the first bound in (1). If it is zero one can take $H_m=\pi^m$. Apply the last representation to $z=(H_m-H^{(0)})/\pi^m$ and add $\pi^m e,\pi^m a,\pi^m w$ to the three control coefficients. All original coefficient congruences and the external integrality are preserved, and (2) follows. The marked row has the same valuation as $C_p(p)$ by the original first-derivative identity and the unit linear coefficient of $J$. This proves (1), including the exact boundary case. The uncertainty about the original group is now the arithmetic of which residue occurs, even when the actual output and all its lifts satisfy the bounds above.
