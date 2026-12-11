# R2171 — An exponential gap for all integral jets and the exact real distance of every simultaneous character

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-an-exponential-gap-for-all-integral-jets-and-the-exact-real-distance-of-every-simultaneous-character.md)。以下保留全部证明正文。

# An exponential gap for all integral jets and the exact real distance of every simultaneous character

Let $C=s_{225}$ be the physical section for $A:y^2=x^3+225$. Use the [two-type jet lattices](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md) with $N=6d$. Thus
$$
 W_N=X\mathbf Z[X]_{\le d-1},\quad
 X=w^6,\quad w=x^{-1/2},\quad
 x=\wp(z),\quad U=(\sigma(z)/w)^{90},\quad
 h_n(f)=n![z^n]U f(w^6).
$$
Take $P_0$ primitive integral with $U P_0$ a fixed nonzero rational multiple of $C$. Enlarge the fixed exclusion set so the multiple is a unit at all retained primes. Use the same letter for the truncation of $P_0$ when $d\ge15$. Write $\mathcal B_N\subset\mathcal M_N\subset W_N$ for the two lattices. The latter imposes the unit moment condition with the physical Euler factor at good split primes, and $\mathcal B_N$ adds the true derivative tests at both types. Fixed excluded places impose just integral coefficients. In particular $P_0\in\mathcal M_N$.

For any fixed $1/2<\alpha<1$ put on the real space and its dual the Euclidean norms
$$
 \|f\|_N^2=\sum_{\substack{0<n\le N\\6\mid n}}\frac{|h_n(f)|^2}{(n!)^{2\alpha}},
 \qquad
 \left\|\sum c_n h_n\right\|_{N,*}^2=\sum |c_n|^2 (n!)^{2\alpha}.
$$
Their first distinguishing feature is that $\|P_0\|_N$ is bounded above and away from zero. Indeed the Gaussian bound for $C$ gives $|h_n(P_0)|\le (n!)^{1/2}\exp(O(n))$ and $h_6(P_0)\ne0$.

There are constants $b,c>0$, independent of $N$, with the following properties for all sufficiently large $N$.

1. Every $f\in W_N$ with $\|f\|_N\le\exp(bN)$ has degree at most $15$. In $\mathcal M_N$ all such vectors lie in $\mathbf Z P_0$. Even a fixed finite set of split conditions suffices for the second statement.
2. For **every** $L$ in the real dual,
$$
 0\le {\rm dist}_{N,*}(L,\mathcal M_N^\vee)
       -\frac{{\rm dist}(L(P_0),\mathbf Z)}{\|P_0\|_N}
       \le \exp(-cN).                                               \tag{1}
$$
Here the dual lattice consists of integer-valued linear forms. The distance estimate holds with the same conclusion for the first lattice defined using just the indicated finite set. It is uniform even for arbitrarily large $L$.

For comparison the [bounded Hermite readings](../notes/2026-12-10-one-two-type-hermite-reading-with-a-superexponential-real-tail-and-the-exact-original-denominator.md) give very small high terms of a representative. Estimate (1) optimizes the **entire** vector, including the low terms, and identifies its one possible obstruction. The proof first treats jets with arbitrary integral coefficients. No moment congruence or infinite extension of a jet is assumed in that step.

## Removing the branch singularities at finite order

Let
$$
 F(z)=\sum_{6\mid n,\ 0<n\le N} h_n(f)z^n/n!,\qquad T=\|f\|_N .
$$
On every fixed compact disk $|F|\le C_{\alpha,R}T$ by Cauchy–Schwarz and $\alpha<1$. Invert $w$ near zero by
$$
 z(w)=\int_0^w \frac{dt}{\sqrt{1+t^6}} .
$$
The function $F(z(w))/U(z(w))$ depends on $X=w^6$ alone and agrees with $f(X)$ through $X^d$. Denote it by $a(X)$. It is holomorphic in the disk $|X|<2$ cut from $-1$ to the negative boundary. It is bounded by $C_\alpha T$ up to both banks of the cut on $|X|\le3/2$. Indeed one can write $z(w)=w\int_0^1(1+X t^6)^{-1/2}dt$ on the slit, and at $X=-1$ the primitive has a convergent expansion in the local square root. Along either bank beyond that point the chosen continuation is regular. The identity $\wp(z(w))=1/w^2$ by continuation excludes any nonzero $w$ in this region mapping to a lattice point, including the limiting values on either bank. At zero the quotient $\sigma(z(w))/w$ is a unit. All the bounds on the fixed compact sets now follow. Invariance under the sixth roots follows from the invariance of the Taylor support and the transformation of sigma.

Fix a small constant $\epsilon>0$ to be chosen below. Set $J=\lfloor\epsilon d\rfloor$, $k=\lfloor J/10\rfloor$. For $J<j\le d$, deform the coefficient contour of $(1+X)^k a(X)$ to the circle of radius $3/2$ and the two banks of the intervening slit. The endpoint arc tends to zero by boundedness. The outer circle costs at most $C_\alpha T(5/2)^k(3/2)^{-j}$, and the two banks together at most $C_\alpha T\,2^{-k}$, since $|X|\ge1$ there. Thus for some absolute $c_0>0$ these coefficients are bounded by $C_\alpha T e^{-c_0 J}$. They are integers, being the corresponding coefficients of $(1+X)^k f(X)$. For $b$ sufficiently small relative to $\epsilon$ and $N$ large they all vanish. Consequently
$$
 f(X)\equiv \frac{g(X)}{(1+X)^k}\pmod{X^{d+1}},\qquad
 g\in\mathbf Z[X],\quad \deg g\le J .                                \tag{2}
$$
The coefficients of $g$ are bounded by $C_\alpha T\,2^k$ by integrating first on $|X|<1$ and then taking the limiting radius. Cancel all possible denominator factors, writing the reduced numerator and exponent as $G$ and $h$. The new coefficients are bounded by $T\exp(O_\alpha(J+1))$, by the binomial expansion of $(1+X)^{-l}$ for $l\le k$ through $J$. If $g=0$ there is nothing to prove.

## An entire function excluding both possible pole divisors

Put $A_0=x\sigma^2$ and $B_0=y\sigma^3$ with $y=x'/2$. These are entire, and $B_0^2=A_0^3+\sigma^6$ since $y^2=x^3+1$. The first has constant term one and the second constant term $-1$. Write $G(X)=\sum_{j=0}^{l}G_jX^j$, $G_l\ne0$, and set
$$
 u=\max(0,3l-45-3h).
$$
Since $U=A_0^{45}$ and $X=\sigma^6/A_0^3$, (2) gives the entire function
$$
 D(z)=A_0^u B_0^{2h} F(z)
       -\sum_{j=0}^{l}G_j\,\sigma^{6j} A_0^{45+3h+u-3j}
$$
a zero of order at least $N+1$ at zero. This is a finite-order identity. On a fixed disk of radius $R$ it satisfies
$$
                  \max |D|\le T\exp(C_R(J+1)).
$$
Choose once and for all representatives $z_0,z_1$ of the points $(0,1),(-1,0)$ on $E_1(\mathbf C)$ and take $R>2\max(|z_0|,|z_1|)$. At both representatives $|D|\le 2^{-N} T\exp(C_R(J+1))$ by the maximum principle.

If $h>0$, evaluating at $z_1$ instead gives
$$
 |D(z_1)|=|A_0(z_1)|^{45+3h+u}|G(-1)|\ge\exp(-C(J+1)).
$$
Here $X=-1$, $A_0(z_1)\ne0$ and $G(-1)$ is a nonzero integer by cancellation. If $h=0$ but $l>15$, evaluation at $z_0$ gives
$$
                  |D(z_0)|=|G_l|\,|\sigma(z_0)|^{6l}
                              \ge\exp(-C(J+1)).
$$
First fix $\epsilon$ sufficiently small in terms of the fixed disk constants and then $b$ sufficiently small for these inequalities and the contour bound. Both possibilities are impossible. Therefore $h=0$ and $l\le15$, proving the assertion in $W_N$.

## Forcing the one physical line at finite precision

Use the finite list of split primes from the [common ordinary eigenline theorem](../notes/2026-12-10-the-only-polynomial-in-the-common-ordinary-moment-lattice-is-the-original-section.md), outside any fixed exclusions. Recall its conclusion on polynomials of degree at most $15$. The joint equations
$$
             W_{90}(a)S=\eta_C S,\qquad
 S=U f(w^6),\qquad p=\pi a,\quad a=\bar\pi
$$
with $\pi$ connected have only the original line in this invariant space. This uses the actual old operators at the selected primes. We show that for the bounded vectors each equation holds exactly.

At one of these fixed primes take the integral ordinary measure $\mu_f$ of the holomorphic section $S$ in the multiplicative coordinate. The normalized sigma and the change of parameter are integral as in the common eigenline theorem. Put $q=\pi/a$ and $\kappa=\eta_C/a$. The measure
$$
                    \nu_f=\mu_f-\kappa[q]_*\mu_f
$$
has the same moments through $N$ as an integral measure on units, by the first jet condition. This includes the constant and all degrees, by sixth-root averaging. For a fixed nonnegative integer $i$, let $l=\lfloor(N-i)/(p-1)\rfloor$. The integral polynomial
$$
 B_l(x)=\sum_{j>l/2}^{l}\binom lj(1-x^{p-1})^j(x^{p-1})^{l-j}
$$
is the indicator of $p\mathbf Z_p$ modulo $p^{\lfloor l/2\rfloor}$ on all of $\mathbf Z_p$. Indeed the included terms vanish to that precision on units and the omitted terms vanish on nonunits. Testing with $x^i B_l(x)$ gives
$$
 v_p\left(\int_{p\mathbf Z_p}x^i\,d\nu_f(x)\right)
                              \ge \lfloor l/2\rfloor .              \tag{3}
$$
In the additive parameter the Amice transform of this restriction is
$$
    a^{-1} \big((W_{90}(a)-\eta_C) S\big)(qz),
$$
by the [rigidified trace](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md), with $z=\Omega\log(1+Y)$ in Amice variable $Y$. Consequently the first $91$ ordinary Taylor derivatives, indexed from zero through $90$, of $(W_{90}(a)-\eta_C)S$ have valuations at least $N/(2(p-1))-O_p(1)$, since division by $q^i$ costs at most $90$. Any section of degree $90$ with all these derivatives zero is zero, by its zero divisor.

The derivatives are fixed algebraic linear combinations of the integers $f_j$ for $1\le j\le15$. Indeed the rigidified trace and its old eigenvalue are algebraic, and these are fixed finite jets over the same field. Also $|f_j|\le C T$ by the fixed initial triangular change of coordinates. For each such linear combination a fixed denominator clears it to an algebraic integer whose conjugates are $O(T)$ for $T\ge1$. A nonzero value would give, by taking the absolute field norm in this fixed number field of degree $D_p'$,
$$
              p^{N/(2(p-1))-O_p(1)}\le C_p\max(1,T)^{D_p'} .
$$
Shrink $b>0$ once for the finite list. Every equation must now hold exactly for all large $N$. The eigenline result and primitivity finish the gap proof. In particular no uniform estimate in the varying study prime was needed.

## Euclidean transference

Here is an elementary bound sufficient for the metric conclusion. In a Euclidean space of dimension $r\ge1$, if every nonzero vector of $\Gamma^\vee$ has length at least $R$, the covering radius of the full lattice $\Gamma$ is at most $C r/R$. To recall the proof, packing disjoint balls of radius $R/2$ bounds the number of dual vectors of length at most $(j+1)R$ by $(2j+3)^r$. For $s=3\sqrt r/R$ it follows by summing over $j\ge1$ that
$$
           \sum_{v\in\Gamma^\vee,\ v\ne0} e^{-\pi s^2 |v|^2}<1/4.
$$
By Gaussian Poisson summation the sum of $e^{-\pi|x-u|^2/s^2}$ over $u\in\Gamma$ lies between $3/4$ and $5/4$ times $s^r/{\rm covol}(\Gamma)$, uniformly in $x$. The same holds for $\sqrt2s$. Comparing these two sums term by term gives
$$
 \frac34\le \frac54\,2^{r/2}
               \exp\!\left(-\frac{\pi\,{\rm dist}(x,\Gamma)^2}{2s^2}\right),
$$
as required.

Identify the primal and dual spaces by the indicated metric. Write $v=P_0$, $M=\mathcal M_N$ and let $\Gamma=M^\vee\cap v^\perp$. Since $v$ is primitive in $M$, $M^\vee(v)=\mathbf Z$ and $\Gamma^\vee$ in the hyperplane is the orthogonal projection of $M$. Both claims follow by completing $v$ to a basis of $M$ and using its dual basis. A nonzero projected vector has a lift in $M$ with parallel component of length at most $\|v\|_N/2$, by subtracting a multiple of $v$. Thus its projected length is at least $\frac12\exp(bN)$ for all large $N$. Apply the covering bound in $v^\perp$ and use the layer of $M^\vee$ evaluating at the nearest integer to $L(v)$. This proves (1), including its lower bound by orthogonal projection. The same argument used only the stated finite list. The proof also shows that after projection perpendicular to the original section the covering radius of the zero-evaluation lattice is exponentially small.

## All classes, arbitrary sets of study primes, and the limiting alternatives

For an arbitrary subset $D$ of retained primes, possibly depending on $N$, let $\mathcal B_{N,D}$ impose the second condition only at the members of $D$, leaving **all** first conditions in place. Write
$$
 Q_{N,D}=\prod_{p\in D}p^{e_p(N)},\qquad
 R_{N,D}=\prod_{p\in D}p^{(e_p(N)-v_p(a_p^*))_+},\qquad
 e_p(N)=m+v_p(m!),\quad m=\lfloor N/(p-\chi_K(p))\rfloor .
$$
Here $a_p^*$ is the physical split or inert reading in the two-type comparison, zero having infinite valuation. In particular its nonvanishing is equivalent to finiteness of the whole usual primary at $p$. The cyclic quotient $\mathcal B_{N,D}^\vee/M^\vee$ has order $Q_{N,D}$ and its evaluation on $P_0$ modulo integers has image of order $R_{N,D}$ by finite duality and the exact order theorem. Thus, uniformly for every real form $L$,
$$
 0\le {\rm dist}_{N,*}(L,\mathcal B_{N,D}^\vee)
     -\frac{{\rm dist}(L(P_0),R_{N,D}^{-1}\mathbf Z)}{\|P_0\|_N}
      \le e^{-cN}.                                                    \tag{4}
$$
Indeed apply (1) to translates and take the minimum. More precisely, the multiset of shortest lengths of all $Q_{N,D}$ classes modulo $M^\vee$ consists, up to errors in $[0,e^{-cN}]$, of
$$
      \frac{\min(j,R_{N,D}-j)}{R_{N,D}\|P_0\|_N},
                \qquad 0\le j<R_{N,D},
$$
each repeated $Q_{N,D}/R_{N,D}$ times. In particular its mean square is
$$
 \frac{1}{\|P_0\|_N^2}
 \begin{cases}
 (1-R_{N,D}^{-2})/12 & R_{N,D}\text{ odd},\\
 (1+2R_{N,D}^{-2})/12 & R_{N,D}\text{ even}
 \end{cases}
 \quad +O(e^{-cN}).
$$
This follows by summing squares over the centered residues. It includes $R_{N,D}=1$.

For any **fixed** subset $D$ there are two alternatives. If it contains even one finite usual primary, then $R_{N,D}$ grows at least exponentially by the factor of that prime. The covering radii of $\mathcal B_{N,D}^\vee$ decay exponentially and the empirical distributions of the shortest class lengths tend to the uniform distribution on $[0,1/(2\|P_0\|_\infty)]$, where $\|P_0\|_\infty=\lim_N\|P_0\|_N$. Otherwise every class has a representative of exponentially small norm and the covering radii converge to $1/(2\|P_0\|_\infty)$. The constants for (1) and (4) do not depend on $D$. Only the exponential growth rate of a nontrivial $R_{N,D}$ in this application can depend on the first prime detected.

Equivalently put the real dual coefficient vectors in the single Hilbert space with norm squared $\sum |c_n|^2(n!)^{2\alpha}$, using zero extension. The first duals are nested, and their union has closure **exactly** the inverse image of $\mathbf Z$ under evaluation on $P_0$. This follows by truncation and (1), since evaluation is continuous. In the first alternative for $D$ the union of the second duals is dense in this Hilbert space, and in the other alternative it has exactly the first closure. The duals are nested since restriction of a longer primal jet preserves every earlier test.

Consequently the original infinite-prime assertion for this curve is equivalent to density after deletion of every finite set of second conditions. One can also test it by the positive limiting mean square above for every such deletion. The gap and distance estimates remove all real directions except the single specified one. They do not prove that any new prime survives an arbitrary finite deletion.
