# Complex conjugation measures the length of the original faithful short-circle group

**已证明。** 对指定分裂短圆，令 $s_+=\dim_{\mathbf F_p}\mathrm{Sel}_p(E/\mathbf Q)$，并令 $w$ 为真实完整有号 Hall 点的忠实深度。若 $w$ 为奇数则 $s_+\le w+1$，若 $w$ 为偶数则 $s_+\le w+2$。因此只要其中一个原短圆满足 $w\le1$，即有通常 $\Sha(E/\mathbf Q)[p]=0$。这由同一范数核的整反自对偶同构与真实双旗符号给出，并未证明有无穷多个此种浅圆。

Retain $E=E_{137}$ over $K=\mathbf Q(\sqrt{-7})$, the specified $p>137$, cyclic degree-$p$ regular split circle $L/K$, and $A=\ker(N:\operatorname{Res}_{L/K}E\to E)$. Write $t$ for its generator, $z=t^{1/2}-t^{-1/2}$, $\mathcal O=\mathbf Z_p[\zeta_p]$, and $c$ for complex conjugation on the dihedral field. The fixed negative eigenspace of $\mathrm{Sel}_p(E/K)$ consists of the point Kummer line of the rank-one twist $E_{959}$ for these sufficiently large $p$. Its positive dimension is $s_+$. The complete signed point is $Y=(1-c)H$, using the genuine quadratic genus trace and both $32$ flags. Fixed prime-to-$p$ factors have no effect, and changing an Artin origin multiplies its residue by a unit. The complete length bound gives
$$
 S=\Sha(A/K)[p^\infty]\simeq M\oplus M,\qquad
 \operatorname{length}_{\mathcal O}M\le w+1,\qquad
 A(K)_p=\mathcal O T,\qquad Y=z^wT.
$$
Here $S$ is finite and the residual local $z$-Selmer structure is the original usual one on $E[p]$ at every place. [The integral short-circle length bound](R1082-the-complete-short-split-circle-heegner-point-bounds-the-length-of-its-faithful-usual-tate-shafarevich-group.md)

## The global sign and the integral duality

In the indicated origin $cY=-Y$ exactly. Since $czc^{-1}=-z$, we have $cT=(-1)^{w+1}T$. The $z$-Kummer cocycle has an additional negative sign: applying $c$ to a solution of $zV=T$ gives a solution of $z(cV)=-cT$. Consequently on the diagonal $A[z]=E[p]$ the primitive point Kummer $y(T)$ has sign $(-1)^w$. For an Artin translate the same argument modulo $z$ gives the identical sign. In the exact sequence
$$
0\longrightarrow k y(T)\longrightarrow\mathrm{Sel}_p(E/K)
     \longrightarrow S[z]\longrightarrow0,\qquad k=\mathbf F_p ,
$$
the right map is induced by the inclusion $A[z]\subset A$ and respects these actual signs. In particular $S[z]$ has dimensions $(s_+,0)$ in the positive and negative spaces when $w$ is odd and $(s_+-1,1)$ when $w$ is even.

Use the product principal polarization on $B=\operatorname{Res}_{L/K}E$. The dual of the norm inclusion identifies $A^\vee=B/\operatorname{diag}E$. On $B$ the map $z$ has kernel precisely the diagonal (the kernel of a cyclic permutation minus the identity), and image $A$. It induces an integral isomorphism $\theta:A^\vee\to A$. The transpose of $t$ on the product is $t^{-1}$, hence $\theta^\vee=-\theta$. Moreover $c\theta c^{-1}=-\theta$. Define on the finite group $S$ the pairing
$$
                      b(x,y)=\mathrm{CT}_{A}(x,\theta^{-1}y).
$$
Cassels–Tate duality and functoriality with the transpose show that $b$ is perfect and symmetric; $b(cx,cy)=-b(x,y)$ and $b(zx,y)=-b(x,zy)$. Explicitly, swapping the two arguments of the original dual-variety pairing introduces a minus sign; transporting across the dual of $\theta^{-1}$ introduces the second minus sign. The sign under $c$ uses field-automorphism invariance of the original pairing. The adjoint of the permutation under the product polarization gives the skew-adjoint identity for $z$. [B. Poonen and M. Stoll, *The Cassels–Tate pairing on polarized abelian varieties*, §3](https://math.mit.edu/~poonen/papers/sha.pdf)

## Reading a single exact elementary-divisor length

For each $n\ge1$ form
$$
 P_n=S[z^n]/\big(S[z^{n-1}]+zS[z^{n+1}]\big),\qquad
 b_n(x,y)=b(z^{n-1}x,y).
$$
This is a $k$-valued perfect form, using $(\mathbf Q_p/\mathbf Z_p)[p]\simeq k$. To check its radical, the annihilator of $S[z^n]$ under $b$ is $z^n S$ by perfectness and skew-adjointness. If $z^{n-1}x=z^nu$ for $x\in S[z^n]$, then $x-zu\in S[z^{n-1}]$ and $z^{n+1}u=0$. This identifies exactly the denominator defining $P_n$. Each cyclic block of exact length $n$ contributes one dimension; other lengths contribute zero. Furthermore
$$
 b_n(y,x)=(-1)^{n-1}b_n(x,y),\qquad
 b_n(cx,cy)=(-1)^n b_n(x,y).
$$
Thus for odd $n$ the two signs are dual of equal dimension. For even $n$ each sign is an alternating perfect space and has even dimension. The same two statements hold on the corresponding graded pieces of the socle $S[z]$: multiplication by $z^{n-1}$ identifies $P_n$ with $(S[z]\cap z^{n-1}S)/(S[z]\cap z^nS)$ and changes both sign labels by the same factor $(-1)^{n-1}$.

If $w$ is odd there is no negative socle. All $s_+$ socle blocks then have even length at least two, so $\operatorname{length}M\ge s_+$. In this case $y(T)$ is the negative point line, and the local norm-kernel Kummer sequence globally gives its generator modulo $p$ as an actual point norm from $L$. If $w$ is even there is exactly one negative socle block. Its length $b_-$ is odd and the same odd length occurs exactly once positively. All other blocks have positive socle sign and even length in equal-length pairs. Therefore
$$
    \operatorname{length}M\ge b_-+s_+-2,\qquad
              1\le b_-\le w-s_++3,\qquad b_-\ \text{odd}.
$$
The negative socle is represented by the original negative point $Z$ in the norm cokernel, since the primitive faithful line now has positive sign. Its class is in $z^{b_--1}S$ and outside $z^{b_-}S$. At the minimal even depth $w=s_+-2$ this length is one and all positive same-sign pairs have length two. At the minimal odd depth $w=s_+-1$ all blocks have length two.

Combining with $\operatorname{length}M\le w+1$ gives the inequalities in the statement. In particular if $w=0$ or $1$, the positive Selmer dimension is at most two. The two given independent rational points already account for these two dimensions, so the original usual positive Tate–Shafarevich group has zero $p$-torsion (and therefore zero $p$-primary subgroup).
