# Effective same-class split primes near the discriminant and the product of all original Cartan depths

Let $K$ be an imaginary quadratic field of ordinary class number $h>1$ and absolute discriminant $D$. There are two **distinct rational split primes** $q,r\ll D\log^6(2D)$ with prime ideals in the same nonprincipal ordinary class. The constant is absolute and effective. For a non-CM elliptic curve $E/\mathbf Q$ and the actual depths attached to $K$, put $H=\log(2D)$. We obtain
$$
 \prod_p p^{k_p}\ll (D H^6)^{24},\qquad
 p^{k_p}\ll (D H^6)^{2\varphi((12,p+1))}.                       \tag{1}
$$
Here $p>37$ runs over the exceptional primes with quadratic quotient $K$, $h_p$ is the largest true nonsplit-Cartan-normalizer depth, $d_E$ is the gcd of the positive pole orders of $j(E)$ with value $0$ for integral $j$, and $k_p=\max(h_p,\min(2h_p,v_p(d_E)))$. The second inequality applies to the whole product of primes assigned the same auxiliary order $m\mid12$, with $\varphi(m)$ in place of $\varphi((12,p+1))$. All implied constants are effective and absolute. The proof uses the reciprocal mass of inert rational-prime ideals, which have square norm, after excluding the small split and ramified primes by exact inclusion-exclusion. It needs no theorem on exceptional real zeros.

## Counting all ideals by the minima of the ordinary classes

Use $\chi_K$ for the primitive quadratic Dirichlet character, $w$ for the number of units of $K$, $L=L(1,\chi_K)=2\pi h/(w\sqrt D)$, and $H=\log(2D)$. Thus $L\asymp h/\sqrt D$ with absolute effective constants, and $h\ll\sqrt D\,H$, since $L\ll H$ by a full-period sum and partial summation. Let $A_C(Y)$ be the number of integral ideals of norm $\le Y$ in class $C$ and $n_C$ the least positive norm there. For $Y\ge1$,
$$
 A_C(Y)=\frac{2\pi Y}{w\sqrt D}
    +O\left(1+\sqrt{Y/n_C}\right), \qquad
 A(Y)=\sum_C A_C(Y)=LY+O(h+\sqrt{YhH}).                       \tag{2}
$$

To see the first estimate choose $\mathfrak b\in C^{-1}$ integral and count nonzero $\gamma\in\mathfrak b$ of norm $\le YN\mathfrak b$, up to multiplication by a unit. The shortest nonzero length of $\mathfrak b\subset\mathbf C$ is exactly $\lambda=\sqrt{n_C N\mathfrak b}$, since $(\gamma)\mathfrak b^{-1}$ runs through the integral ideals in $C$. The disk radius is $R=\sqrt{YN\mathfrak b}$ and the covolume is $(\sqrt D/2)N\mathfrak b$. Use a shortest vector as a primitive basis vector and reduce the parallel component of a second basis vector modulo it. The spacing $b$ of the corresponding parallel lines is at least $\sqrt3\lambda/2$. Rounding chord counts to integers costs $O(1+R/b)$. The difference between the sum of the chord lengths divided by $\lambda$ and the area divided by $b\lambda$ is $O(R/\lambda)$, by monotonicity on both sides of the longest chord. Removing zero and dividing by $w$ gives (2) for one class.

For $T\ge1$ the classes with $n_C\le T$ are no more numerous than the integral ideals up to that norm. At a given integer $n$ these number $(1*\chi_K)(n)\le\tau(n)$. Hence their count is $O(T\log(2T))$. Minkowski gives $n_C\ll\sqrt D$ for every class. Sorting the $h$ minima in ascending order therefore gives $n_{(j)}\gg j/H$ for $1\le j\le h$, including classes with the same minimum. The resulting estimate $\sum_C n_C^{-1/2}\ll\sqrt{hH}$ gives (2) globally. We also use the absolute bound $A(Y)\ll Y(1+\log Y)$.

## Class numbers at least the cube of the logarithm

Take $X=DH^6$, $y=hH$. Suppose $h\ge H^3$. For all sufficiently large $D$ effectively, $1<y<\sqrt X$ and, by $h\ll\sqrt D H$,
$$
 \log X-2\log y\ge 2\log H-O(1).                                 \tag{3}
$$
Use the exact identity
$$
 \sum_{N\mathfrak a\le X}\log N\mathfrak a
 =
 \sum_{(N\mathfrak l)^j\le X}
     (\log N\mathfrak l) A\big(X/(N\mathfrak l)^j\big).           \tag{4}
$$
Partial summation of (2) gives $LX\log X+O(LX+(h+\sqrt{XhH})\log(2X))$ on the left. This error is $O(LX)$, using $h/L\asymp\sqrt D$, $\log(2X)\ll H$ and $\sqrt{D/X}=H^{-3}$.

The contribution on the right from $(N\mathfrak l)^j\le y$ is at most
$$
 LX(2\log y+O(1))
 +O\big((hy+\sqrt{XhyH})\log(2y)\big).                           \tag{5}
$$
Each rational prime power $l^e$ occurs at most twice and its combined logarithmic weight is at most $2\log l$, including inert rational primes. For the main term use the elementary estimate $\sum_{l^e\le y}(\log l)/l^e=\log y+O(1)$. The errors use $\sum_{n\le y}1\le y$ and $\sum_{n\le y}n^{-1/2}\le2\sqrt y$. Dividing by $LX$ bounds those errors by $O(H\sqrt D\,y/X+H\sqrt{DyH/(hX)})=O(1)$.

We bound every remaining contribution other than nonprincipal split primes.

* For $l^e>y$, $e\ge2$, the main term of (2) costs $O(LX\log(2y)/\sqrt y)$. For $l\le\sqrt y$ the tail of $l^{-e}$ is $\le2/y$ at each prime. For $l>\sqrt y$ sum $2(\log l)/l^2$. The $O(h)$ error per norm power costs $O(h\sqrt X\log^2(2X))$, since there are at most $\sqrt X\log_2 X$ rational powers under consideration. The square-root error costs $O(\sqrt{XhH}\log^2(2X))$, since $\sum_{e\ge2}l^{-e/2}\ll1/l$ and $\sum_{l\le\sqrt X}(\log l)/l\ll\log^2(2X)$. The last two bounds divided by $LX$ are $O(H^2\sqrt{D/X}+H^2\sqrt{DH/(hX)})=O(1)$. The main term is also $O(LX)$. This includes first powers of inert prime ideals.
* The remaining ramified primes $l>y$ satisfy $\sum_{l\mid D}\log l\le\log D$. Their cost is $O(H(LX/y+h+\sqrt{XhH/y}))=O(LX)$.
* The count $\pi_{\rm pr}(T)$ of rational split primes $\le T$ represented by principal ideals is zero for $T<D/4$. A generator is nonreal and its imaginary coordinate is a nonzero multiple of $\sqrt D/2$. For $T\ge D/4$ there are $O((\sqrt T/\sqrt D)(1+\sqrt T))\ll T/\sqrt D$ possible elements. Partial summation gives $\sum_{l\le X,\rm pr}1/l\ll(1+\log X)/\sqrt D$. Both orientations together contribute $O(X\log^3(2X)/\sqrt D)$ using $A(X/l)\ll(X/l)(1+\log X)$. This is $O(LX)$ because $h\ge H^3$.

Suppose no two distinct rational split primes $\le X$ give primes in the same nonprincipal class. Assign one prime ideal over each remaining rational prime $l>y$ to its class. Thus there are at most $h$ such $l$. Both orientations together contribute at most
$$
 O\!\left(h\log(2X)(LX/y+h+\sqrt{XhH/y})\right).
$$
Relative to $LX$ the three terms are $O(hH/y+hH\sqrt D/X+H\sqrt{hDH/(Xy)})=O(1)$. Equation (4) would give $\log X\le2\log y+O(1)$, contradicting the unbounded effective gap (3).

## Smaller class numbers and sparse small degree-one primes

Now $1<h<H^3$, still with $X=DH^6$. Put $z=H^8$. For all sufficiently large $D$ there are at most three rational split primes $\le z$. Indeed, from four distinct such primes choose one ideal over each and vary its exponent from zero to $\lfloor(\log D)/(100\log z)\rfloor$. Every product $\mathfrak a$ has norm at most $D^{4/100}$. If two products represent the same class, then $\mathfrak a\overline{\mathfrak b}$ has an integral generator of norm at most $D^{8/100}<D/4$. This forces the generator to be a rational integer. At each of the four split primes its valuations on the two sides agree, so all four exponents agree. We have constructed $\gg(H/\log H)^4>H^3$ different classes, a contradiction.

The number of different ramified rational primes $\le z$ is at most $\log_2 h$. Otherwise choose $s=\lfloor\log_2h\rfloor+1$ and form the $2^s$ squarefree products of their ramified prime ideals. For two of these products, the norm of $\mathfrak a\overline{\mathfrak b}$ is $\le z^{2s}=\exp(O((\log H)^2))<D/4$. If they represent the same class, its generator is again a rational integer. Its valuation at each ramified ideal is even, forcing the two subset indicators to agree at each rational prime. This would give $2^s>h$ different classes. Both sparsity arguments concern the actual imaginary quadratic integer lattice.

Let $\mathcal S$ be the prime ideals over the split or ramified rational primes $\le z$. For squarefree products $\mathfrak d$ of these prime ideals, including $(1)$, we have
$$
 \sum_{\mathfrak d}1\ll h,\qquad
 \sum_{\mathfrak d}(N\mathfrak d)^{-1/2}\ll h^{1/4},\qquad
 V=\prod_{\mathfrak l\in\mathcal S}(1-(N\mathfrak l)^{-1})
       \gg (\log(2z))^{-2}.                                      \tag{6}
$$
There are at most six split prime ideals. Among the remaining primes every one of sufficiently large rational norm has $1+(N\mathfrak l)^{-1/2}\le2^{1/4}$, and the finitely many other factors are bounded by an absolute constant. The first two bounds follow by multiplication. For the third, every rational prime contributes at worst $(1-1/l)^2$. Apply the ordinary Mertens product estimate over all primes $l\le z$.

Fix any nonprincipal class $C$, set $M=2\pi X/(w\sqrt D)$, and use exact inclusion-exclusion over $\mathcal S$. The single-class count (2) has error $O(1+\sqrt Y)$, uniformly also for $0<Y<1$ where it follows trivially. For any ideal $\mathfrak e$ prime to $\mathcal S$, the ideals in $C$ of norm $\le X$ divisible by $\mathfrak e$ and coprime to $\mathcal S$ therefore number
$$
     \frac{MV}{N\mathfrak e}
        +O\left(h+\sqrt{X/N\mathfrak e}\,h^{1/4}\right).           \tag{7}
$$
Each divisor term counts integral ideals in class $C[\mathfrak e\mathfrak d]^{-1}$ of norm at most $X/N(\mathfrak e\mathfrak d)$; use (6) for the sum of the errors.

Start with (7) for $\mathfrak e=(1)$ and subtract the union of divisibility by the inert prime ideals $(l)$ of norm $l^2\le\sqrt X$. The remaining count is at least
$$
 MV\left(1-\sum_{l\,\rm inert}l^{-2}\right)
      -O\big(h(1+X^{1/4})+\sqrt X\,h^{1/4}(1+\log X)\big).
$$
The coefficient is at least $2-\pi^2/6>0$ even if the reciprocal-square sum runs over every integer $l\ge2$. Relative to $M$ the error is $O(D^{-1/4}H^{O(1)}+H^{-5/4})$, hence $o(V)$ after the same division. This step controls inert primes even when very many small rational primes are inert.

To count the remaining primes, an integral ideal is called primitive if it is not an integer multiple $n\mathfrak a$ with $n>1$. In each ordinary class the number of **primitive** integral ideals of norm $\le Y$ is $O(1+Y/\sqrt D)$ with an absolute constant. Indeed in the disk used for (2) this condition is primitivity of the lattice vector relative to $\mathfrak b$. On the line of the shortest vector there are at most two primitive vectors. If $R<b$, all other lines are absent. If $R\ge b$, all noncentral lines together have at most $O((R/b)(1+R/\lambda))=O(R^2/(b\lambda))$ vectors, since $b\ge\sqrt3\lambda/2$. This proves the count after dividing by $w$. Every split or ramified prime ideal is primitive. Consequently the total number of such ideals of norm $\le\sqrt X$ in all classes combined is
$$
        O\big(h(1+\sqrt X/\sqrt D)\big)=O(H^6).
$$
For the remaining ones with norms in $(z,\sqrt X]$, subtract all their multiples, using the unrestricted class count as an upper bound. Their cost is
$$
 O\big(H^6(M/z+1+\sqrt{X/z})\big)=O(M/H)=o(MV),
$$
using $z=H^8$ and $\sqrt{D/X}=H^{-3}$. The $\gg MV$ survivors in $C$ have no prime divisor of norm at most $\sqrt X$. None is the unit ideal, so every survivor is a prime. Removing the remaining ramified primes costs $O(H)$, and conjugates cost a factor of at most two. In the range $1<h<H^3$ **every specified nonprincipal class** thus has $\gg X/(\sqrt D(\log(2z))^2)$ distinct rational split primes of norm at most $X$. In the large-class case the proved pair occurs in some nonprincipal class.

All thresholds here are effective. For the bounded range of $D$ below them, enumerate the finitely many fields and ordinary classes and enumerate primes in any nonprincipal class until two distinct rational split primes occur. Termination follows from the prime-ideal theorem for ideal classes. This gives one effective absolute constant in $q,r\ll DH^6$.

## The bound on the original curve

Choose $\mathfrak q,\mathfrak r$ over the two distinct rational split primes in the same nonprincipal class. Then $(\alpha)=\mathfrak q\overline{\mathfrak r}$ with $\alpha\bar\alpha=qr\ll (D H^6)^2$. If either prime is a pole, its rational norm is $1$ modulo $P_K=\prod p^{h_p}$ by the actual degree-one Tate representation, so $\prod p^{k_p}\le P_K^2\ll(DH^6)^2$. Otherwise the two-prime Weil-root integer of the [principal relation](2026-12-08-two-split-primes-in-one-nonprincipal-class-and-the-discriminant-of-an-actual-cartan-quotient.md) gives for each $m\mid12$
$$
 \prod_{p\text{ assigned }m}p^{k_p}
 \le(4\sqrt{\alpha\bar\alpha})^{2\varphi(m)}
 \ll(DH^6)^{2\varphi(m)}.
$$
Its nonvanishing uses a split nonprincipal prime in one orientation, and evaluation is valid for repeated roots of the Weil polynomial modulo $p$. As $\sum_{m\mid12}\varphi(m)=12$, this proves (1). The independent [four-factor argument](2026-12-08-four-prime-factors-in-a-prescribed-ideal-class-and-all-the-actual-cartan-levels.md) also supplies an effective bound with a larger exponent.

For any input with $P_K^2\mid d_E$, including integral $j$, (1) gives $P_K\ll(D H^6)^{12}$ effectively. These estimates restrict the discriminant of the actual quadratic quotient. They impose no absolute upper bound on a varying $D$.

**Source correction.** The initial version of the small-class proof appealed to Lemma 4.2 of arXiv:1506.01635v1. In the displayed passage to (4.10) a product $\mathfrak l\mathfrak a$ can occur for several prime divisors $\mathfrak l$; the preceding termwise inequality does not control those multiplicities. The same qualification applies to the exceptional-case derivation of exponent $30+\epsilon$ in the earlier two-prime note. The direct proof (6)–(7) establishes the Cartan bounds and the required same-class pair without that input. The prescribed-class lower bound above is proved under $h<H^3$; it does not extend here to the full exceptional-zero range in the earlier note.