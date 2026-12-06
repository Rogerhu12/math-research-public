# Reflection errors with all intermediate angular orders retained

Use the final physical reference, outward conormals on both sides of each seam, the true $L_0$ basis and the retained multiplier in the [first correction prices](2026-12-06-e68bc6c3-R508-effective-first-multiplier-bounds-in-the-complete-positive-caps.md). Set $B=\widehat\Lambda-M_{C_1}-K_\Delta$ and $D=D_0(L_0/q_0^2)$. On both sides of a seam apply the corresponding opposite shifts to preserve the flux. For a positive boundary impedance $T$ write $\mathcal R_B=(T^{-1/2} B T^{-1/2}-i)(T^{-1/2} B T^{-1/2}+i)^{-1}$, with the inverse on the **entire** trace space. Put $T=D$ on all orders $j\ge4096$. The table gives bounds for
$$
 J^{4/3}\|\Pi_J(\mathcal R_B-\mathcal R_D)\Pi_J\|,\qquad J\ge N .
$$
The first choice sets $T=65536$ on the finite space $j<4096$. The second sets $T=D$ on every order. In particular $\mathcal R_D=-i$ on the high space in both choices.

| $N$ | South, finite impedance 65536 | North, finite impedance 65536 | South, $T=D$ | North, $T=D$ |
|---:|---:|---:|---:|---:|
|8192|1.417|4.651|11.314|55.970|
|16384|1.405|4.617|11.211|55.551|
|65536|1.324|4.573|10.560|55.015|
|262144|1.322|1.272|10.546|15.302|
|1048576|1.292|1.271|10.306|15.288|

Each bound includes propagation from the incident high trace into any intermediate order in the complete cap inverse, then back to the indicated outgoing high trace. The full equation with the negative band also needs its scattering in the chosen impedances and shifted momenta.

### Lower bound for the true impedance

For every order $D\ge1/L=16$ by the radial Dirichlet energy, $L=1/16$. On $[0,.006]$, the actual metric bounds $k(t)\ge c t$ hold for $c=19.17$ south and $2.16$ north. Truncating the variational energy and freeing the far end gives $D\ge(c\nu^2)^{1/3}d(X)$, where $d(X)=-Z_X'(0)$ is the mixed positive Airy impedance and $X=.006(c\nu^2)^{1/3}$. Monotonicity follows from its variational formula. When $j\ge4096$, $\nu^2\ge8j^2$ gives $X>3$. At $3$, $d=C'/S'>.727$, for $C(0)=1,C'(0)=0,S(0)=0,S'(0)=1$. The series coefficients obey $z_n=z_{n-3}/(n(n-1))$ with $z_2=0$. Summing derivatives through degree 30 gives $C'(3)>18.62139$, $S'(3)<25.58939$ including its remaining positive tail (successive terms after that order decrease by a factor below $.04$). Thus $D\ge d_\pm\nu^{2/3}$ with $d_S=1.94$ and $d_N=.939$.

### The full column of the error

Let $G=T^{-1/2}(B-D)T^{-1/2}=G_r+G_a$. Here the radial term comprises the whole coupled variational second-order error, the two angularly variable Taylor remainders and the actual potential. Pointwise positive majorants in the variational and Taylor proofs give the **same diagonal operator** $R\ge0$ bounding both signs of $G_r$, including mixed low and high input through polarization. Equivalently $G_r=R^{1/2} K R^{1/2}$ with $\|K\|\le1$. For $J\ge N$ in the table, write $P_J=p_N J^{-4/3}$, where $p_N$ is the earlier retained coefficient divided by $d_\pm$. The earlier proof actually used only $\nu^{2/3}$ as lower impedance on high modes. Consequently $\|\Pi_J G\Pi_J\|\le P_J$ and $\|R\Pi_J\|\le P_J$.

A bound for all orders is needed for the intermediate response. In raw units $R$ is at most
$$
 3\left[L\max(C_A^2/\alpha,C_D^2/d_{\min})+
 \frac{q_{\max}^2 L^3}{2\alpha}+\frac{1}{\alpha L}\right]
 +\frac12\max(C_A+\|A_1\|,C_D+\|D_1\|)+q_{\max}L .
$$
Indeed $\int Y^2\le L$, $\int t^2(Y'^2+\nu^2 kY^2)\le\int Y^2$, $|Y'(L)|\le1/L$, and $I_f+I_g=1/2$. This includes the zero order. Inserting the complete collar constants gives raw upper bounds $112$ south and $177$ north. In normalized units take $U=.00271$ for the finite-impedance choice, since $177/65536<.00271$ and the earlier $4096$ row bounds all remaining orders by less than $.00018$. For $T=D$ take $U_S=7,U_N=11.063$. It follows that $\|G_r\Pi_J\|\le\sqrt{UP_J}$.

The angular error $G_a$ consists of the two first-moment kernels less their retained angular operators. If $m\ge J/2,n\ge J$, the complete near-order raw Schur bound from the first correction proof is below $.28/J$. Both commutator constants $C(M)$ are less than $.361$ when $\min(m,n)\ge4096$. For $0\le m<J/2,n\ge J$ use each multiplication in its own even or odd Schrödinger basis. Uniformly in the two multipliers, the $L^2$ norm of $[L,[L,M]]e_m$ is at most $1000(1+m^2)$, from $\|M''\|<.802,\|M'''\|<17.711,\|M''''\|<519.309$ and the R498 potential bounds. The gap satisfies $\ell_n-\ell_m>6.74n^2$. Thus each raw angular element is bounded by $46(1+m^2)/n^4$: the two Gram kernels have magnitude at most $1/2$, and so do their two arithmetic-mean factors. For $m=0$ the odd gradient vanishes, and the remaining terms use the even commutator estimate. Since $\sum_{m<J/2}(1+m^2)^2<.032J^5$ and $\sum_{n\ge J}n^{-8}<.144J^{-7}$, the full far block has Hilbert--Schmidt norm less than $3.13/J$. Even for odd $J$ these integer sums have the stated margins. Combining the two blocks and normalizing by $\inf T\ge16$, $\inf_{j\ge J}T_j\ge2d_\pm J^{2/3}$ gives
$$
 \|G_a\Pi_J\|\le .64 J^{-4/3}.
$$

### Entire resolvent

Let $R_0=(T^{-1/2}DT^{-1/2}+i)^{-1}$ and $R_B=(T^{-1/2}BT^{-1/2}+i)^{-1}$. Self-adjointness gives $\|R_B\|\le1$. Since $R_0\Pi_J=(1+i)^{-1}\Pi_J$, applying the second resolvent identity twice yields
$$
 \|\Pi_J(\mathcal R_B-\mathcal R_D)\Pi_J\|
 \le P_J+\big(\sqrt{UP_J}+.64J^{-4/3}\big)^2.
$$
This is the displayed table after rounding upwards. In particular the cap error is smaller in order than the arithmetic $1/j$ phase scale; the closed return still includes scattering by the variable central band, transitions out of this high subspace and its finite constraints. [Exact rational price checks](2026-12-06-e68bc6c3-R508-whole-cap-cayley-prices.mjs)

### Singular values under changes of the boundary coordinate

Write $E=\mathcal R_B-\mathcal R_D$ in the reflection-even scalar trace space, with one basis vector for each $j\ge0$. The difference $E-\Pi_J E\Pi_J=(I-\Pi_J)E+\Pi_J E(I-\Pi_J)$ has rank at most $2J$. Therefore the approximation numbers obey $s_{2J+1}(E)\le C J^{-4/3}$ for the complete, uncompressed reflection error. In particular $\sum_n s_n(E)<\infty$. For the direct sum of the two caps the rank is at most $4J$ and the constant is the larger of the corresponding two entries. Unitary changes of trace coordinates and composition with the full central scattering preserve the singular values. The error consequently contributes zero to any logarithmically normalized sum of diagonal elements in an orthonormal trace basis, since every partial diagonal sum is bounded by the trace norm. Individual resonant diagonal entries and their coupling to the complementary space still require separate estimates in the chosen scattering coordinates.
