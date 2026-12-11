# R2031 — The exact wild linear term of the companion quotient from the original inert rows

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-wild-linear-term-of-the-companion-quotient-from-the-original-inert-rows.md)。以下保留全部证明正文。

# The exact wild linear term of the companion quotient from the original inert rows

Keep [the wild companion quotient](../notes/2026-12-11-the-integral-wild-companion-quotient-and-its-exact-norm-at-every-odd-layer.md), [the adelic coefficient](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md) and [the integral single-theta map](../notes/2026-12-11-an-integral-single-theta-annihilator-and-the-two-rational-mordell-weil-directions-in-the-complementary-signed-lattice.md). Thus $p$ is any sufficiently large inert study prime. Write $\lambda=\sqrt{-3}$, $K=\mathbf Q(\lambda)$, $\mathcal O=\mathcal O_K\otimes\mathbf Z_p$. The $A,B,C$ of the wild quotient have coefficients $225,2025,25$, respectively. In the single-theta calculation the curve of coefficient $225$ is called $C$. Use the same CM action of $\lambda$ on all three curves.

Use the following fixed conventions.
* $P_1=(-6,3),P_2=(6,21)$ on $A$, and $Q=(-9,36)$ on $B$.
* $T=\gamma-1$ and $Z=\lambda T/(2+T)$ on the anticyclotomic tower, with the group acting on the coefficients by $g(x\otimes a)=gx\otimes[g]^{-1}a$. The bar on $\mathcal O$ is CM conjugation. In particular conjugating coefficients while **fixing $T$** takes $Z$ to $-Z$.
* Put $H=h_Z(P_1,P_2)$, with the Bockstein acting on the first argument and the Poitou–Tate functional evaluated on the second. Use the cone differential $d(c,l,b)=(dc,dl,{\rm res}\,c-i(l)-db)$ and the trace on compact cohomology giving the sum of local invariants on local boundaries. The determinant form at the bottom is the original Weil form. These are the orientations of the single-theta calculation, with $h_Z(x,y)=(qi(x))(y)$ in its notation.
* $\xi\in K^\times$ and $c(p)\in\mathbf Z_p$ are the fixed old scalar and the signed scalar of the adelic coefficient, including the division by six in the actual old point sums. The wild quotient $\Theta\in\mathcal O[[T]]$ is defined by $U=\Theta U'$ on the two $B$ families in that order, with the exchanged initial point $Q$.

Then the **actual first coefficient** of this integral quotient satisfies
$$
              \boxed{\quad \Theta'_Z(0)
                       =2\lambda\bar\xi\,c(p)\,H .\quad}           \tag{1}
$$
There is no undetermined local height multiplier. In particular for $F$ and $s_{\rm nat}(p)$ of the single-theta map,
$$
       \Theta'_Z(0)\,s_{\rm nat}(p)
               =-2\lambda\bar\xi\,c(p)\,F'_Z(0).                 \tag{2}
$$
When the usual primary is finite, the ratio $c(p)/s_{\rm nat}(p)$ is exactly $-\Theta'_Z(0)/(2\lambda\bar\xi F'_Z(0))$. Formula (1) also holds without finiteness. It is obtained by applying a single coefficient Bockstein to mixed point classes, without taking square roots of character norms.

## 1. Mixed classes over the wild tower

Write $L_n$ for the layer of degree $p^n$ over $K$ and $\Lambda=\mathcal O[[T]]$. Fix $h\ge1$ and an inert auxiliary $r\equiv-1\bmod120p^h$. Use the generators, places and ordered local coordinates of the adelic coefficient. In particular the reduction of $u=\sqrt[3]3$ at the selected place lies in $\mathbf F_r$. The extension $L_\infty/K$ is split at $r$, since $(r)$ is principal in every order defining the tower. We use the original system with source $C$ and target $A$.

For $n\ge1$ odd, add one downward $r$-line to the compatible $p$-path of length $n+1$. Denote the original $A$ point after the old sum and the order-$(p+1)$ tame sum by $P_{r,n}$, and put $P_{r,0}=W_{A,r}$ before any $p$-path. Apply
$$
                    D_r=\sum_{j=0}^{r}j\sigma_r^j
$$
at every such level. The class of $D_rP_{r,n}$ modulo $p^h$ descends uniquely to
$$
                    x_{r,n}\in H^1(L_n,A[p^h]).
$$
Indeed $(\sigma_r-1)D_r=(r+1)-N_r$, and the complete $r$-norm is zero by $a_r(C)=0$. The old and tame sums give exact invariance under the two corresponding groups. These groups and the $r$-group generate the entire kernel over $L_n$: the class group is the quotient of the three local factors by the common six units, and its map to the $p$-part of the $p$-factor kills exactly those generators. This remains the case when $r+1$ has an arbitrarily large $p$-part. There is no $p$-torsion over the ring class fields by [the alternating packet, Section 6](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md), so the Kummer class descends by inflation–restriction. It is unramified away from $r,p$ and the fixed bad places by the good reduction and unramified extension there.

The classes satisfy (3) of the wild quotient with $y_0=x_{r,0}$. The forward $p$-sum calculation is unchanged in the presence of the $r$-line, which is transported through the isogenies. For clarity about descent, restrict both sides of the corestriction relation to the upper ring class field. The sum over lifts of the layer group on this restriction is the actual sum over the new forward $p$-choices, and $D_r$ commutes with these lifts. The upper restriction is injective by the torsion assertion. The same argument gives the bottom factor $-(p+1)$. Thus the integral division argument of Section 2 of the wild quotient, now modulo $p^h$, gives
$$
       X_r\in H^1(K,A[p^h]\otimes_{\mathcal O}\Lambda),\qquad
       X_r(0)=M\,\xi c(p)R,\quad M=-(p+1),\quad
       R=L_1P_2-L_2P_1,\quad L_i=L_{r,h}(P_i).                   \tag{3}
$$
Here $R$ is read in Kummer classes and the equality at augmentation uses (1) of the adelic coefficient. We can lift its two scalar entries arbitrarily to $\mathbf Z_p$ in a calculation modulo $p^h$.

## 2. The true singular series

At $r$ let $a_r$ denote finite evaluation at arithmetic $r^2$-Frobenius, $b_r=a_r(Q)$, and $\partial_r$ singular evaluation at the fixed inertia lift of $\sigma_r$. We suppress $h$ in these symbols. Write
$$
       J=\tau_{\bar u^{-1}}{\rm Fr}_r:B[p^h]\longrightarrow A[p^h],
               \qquad \tau_d(x,y)=(d^2x,d^3y)
$$
on the reduced curves. The bar on $u$ here denotes reduction. Its inverse is $\tau_{\bar u}{\rm Fr}_r$, since square Frobenius is $[-r]=1$ at this depth. Both maps are anti-CM and reverse the Weil pairing. They use the identical singular-first scalar cup unit on the two curves.

With all coefficients read modulo $p^h$ one has
$$
             \partial_r X_r=J\,a_r(U)
                     =\overline{\Theta}^{\,T}\ J\,a_r(U'),        \tag{4}
$$
where the superscript denotes conjugation of the coefficients at fixed $T$. To verify this before division, at every place of $L_n$ over $r$ use the reduction of the corresponding translate in the selected residue field. The singular value of $x_{r,n}$ is $-[(r+1)/p^h]$ times the reduction of $P_{r,n}$. This follows by reducing the coboundary of a division point and subtracting the division of the difference under inertia, as in (13)–(14) of the alternating packet. The $r$-quotient on the CM source reduces to relative Frobenius with all the old and $p$-markings transported. The isomorphism to $A$ divided by the Frobenius transport of the isomorphism to $B$ has ratio $\bar u^{-1}$ at each old translate, since $r\equiv-1\bmod3$. The finite value of the lower $B$ point is given by the same multiplier $-[(r+1)/p^h]$ by square Frobenius. Thus $\partial_r x_{r,n}=J a_r(U_n)$ at each place, including the old multiplicity and the tame sum. The calculation applies at every translate by lifting its wild component with trivial old component.

Under the above Shapiro convention the local array at a split place has coefficient at $g$ given by the evaluation of the $g^{-1}$-translate. Indeed restriction to the kernel of the tower action identifies the coefficient at the identity with the original cocycle, and equivariance gives the other coordinates. Thus (4) uses $J$ on the point coefficients and does not invert the group elements. In the injection from coefficients modulo $d_n$ to those modulo $\omega_n$ of the wild quotient the multiplier $e_n$ has rational integral coefficients. It commutes with $J$. At $r$ the singular coordinate is an ordinary free coefficient module, so multiplication by $e_n$ there is injective from the indicated quotient. This proves (4) after division and passage to the limit. Finite evaluation on the $B$ arrays is valid since their inertia restrictions vanish already before division at $r$.

Let $a=\Theta'_Z(0)$. As $\Theta(0)=0$ and $U'(0)=M Q$, (4) gives
$$
                       [Z]\partial_r X_r=-M\bar a\,Jb_r .        \tag{5}
$$
The minus sign comes from coefficient conjugation of $\lambda$ at fixed group variable. No scalar from the $p$-layer norm survives separately from $M$.

## 3. A strict second argument and all the signs

Let $u_i=\log_A(P_i)$ for $dx/(2y)$ and let $e=u_2P_1-u_1P_2$. This is an integral class strict at $p$: the logarithms are in $p\mathbf Z_p$ by the non-anomalous reduction, and the local completed point group injects under the logarithm since there is no $p$-torsion. In particular strictness holds after reduction modulo $p^h$. Also $u_1\ne0$ since $P_1$ has infinite order. No primitivity of the logarithms is assumed.

Apply the coefficient Bockstein in $Z$ over $K$ to $X_r(0)$, and pair with $[w]e$, $w=1,\lambda$. We explain the two computations of the same quantity. Use the signed complex and orientation of the single-theta calculation and [the first global derivative, (4)–(6)](../notes/2026-12-09-the-first-global-derivative-of-the-twisted-elliptic-unit-and-the-two-mordell-weil-division-fields.md). Its condition at zero is the ordinary finite one. The calculation can be reduced modulo $p^h$ by coefficient change: the Kummer entries are reductions of integral classes, the boundary uses the coefficient of the differential of a lift, and the compact trace uses the compatible Weil invariants.

First, restriction of the real height to $K$ multiplies its pairing on rational arguments by two. The $Z$-direction is fixed by complex conjugation on the real family, since it inverts $\gamma$ and negates $\lambda$. Therefore the pairing of a rational and an anti-invariant argument vanishes. The adjoint of a CM scalar is its conjugate for the Weil form. With ${\rm Re}(z)=(z+\bar z)/2$, the value over $K$ is thus
$$
       2M c(p){\rm Re}(\xi\bar w)\, h_Z(R,e)
         =-2M c(p){\rm Re}(\xi\bar w)\,H\,L_{r,h}(e) .            \tag{6}
$$
Here $h_Z(R,e)=H(L_2u_1-L_1u_2)$ by alternation. Only the pairing with one strict entry is used. Equivalently these equalities follow by passing the CM scalar to the strict entry in the compact cup product. The fixed real involution is crucial because $T$ itself would change sign to first order.

Second, work with the global lift $X_r\bmod Z^2$ supplied by (3). Its global differential is zero. At $r$ the initially finite local class admits an unramified lift since $r$ splits in the tower. Subtracting that lift leaves as singular coordinate in degree two exactly (5). Finite changes of lift pair trivially with the finite second entry. At $p$ the higher local condition on the global lift is immaterial here. The local boundary pairs with the restriction of $[w]e$, which is zero. More explicitly the local signed line in degree one lifts its bottom value, and the first correction to the difference between this lift and the restriction of $X_r$ is paired with the bottom restriction of the second entry. This is zero regardless of that correction. Equivalently use the zero local representative of the strict entry and its primitive in the compact cone. Away from $p,r$ the fixed bad local groups vanish and the others are unramified. These calculations require no equality between independently chosen local splittings. With the displayed differential a first-slot local boundary $(0,0,b)$ contributes $+{\rm inv}(b\cup{\rm res}\,y)$ against $y$, as follows from $(c,b)\cup y=(c\cup y,b\cup{\rm res}\,y)$ on compact cochains. The value is consequently
$$
    \big\langle-M\bar a\,J b_r,\,[w]a_r(e)\big\rangle_{A,r}
                =-M\,{\rm coeff}_{\lambda}(wa)\, L_{r,h}(e).     \tag{7}
$$
Indeed $\bar a J b_r=J(a b_r)$ by antilinearity. Apply the two inverse anti-isometries in Section 2 and alternation of the coordinate Weil pairing to get
$\langle J^{-1}a_r(e),[wa]b_r\rangle_{B,r}$ before the factor $-M$. This is precisely the row formula of the adelic coefficient. The notation ${\rm coeff}_\lambda$ uses the basis $1,\lambda$ of $\mathcal O$.

To compare (6) and (7), put $d=\min_i v_p(u_i)<\infty$. At every $h>d$ choose a row with $L_{r,h}(e)$ of valuation exactly $d$. This is possible by Section 1 of the adelic coefficient since the two point classes form a free direct summand, and one can read either of the two coefficients up to a unit. For the summand assertion, the divisible Mordell–Weil subgroup splits in the discrete Selmer group by injectivity of divisible abelian groups, and the two points span it after the fixed index exclusions. Thus
$$
           {\rm coeff}_{\lambda}(wa)
                   =2 c(p){\rm Re}(\xi\bar w)H\bmod p^{h-d}.
$$
The two sides are independent of the auxiliary. Letting $h$ grow proves equality in $\mathbf Z_p$. For $w=1,\lambda$, these two readings determine $a$ uniquely, and ${\rm coeff}_\lambda(w\lambda\bar\xi)={\rm Re}(\xi\bar w)$. This proves (1).

Finally the actual single-theta map satisfies $C_p h_Z=F'_Z(0)\,1$ and $C_p(\ell)=s_{\rm nat}(p)(\ell(P_1)P_2-\ell(P_2)P_1)$. Evaluating at $P_1$ gives $-s_{\rm nat}(p)H=F'_Z(0)$. Substitution proves (2). The fixed sign used for $H$ is the same throughout. The remaining comparison of the two angular first coefficients across different study primes is separate from (1); in particular the formula by itself does not imply nonvanishing at a new prime.
