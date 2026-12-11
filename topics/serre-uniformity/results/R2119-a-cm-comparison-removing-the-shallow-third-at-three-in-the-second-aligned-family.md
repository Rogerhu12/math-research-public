# A CM comparison removing the shallow third at three in the second aligned family

Take integral actual B2 with $3\parallel p+1$, $v_3u=1$ and
$$
   Y=u/24,\quad d=1-Y^2,\quad t=v_3d\ge1,\quad m=(p+1)/3.
$$
Keep [the two exact rational thirds](R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces.md) and [the marked target functions](R2119-both-individual-b2-torsion-corrections-from-the-prime-and-the-local-binary-orientation.md). Use additive cube classes $U=[(Y-1)/(Y+1)]$, $V=[\kappa_p]$, $a_i=[2\xi_i]$ for $\xi_i=d^2\kappa_p^i$, $i=\pm1$. Let $T=-x/y$ at the origin of $A_1:y^2=x^3+1$, with $v=v_3$ normalized by $v(3)=1$. Set $vT(O)=+\infty$.

**Claim.** Every actual block $S_B$ satisfies $vT(S_B)>1/3$. Both normalized rational points $Q_i$ on $E_{\xi_i}$ satisfy
$$
               Q_i=O\quad\hbox{or}\quad v(Z_i)\le-2,\qquad
                     Z_i=y(Q_i)/\xi_i .
$$
In particular both $c_i$ are cubes locally at three. In the shallow case $t=1$ the ramified point actually has $v(Z_i)\le-4$ if nonzero. The enlarged-span exception in [the shallow character test](R2119-primitivity-in-the-shallow-wild-b2-disc-by-a-rational-cubic-character.md) is impossible.

## 1. Comparing all marked targets at the same CM source

Use a binary ordering, $z=\lambda+1$, $B(z)=z^2-3z+3$ and $D(z)=1-B(z)$. Then $d=4B(z)^3/(27D(z)^2)$. Since $J$ is integral and $256$ is a unit, $\lambda$ and $1-\lambda$ are units, hence
$$
        v(B(z))=1+t/3,\qquad v(z)=1/2 .
$$
Choose the nearer zero $z_0$ of $B$, so $v(z-z_0)=1/2+t/3$ since the distance between the roots has valuation $1/2$. Work over the completion $K$ of the maximal unramified extension of $\mathbf Q_3(\omega)$ with $\omega^3=1$, $\omega\ne1$. Both roots belong to $K$ and $v(K^\times)=\tfrac12\mathbf Z$.

Choose $h^3=D(z)$ so $r=\sqrt[3]d=\sqrt[3]4\,B(z)/(3h^2)$ with the actual source marking. **Every** such root satisfies $v(h-1)>1/3$. Indeed $h$ reduces to one. If $0<v(h-1)\le1/3$ then the cubic term in $h^3-1$ uniquely dominates and gives valuation at most one.

For each actual $p$-kernel use the target chart $Z_H(z)$ for the transported Legendre coordinate plus one. Write $a_H$ for the reduced linear coefficient. We use
$$
             Z_H(0)\in 3W(\overline{\mathbf F}_3),\qquad a_H^2=-1 .
$$
The first fact follows from the unique supersingular Legendre parameter in characteristic three and the étale lifting of prime-to-three kernels. For the second, at the common reduction $y^2=x^3-x$ a target isogeny of degree $p$ has differential multiplier $b$ with $b^4=p=-1$ in the residue field: the reduced norm of the quaternion order at three reduces to the norm of $\mathbf F_9$ over $\mathbf F_3$. The Kodaira–Spencer tangent multiplier at identical source and target coordinates is $b^2/p$ in the pullback convention (its inverse gives the same square). This is also the marked tangent calculation of [the quaternion expansion](R2119-a-fixed-quaternion-theta-coefficient-for-the-actual-b2-torsion-corrections.md). Thus its square is $-1$.

For $w=z,z_0$ one has $v(Z_H(w))=1/2$, with $Z_H(w)/w$ reducing to $a_H$. Hence $B(Z_H(w))/3$ reduces to $1-a_H^2=2$. The integral units $W_H$ of (5) of the marked target calculation satisfy
$$
 W_H(w)^3=16D(w)D(Z_H(w)),\qquad
 x_H=-\zeta\,8\sqrt[3]2\,h^2\frac{B(Z_H(z))}{3W_H(z)^2}
$$
for the abscissa of the transported point $R_H$, with a cube root of unity $\zeta$. Define $x_H^0$ by this formula at $z_0$ with $h=1$. These abscissae all reduce to $1$, because $W_H(w)$ reduces to one. Take the square root of $(x_H^0)^3+1$ with the same residue as the actual ordinate $y_H$. It lies in $K$ by Hensel since $x_H^0\in\sqrt[3]2\,K$ and the ordinate has nonzero residue. Write $R_H^0=(x_H^0,y_H^0)$. The choice matches reductions without any independent sign assumption on the target branches.

## 2. The common first variation cancels on each block

We have
$$
 \frac{B(Z_H(z))-B(Z_H(z_0))}{B(z)}
  =\frac{Z_H(z)-Z_H(z_0)}{z-z_0}
                    \frac{Z_H(z)+Z_H(z_0)-3}{z+z_0-3}
             \equiv a_H^2=-1\pmod{\mathfrak m}.
$$
Indeed the first factor is a power-series difference quotient and the second uses $v(z-z_0)>1/2$. Since $v(W_H(z)-W_H(z_0))\ge v(z-z_0)$ and $v(h-1)>1/3$, we obtain
$$
 \begin{cases}
    (x_H-x_H^0)/(B(z)/3)\text{ has the same nonzero residue for every }H,
                                             & t=1,\\
    v(x_H-x_H^0)>1/3,                         & t\ge2 .
 \end{cases}                                                       \tag{1}
$$
The reduction of $\zeta$ is one. This is the step in which separate valuations of the summands would lose the shallow case.

All reductions are smooth on $y^2=(x+1)^3$, with ordinates $\pm\sqrt{-1}$. The actual block sum $S_B$ reduces to the origin by [the infinite-order block theorem](R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order.md), §5. Thus $S_B^0=\sum_{H\in B}R_H^0$ also reduces to the origin. Its formal parameter has valuation at least $1/2$. In fact $K(\sqrt[3]2)/K$ is cyclic of degree three, since a nontrivial rational unit cube class at three gives a ramified cubic over $\mathbf Q_3(\omega)$ by the wild test. A generator sends $\sqrt[3]2$ to $\omega\sqrt[3]2$, and every $R_H^0$ to $[\omega]R_H^0$. Hence $T(S_B^0)\in\sqrt[3]2\,K$, proving the assertion by the value group.

For a point near $R_H^0$ the translated parameter at the origin has linear term $(x_H-x_H^0)/(2y_H^0)$ by the invariant differential, with higher terms integral since $2y_H^0$ is a unit. The smooth locus has an integral group law, and the formal sum is additive to first order. For $t=1$ the putative coefficient at valuation $1/3$ in $T(S_B-S_B^0)$ is therefore proportional to
$$
                           \sum_{H\in B}1/\bar y_H.
$$
But the additive coordinate on the smooth reduced cubic is $(x+1)/y$, so this sum vanishes since $\bar x_H=1$ and the block reduces to the identity. For $t\ge2$ (1) already gives the strict inequality term by term. This proves $vT(S_B)>1/3$ in all cases.

## 3. From the block to the two rational points

By the wild test, if $3\nmid t$ then $V_3=\eta U_3$ for some $\eta=\pm1$ and $v_3U=\epsilon t\bmod3$, where $\epsilon=Y\bmod3$. Thus exactly one $\xi_i$ has valuation divisible by three. If $3\mid t$ then $U_3=0$ because the local unit line has dimension one and $[d]_3\notin\langle U_3\rangle$. Hence $V_3=0$ by the common wild kernel, and both valuations are divisible by three.

Each normalized $Q_i$ is formal on $A_1$, with $-vZ_i=3vT(Q_i)$ when nonzero. Moreover $vZ_i\equiv-v\xi_i\bmod3$ by rationality of the unscaled abscissa. Thus at least one of the two formal parameters has valuation at least one. Since $S_0=Q_++Q_-$ on $A_1$, the remaining parameter also has valuation strictly greater than $1/3$. The rational number $Z_i$ therefore has valuation at most $-2$, and $(Z_i-1)/(Z_i+1)$ belongs to $1+9\mathbf Z_3$. For $t=1$ the ramified twist has valuation one modulo three, forcing $vZ_i\le-4$. This contradicts the locally nontrivial $l[2]$ in the enlarged-span exception of the shallow character test since $2$ is a noncube at three.

Only the local assertions and the indicated exclusion are claimed here. The two actual points may have very different global cube classes.
