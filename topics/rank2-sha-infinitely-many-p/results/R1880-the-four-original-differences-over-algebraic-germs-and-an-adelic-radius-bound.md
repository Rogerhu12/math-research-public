# R1880 — The four original differences over algebraic germs and an adelic radius bound

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-four-original-differences-over-algebraic-germs-and-an-adelic-radius-bound.md)。以下保留全部证明正文。

# The four original differences over algebraic germs and an adelic radius bound

Take $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, the four CM multipliers $a_i$ of [the fixed-function calculation](../notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md) and its original $B_E=B(1/x^3)$. Use $t=-x/y$ and $z=\log_E(t)$ with $dt/dz(0)=1$. Let $\Delta_a H=H\circ[a]-H$. Consider any finite identity of formal germs
$$
              B_E=\sum_{\nu=1}^r\Delta_{b_\nu}^{k_\nu} H_\nu,
       \qquad k_\nu\ge1,                                             \tag{1}
$$
where the $b_\nu$ are nonempty products of the four maps. The $H_\nu$ are power series at the origin. Their constants may be taken zero. We give two obstructions to simultaneous solutions.

* At least one summand function is transcendental over $\mathbf C(E)$. In particular neither arbitrary finite isogeny covers nor ramified algebraic germs can solve (1).
* Suppose the germs have coefficients in $K$. For a single such germ $H=\sum_{j\ge1} h_j t^j$ define
$$
        A_H(n)=\frac12\sum_{\mathfrak l}
              \max_{1\le j\le n}\frac{\max(0,-v_{\mathfrak l}(h_j))}{j}
                                     \log N\mathfrak l .              \tag{2}
$$
The sum is over all finite primes, with integral valuations. If $A_H(\infty)=\sup_n A_H(n)$ is finite, write $R_H$ for the radius of meromorphic continuation of $H(t_E(z))$ on disks centered at zero, for the chosen complex embedding. Then for some $H=H_\nu$ either $A_H(\infty)=\infty$ or
$$
                               R_H\le \exp A_H(\infty).               \tag{3}
$$
If every $H_\nu(t_E(z))$ is a quotient of entire functions of order at most $\rho$ with $\rho\ge2$, one has
$$
              \boxed{\displaystyle
               \max_\nu\limsup_{n\to\infty}
                        \frac{A_{H_\nu}(n)}{\log n}\ \ge\
                                     \frac{1}{2\rho}.}                \tag{4}
$$
In particular the natural meromorphic contraction solutions, and finite changes by meromorphic functions of the same order, have threshold $1/4$ for the combined obstruction. Integral solutions on separate finite schemes need not have a common complex germ. Even for a single germ, a denominator prime in (2) need not give a denominator on a sifted division orbit.

## 1. Descent from all algebraic germs

Work inside the Laurent series in $z$. Put
$$
      \mathcal F=\bigcup_{m\ge1}\mathbf C(E)(z/m),
$$
where the term on the right means the field of functions $f(\exp_E(z/m))$ for $f\in\mathbf C(E)$. The union is directed by divisibility. Substitution $z\mapsto a_i z$ is an automorphism of this field. Indeed the inverse has multiplier $\bar a_i/(Na_i)$, which is available by enlarging the denominator. The same substitution preserves the Laurent series algebraic over $\mathcal F$. On this latter field take normalized trace to $\mathcal F$, defined on each finite subextension by ordinary trace divided by degree. Transitivity makes the definition compatible, and normalized trace commutes with the substitutions since they are automorphisms of the base and the ambient Laurent field.

If all $H_\nu$ were algebraic over $\mathbf C(E)$ we could therefore replace them by their normalized traces. After taking a common denominator $m$ and substituting $mz$ for $z$, this puts $[m]^*B_E$ in
$$
                        W=\sum_{i=1}^4\Delta_{a_i}\mathbf C(E),
$$
since product differences telescope. We show that this would imply $B_E\in W$ itself.

The four multipliers generate the four indicated prime ideals over $2,3,7$ as in [the residue calculation](../notes/2026-12-11-a-joint-residue-obstruction-for-all-four-maps-and-linear-degree-on-every-division-orbit.md). Write $m=\beta\gamma$ in $\mathcal O_K$ with $\beta$ a product of these elements using all their prime factors in $m$, and $\gamma$ coprime to them. The space $W$ is preserved by pullbacks, and $[\beta]^*$ acts as the identity modulo $W$. Hence $[\gamma]^*B_E\in W$. The normalized trace for $[\gamma]$ commutes with each $[a_i]^*$, because $[a_i]$ takes a fiber of $[\gamma]$ bijectively to the fiber over the image point by coprimality on the kernel. This trace carries $W$ to $W$ and sends $[\gamma]^*B_E$ to $B_E$. That contradicts the residue calculation. The use of the full union before taking trace is important when branch points or denominators at primes of the maps are present.

## 2. An elementary radius estimate

We prove the bounds for any $H\in tK[[t]]$ transcendental over $\mathbf C(E)$. It suffices that it be transcendental over $\mathbf C(t)$, which holds by finiteness of the elliptic function field over that subfield. In either claim we need only consider the case of a convergent complex germ with $A_H(n)=O(\log(2n))$.

Fix $0<\varepsilon<1/2$. For large $N$ put $d=\lceil N^{1/2+\varepsilon}\rceil$. There is a nonzero polynomial $P\in\mathbf Z[X,Y]$ of separate degrees at most $d$ with
$$
           \operatorname{ord}_t P(t,H)\ge N,\qquad
           \log\|P\|_\infty=o(N).                                    \tag{5}
$$
Here the norm is maximum coefficient size. In fact at any $1\le j<N$ the coefficients of $t^j$ in all monomials $t^u H^v$ lie in the same fractional ideal containing $\mathcal O_K$ and of inverse norm at most $\exp(2j A_H(j))$. At each prime take the negative of the floor of $j$ times the local maximum in (2) as the ideal exponent. The bound follows because the total of the indices of factors in the coefficient is at most $j$. The constant coefficients are ordinary integers. By convergence in a fixed disk the archimedean absolute values in either embedding have logarithm bounded above by $O(N+d)$.

Take all polynomials with coefficients between $0$ and $L$. The logarithm of the number of possible vectors of the first $N$ coefficients after substitution is at most
$$
                        O(N^2\log(2N)+N\log(2L)).
$$
Indeed at each index count the cosets of the integer lattice inside the fractional ideal and then count lattice points of each coset in the given disk. Taking $\log L$ of size $C N^2\log(2N)/(d+1)^2$ with a sufficiently large constant gives fewer outputs than choices. Subtraction proves (5).

Let $M\ge N$ be the actual order and $c\in K^\times$ the leading coefficient, nonzero by transcendence. The same finite ideal estimate and the product formula give
$$
                             \log |c|\ge -M A_H(M),                  \tag{6}
$$
since the two embeddings have the same absolute value. This leading coefficient is unchanged on passing to $z$.

On a closed disk of radius $R<R_H$ take holomorphic denominators for $t_E(z)$ and $H(t_E(z))$ equal to one at zero, clearing the finitely many poles on a neighborhood of the disk. Clearing each to power $d$ in (5) and applying Cauchy gives
$$
                        \log |c|\le -M\log R+O_R(d)+o(N).
$$
Together with (6) and $M\ge N$ this proves (3).

## 3. Finite order and the original contraction

If the two meromorphic functions are quotients of entire functions of order at most $\rho$, choose those denominators normalized at zero after canceling any zero there. For $t_E$ one can use the standard Weierstrass sigma quotients of order at most two. For every $\tau>\rho$ the preceding upper bound becomes
$$
                  \log |c|\le -M\log R+O_\tau(d R^\tau)+o(N)
                         \quad (R\ge 2).
$$
Choose $R=M^\theta$ with $\theta\tau<1/2-\varepsilon$. Since $d=O(M^{1/2+\varepsilon})$, (6) gives $A_H(M)\ge\theta\log M-o(1)$. Let $\varepsilon$ decrease to zero and $\tau$ decrease to $\rho$. No upper bound for the contact order $M$ is required. This proves (4).

For clarity the natural solution for one nonempty product $b$ and order $k$ is the meromorphic function
$$
        \mathcal H(z)=\sum_{j\ge k}\binom{j-1}{k-1}
                            B_E(\exp_E(b^{-j}z)).
$$
Here $|b|>1$ and $B_E(O)=0$. The sum converges normally on compact sets away from the discrete poles by geometric decay, and the Taylor eigenvalue calculation gives $\Delta_b^k\mathcal H=B_E$. Its coefficients in $t$ are in $K$ by formal inversion. To check its growth write the original elliptic input as $U(z)/V(z)$ for entire functions of order at most two with $U(0)=0$, $V(0)=1$. Such expressions follow for instance by clearing the poles of an elliptic function with a product of translated sigma functions. Use $\prod_{j\ge k}V(b^{-j}z)$ as common denominator. The product converges locally uniformly. For $|z|\le R$ and any $\tau>2$, factors with $|b|^{-j}R\ge1$ have positive logarithmic size at most $C_\tau (|b|^{-j}R)^\tau$, and the remaining ones at most $C|b|^{-j}R$. Their total is $O_\tau(R^\tau)$. The same product bound holds on removing any one factor. In the numerator, the corresponding $U$ at small arguments contributes $O(|b|^{-j}R)$ and otherwise has logarithmic size bounded as above. The polynomial binomial weights preserve the order bound after summing. Thus (4) applies with $\rho=2$.

In particular enlarging the coefficient functions from rational ones to common algebraic branches does not remove the old obstruction. For a meromorphic splitting of order two the weighted denominator budget cannot be $o(\log n)$ for all components. To apply this to the usual primary one would still need to pass from integrality on each admissible finite scheme to a common splitting with the required analytic and arithmetic bounds. Separate integral interpolation polynomials supply no such passage.
