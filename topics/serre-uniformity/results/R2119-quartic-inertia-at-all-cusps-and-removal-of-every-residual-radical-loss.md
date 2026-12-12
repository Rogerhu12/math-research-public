# Quartic inertia at all cusps and removal of every extra additive factor

**Theorem (proved).** In (3) of the [linear radical theorem](R2119-a-linear-radical-bound-for-the-square-of-every-original-cartan-cluster.md) one can omit $\prod_{s\mid B}(s+1)$ entirely. In particular when $J$ is integral, for the product $P$ of **all** full exceptional levels of the original non-CM curve and the rank $d$ of all its sign characters,
$$
                         P^2\le 20736\cdot4^d S .                  \tag{1}
$$
When every pole splits in all the selected quadratic fields multiply the right hand side by $\prod_{q\ {\rm pole}}((q+1)/2)$. There is no assumption here on the ramified primes congruent to one modulo four. As before $S$ consists of the two kinds of positive contact primes at least five, and $P$ uses the actual normalizer depths.

## 1. A local equality even for distinct principal series

Let $s\equiv1\bmod4$ be prime. Work over $\mathbf Q_s$ with uniformizer $\varpi=s$ and a fixed additive character of conductor zero. Let $\pi=\xi\boxplus\xi^{-1}$ be a normalized principal series with $\theta=\xi|_{\mathbf Z_s^\times}$ of conductor exponent one and order four. Let $W$ denote its Whittaker newvector, normalized at the identity. For $k\in\mathrm{SL}_2(\mathbf Z_s)$ put $i=\min(2,v_s(k_{21}))$, $b=\max(0,2-2i)$. At an index of valuation $j\ge0$ the local cusp value has argument
$$
                  W(a(y)k),\qquad v_s(y)=j-b,\qquad
                         a(y)=\operatorname{diag}(y,1).
$$
As a function of a quadratic twist of $\pi$ this value

* is constant if $j=0$,
* is multiplied by $(-1)^j$ under the unramified quadratic twist for every $j$.

For the second assertion just use the determinant, since $b$ is even. For the first, interchanging the two inducing characters lets us fix the same $\theta$ for all twists, because multiplying it by the quadratic character of units inverts it. It suffices to show independence from $\xi(\varpi)$.

Use the normalized induction model with $K_0(s^2)$-fixed vector $v$ scaled to be one at $\bar n(\varpi)$, the lower unipotent. Its support on the compact group consists of the double coset with lower-left valuation one. Indeed the two other cells (unit and divisible by $s^2$) have diagonal stabilizers on which the inducing character is nontrivial. At the middle representative the upper triangular stabilizer has diagonal entries congruent modulo $s$, hence gives trivial inducing character. On $\bar n(\varpi u)$ the value is $\theta(u)^{-1}$ by right invariance under $\operatorname{diag}(u,1)$. These statements also follow directly by reducing the bottom row modulo $s^2$.

Take $w=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$, $n(x)$ upper unipotent. In the Jacquet integral of $v(w n(x)g)$ against $\psi(-x)$ a matrix with bottom row $(c,d')$ contributes only when $v_s(c/d')=1$. Then its value is
$$
  \xi(\det/d'^2)\,|\det/d'^2|_s^{1/2}
                                 \theta(c/(\varpi d'))^{-1},
$$
by factoring off the upper triangular matrix. For $g=1$ the shell is $v_s(x)=-1$, and the common power of $\xi(\varpi)$ is two. The integral is nonzero by the primitive Gauss sum on that shell (unit character $\theta^{-1}$). We divide by this integral in normalizing.

For $i=2$ the unit value is one. For $i=0$ we can replace $k$ by $w$ and for $i=1$ by $\bar n(t)$ with $v_s(t)=1$, up to an upper triangular integral matrix with diagonal units on the left and an integral upper unipotent on the right. Left multiplication only changes $y$ by a unit and contributes a fixed additive phase, using the trivial central character. In the first case the bottom row in the integral is $(x,-y)$, with $v_s(y)=-2$. The contributing shell has $v_s(x)=-1$ and the determinant divided by the square of the bottom-right entry has valuation two. In the second case $y$ is a unit and the bottom row is $(y+tx,x)$. The shell $v_s(x)=-1$ again has power two, with one possible canceled residue class removed. For $v_s(x)<-1$ the last character factor is independent of the unit part of $x$, while the other unit character $\theta^{-2}$ has conductor exponent one. Every such shell integrates to zero against the higher conductor additive phase. No other shell contributes. This proves the local equality. The calculation uses finite shell integrals, so is valid also with the usual stable integral definition of the Jacquet functional.

## 2. Changing the sign fibre at a nonunit index

Let $\Gamma$ be the Galois group of the compositum of the selected quadratic fields. Use the projected form $F_*$ and the level $N$ from the linear radical theorem. Write the projection as the average over $\chi\in\widehat\Gamma$ of the depleted quadratic twists, weighted by $\chi(v)$ for $v$ the image of complex conjugation. At every $s\mid B$ the inertia of $E_0$ has order four and Frobenius commutes with it. Thus the local parameter gives the principal series of §1. This local type remains of conductor exponent two under every quadratic twist.

Take all cusps in the [simultaneous cusp proof](R2119-simultaneous-residual-sturm-at-all-cusps-of-common-local-type.md) for $M$ the product of $S$ and all the poles. The index $n$ at such a cusp has outside part $m$ prime to $M$. At the matching primes the local factors are independent of $\chi$. At each $s\mid B$ the local factor is a function only of $\chi|_{D_s}$, with $D_s\subseteq\Gamma$ the decomposition group. Expand it in characters of $\widehat{D_s}$, indexed by $D_s$. If $j_s=v_s(n)=0$ only the identity occurs by §1. If $j_s>0$, every occurring label can be represented by
$$
                              F_s^{j_s} I_s^{k_s},\qquad k_s=0,1,
$$
where $F_s$ is a Frobenius lift and $I_s$ a tame inertia generator. Indeed modulo the inertia image the group is trivial or quadratic. In the quadratic case §1 evaluated on the unramified quadratic twist fixes the parity in that quotient. In the trivial case the assertion is automatic. All characters of $D_s$ extend to $\Gamma$ because the groups are elementary abelian.

The outside coefficient of the depleted twist is zero if $2$ or $3$ divides $m$, and otherwise is $\chi(m)a_m(E_0)$. Hence at a nonzero coefficient there are labels as above with
$$
                v=\operatorname{Frob}(m)
                        \prod_{s\mid B,\ j_s>0} F_s^{j_s}I_s^{k_s}
                     \quad\text{in }\Gamma,\qquad a_m(E_0)\ne0 .     \tag{2}
$$
This uses the actual Fourier projection. In particular $m$ alone need not be in the originally requested fibre.

## 3. Paying for every changed sign by its index

Use a basis of the span of the local labels in (2) and the good Frobenius vectors occurring to odd exponent in $m$. Assign each selected prime power to one basis vector on which its sign is negative. As before each occupied good prime $\ell$ costs at most $2\sqrt\ell$. At an occupied $s\mid B$ the following sharper payment is available.

If $j_s$ is odd, the label is represented by $F_s$ or $F_s I_s$ on this elementary group. Every assigned power divides the **same** corresponding trace $A$ or $C$ from §1 of the linear radical theorem. Neither trace is zero, both are even by $A^2+C^2=4s$, and the assigned powers are odd. Their product is at most $\sqrt s$. If $j_s$ is positive even, a negative value requires ramification. Partition the powers according to which of $F_s,F_s I_s$ has negative sign. The product is at most $|AC|/4\le s/2$, by the same two traces. An exceptional prime equal to $s$ cannot be charged here: at such a quartic contact the residue characteristic of an exceptional prime must be $-1\bmod4$ by the local supersingularity argument. Thus in either case the cost is at most $s^{j_s/2}$.

We obtain $P\le2^d\sqrt n$ at **every** contributing cusp and index. Summing these lower bounds for the first nonvanishing index, with the cusp widths canceled by the number of translates as in the simultaneous cusp argument, gives
$$
             P^2/4^d \le
                  \frac{\psi(N)}{6\prod_{s\mid S}(s+1)
                                      \prod_{q\ {\rm pole}}2}.
$$
This is the claimed estimate. The proof gains the whole cusp count even at the primes where the local representations themselves may differ.
