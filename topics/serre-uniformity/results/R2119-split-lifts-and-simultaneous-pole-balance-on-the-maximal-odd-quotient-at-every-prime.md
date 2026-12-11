# Split lifts and simultaneous pole balance on the maximal odd quotient at every prime

**Theorem (proved).** Let $p$ be a sufficiently large nonsplit-normalizer prime, $J=A/B^p$ reduced. Write
$$
 G=\mathbf F_p^\times/\{\pm1\}=G_2\times G_o,\quad
 |G_2|=N\ \text{a power of two},\qquad |G_o|=m\ \text{odd},
$$
and use a bar for projection to $G_o$. Put $F=\mathbf Q(\zeta_p)^+$, $T=F^{G_2}$. For $v\in G_o$ use its multiplicative odd-order lift $\tilde v$ in $\mathbf F_p^\times$. Choose any lifts $\tilde z$ of $z\in G_2$. Write $\varepsilon(x)$ for the upper-half bit modulo $p$ and put
$$
                    U_o(v)=\sum_{z\in G_2}\varepsilon(\tilde z\tilde v)
                                      \quad\bmod2 .
$$
Changing the lifts adds at most a constant. All characters below are nontrivial characters of $G_o$ over $\overline{\mathbf F}_2$, grouped in Frobenius orbits.

Suppose first $J$ is a dyadic unit. Take the orbits satisfying
$$
    \boxed{\quad \widehat U_o(\psi)\widehat U_o(\psi^{-1})\ne0,\qquad
        \psi(\bar7)\ne1,\qquad B\text{ square or }\psi(\bar2)=1 .\quad} \tag{1}
$$
If any such character has $\psi(\bar2)\ne1$, then $J<1728$ exactly when $J\equiv1\bmod4$. This includes a test at primes $1\bmod8$ even if $[2]$ has odd order in $G$.

Let $l$ be the number of chosen orbits. Set $t=0$ for $J>1728$ and $t=1$ for $J<1728$. Form one bit per orbit by
$$
               b_\psi=\operatorname{Tr}_{\mathbf F_2(\psi(G_o))/\mathbf F_2}
               \frac{\psi(\sqrt{\bar7})\psi(\bar2)^{2t-1}}
                                     {(1+\psi(\sqrt{\bar7}))^2}.
$$
Then $r=l-\operatorname{rank}_{\mathbf F_2}(b_\psi)_\psi$ independent split square-root directions are available, where the rank is that of the **one-row** matrix. The signs $x_v\in\mathbf F_2^r$ at the real place and all poles satisfy, with $H=h(J)$ and $H_v=\log^+|J|_v$, for $0<\delta\le1/4$,
$$
     H\ll\delta^{-2}p^5\log p\qquad\text{or}\qquad
     \left|\sum_v(-1)^{L(x_v)}H_v\right|\le\delta H
                           \quad\text{for every nonzero linear }L.       \tag{2}
$$
In particular $r\ge1$ gives $H\ll p^5\log p$ for integral points. All constants are absolute and effective.

We also give a version **without any dyadic hypothesis** in §3 using the actual real label.

## 1. The real and leading signatures

Use the real pairing frame with diagonal norm $(D/h)x^2+h y^2$ as in [the Sylow comparison](R2119-the-sylow-two-component-of-the-real-marking-and-the-two-ordinary-disks-at-primes-one-modulo-four.md), now using $D$ for the determinant. Put
$$
                    c=\sqrt{\bar h/\sqrt{\bar D}}\in G_o .
$$
Parametrize projected colors by $[\bar4\sqrt{\bar D}\,v^2]$. Thus the two axes in the half coordinates $(2x,2y)$ have projected labels $\bar x=cv$ and $\bar y=v/c$, respectively. Use the adjacent signed ratios $R_i$ projected by $N_{F/T}$, that is, products over each fiber of the projection on colors. As in [the splitting theorem](R2119-splitting-the-cusp-on-simultaneous-lifts-selected-by-the-actual-odd-ordinary-point.md), an augmentation vector of adjacent exponents gives by transpose difference an arbitrary augmentation vector $e(v)$ of half-product exponents on $G_o$. Write $W_e$ for its product and
$$
           u(x)=\sum_v e(v)U_o(xv/c),\qquad a_0=c^2/\bar2^t .
$$
At the real path cusp, with its real parameter, the formulas are
$$
 \begin{aligned}
  \operatorname{sgn}_2\sigma_x W_e(P)&=u(\sqrt x)+u(a_0\sqrt x),\\
  \operatorname{sgn}_2\sigma_x\operatorname{lead} W_e&=u(x)+\text{constant},\\
  \operatorname{ord}W_e\bmod2&=u(c^2)+u(c^2/\bar2).                    \tag{3}
 \end{aligned}
$$
The leading coefficient belongs to $T$ and is a unit. We justify the transport in the presence of the even kernel.

In the transversals $S_j$ of [signed descent, §1](R2119-signed-descent-and-an-exact-twenty-fourth-power-for-every-individual-norm-product.md) take the product of the $p$-th powers of the half products at indices $j+im$, $0\le i<N$, and call it $P_j$. Then $P_{j+m}=-P_j$ because $S_{j+s}$ changes one sign. The projected adjacent $p$-th powers are exactly $P_{j+1}/P_j$. Thus replacing $P_j$ by $(-1)^jP_j$ makes it periodic modulo $m$ and contributes just a constant sign to the ratios, killed by choosing adjacent exponents of sum zero modulo two.

The index shift from multiplication by the scalar $a^{Nu}$, where $a=N_{\mathbf F_{p^2}/\mathbf F_p}(z)$ for the generator of the transversals, is $(p+1)Nu$. This is even and realizes every projected square shift since $p+1\equiv2\bmod m$. It therefore transports the periodic products without a sign correction; explicitly the new transversal indices are shifted by this integer and even lift changes disappear after the $p$-th powers. Off the axes the change of leading sign cancels between $(x,y)$ and $(x,-y)$. The axes each have $N$ opposite pairs in a projected color, indexed by the lifts of $cv$ and $v/c$. Summing the upper-half bits on them gives $U_o(cv)+U_o(v/c)$ up to a color-independent term. This is the rectangular sign computation of the splitting theorem, now with all the fibers included. The common imaginary factors from $x=0$ cancel. In negative type the order parity adds
$$
 \sum_{z\in G_2}H(zcv)=U_o(cv)+U_o(cv/\bar2)+\text{constant}
$$
by the [axis parity formula](R2119-an-unconditional-square-class-restriction-on-all-odd-order-poles-for-every-large-prime.md). Galois transport of a projected color by $x$ multiplies $v$ by $\sqrt x$, proving the first and third formulas.

For the second formula only the $x=0$ axis contributes sine factors in the leading coefficients. For each projected label they are the product of $\zeta^{b}-\zeta^{-b}$ over the $N$ lifts of $v/c$ modulo sign. Acting by $G_2$ gives the same sign on every such product: the permutation with signs on the lifts is conjugated by the odd scalar relating the two labels. Ratios of these products therefore belong to $T$ and have valuation zero over $p$. As before the remaining phases in the real coefficient are signs, seen first on taking $p$-th powers. This gives the claimed signatures and unit property.

## 2. From dyadic congruence to the labels

Fix an orbit satisfying (1). The unit and class calculation of [the no-loss theorem, §1](R2119-no-loss-to-the-class-group-on-the-signature-components-and-a-lift-criterion-with-arbitrary-poles.md) applies to $T$ itself. Indeed $T$ is real cyclic of odd degree, and the norm to $T$ of a sine ratio for a generator of $G_o$ has signatures $(1+T_a)U_o$ up to a constant, with $a$ here the projected generator. Its square belongs to the small circular group by transitivity of norms from $\mathbf Q(\zeta_p)$. Thus (3) of that theorem kills the two-class components of $T$ for both $\psi$ and $\psi^{-1}$.

Use $e$ on the inverse summand to $\psi$. The orders of $W_e(P)$ are even: for nonsquare $B$ this follows because $\psi(\bar2)=1$ makes the third formula of (3) zero on every translate. All pole primes split completely in $F$, so these statements descend to $T$. The half-divisor argument and the vanishing of the selected class components make $W_e(P)$ a unit modulo squares in $T$. The signatures in (3) determine this unit class modulo sign on the selected summands, since the ordinary units modulo sign and squares have multiplicity one and the sine-ratio signatures are nonzero. The same applies to the leading coefficients. As in §2 of the splitting theorem, the two maps on an input translated by $x$ are transported respectively by $x^2$ and $x$, so the same Frobenius orbits suffice.

At the CM reference of discriminant $-7$ or $-28$ matching $J\bmod4$, let the corresponding data be $c_*,t_*$. The ordinary model and equality of markings modulo four are as in [the two ordinary disks](R2119-the-two-ordinary-disks-determine-the-real-type-for-every-prime-three-modulo-four.md). Hilbert comparison applies to the projected products with even valuations. Testing by the opposite component of the unit signatures shows equality of the first lines of (3) for the actual and reference points, for all $e$ on the selected components. Write $x=\psi(c)$, $x_*=\psi(c_*)$, $B_0=\psi(\bar2)$. Since the $U_o$ transforms on both sides are nonzero, the equality at the character and its inverse says
$$
       x^{-1}+x B_0^{-t}=x_*^{-1}+x_* B_0^{-t_*},\qquad
       x+x^{-1}B_0^t=x_*+x_*^{-1}B_0^{t_*}.
$$
The first common value is nonzero, because $(c_*^2/\bar2^{t_*})^2=1/\bar7$ by the CM forms. The second is the first multiplied by $B_0^t$ and also by $B_0^{t_*}$. Thus $B_0^t=B_0^{t_*}$, proving the type assertion, and the two roots of the first equation give
$$
                         \psi(a_0)=\psi(\sqrt{\bar7})^{\pm1}.            \tag{4}
$$

## 3. Matching and the version for an arbitrary real marking

For every chosen orbit one can take $e$ giving the nonzero vector
$$
                 u(x)=\operatorname{Tr}
                       \left(\psi(x)/(1+\psi(a_0))^2\right),
$$
as in (7) of the splitting theorem, by the nonzero transform of $U_o$. Thus $u(x^2)=u(x)+u(a_0x)$ and the signatures in the first two lines of (3) agree up to a constant. The third line gives exactly $b_\psi$ by (4). Taking the kernel of that one bit equation gives even order at the chosen cusp, so the real sign is positive for the quotient by the leading coefficient. The unit argument proves $W_e(P)/\operatorname{lead} W_e\in T^{\times2}$ for these directions.

This last step works for **any** real type and label without $v_2(J)=0$ if in (1) we replace $\psi(\bar7)\ne1$ by $\psi(a_0)\ne1$ and in the trace formula use $\psi(a_0)$ instead of $\psi(\sqrt{\bar7})$. No dyadic comparison or equation (4) is then needed. The condition on $B$ stays the same.

Geometric independence follows from §2 of the no-loss theorem, applied to the exponents repeated over each color fiber. The first Fourier coefficient argument there uses only the full-level vectors and the characteristic two reduction, not odd order of the full group. Its final implication here is that a constant vector on full colors would be constant on projected colors, hence zero by augmentation on the odd quotient.

## 4. Uniform estimates for arbitrary $N$

We verify the two modifications needed to apply the [fifth-power argument](R2119-a-fifth-power-height-bound-and-simultaneous-balance-of-the-masses-on-the-split-lifts.md).

First, [the small-order basis construction](R2119-a-basis-of-small-cusp-order-over-the-j-line-and-a-sixth-power-runge-bound.md) works at every odd prime by taking invariant sums **after** interpolation. On the full-level component take separately the functions (2) there for each of the $p+1$ lines with any fixed decoration, omitting the sum over lines. These $(p+1)ps$ functions form a basis over the cyclotomic $j$-field: at each full cusp only the distinguished line enters the first $p$ coefficients after multiplication by $w^{p^2}$, and for each line the cusps distinguished by that line run over $y$ modulo sign exactly as in the invertible block proof there. This is the full geometric degree. Trace these functions by summing over the determinant-one normalizer modulo sign. The sums span the invariant field over the cyclotomic $j$-field by surjectivity of the trace in characteristic zero. Choose $ps$ independent sums. Their pole bounds, integrality after the same scaling and analytic estimates persist since each sum has only $p+1$ terms, all with the same bounds at transformed frames.

Second, to keep the leading coefficient a unit before and after balancing, one can choose the binary representatives of the projected adjacent exponents and repeat them identically over the fibers, with **no** sign changes. In fact any such choice satisfies $\sum_{c'}|\operatorname{ord}_{c'}W_e|\ll p^3$. Here is a deterministic estimate. The matrix of the adjacent orders over all cusps is a group convolution up to row or column permutations. Its complex operator norm is $O(p^2)$. By the Bernoulli formula of the basis proof one need only bound, for any nontrivial even complex character $\theta$ modulo $p$,
$$
            p\sum_x B_2(x/p)\sum_{i\ne0}\theta(i)\chi_p(i+\lambda x^2).
$$
The $x=0$ term costs $O(p^2)$. For $x\ne0$ substitution $i=x^2 u$ gives $\theta^2(x)$ times a fixed Jacobi sum of absolute value at most $\sqrt p$. If $\theta^2$ is trivial the remaining Bernoulli sum over $x\ne0$ is bounded. Otherwise it is $O(\sqrt p)$ by the absolutely summable Fourier series of $B_2$ and the Gauss sum bound. The trivial character disappears by adjacent difference. This proves the operator bound by Fourier diagonalization. The input vector has Euclidean norm at most $\sqrt s$, so Cauchy's inequality gives the asserted total $O(sp^2)$. Individual projected leading ratios are units at every cusp by the same equal counts of distinguished pairs as in §1, including for all transformed frames.

The field of the cusps remains $F$ of degree $s$, and every pole splits completely there. The single split double covers used in the fifth-power proof therefore satisfy all of its basis, integral expansion and order requirements. This proves (2), with no dependence of the constant on $N$ or the orbit sizes.

If $m=1$ there is no nontrivial odd component. Even with $r>0$ the height bound is larger than the known linear lower bound and the alternative permits many balanced poles.
