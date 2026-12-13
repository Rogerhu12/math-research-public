# R2885 — Moving just one horizontal line gives an exact order drop and recovers the complete prime-angle Artin projection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-moving-just-one-horizontal-line-gives-an-exact-order-drop-and-recovers-the-complete-prime-angle-artin-projection.md)。以下保留全部证明正文。

# Moving just one horizontal line gives an exact order drop and recovers the complete prime-angle Artin projection

Use the same single $q^2$-new form $F$ and the actual CM evaluations $F_{a,b}$ of [the axis calculation](../notes/2026-12-13-recovering-the-full-artin-list-and-every-antisymmetric-correlation-from-actual-cm-evaluations-of-one-square-level-new-form.md). Take any good regular split conductor $q$ and sufficiently large study prime $p\mid q-1$, without size or splitting-type conditions on $p$. Use a marked order-$p$ logarithm $\ell$ and work over the algebraic residue field $k$ of characteristic $p$. The fixed old normalization is the one with factor $1/q$ in the [weight-two form](../notes/2026-12-13-a-uniform-nonzero-cusp-coefficient-of-the-actual-square-level-new-form-for-the-first-angular-logarithm.md).

For $i\in\mathbf F_p$ form the **complete** sums
$$
                 D_i=q\sum_{\ell(a)=i}\big(F_{a,0}-F_{a,\infty}\big),
                         \qquad a\in\mathbf F_q^\times .
$$
In particular each evaluation keeps one of the original CM lines, and neither is the original pair. Let $B_i$ be the true Artin list projected to $C_p$, including the entire kernel over each label. Write $I$ for the augmentation ideal in $k[C_p]$, $v_I$ for its order and $[i]$ for a basis element. Write lists as group-ring elements.

**Theorem.** If $B\ne0$ and $j=v_I B$, then
$$
                \boxed{\qquad v_I D=j-1,\qquad
                       \sum_i D_i=2q F_{0,\infty} .\qquad}                 \tag{1}
$$
If $B=0$ then $D=0$. The actual Eisenstein list and the two horizontal Eisenstein readings suffice as known coefficients to recover **all** of $B$ from $D$, not just its order. The linear recovery is triangular over $k$. In particular on every [retained short pair](../notes/2026-12-13-a-two-digit-bound-for-the-complete-original-index-weighted-sums-at-short-conductors-and-the-exact-residual-degree-of-all-their-integral-lifts.md) at least $j$ different first-angle classes give nonzero $D_i$ and their cyclic translates span dimension $p-j+1>5(p-1)/8$. There is no three-term exception in this statement. The original test is exactly the augmentation in (1).

## Formula at the marked source

Write $(g_x,e_x)^{\mathsf t}=v_x$ for the two lists on $\mathbf P^1(\mathbf F_q)$ at the marked source, with the mean over all $q+1$ entries subtracted as in the axis calculation. One can use the original lists directly before the three-rotation average, since the sums defining $D_i$ are unchanged by that average. Equivalently use the averaged lists and averaged evaluations throughout. Then
$$
       \sum_x v_x=0,\qquad g_0=g_\infty=0,\qquad
       u=e_0+e_\infty=-\sum_{x\in\mathbf F_q^\times}e_x\in k^\times .
$$
These properties follow from the empty Artin zero, the two individual horizontal zeros, and the Eisenstein deletion unit. In particular the $e$ entries here include all three second maps. Define
$$
   G=\sum_{x\ne0,\infty}g_x[\ell(x)]=q B,\qquad
   E=\sum_{x\ne0,\infty}e_x[\ell(x)],\qquad
   A=\sum_{x\ne0,\infty}\ell(x)g_x,\qquad
   C=\sum_{x\ne0,\infty}\ell(x)e_x .
$$
Thus $\operatorname{aug}G=0$, $\operatorname{aug}E=-u$, and $qF_{0,\infty}=u A$ by the determinant formula. The mean corrections to the averaged Eisenstein entries are computed from the known full list and horizontals. Put
$$
        \partial[i]=i[i],\qquad
        K_0=\sum_{s\in\mathbf F_q^\times}\ell(1-s)[-\ell(s)],
        \qquad N=\sum_{i\in\mathbf F_p}[i],\qquad m=(q-1)/p ,
$$
with the convention $\ell(0)=0$. Multiplication in the group ring is convolution. Then
$$
             D=u\partial G+
                    \big(C[0]+(e_0-e_\infty)K_0\big)G
                              -A(E+m e_0 N).                              \tag{2}
$$

Here are the boundary terms in detail. Write $L_a=\sum_{x\in\mathbf F_q}\ell(x-a)v_x$ and denote a component by $L_a^g,L_a^e$. For $a\ne0,\infty$ the coordinate with axes $a,\infty$ gives
$$
                  qF_{a,\infty}=-g_a L_a^e+(e_a+e_\infty)L_a^g.
$$
For $a,0$ the sum in the second determinant column is $L_a-L_0+\ell(a)(v_a-v_0)$. Since $L_0=(A,C)^{\mathsf t}$, subtraction gives
$$
        q(F_{a,0}-F_{a,\infty})
             = Cg_a+(e_0-e_\infty)L_a^g
                     -A(e_a+e_0)+2e_0\ell(a)g_a .                       \tag{3}
$$
In $L_a^g$ use $x=as$. The contribution of $\ell(a)$ would sum to zero over all $x$ but must be omitted at $s=1$. Hence
$$
                  L_a^g=\sum_{s\ne0}\ell(1-s)g_{as}-\ell(a)g_a .
$$
This last term changes the apparent coefficient $2e_0$ in (3) into the unit $u$. Summing in each class proves (2). In particular no information about whether $e_0$ alone vanishes is needed.

## Inversion and the original test

Use $X=[1]-[0]$, so $k[C_p]=k[X]/X^p$ and $\partial=(1+X)d/dX$. Augmentation of (2) gives $uA+uA$ since $\operatorname{aug}N=0$. This proves the second equality in (1) and determines $A$. If $j=1$ then $A\ne0$ and $v_I D=0$. For $2\le j\le p-1$ one has $A=0$, and $u\partial$ lowers order exactly one while the other multiplier in (2) cannot lower it. This proves the first equality as well.

For full recovery add $A(E+m e_0 N)$ to $D$. The remaining operator on $I$ sends $X^j$ to $u j X^{j-1}$ plus terms of degree at least $j$. Reading degrees $0,\ldots,p-2$ successively recovers all coefficients of $G$, since every $u j$ for $1\le j<p$ is invertible. This includes the case of zero input. Dividing by $q$ gives the actual projected Artin coefficients.

A list of order $s<p$ must have support of size at least $s+1$: the first $s$ vanishing binomial moments have full column rank on any set of at most $s$ indices by the Vandermonde determinant. Its translates span the ideal $I^s$, of dimension $p-s$. The stated short-pair bounds now follow since the projected correlation has the same order as $B$ by Eisenstein invertibility and inversion and that order is less than $3(p-1)/8$ there.

In particular if the original first coefficient is zero for the retained pair, the complete sums from moving one line have zero total but their exact order is still one less than the original Artin order. This order drop by itself is compatible with any $j\ge2$ in the stated range.
