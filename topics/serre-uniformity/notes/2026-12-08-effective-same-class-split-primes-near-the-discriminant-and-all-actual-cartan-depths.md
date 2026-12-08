# Effective same-class split primes near the discriminant and the product of all original Cartan depths

Let $K$ be an imaginary quadratic field of ordinary class number $h>1$ and absolute discriminant $D$. For every $\epsilon>0$ there are two **distinct rational split primes** $q,r\ll_\epsilon D^{1+\epsilon}$ with primes of $K$ over them in the same nonprincipal ordinary ideal class. The constant is effective. For the non-CM curve $E/\mathbf Q$ and the actual depths attached to $K$, the following bounds are consequently effective:
$$
 \prod_p p^{k_p}\ll_\epsilon D^{24+\epsilon},\qquad
 p^{k_p}\ll_\epsilon D^{(2+\epsilon)\varphi((12,p+1))}.
 \tag{1}
$$
Here $p>37$ runs over the exceptional primes with quadratic quotient $K$, $h_p$ is the largest true nonsplit-Cartan-normalizer depth, $d_E$ is the gcd of the positive pole orders of $j(E)$ with value $0$ for integral $j$, and $k_p=\max(h_p,\min(2h_p,v_p(d_E)))$. The exact-order version of the second inequality holds for the whole product of primes assigned the same $m\mid12$, with $\varphi(m)$ in place of $\varphi((12,p+1))$. The earlier [two-prime argument](2026-12-08-two-split-primes-in-one-nonprincipal-class-and-the-discriminant-of-an-actual-cartan-quotient.md) supplies independent proofs with effective exponent $30+\epsilon$ and ineffective exponent $24+\epsilon$. We give the effective near-linear prime bound below.

## Counting all ideals by the minima of the ordinary classes

Use $\chi_K$ for the primitive quadratic Dirichlet character, $w$ for the number of units of $K$, $L=L(1,\chi_K)=2\pi h/(w\sqrt D)$, and $H=\log(2D)$. Thus $L\asymp h/\sqrt D$ with absolute effective constants, and $h\ll\sqrt D\,H$, since $L\ll H$ by a full-period sum and partial summation. Let $A_C(Y)$ be the number of integral ideals of norm $\le Y$ in class $C$ and $n_C$ the least positive norm there. For $Y\ge1$,
$$
 A_C(Y)=\frac{2\pi Y}{w\sqrt D}
    +O\left(1+\sqrt{Y/n_C}\right), \qquad
 A(Y)=\sum_C A_C(Y)=LY+O(h+\sqrt{YhH}).                       \tag{2}
$$

To see the first estimate choose $\mathfrak b\in C^{-1}$ integral and count nonzero $\gamma\in\mathfrak b$ of norm $\le YN\mathfrak b$, up to multiplication by a unit. The shortest nonzero length of $\mathfrak b\subset\mathbf C$ is exactly $\lambda=\sqrt{n_C N\mathfrak b}$, since $(\gamma)\mathfrak b^{-1}$ runs through the integral ideals in $C$. The disk radius is $R=\sqrt{YN\mathfrak b}$ and the covolume is $(\sqrt D/2)N\mathfrak b$. Use a shortest vector as a primitive basis vector and reduce the parallel component of a second basis vector modulo it. The spacing $b$ of the corresponding parallel lines is at least $\sqrt3\lambda/2$. Rounding chord counts to integers costs $O(1+R/b)$. The difference between the sum of the chord lengths divided by $\lambda$ and the area divided by $b\lambda$ is $O(R/\lambda)$, by monotonicity on both sides of the longest chord. Removing zero and dividing by $w$ gives (2) for one class.

For $T\ge1$ the classes with $n_C\le T$ are no more numerous than the integral ideals up to that norm. At a given integer $n$ these number $(1*\chi_K)(n)\le\tau(n)$. Hence their count is $O(T\log(2T))$. Minkowski gives $n_C\ll\sqrt D$ for every class. Sorting the $h$ minima in ascending order therefore gives $n_{(j)}\gg j/H$ for $1\le j\le h$, including classes with the same minimum. The resulting estimate $\sum_C n_C^{-1/2}\ll\sqrt{hH}$ gives (2) globally. We also use the absolute bound $A(Y)\ll Y(1+\log Y)$.

## Class numbers at least the fourth power of the logarithm

Fix $0<\delta<1/4$, $X=D^{1+\delta}$ and $y=hD^{\delta/4}$. Assume $h\ge H^4$. For all sufficiently large $D$ effectively in $\delta$, we have
$$
 1<y<\sqrt X,\qquad
 \log X-2\log y\ge(\delta/2)\log D-2\log H-O(1).
 \tag{3}
$$
Use the exact identity
$$
 \sum_{N\mathfrak a\le X}\log N\mathfrak a
 =
 \sum_{(N\mathfrak l)^j\le X}
     (\log N\mathfrak l) A\big(X/(N\mathfrak l)^j\big).
 \tag{4}
$$
Partial summation of (2) gives on the left $LX\log X+O(LX+(h+\sqrt{XhH})\log(2X))$. The error is $o(LX\log X)$ effectively, using $h/L\asymp\sqrt D$ and $X=D^{1+\delta}$.

The contribution on the right for $(N\mathfrak l)^j\le y$ is bounded by
$$
 LX(2\log y+O(1))
 +O\big((hy+\sqrt{XhyH})\log(2y)\big).                       \tag{5}
$$
Indeed, each rational prime power $l^e$ occurs at most twice; the total logarithmic weight at that power is at most $2\log l$, including the case of an inert rational prime. For the main term use the elementary estimate $\sum_{l^e\le y}(\log l)/l^e=\log y+O(1)$. For the errors use $\sum_{n\le y}1\le y$ and $\sum_{n\le y}n^{-1/2}\le2\sqrt y$. Relative to $LX\log X$ the two error terms are $O(\sqrt D\,y/X+\sqrt{DyH/(hX)})=o(1)$.

We next bound every remaining contribution other than the nonprincipal split primes.

* For all $l^e>y$, $e\ge2$, the first term of (2) contributes $O(LX\log(2y)/\sqrt y)$. The sum $\sum_{l^e>y,e\ge2}(\log l)/l^e$ is $O(\log(2y)/\sqrt y)$: for $l\le\sqrt y$ use the geometric tail $\le 2/y$ at each prime, and for $l>\sqrt y$ sum $2(\log l)/l^2$. The error $O(h)$ in (2) per norm power costs $O(h\sqrt X\log^2(2X))$ in total: there are at most $\sqrt X\log_2 X$ rational powers under consideration. The square-root error costs $O(\sqrt{XhH}\log^2(2X))$, since for $l\le\sqrt X$ we have $\sum_{e\ge2}l^{-e/2}\ll 1/l$, and $\sum_{l\le\sqrt X}(\log l)/l\ll\log^2(2X)$. These expressions are all $o(LX\log X)$. This count includes the first power of an inert prime ideal.
* The remaining ramified primes have $l>y$ and $\sum_{l\mid D}\log l\le\log D$. Their contribution is $O((\log D)(LX/y+h+\sqrt{XhH/y}))$, again $o(LX\log X)$.
* Write $\pi_{\rm pr}(T)$ for rational split primes $\le T$ represented by a principal prime ideal. A generator of prime norm is nonreal. Its imaginary coordinate is a nonzero multiple of $\sqrt D/2$, so the count is zero for $T<D/4$. Otherwise there are $O((\sqrt T/\sqrt D)(1+\sqrt T))\ll T/\sqrt D$ possible lattice elements. Partial summation gives $\sum_{l\le X,\rm pr}1/l\ll(1+\log X)/\sqrt D$. In (4) both orientations together cost $O(X\log^3(2X)/\sqrt D)$, using the crude bound $A(X/l)\ll (X/l)(1+\log X)$. This is $o(LX\log X)$ because $h\ge H^4$.

Suppose no two distinct rational split primes $\le X$ give primes in the same nonprincipal class. The number of remaining rational primes $l>y$ is at most $h$ by assigning one of the prime ideals at each $l$ to its class. Both possible orientations together contribute at most
$$
 O\!\left(h\log(2X)(LX/y+h+\sqrt{XhH/y})\right).
$$
Relative to $LX\log X$ the terms are $O(h/y+h\sqrt D/X+\sqrt{hDH/(Xy)})=o(1)$. Thus (4) contradicts (3) and (5). All the $o(1)$ estimates used power savings in $D$ or an explicit negative power of $H$, uniformly and effectively for $h\ge H^4$.

## Smaller class numbers

Now suppose $1<h<H^4$. Then $L\ll H^4/\sqrt D$, effectively. For all sufficiently large $D$ this forces a real zero $\beta$ of $\zeta_K$ with $(1-\beta)\log(4D)$ as small as any prescribed positive constant. For the effective implication, use the zero-free region of the primitive real Dirichlet $L$-function and its logarithmic derivative on $[1,1+1/\log D]$: absence of a zero in the disk of radius $c/\log D$ about $1$ gives $L\gg_c1/\log D$ effectively, as shown explicitly in the [preceding two-prime argument](2026-12-08-two-split-primes-in-one-nonprincipal-class-and-the-discriminant-of-an-actual-cartan-quotient.md). The resulting exceptional zero is one of $\zeta_K$. For the principal Hecke character with trivial modulus, Zaman's Lemma 4.2 yields
$$
       \sum_{N\mathfrak l<2\sqrt X}\frac1{N\mathfrak l}\le 1+1/16
       \tag{6}
$$
once the prescribed constant is sufficiently small. The field degree is two and $2\sqrt X\le(4D)^2$. The constants in this use of the lemma are effective. [Zaman, *On the least prime ideal and Siegel zeros*, Lemma 4.2, p. 19](https://arxiv.org/pdf/1506.01635#page=19)

Fix any nonprincipal class $C$ and a single prime $\mathfrak b$ over $2$, with $u=N\mathfrak b\in\{2,4\}$. Write $M=2\pi X/(w\sqrt D)$. Exclude multiples of $\mathfrak b$ first, leaving $(1-1/u)M+O(1+\sqrt X)$ ideals in $C$. For each other prime $\mathfrak l$ of norm $v\le\sqrt X$, its multiples in that set number $(1-1/u)M/v+O(1+\sqrt{X/v})$; subtract the multiples of both primes from the multiples of $\mathfrak l$, using (2) in the two translated classes. The sum of all the errors is bounded by
$$
 \ll \sqrt X + A(\sqrt X)+
     \sqrt X\sum_{N\mathfrak a\le\sqrt X}(N\mathfrak a)^{-1/2}.
 \tag{7}
$$
Partial summation of the global estimate (2) gives for $Y\ge1$
$$
 \sum_{N\mathfrak a\le Y}(N\mathfrak a)^{-1/2}
 \ll L\sqrt Y+h+\sqrt{hH}\log(2Y).
$$
Here $L X^{1/4}\ll H^4 D^{-1/2+(1+\delta)/4}\ll1$ at large $D$. Since $h<H^4$, (7) is $O(\sqrt X\,H^6)$, which is effectively $o(X/\sqrt D)$. By (6), the union bound after excluding $\mathfrak b$ leaves at least
$$
 M(1-1/u)(1/u-1/16)-o(X/\sqrt D)\gg X/\sqrt D
$$
ideals in $C$ having no prime divisor of norm at most $\sqrt X$. Each is prime, since $C$ is nonprincipal. Removing the $O(\log D)$ ramified primes leaves $\gg X/\sqrt D$ distinct rational split primes, even after dividing by two for their conjugates. In particular there are two distinct rational split primes giving ideals in the same specified class. Combined with the large-class-number case this proves the first assertion with an effective threshold in $D$. The finitely many smaller fields have effectively enumerable class groups; enumerate primes in a nonprincipal class until two distinct rational split primes occur. Termination follows from the ordinary prime-ideal theorem for ideal classes. Thus an effective implied constant works for every $D$.

## The bound on the original curve

Choose $\mathfrak q,\mathfrak r$ in the class provided, above distinct split primes of rational norm at most $X$ (or at most $C_\delta X$ in the bounded range). Their product with the second ideal conjugated is principal, $(\alpha)=\mathfrak q\overline{\mathfrak r}$, with $\alpha\bar\alpha\ll_\delta D^{2+2\delta}$. If either auxiliary prime is a pole then $P_K=\prod p^{h_p}$ divides that rational prime minus one, and $\prod p^{k_p}\le P_K^2\ll_\delta D^{2+2\delta}$. Otherwise the two-prime Weil-root integer in the [preceding argument](2026-12-08-two-split-primes-in-one-nonprincipal-class-and-the-discriminant-of-an-actual-cartan-quotient.md) gives for each $m\mid12$ the same original set of primes assigned that order, with $\prod_{p\text{ assigned }m}p^{k_p}\le(4\sqrt{\alpha\bar\alpha})^{2\varphi(m)}$. Its nonvanishing uses a split nonprincipal prime in one orientation, and evaluation is valid also at repeated roots of the Weil polynomial modulo $p$. The factor at $m$ is therefore $\ll_\delta D^{(2+2\delta)\varphi(m)}$, uniformly in the original curve. As $\sum_{m\mid12}\varphi(m)=12$, choosing $\delta$ sufficiently small yields (1).

For any input with $P_K^2\mid d_E$, including integral $j$, (1) gives $P_K\ll_\epsilon D^{12+\epsilon}$ effectively. Without a depth restriction the original $P_K$ satisfies the effective bound $D^{24+\epsilon}$. These conclusions concern the discriminant of the actual quadratic quotient of the original representation. There is no absolute upper bound on that discriminant in this argument.
