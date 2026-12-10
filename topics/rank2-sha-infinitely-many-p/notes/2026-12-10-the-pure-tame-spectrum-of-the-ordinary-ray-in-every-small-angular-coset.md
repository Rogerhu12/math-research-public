# The pure tame spectrum of the ordinary ray in each small angular coset

Use the two fixed degree $90$ sections $S=C=s_{225}$ and $S=V=a_{5625}/a_{5625}(0)$ of the original [opposite-ray transform](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). All estimates in this note are complex. Let $p=\rho\bar\rho$ be a sufficiently large good split prime and choose a generator of the indicated CM ray. Write $U_x=S_\rho(xP)$ at level $p$, with the physical torsion rigidification, for $x\in\mathbf F_p$. Up to a factor of absolute value one and relabeling by a unit, the actual toric evaluation at a character $\chi$ of $\mathbf F_p^\times$ is
$$
                   A_S(\chi)=p^{-1/2}\sum_{x\ne0}\chi(x)U_x.
$$
The trivial character has bounded value by the unit-ball mass formula $(1-\eta_{\pi,S}/\bar\pi)S(0)$. For every nontrivial character,
$$
                              |A_S(\chi)|\ll p^{1/4}.                 \tag{1}
$$
Let $H\subset\mathbf F_p^\times$ have order $g$, and let $\nu$ be a character of $H$ trivial on $H\cap\mu_6$. For either original section there is a fixed real $I_S>0$ such that
$$
 \sum_{\chi|_H=\nu}|A_S(\chi)|^2
       =\frac{p-1}{g}\left(|H\cap\mu_6| I_S+
                         O_S(p^{-1}+g p^{-1/g})\right).              \tag{2}
$$
The error is uniform in the prime, subgroup and character. If $g\le(1-\epsilon)\log p/\log\log p$, then at least $\gg_{S,\epsilon}\sqrt p/g$ of the characters in this coset have $|A_S(\chi)|$ bounded below by a fixed positive number. Each such character is trivial on the six rotations of the original section. The conclusion concerns each section separately.

## The prime-level mixed sum

The [two-lattice correlation formula](2026-12-10-the-two-dimensional-ordinary-ray-bound-from-the-two-conjugate-translation-lattices.md) holds at $h=1$ before any restriction on translations. For every $t\in\mathbf F_p$, choose $R_t\equiv t\bmod\rho$ in a fundamental parallelogram of diameter $O(\sqrt p)$. For each smooth mode $m\in\mathcal O_K$ the correlation $U_{x+t}\overline{U_x}$ is a sum of additive characters $e_p(k_{t,m}x)$, with a fixed summable coefficient majorant $b_m$, and
$$
                  \delta k_{t,m}\equiv\bar m\bar\rho-d\bar R_t
                    \pmod\rho,\qquad d=90,\quad\delta=\sqrt{-3}.
                                                                    \tag{3}
$$
For $t\ne0$ a multiplicative twist supplies the additional factor $\chi((x+t)/x)$, interpreted as zero at $0,-t$. At frequency zero its complete sum is $-1$, by the bijection $x\mapsto1+t/x$. At nonzero frequency the mixed Weil bound gives $2\sqrt p$. Indeed the multiplicative function has its simple zero and pole at $-t,0$, and the linear additive argument has its single pole at infinity; the nontrivial Kummer factor has multiplicities prime to its order at both finite points. One can use [Cochrane and Pinner, Theorem 1.1](https://www.math.ksu.edu/~cochrane/research/stepmix.pdf) for this bound. Thus every nonzero translation has normalized correlation $O(p^{-1/2})$ after summing its smooth modes. Averaging all translations expresses the squared absolute value of the mean exactly as the mean correlation. The zero translate contributes $O(p^{-1})$ to that average. Multiplication by $\sqrt p$ proves (1).

## Independence of the angular dilations

Put $K_S(u)=p^{-1}\sum_{x\ne0}U_{ux}\overline{U_x}$. The omitted origin affects complete normalized sums by $O(p^{-1})$. For $u\in\mu_6$ the two rigidified values agree for every $x$. The positive constant $I_S$ is the normalized area integral of $|S^*|^2$ over the complex elliptic curve, where $S^*$ is the original section in the unitary frame. Its smooth norm square has rapidly decreasing Fourier coefficients. The average over the $\rho$-grid selects the annihilator lattice of spacing $\sqrt p$, so that the full-grid mean differs from $I_S$ by $O_{S,A}(p^{-A})$ for any fixed $A$. In particular $K_S(u)=I_S+O_S(p^{-1})$ on the six rotations.

For $u\notin\mu_6$, let $o$ denote its order. Apply the complete translation identity to the function $x\mapsto U_{ux}\overline{U_x}$. In the two correlation expansions (3), an $x$-average survives only at $u k_{ut,m}=k_{t,n}$. With $X=R_{ut}, Y=R_t$, the simultaneous conditions are
$$
   X=uY\bmod\rho,\qquad d(uX-Y)=\rho(um-n)\bmod\bar\rho.            \tag{4}
$$
For each pair of modes the possible $(X,Y)$ therefore belong to a translate of a rank-four real lattice $\mathcal L_u$ with the homogeneous versions of (4). The Chinese remainder theorem gives one residue $a\in\mathcal O_K/p$ such that $\mathcal L_u$ is $X=aY\bmod p$. Its real covolume is a fixed constant times $p^2$. Write $\ell$ for the Euclidean length of a shortest nonzero vector $(A,B)$. Minkowski's theorem gives $\ell\ll\sqrt p$. If $\ell<\sqrt p$ then its coordinates satisfy $A^o=B^o\bmod p$ in the full ring $\mathcal O_K$. Equality in $K$ would give $A/B\in\mu_6$ and $u=A/B\bmod\rho$, since a nonzero $B$ of length $<\sqrt p$ is a unit modulo $\rho$. A zero coordinate would force the other into $p\mathcal O_K$, also impossible at this length. Hence $|A^o-B^o|\ge p$, proving $\ell\gg p^{1/o}$ in all cases.

In a box of side $O(\sqrt p)$ each translate of this lattice has $O(1+p/\ell^2)$ points. To see this, take the exterior product with $(A,B)$. Differences of exterior products belong to $p\mathcal O_K$, and the products lie in a disk of radius $O(\ell\sqrt p)$. There are $O(1+\ell^2/p)$ possibilities. On a fixed complex line so obtained, distinct points are at least $\ell$ apart. Disk packing gives $O(1+p/\ell^2)$ points on the line, and $\ell\ll\sqrt p$ absorbs the first factor. The pair $(X,Y)$ determines $t$, so this bounds all surviving translates for the two chosen modes. Summation with $b_m b_n$ and the complete translation identity now give
$$
                         |K_S(u)|\ll_S p^{-1/2}+p^{-1/o}.            \tag{5}
$$

Finally character orthogonality gives exactly $(p-1)g^{-1}\sum_{u\in H}\nu(u)K_S(u)$ for the left side of (2). On each excluded angular coset, for which $\nu$ is nontrivial on $H\cap\mu_6$, every evaluation vanishes by rotation. On the allowed cosets the stated uniform main term follows from (5). In the specified range of $g$, the error $g p^{-1/g}$ tends to zero. There are at most $(p-1)/g$ characters in a coset, so the characters with square magnitude below $I_S/4$ contribute at most one fourth of the first main term. The upper bound (1) on each remaining term proves the count. These angular bounds retain the true cyclic group and actual coherent theta phases. They supply neither a lower bound for the trivial linear $p$-adic moment nor a simultaneous lower bound for the original numerator and reference.