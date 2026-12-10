# A nonzero middle cyclic derivative and a simultaneous lattice bound for the exact prime-order Heegner traces

Keep $F=\mathbf Q(\sqrt{-11})$, $E:y^2=x^3+225$, the fixed map $f:X\to E$ and the pairs $\ell+1=pg$, $\ell\le X_0$, $p>X_0^{0.67}$ of [the exact order-$p$ nonvanishing theorem](2026-12-10-the-exact-order-p-heegner-trace-of-a-fixed-class-number-one-cm-point-on-the-shifted-prime-pairs.md). Let $D_\ell/F$ be the cyclic degree-$p$ ring class subextension, let $R_\ell$ be the trace to $D_\ell$ of $P_\ell=f(x_\ell)$, and write $A_\ell$ for the kernel of its norm on the $p$-adic Mordell–Weil lattice. On the pairs of that theorem $R_\ell$ is nontorsion, and after the fixed negative-twist reduction exclusions its $\lambda=\sigma-1$ order $b_\ell$ in $A_\ell$ is even. We prove for every sufficiently large retained pair
$$
                           0\le b_\ell<\frac{p-1}{2}.                 \tag{1}
$$
Consequently the actual cyclic derivative $D_{(p-1)/2}R_\ell$ in $E(D_\ell)/p$ is nonzero. An entire collection of these traces for one $p$ also remains independent to an explicit common precision inside the same compositum.

## Canonical height and the quadratic Gauss sum

The fixed map $j:X\to\mathbf P^1$ which forgets the old markings is finite. There is a constant $C$ depending only on the fixed maps and heights such that
$$
          \widehat h_E(f(y))\le C(1+h(j(y)))\qquad(y\in X(\overline{\mathbf Q})).
$$
Indeed a sufficiently large multiple of the positive-degree $j$-line minus the pullback of a symmetric ample line on $E$ is ample, and an ample height on a projective curve is bounded below. The elliptic object at $x_\ell$ is $\ell$-isogenous to the one fixed object at $x$. By [Pazuki, *Modular invariants and isogenies*, Theorem 1.1](https://arxiv.org/abs/1611.01094), its $j$-height is at most $h(j(x))+9.204+12\log\ell$. The triangle inequality for the square root of the canonical height therefore gives the unconditional upper bound
$$
                         \widehat h_E(R_\ell)\le C' g^2\log(2\ell).  \tag{2}
$$

The integral group operator to use on this norm-zero lattice is
$$
                   \mathcal G=\sum_{a\in\mathbf F_p^\times}
                                \left(\frac ap\right)\sigma^a .
$$
The adjoint for the Néron–Tate pairing sends $\sigma$ to $\sigma^{-1}$, by Galois invariance. The elementary quadratic Gauss identity is $\mathcal G^\dagger\mathcal G=p$ on the norm-zero space: at every nontrivial character this is the absolute square of its quadratic Gauss sum. Equivalently it follows from $\sum_a(\frac {a(a+t)}p)=-1$ for $t\ne0$ and the zero norm. On the cyclotomic ring $\mathbf Z_p[\zeta_p]$ the adjoint preserves valuation, $v_\lambda(p)=p-1$, and hence
$$
                           v_\lambda(\mathcal G)=(p-1)/2 .
$$
If $b_\ell\ge(p-1)/2$ then the point
$$
                         Q=\mathcal G^\dagger R_\ell/p
$$
is integral at $p$ in the Mordell–Weil lattice since there it equals $\mathcal G^{-1}R_\ell$. At every other rational prime it is integral by the displayed denominator. Thus it is represented by an actual point of $E(D_\ell)$ modulo torsion: apply the integral basis criterion in the fixed finitely generated group modulo torsion. It is nontorsion and its height is exactly $\widehat h_E(R_\ell)/p$. However $D_\ell\subset F^{\rm ab}$, and [Baker's lower bound for CM elliptic curves over abelian extensions](https://arxiv.org/abs/math/0212132) gives a fixed positive lower bound for $\widehat h_E(Q)$ on this nontorsion set. By (2) one has instead
$$
        \widehat h_E(Q)\ll X_0^{\,0.66-0.67}\log(2X_0)\longrightarrow0.
$$
This proves (1). The derivative assertion follows from $D_jR_\ell=0\bmod p$ if and only if $b_\ell\ge j$, proved for the actual cyclic operators in [the single-orbit calculation](2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md). Since $b_\ell$ is even, when $(p-1)/2$ is even the preceding odd derivative also survives. More generally, the same argument applies to any sequence of retained nonzero traces with $g^2\log(2\ell)=o(p)$.

## All conductors over the same study prime

For a fixed large $p$ use any finite collection of the retained conductors $\ell_i$, put $L=\prod_i D_{\ell_i}$ for their compositum over $F$, and let $\sigma_i$ act through a generator in the $i$th factor and trivially in the others. The factors are linearly disjoint as a family: each is ramified at its own $\ell_i$ where the full compositum of the others is unramified, and it has prime degree. Write $\sigma=\prod_i\sigma_i$ and
$$
 A_L=\ker(1+\sigma+\cdots+\sigma^{p-1}
                            :E(L)\otimes\mathbf Z_p\longrightarrow E(L)\otimes\mathbf Z_p).
$$
The diagonal action gives $A_L$ the structure of a torsion-free $\mathcal O=\mathbf Z_p[\zeta_p]$-module, even though the compositum has a larger Galois group. In particular $\lambda=\sigma-1$ is injective. On $A_{\ell_i}$ it agrees with $\sigma_i-1$. Suppose
$$
                      \sum_i a_iR_{\ell_i}\in\lambda^s A_L,\qquad a_i\in\mathcal O .
$$
For $a_i\ne0$ there is the individual estimate
$$
                            v_\lambda(a_i)+b_{\ell_i}\ge s-1.        \tag{3}
$$
Indeed apply $\sigma_i-1$ to isolate exactly $(\sigma-1)a_iR_{\ell_i}$. Dividing by $\lambda^s$ places this element in $A_L$, and the quotient is fixed by all the other factors because multiplication by $\lambda^s$ is injective there. Hence it belongs to $A_{\ell_i}$: taking fixed points in these finitely generated Mordell–Weil groups commutes with tensoring by the flat $\mathbf Z_p$. Dividing by $\lambda$ in the resulting relation gives (3).

At $s=(p-1)/2+1$, (1) and (3) force every $a_i$ to be in $\lambda\mathcal O$. Equivalently the images of the $R_{\ell_i}$ have independent generators modulo $\lambda$ in the submodule that they generate inside $A_L/\lambda^s A_L$. No bound on the number of fields or on their joint degree occurs here. If individually primitive elements $Q_i=R_{\ell_i}/\lambda^{b_{\ell_i}}$ are used, then (3) with $b_{\ell_i}$ replaced by zero gives the stronger $s=2$ for this independence. This last normalization is inside the $p$-adic lattices and changes the original points when $b_{\ell_i}>0$. Neither joint independence nor the strict bound (1) identifies a conductor with $b_\ell=0$, the condition that would give the usual primary vanishing by the original first derivative.
