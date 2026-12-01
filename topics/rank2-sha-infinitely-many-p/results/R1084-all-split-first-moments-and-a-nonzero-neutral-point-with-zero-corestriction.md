# All first moments of the split derivatives and an original point with zero corestriction

**已证明（原 ordinary bad-prime 假设下）。** 在相同三标签域及其全导子中性循环商上，新辅助素即使把原负点 $Z$ 的整个有限值冻结为零，原 Heegner 导数的一阶矩仍可恰等于 $Z$ 的非零倍数。这里的两个输入分别是保护正号类及其在同一循环域上的负号严格提升的有限值。

Keep the notation of [the two complete split derivatives](R1084-two-full-split-heegner-derivatives-recover-the-neutral-strict-negative-pair.md). Take a $k$-linear section $\boldsymbol b:P_+\to H^1(C,E[p])^-$ of the map $x$ on the two strict negative lifts. Thus $x\boldsymbol b(v)=v_C$ for each $v\in P_+$. At every new split prime $r$ meeting the true transvection conditions define
$$
d_r(v)=\lambda_r(v_C),\qquad e_r(v)=\lambda_r(\boldsymbol b(v)),\qquad z_r=\lambda_r(Z_C).
$$
These are two covectors and one scalar, all at the same designated place. Write $B_r=\operatorname{cor}_{D/C}A_r$ and $W_r=\operatorname{cor}_{C/K} B_r$. Normalize the local scalar $l_r$ by twice the invariant at that place of the singular $J_r\bar e_2$ against the finite $\bar e_2$ in the chosen transvection frame. As usual $k$ is identified once with the subgroup of $\mathbf Q/\mathbf Z$ of order $p$. This defines a unit, and the common global cup sign in the first-lift test can be absorbed once in the fixed map below.

There is an invertible alternating map $J:P_+^\vee\to P_+$ such that for these actual primes
$$
 W_r=l_r z_r Jd_r,\qquad
 T B_r=l_r\big(-z_r\boldsymbol b(Jd_r)+e_r(Jd_r)Z_C\big).           \tag{1}
$$
Alternating here means $d(Jd)=0$ for every covector $d$. Changing the common orientations conjugates the data in these two formulas consistently. The $T$ is the literal operator $\sum_{j=0}^{p-1}j\sigma^j$ in $k[C_p]$.

Indeed apply the original signed first-lift pairing to two independent full-support directions in the old three-label group. Their protected covectors are independent, and the corresponding physical linear coefficients $Y_i$ span $P_+$, by the quadratic neutral theorem. The local singular/finite scalar in each such pairing is the same $l_r$ used for the two-circle reciprocity: the designated-place inputs are exactly $J_r\operatorname{ev}(Y_i)$ and $\operatorname{ev}(Z)$, and the conjugate place contributes the same invariant. The fixed old pairing signs are independent of $r$. Thus (3) of the two-derivative theorem gives the first assertion of (1) for a fixed invertible $J$, before knowing it is alternating.

Suppose first $z_r\ne0,\ d_r\ne0$. For any nonzero generator $v$ of $\ker d_r$ choose the strict lift $\boldsymbol b(v)-e_r(v) Z_C/z_r$. Its full orbit evaluates to zero. The proof of the two-derivative theorem at this very prime gives $W_r\in kv$, and
$$
       T B_r=-\boldsymbol b(W_r)+e_r(W_r)Z_C/z_r .
$$
All prescribed $d$ and $z=1$ are available by Kummer translations. Hence $d(Jd)=0$ on the whole dual plane, proving alternation. The displayed formula gives (1) on the stated range.

Now fix an arbitrary $r$, and select a later prime $s$ with $d_s\ne0,\ z_s\ne0$. Use the actual pair on the full conductor $Rrs$ with the mutual circle splitting described in the two-derivative theorem. Evaluate against $\boldsymbol b(v)$ for arbitrary $v\in P_+$. Both split pairs must now be retained. The entire reciprocity equation is
$$
l_s\{\lambda_s((W_r)_C)e_s(v)+\lambda_s(T B_r)d_s(v)\}
+l_r\{\lambda_r((W_s)_C)e_r(v)+\lambda_r(T B_s)d_r(v)\}=0.         \tag{2}
$$
The complete old and study terms vanish because the tester is strict at the old primes and the remaining conditions are usual. At each new prime all $\sigma^j\boldsymbol b(v)$ have finite row $\lambda(\boldsymbol b(v))+j\lambda(v_C)$, which produces exactly the norm and first moments in (2). The local invariant bases and the circle generators at any given prime are shared in its applications to the first-lift and the two-circle formulas.

If $z_r=0$, the first equation of (1) gives $W_r=0$. Substituting the already proved identities for $s$ into (2) gives
$$
 \lambda_s(TB_r)d_s(v)
  =-l_r z_s\{d_r(Jd_s)e_r(v)-e_r(Jd_s)d_r(v)\}
  =l_r z_s e_r(Jd_r)d_s(v).
$$
The last equality is the alternating determinant identity in the two-dimensional space $P_+^\vee$. Since $d_s\ne0$ we may choose $v$ with $d_s(v)\ne0$. The conclusion holds for all later functionals with $d_s\ne0,\ z_s\ne0$. Those functionals span the whole dual of the actual finite space, even after adjoining $TB_r$ to it. Indeed one can restrict to the complement of the hyperplanes $z_s=0$ and $d_s(v_0)=0$ for one fixed nonzero $v_0$; over $p>3$ no further nonzero linear form vanishes there. The same solvable splitting fields and the natural-module translation proof apply. This proves the second assertion of (1) for $z_r=0$. If $z_r\ne0,d_r=0$, both $W_r$ and $\lambda_r((W_s)_C)$ vanish. In (2) the last term also vanishes, giving $TB_r=0$ by the same argument. This exhausts the cases. Replacing the section by $\boldsymbol b(v)+c(v)Z_C$ changes both terms on the right of (1) by opposite quantities.

## A prime freezing the whole neutral elliptic point lattice

We may impose $\lambda_r=0$ on all of $M_C/p$ while taking $d_r,e_r$ linearly independent. In fact the four WC images of $\boldsymbol b_i,(X_i)_C$ are independent. Applying $x$ to a putative relation kills the two invariant inputs and detects both $\boldsymbol b_i$ independently because $C/K$ has zero full WC kernel. After this step the same independence detects both remaining protected inputs. Consequently those four finite classes are independent modulo the entire ordinary point Kummer space, and the preceding joint Chebotarev construction applies to their span with that space. It follows that $W_r=0$ and $TB_r=l_r e_r(Jd_r)Z_C$ with a nonzero coefficient. In particular $TB_r$ is the ordinary Kummer of an actual fixed elliptic point.

The source $B_r$ itself is residual usual over $C$ for this last choice. Here it matters that the projected neutral parent really is a point. Use the [simultaneous pencil refinement](R1084-the-original-heegner-orbit-on-the-special-plane-pencil.md) of the same three-block construction and the projected genuine norm-zero point in its exceptional plane $V$. The further corestriction from $V$ to $C$ is then a point at the required finite depth, including the entire fiber above the trivial old labels. Its value agrees with the parent in the projection of the full split finite–singular formula. All its translates are frozen, so $B_r$ is usual at both new places. At each old prime its original residue Frobenius is zero; the entire neutral modified group with those old conditions is strict and usual at coefficient $p$, as proved with the [strict negative pair](R1084-neutral-cyclic-strict-negative-pair-and-exceptional-relative-kernel.md). Thus $B_r$ belongs to that group. Its positive WC image lies in the span of the two protected restrictions. For a point $P\in M_C$ of norm $Z$, the equality $Tx=p-N$ shows exactly how the nonzero $Z_C$ can occur in the regular point summand of that group. In particular this result does not assert a point descent of $A_r$ itself from $D$.
