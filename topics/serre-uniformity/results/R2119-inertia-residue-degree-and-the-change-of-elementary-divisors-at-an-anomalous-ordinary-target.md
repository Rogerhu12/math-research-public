# Inertia, residue degree and the change of elementary divisors at an anomalous ordinary target

In the setting of [ordinary inertia](R2119-exact-inertia-over-the-entire-torsion-tower-at-a-nonanomalous-ordinary-target.md), now assume $a_p(A)=\pm1$. Keep its $F,K_0,O,e,H,T^+,\chi,\psi,m_i$ and $I_\infty$, with $H$ the formal subgroup of $A(F)$. Write $R_n=\mathbf Z/p^n$, $R_0=0$, and let $c\in\mathbf Z_{\ge0}\cup\{\infty\}$ be given by the image of inertia with trivial cyclotomic character on $T_p A$,
$$
           \left\{\begin{pmatrix}1&b\\0&1\end{pmatrix}:
                         b\in p^c\mathbf Z_p\right\}.
$$
Use $p^\infty\mathbf Z_p=0$. Changing an adapted integral basis does not change $c$.

**Theorem.** For the $p^n$-divisions of the undivided marked points of any sufficiently high single layer over $F(A[p^n])$, the relative inertia group is isomorphic to
$$
 \left(\bigoplus_{1\le i<e} R_{\max(n-m_i,0)}^2\right)\oplus
 \begin{cases}
   R_n^2,& c=0\text{ or }n\le c,\\
   R_n\oplus R_{n-1}\oplus R_1,&0<c<n .
 \end{cases}                                                       \tag{1}
$$
The residue degree is exactly $p$, and the relative Galois group is the direct sum of (1) and $R_1$. Thus, in all cases, the ramification degree is exactly the same as for a nonanomalous ordinary or a supersingular target. The extra factor in the local degree is always unramified. Adjoining the marked divisions on the other layers leaves this field unchanged.

## 1. The unique possible loss on formal points

Put $\alpha=\chi\psi^{-1}$, $\beta=\alpha/\psi$. The unramified $\psi$ satisfies
$$
        v_p(\psi(\operatorname{Frob}_F)-1)=1
$$
because $\#A(k)=p(p+2)$ for $k=\mathbf F_{p^2}$ and the other Frobenius root over $k$ has positive valuation. Use a triangular integral basis $e_1,e_2$, with $e_1$ in $T^+$, writing
$$
                  g e_2=\psi(g)(e_2+z(g)e_1).
$$
Here $z$ is a cocycle for $\beta$. By changing $e_2$ by a multiple of $e_1$ make $z(\tau)=0$ for an inertia element with $\chi(\tau)-1$ a unit. The commutator of $\tau$ with $g$ lies in the group defining $c$, with entry $(\chi(\tau)-1)z(g)$. Thus $z$ has values in $p^c\mathbf Z_p$ everywhere. The same argument works on $G_{K_0}$, using $\tau$ over $F$, since $F/K_0$ is abelian. For the latter assertion the commutator has trivial cyclotomic character and belongs to $I_F$.

At every depth $d\ge1$, restriction of the formal Kummer map of $H/p^dH$ to $I_\infty$ has kernel of order at most $p$ (trivial if $c=\infty$). Indeed its values before restriction lie in $H^1(F,T^+/p^d)$ with injectivity as in the nonanomalous calculation. In the same notation $G=G_F/I_\infty$, $U=p^c\mathbf Z_p$, $C=G/U$, the central element argument kills $H^1(C,T^+/p^d)$. The remaining possible inflation has order bounded by
$$
       |\operatorname{Hom}(U,T^+/p^d)^C|\le p
$$
by the action through $\psi$ and its valuation above. Therefore the translation image on any formal basis over $I_\infty$ has index at most $p$ in $(T^+)^{2e}$. Indeed the kernel at each finite depth is the annihilator of the translation image under the perfect dot product after identifying the line with $R_d$. The bound for every $d$ gives the integral index bound by compactness.

For finite $c$ the loss is attained on a primitive point $P$ in the **unramified** formal subgroup. Precisely its formal mod-$p$ Kummer class is $z/p^c\bmod p$ under the basis $e_1$ (since $\bar\psi=1$ on $G_{K_0}$). This class is nonzero by the definition of $c$. Here is a direct construction avoiding any assumption on the splitting of the ordinary group scheme.

Over $K_0^{\rm nr}$ choose a point $S$ lifting the reduction of $e_2/p^{c+1}$, using smoothness. We write fractions of Tate vectors for the associated torsion. Then
$$
                      Q=p S-e_2/p^c
$$
is a rational formal point over $K_0^{\rm nr}$ by the divisibility of $z$ on inertia. Its formal division $S-e_2/p^{c+1}$ gives cocycle $-z/p^c$ on inertia. Hence the class of $-Q$ modulo $p$ in the formal group over $K_0^{\rm nr}$ is Frobenius invariant, by formal Kummer injectivity there and the existence of the indicated global local-field cocycle on $G_{K_0}$. Under the formal logarithm this quotient is $p\mathcal O_{K_0^{\rm nr}}/p^2$, with invariants exactly $pO/p^2O$. Lift to a formal $P$ over $K_0$. Its class is as asserted since restriction to inertia on $H^1(K_0,T^+/p)$ is injective by the nontrivial tame character. It stays nonzero over $F$ on $U$. Consequently in a formal basis starting with $P$, the $I_\infty$ image is exactly the full product with just that coordinate required to be zero modulo $p$.

## 2. Adding back the residue point

The completed group is an extension of $A(k)[p]\simeq R_1$ by $H$. Use a lift $Y$ of the reduction of $e_2/p$ over $K_0$. In the case $c=0$ we may take $S=Y$ in the construction, so that $P=-pY$. It follows that replacing $P$ by $Y$ gives a basis of the completed group, and inertia on $I_\infty$ gives **all** formal-line translations on this new basis. Indeed multiplication by $p$ on the integral translation coordinate of $Y$ gives that of $-P$, with zero kernel. The translations on $Y$ on inertia lie in the connected line, since reduction is unramified. This proves the unramified-input contribution $R_n^2$ to (1) in this case.

For $c\ge1$ take $Y=e_2/p$ itself, a rational torsion point over $K_0$. For finite $c$ work in the basis of §1 with $P$ first. Put $I_n=I_F\cap G_{F(A[p^n])}$. On $I_n$ we have $z\in p^{\max(c,n)}\mathbf Z_p$ and every value in that ideal occurs already on elements with $\chi=1$. The first formal coordinate modulo $p$ is $z/p^c\bmod p$ there. The translation on $Y$ in the formal line at depth $n$, using $e_2/p^{n+1}$, is
$$
                    p^{n-1}(z/p^n\bmod p)\quad\text{in } R_n .
$$
All remaining formal coordinates, and arbitrary multiples of $p$ in the first coordinate, are available independently by $I_\infty$, which has zero translation on $Y$. For $n<c$ this gives full formal image and zero torsion translation. For $n=c$ it gives a graph over the full formal image since the torsion translation is determined by the first coordinate. For $n>c$ it gives index $p$ in the formal coordinates and a separate order-$p$ torsion translation. For $c=\infty$ all formal coordinates are free and $Y$ contributes no inertia. These are precisely the unramified-input factors in (1).

In applying these calculations to the marked inputs, take a second basis vector completing $P$ in the unramified formal group when $c$ is finite, and any unramified formal basis otherwise. The remaining formal vectors can be taken from the ramified summands of the formal logarithm. By [the exact lattice](R2119-the-exact-local-span-of-one-high-layer-including-ramified-directions-and-anomalous-residue.md) the marked points span the entire unramified completion and the indicated multiples $p^{m_i}$ of the ramified basis pairs after reordering. This gives (1) and the assertion about the other layers.

## 3. The entire decomposition image

Choose a lift $g\in G_F$ of the $(p-1)p^{n-1}$-th power of arithmetic Frobenius with $\chi(g)=1$ and $z(g)=0$. Indeed taking this power first gives cyclotomic value in $1+p\mathbf Z_p$, which is covered by inertia since $F$ has ramification index prime to $p$. After adjusting that value one can remove $z$ by the defining subgroup for $c$. Then $\psi(g)-1$ has valuation exactly $n$, and $g$ fixes $A[p^n]$. The translation on $Y$ projects to a nonzero étale element of order $p$ by reduction of its divisions. When $Y=e_2/p$, this translation is purely étale. The formal components of the image of $g$ can be subtracted using inertia with zero torsion translation in this case, since the first formal coordinate, when constrained, is zero modulo $p$ by $z(g)=0$. For $c=0$ simply use the full formal-line inertia on the adapted basis, including $Y$. Thus a pure order-$p$ factor occurs.

Conversely, for any element fixing $A[p^n]$, the projection of the $Y$ translation to the étale quotient has order dividing $p$. If that projection is zero, its formal-line translations satisfy exactly the inertia bounds already obtained. Indeed for $0<c<\infty$ the constraint on the first coordinate is still $z/p^c\bmod p$ since the element acts trivially on residual torsion. In the torsion formula for $Y$ the possible extra multiplier $\psi$ is one modulo $p$. The cases $c=0,\infty$ follow directly from their descriptions above. Hence the kernel of the étale projection is inertia, proving the theorem.
