# R2505 — Simultaneous harmonic interpolation on both study lattices and all depths of ramified Hilbert readings

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-simultaneous-harmonic-interpolation-on-both-study-lattices-and-all-depths-of-ramified-hilbert-readings.md)。以下保留全部证明正文。

# Simultaneous harmonic interpolation on both study lattices and all depths of ramified Hilbert readings

Use $E:y^2=x^3+225$, large $p\equiv2\bmod3$, $m\ge1$, an inert conductor $q$ in $\mathbf Q(\sqrt{-3})$ with $p^m\mid q+1$, and the lattices, masks and cyclic derivative of [the two-lattice quadratic identity](../notes/2026-12-12-one-harmonic-lift-on-the-two-local-dual-lattices-reads-inert-and-ramified-full-heegner-traces.md). The ramified first-digit test separately is also given by [the intrinsic inert logarithm](../notes/2026-12-11-an-intrinsic-inert-logarithm-and-the-whole-harmonic-theta-series-for-the-original-primary.md). Here we prove **independent simultaneous interpolation** at arbitrary precision, with no extra congruence masks at $p$.

For all sufficiently large $M$ put $L=p^M-1$, $h=L/2$. There is a single characteristic-zero harmonic theta series $\Theta$ of weight $L+3/2$ on the original lattices such that both
$$
                 \Theta,\qquad \Theta^\dagger=p^{-h}U_p\Theta
$$
are coefficientwise integral at the chosen place. At allowed fundamental discriminants the readings modulo $p^m$ are
$$
 \begin{aligned}
 [T^D]\Theta &= 2(-D)^h S_D
      && (p\text{ inert in }\mathbf Q(\sqrt{-D})),\\
 [T^d]\Theta^\dagger &=(-d)^h S_{pd} &&(D=pd,\quad p\nmid d).
 \end{aligned}                                                       \tag{1}
$$
$S_D$ is the full Hilbert derivative logarithm as in the quadratic identity, now modulo $p^m$, with the same inertia average in the ramified case. The sign and scale in the second line use a new normalization of the harmonic lift. In fact either reading can be set identically zero while preserving the other one. A nonzero standard reading in (1), even if divisible by $p$, implies finiteness of the full usual $p$-primary.

## The two local expansions

Write $W=W(\mathbf F_{p^2})$, $a^\sigma=-a$, $c=b^\sigma$, $D_0=a^2+pbc=-n$ in the crystal notation of the quadratic identity. The line coordinate is $y$ and $cy^2-2ay-pb=0$. On the original unit chart ($a$ a unit) the reading is a polynomial modulo $p^m$ in $x=y/p=-b/(a+\sqrt{D_0})$ with the square root congruent to $a$. The [all-depth Witt construction](../notes/2026-12-12-all-witt-depths-of-the-full-heegner-derivative-on-the-same-study-prime-quaternion-lattice.md) gives a degree-$L$ solid harmonic $H_{L,j}$ for each of the finitely many monomials $x^j$. It approximates $D_0^h x^j$ to the chosen precision and is integral on the original lattice.

For the second chart write $a=p\alpha$, $R=p\alpha^2+bc=-n/p$, $b$ a unit. Take $\varpi^2=p$, $y=\varpi z$. The two lifted lines are given by
$$
      z_\pm=(\varpi\alpha\pm\sqrt R)/c,\qquad
      \Xi_j=(z_+^j+z_-^j)/2,\qquad \epsilon=j\bmod2\in\{0,1\}.
$$
All unit $R$ here have square roots in $W$, since $R$ is rational over $\mathbf Z_p$. We need the functions $\Xi_j/\varpi^\epsilon$.

Indeed with $B=\#E(\mathbf F_{p^2})$ evaluate $B^{-1}\log_E([B]A(y))$ for the actual marked map on the line $e_2+\varpi Z e_1$ over
$$
               (W[\varpi]/\varpi^{2m+2})[Z].
$$
The ideal $(\varpi)$ has nilpotent divided powers as in the quadratic identity. The constant special elliptic curve, crystal and line give a family by Grothendieck–Messing and Serre–Tate. Its image after $[B]$ is in the formal ideal, and the logarithm is a polynomial in $Z$ at this precision by the bound $i-2v_p(i)$ for the terms of degree $i$ in the formal parameter. For precision about representatives, changing a parameter in $(\varpi)$ by $O(\varpi^{2m+2})$ changes its logarithm by $O(\varpi^{2m+2})$, by the formal group law and the same bound. The involution on $\varpi$ acts on the polynomial by $Z\mapsto -Z$ by functoriality. Thus even coefficients are in $pW$, and odd ones in $\varpi W$, at this precision. Averaging the two evaluations and dividing by $p$ gives a finite $W$-linear combination of $\Xi_j/\varpi^\epsilon$ modulo $p^m$. This argument is polynomial over the residue affine line, so it does not infer coefficient parity merely from values at finitely many elements of the residue field.

## Harmonics starting at the dual lattice

Put $l=\lceil j/2\rceil$, $u=h-l$, $v=h+\lfloor j/2\rfloor$. Consider
$$
 G_{L,j}=\alpha^\epsilon b^j\sum_{s=0}^{u} F_s p^s\alpha^{2s}(bc)^{u-s},
 \qquad
 F_s={(-4)^s (u)_{\underline{s}}(v)_{\underline{s}}\over(2s+\epsilon)!}.
                                                                    \tag{2}
$$
Falling factorials are used. The ratio of successive coefficients makes this harmonic for $\partial_\alpha^2+4p\partial_b\partial_c$. The denominator after writing the falling factorials as binomials costs at most $2\log_p(2s+1)$ in valuation: use $\binom{2s}{s}(2s+1)^\epsilon$ and the carry bound. Thus the coefficients with $p^s$ are integral for $p\ge7$ and the tails tend to zero uniformly for all the displayed integral indices.

For fixed $j$ on this chart one has as $M$ increases
$$
       R^h\,\Xi_j/\varpi^\epsilon
             \equiv e_j G_{L,j}\pmod {p^m},
             \qquad e_j=\begin{cases}1&j\text{ even},\\ j&j\text{ odd}.\end{cases}       \tag{3}
$$
Here is a verification. In the variables $t=\varpi\alpha,b,c$ expand the two roots of $cz^2-2tz-b=0$ at $t=0$. After averaging and multiplication by $(t^2+bc)^h$ the leading term is $e_j t^\epsilon b^j(bc)^u$. In the resulting series in $t^2/(bc)$ all coefficients after extracting $t^\epsilon b^j(bc)^u$ are integral at $p$ and, term by term, polynomial over $\mathbf Q$ in $h$. This follows directly by the binomial expansion with the odd powers of $\sqrt{t^2+bc}$ canceled. At $L=-1$ the function $(t^2+bc)^{-1/2}\Xi_j$ is harmonic for $\partial_t^2+4\partial_b\partial_c$. Both root branches satisfy the derivative and isotropic gradient identities of the all-depth Witt construction, with either choice of square root. The harmonic recurrence therefore uniquely gives $e_j F_s$ at $L=-1$, including on the odd branch since the initial $t$ coefficient was specified. Since $L\to-1$ $p$-adically, the finite initial ranges agree to arbitrary precision after inserting $t=\varpi\alpha$ and removing $\varpi^\epsilon$. Both tails are uniformly small by integrality on the function side and the bound in (2) on the polynomial side. This proves (3).

## Correcting one chart without changing the other

The potential problem is that a harmonic normalized on one lattice need not have the desired integrality or value on the other. The following change of angular index resolves it.

First take the finite sum $H$ of the $H_{L,j}$ giving the required original unit reading. Its transfer $p^{-h}H(p\alpha,b,c)$ is a linear combination of the $G_{L,j}$ with **bounded denominators independently of $M$**. In fact the exact transfer of each summand is
$$
 p^{-h}H_{L,j}(p\alpha,b,c)
       =(-1/2)^j p^{-\lfloor j/2\rfloor} C_{L,j,h-l}G_{L,j},
$$
by taking the last term of the original expansion and using the reversed harmonic recurrence. In the notation of (4) of the Witt construction,
$$
 \frac{C_{L,j,h-l}}{C_{L,0,h}}
   =(-4)^l\,\frac{j!}{\epsilon!}
       \frac{(L-j)!}{L!}
       \frac{h!^2}{(h-l)!(h+\lfloor j/2\rfloor)!}.
$$
The right side is a fixed rational function in $L$ regular at $-1$ and $C_{L,0,h}=(-4)^{-h}\binom{2h}{h}$ is a unit by the base-$p$ digits. This proves the assertion.

Subtract the transferred sum formally from the required combination on the right of (3), obtaining coefficients $d_j$ with valuations at least $-A$ for one fixed $A$. We will add this correction using **different** indices
$$
                        j'=j+2(p+1)p^{\lfloor M/2\rfloor}.
$$
They are less than $L$ for large $M$. On the dual unit chart $G_{L,j'}\equiv G_{L,j}\bmod p^{m+A}$. Indeed the leading factors differ by $(b/c)^{(j'-j)/2}$, which tends uniformly to one since $b/c$ has residue norm one. In (2) each fixed $F_s$ changes by a quantity tending to zero, and the tail estimate is uniform even for the moving $j'$. On the other hand the polynomial
$$
                   p^h G_{L,j'}(a/p,b,c)
$$
has all coefficients tending to zero $p$-adically. In term $s$ the power is $p^{h-\epsilon-s}$, with exponent at least $\lfloor j'/2\rfloor$, while the possible denominator costs at most $2\log_p(L+1)$. Consequently
$$
                 P=H+\sum_j d_j p^h G_{L,j'}(a/p,b,c)
$$
retains every prescribed original unit value and attains every prescribed dual unit value after transfer. It is harmonic. The transferred polynomial is integral-valued also when $b$ is a nonunit: then $c$ is a nonunit too, and in (2) all bounded $s$ terms have arbitrarily large valuation from $j+2(u-s)=L-\epsilon-2s$ powers of $b,c$. Large $s$ are controlled by the same uniform tail estimate. This also proves vanishing to the required precision there. Integrality on the dual lattice here is integrality of values, with no claim about every polynomial coefficient in arbitrary coordinates.

## The two series

Approximate these finitely many chosen harmonic polynomials on the original lattices by global harmonic polynomials coefficientwise modulo $p^{h+m}$. The extra $h$ digits ensure the desired precision on transfer. The original masked series and the one on $L_s'$ with norm $n/p$ and weight $P/p^h$ are then integral and related by the stated operator, since $p\mid n$ is exactly the defining condition for $L_s'$. The original unit readings sum to the first line of (1) by the all-depth Witt construction. For $D=pd$ the two characteristic-zero lines above each reduced embedding are the two inertia images of the quadratic identity. There is one packet for a specified type. Their averaged reading is precisely the combination used in (3), giving the second line of (1). Independence of initial lines holds after the trace and division because the trace is unramified and $p^m\mid q+1$.

The same signed finite-level argument as in the all-depth Witt construction applies over the ramified quadratic field: the ring class extensions at the study place are unramified over that field. The local functional after inertia trace kills $p^m$-multiples. If the primary were infinite, three free rational Selmer columns at precision $p^m$ would force the complete one-conductor class to vanish by finite-to-transverse exchange against a primitive strict vector, contradicting either nonzero reading. Thus (1) tests finiteness also with nonunit values. The missing input is nonvanishing of a complete reading at infinitely many study primes.
