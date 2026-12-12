# Split directions from the first even layer when the odd value map vanishes

**Theorem (proved).** Let $p\equiv1\bmod4$ be a sufficiently large nonsplit-normalizer prime of the original non-CM rational point, $J=A/B^p$ reduced. Use the notation of [the maximal odd quotient theorem](R2119-split-lifts-and-simultaneous-pole-balance-on-the-maximal-odd-quotient-at-every-prime.md). In particular
$$
 G=G_2\times G_o,\quad |G_2|=N\ge2,\quad |G_o|=m,\quad
        a_0=c^2/\bar2^t,\qquad c=\sqrt{\bar h/\sqrt{\bar D}},
$$
where the bars denote projection to the odd quotient, $(D/h)x^2+h y^2$ is the actual real form and $t$ is zero for $J>1728$ and one for $J<1728$. No ordinary hypothesis is needed.

Take a nontrivial characteristic-two character $\psi$ of $G_o$ of order $d$, with Frobenius orbit size $f$. Suppose
$$
 \widehat U_o(\psi)\ne0,\qquad
 \boxed{\ \psi(a_0)=1\ },\qquad B\text{ square or }\psi(\bar2)=1.        \tag{1}
$$
Here the transform denotes the coefficient of $\psi$ in $U_o$. For $B>1$ also assume $\widehat U_o(\psi^{-1})\ne0$.

There are at least $f-1\ge1$ independent split directions. If $\psi(\bar2)=1$ there are $f$. For several such orbits one can use their full sum of dimensions and impose at most **one** order equation. In particular a single orbit in (1) gives
$$
                             H=h(J)\ll d p^3                              \tag{2}
$$
for an integral point. For arbitrary allowed denominators a sign imbalance $>\delta H$ in any one of these directions gives $H\ll\delta^{-2}d p^3$, where for sums $d$ denotes the least common multiple of the orders used and $0<\delta\le1/4$.

For $v_2(J)=0$ and both transforms nonzero, the middle condition of (1) can be tested simply by
$$
                                  \psi(\bar7)=1 .                         \tag{3}
$$
Indeed the two common values in the CM comparison of §2 of the maximal odd quotient theorem are zero precisely in this case. The comparison of the first lines of (3) there needs only the even finite valuations and the two transforms, so it applies before requiring the common value to be nonzero. The test here treats the vanishing case excluded by the earlier construction.

## 1. Two copies of the input

Put $F=\mathbf Q(\zeta_p)^+$, $T=F^{G_2}$, $E=F^{G_2^2}$. Thus $E/T$ is quadratic with involution $\iota$. Work over $\mathbf F_2$. Let $V$ denote the simple input space of dimension $f$ used in §3 of the maximal odd quotient theorem, indexed by half-product exponents $e(v)$ on $G_o$ with characters in the inverse orbit. The map
$$
                  e\longmapsto u_e(x)=\sum_v e(v)U_o(xv/c)
$$
is an isomorphism onto the $\psi$-orbit of functions on $G_o$ by (1).

Split each odd color $[\bar4\sqrt{\bar D}\,v^2]$ into its two classes modulo $G_2^2$. One is the class of colors occurring on the vertical axis of the given real frame, and the other occurs on the horizontal axis. Indeed $D$ is nonsquare, and $-1$ is square, so the two axis coefficients have opposite square classes. Each class contains $N/2$ colors. The full set of vertical pairs for this odd label has half coordinates $y$ with $\bar y=v/c$, and all $N$ such pairs lie in the vertical class. Likewise the horizontal pairs have $\bar x=cv$ and lie in the horizontal class.

Use $V\oplus V$ for the two sets of half-product exponents $(e_v,e_h)$ repeated on the respective fibers. These are realized by adjacent ratios. In fact the transpose difference of adjacent indices is invertible on the subspace with zero sum on each parity block. Its kernel on the full cyclic quotient consists of constants, and the length of each block is odd. It preserves the pair of simple summands since translation commutes with odd color shifts. Thus the adjacent vector can be taken on the same pair of summands. Choose **integer** lifts of its entries in $\{0,1,-1\}$ of sum zero on each parity block, possible since each has even support. They may be taken periodic on the quotient of odd order $d$, by making these choices first there and repeating. Write $W$ for the resulting product. All subsequent classes modulo squares depend only on the binary vector.

By Galois permutation of the ratios, $W$ is defined over $E$, and even over the subfield of degree $2d$. The leading coefficient $\lambda$ at the selected real cusp belongs to $T$ and is a unit. Indeed its sine factors come only from the vertical block, with integer exponents of sum zero there by the balanced lift. The product over all $N$ lifts of the same odd coordinate changes by a common sign under $G_2$, independent of that coordinate, as in §1 of the maximal odd quotient theorem. The remaining phase is a sign, first on taking $p$-th powers. This proves the assertion and gives
$$
                   \operatorname{sgn}_2\sigma_x\lambda
                         =u_{e_v}(x)+\text{constant}.                  \tag{4}
$$
The same counting at every cusp gives a unit leading coefficient, since the vertical block is one or the other parity class there.

At the selected cusp the order modulo two is
$$
                          u_{e_h}(c^2)+u_{e_h}(c^2/\bar2).              \tag{5}
$$
Indeed the row parity comes solely from the horizontal pairs, with weights $H(x)=\varepsilon(x)+\varepsilon(x/2)$ up to a constant, exactly as for the folded formula of that theorem. Alternatively split the folded order calculation into the two classes before summation. The off-axis pairs have equal first coordinate and cancel in parity, and the $x=0$ pairs do not contribute. Thus if $\psi(\bar2)=1$ order is even at every cusp by the same argument with the blocks transported. For all cases of (1), $W(P)$ has even valuations everywhere finite, since the only possible support is at the split primes dividing $B$ and the order there is multiplied by $v_q(B)$.

## 2. The value descends modulo squares

Write $z=W(P)\in E^\times$. The norm $z\iota(z)$ corresponds to the **diagonal** input $(e_v+e_h,e_v+e_h)$, since the nonidentity element on the quadratic layer interchanges the two color blocks without changing the odd coordinate. More explicitly its adjacent exponents are the sums of the two adjacent blocks repeated on both, so it is itself an odd-quotient product. By the first formula of (3) of the maximal odd quotient theorem its signatures vanish on the chosen orbit, because
$$
                     u(\sqrt x)+u(a_0\sqrt x)=0 .
$$
It follows that $z\iota(z)$ is a square in $T$. For clarity, the norm class is entirely in a nontrivial simple component for the odd Galois action, by equivariance on the adjacent exponents, and hence has no constant component. For an integral point it is a unit. The signatures on its component are injective because the sine ratios have nonzero transform there and the component occurs once in the units modulo squares by Dirichlet's theorem. Here translation of $v$ by $x$ acts on values by $x^2$, and on leading classes by $x$, giving the same Frobenius orbit. For $B>1$ the two transforms kill the relevant two-class components of $T$ by [the circular-unit argument](R2119-no-loss-to-the-class-group-on-the-signature-components-and-a-lift-criterion-with-arbitrary-poles.md) as applied in §2 of the maximal odd quotient theorem, so the even valuations again give a unit modulo squares.

We detail why the square norm suffices despite possible extra two-class groups in $E$. If $z\iota(z)=b^2$ in $T$, then $z/b=\alpha/\iota(\alpha)$ for some $\alpha\in E^\times$ by quadratic Hilbert 90. Thus $z$ is congruent to $bN_{E/T}\alpha$ modulo squares in $E$. The kernel of $T^\times/T^{\times2}\to E^\times/E^{\times2}$ consists of the trivial class and the defining class of the quadratic extension, both fixed by the odd group. Hence the descended class on the selected nontrivial component is unique. Projecting to it discards any ambiguity. Its finite valuations are even away from $p$ since $E/T$ is unramified there. The prime above $p$ is unique and its valuation modulo two vanishes on a nontrivial component. If $B>1$ the preceding class argument in $T$ applies.

For $B=1$ one can avoid any class assumption, even with only one transform. Use the unit signatures in $E$ itself. The units modulo sign and squares in $E$ on the given odd component have dimension $2f$ by the rational logarithmic representation restricted to the odd subgroup and semisimplicity there. The signatures in $E$ span this whole component. In fact take the norm from $F$ to $E$ of a sine ratio for an odd generator. Its signature summed along $E/T$ is the signature of the corresponding norm to $T$, nonzero on the component by (1). In the two copies of the regular odd module of signs, this vector and its $\iota$-translate span both copies over the simple coefficient field: for a pair $(a,b)$ the determinant is $(a+b)^2$. Thus the unit signatures in $E$ are injective on this component. The signature of $z$ is $\iota$-invariant by its square norm, and these invariant signatures are precisely those from units of $T$ on this component. This proves the unit assertion also for $B=1$.

In all cases, modulo a constant sign, the value class lies in the image of the same $f$-dimensional unit component of $T$ as in (4).

## 3. The space of matches

The value map on $V\oplus V$ vanishes on the diagonal, again by (1) and the odd-quotient formula. Therefore it is a linear function of $e_v+e_h$ alone. The leading class modulo constant signs is an isomorphism on $e_v$ by (4) and the unit calculation. For every one of the $2^f$ choices of $e_v+e_h$, there is exactly one $e_v$ matching it. Thus the matching space has dimension $f$. Its intersection with the diagonal is zero. Imposing (5) costs at most one dimension, shared among all the orbits if several are taken.

For even order at the chosen cusp, the sign of $W(P)/\lambda$ at the actual real embedding is positive by continuity along the path. This gives a square in $E$, with no unresolved sign. Every nonzero input obtained here is geometrically nonsquare by the first Fourier coefficient test in §2 of the circular-unit argument: its half-product vector on the full set of colors is nonconstant. Hence these directions are geometrically independent.

Finally the proof of [the character-period bound](R2119-simultaneous-vanishing-on-a-cusp-orbit-and-a-height-bound-by-the-character-period.md) applies with period $2d$. The balanced exponents have absolute values at most one, so the same order and coefficient bounds hold. The leading coefficient is fixed by the subgroup fixing the degree $2d$ field by the sine formula. The root at $P$ is defined there since $[E:\mathbf Q]=2m$ and $m/d$ is odd. The branches thus repeat on the full orbit over that field. Products of normalized roots have the sign convention of the mass argument, and the factor two in the period is absorbed by the absolute constant. This proves (2) and its stated extensions.

The theorem needs a nontrivial odd character. It leaves the case $m=1$ and does not eliminate the heights below (2).
