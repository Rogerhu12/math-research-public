# R1967 — The fixed semiabelian lift of the six branch divisors and its symmetric Kummer pairing for the original tame coefficient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-fixed-semiabelian-lift-of-the-six-branch-divisors-and-its-symmetric-kummer-pairing-for-the-original-tame-coefficient.md)。以下保留全部证明正文。

# The fixed semiabelian lift of the six branch divisors and its symmetric Kummer pairing for the original tame coefficient

Retain the original elliptic curve $E/K$, marked function $U$, simple branch points $P_i$, exponents $s_i=\operatorname{ord}_{P_i}(U)=\pm1$, and Alexander lattices $\mathcal B\subset\mathcal A$ of [the complete marked Prym determinant](../notes/2026-12-11-one-integral-alexander-module-for-every-marked-prym-and-the-fixed-logarithm-extension.md). There are three exponents of each sign. Put $D=\sum_iP_i$, $s=(s_i)$ and $L=\{\sum x_i=0\}/\mathbf Zs$. The sign convention for the original map of this lattice to $E$ is $u(x)=[-\sum x_iP_i]$.

**A lift over the ground field.** Let $J_D=\operatorname{Pic}^0(E,D)$. Use the convention that a rigidification specifies a nonzero vector in each marked fiber. Its torus is $\mathbf G_m^6/\mathbf G_m$, with the diagonal quotient. The map $U_*:J_D\to\mathbf G_m$ sends a divisor disjoint from $D$ to its $U$-value using residue-field norms. On the torus its character is $s$ up to simultaneous sign depending on the Abel convention; its kernel is the same in either convention. This follows by applying Weil reciprocity to a principal divisor disjoint from $D$. The kernel $G$ is connected since the character on the torus is primitive. It is an extension of $E$ by a split torus $T$ with character group $L$. Equivalently $G$ is the semiabelian Cartier dual of the original marked 1-motive, up to the fixed identification of $E$ with its dual.

Use the actual parameters $w_i=U^{s_i}$ near the marks, with their specified multiplicative constants. Define $\tilde u(x)\in J_D(K)$ by $\mathcal O_E(-\sum x_iP_i)$ with the generator $w_i^{x_i}$ in the $i$th fiber. If $x=s$, division by $U$ trivializes the line and all six vectors. This defines a map from $L$. Its image lies in $G$. To see this choose a rational section represented by a rational function $f$ of exact order $x_i$ and leading coefficient one in $w_i$ at all the marks, using weak approximation. Its divisor as a section of the displayed line is $(f)-\sum x_iP_i$, disjoint from $D$, and it induces the specified rigidification. At $P_i$ the tame symbol of $U,f$ is $(-1)^{s_ix_i}$, as both leading units are one. Their product is one since $\sum x_i=0$ and $s_i\equiv1\bmod 2$. Weil reciprocity gives $U_* \tilde u(x)=1$. We have constructed the fixed algebraic 1-motive
$$
 \mathcal N=[L\xrightarrow{\tilde u}G].
 \tag{1}
$$
Write $b:L\xrightarrow{\sim}X_*(T)=L^\vee$ for the map induced by $x_i\mapsto s_ix_i$. This is an integral isomorphism since it exchanges the total degree relation with the orthogonality relation for $s$, and sends the line $\mathbf Zs$ to the diagonal line. Its pairing is $b(x,y)=\sum_i s_i x_i y_i$.

**The middle ten coordinates of the true deformation.** At every $p>3$ there is a $G_K$-equivariant identification
$$
 T_p\mathcal N =(\mathcal B_p/I^2\mathcal A_p)(-1).
 \tag{2}
$$
Here $I$ is the augmentation ideal of the completed geometric Kummer group ring, and (2) is a quotient of the twelve-dimensional first logarithm module. We prove it using finite generalized Jacobians and their actual maps.

For $m=p^a$ use the compact cover $\pi:C_m\to E$, $S^m=U$, and let $\widetilde D$ be its six ramification points. Define $G'_m=\ker(S_*:J_{\widetilde D}(C_m)\to\mathbf G_m)$. Its torus is again $T$ and is fixed by the deck group. Write $t$ for the deck action $S\mapsto\zeta_m S$ and on Picard points use pushforward, equivalently pullback by $t^{-1}$. The norm carries $G'_m$ to $G$ and acts by $m$ on the torus. The latter assertion follows by taking the leading coefficient of a local function at the totally ramified point: its norm on the base has the $m$th power of the leading unit, up to the uniformizer norm already accounted for below.

In the integral basis for homology in the preceding source the finite affine cover has $R_m^6\oplus\mathbf ZN_m d_1$, where $R_m=\mathbf Z[t]/(t^m-1)$, $N_m=\sum_{i=0}^{m-1}t^i$, and $d_1$ has winding one under $U$. The winding under $S$ sends $N_m d_1$ to one and is zero on the six corrected generators. Thus $H_1(G'_m)=R_m^6$, and norm to $H_1(G)=\mathbf Z^6$ is augmentation in each of the six coordinates. It is surjective on integral lattices. Its kernel $A_m$ is connected; it is abelian because norm is an isogeny on the torus. The quotient by the torus gives an isogeny $A_m\to B_m$ with kernel precisely $T[m]$, since every point of $T[m]$ belongs to the connected norm kernel and the two groups have equal dimension. After geometric comparison its inclusion of $p$-adic lattices is the natural map
$$
 S_A=I\mathcal A_p/N_m I\mathcal A_p
       \ \longrightarrow\
 S_B=\mathcal B_p/N_m\mathcal B_p .
$$
Indeed these are the norm kernels before and after quotienting by the marked boundary loops in the preceding source. Both may therefore be regarded inside their common rational Tate space, with $S_B/S_A=T[m]$ via the isogeny. The formula for the finite homology of a generalized Jacobian here is equivalently the homology of its punctured curve, by its Abel map.

On the cover put $v_i=S^{s_i}$. These are parameters with $v_i^m=w_i$. Repeating the construction of $\tilde u$ gives a homomorphism $\hat u:L\to G'_m$ using the lifted branch points and the vectors $v_i^{x_i}$. It satisfies $m\hat u=\pi^*\tilde u$ and $\pi_*\hat u=\tilde u$. For the first equality pull back the base divisors and frames. For the second push the divisors down and take norms of the local vectors. The norm of $v_i$ is exactly $w_i$, since the product of the odd-order roots of unity is one. The same calculation proves compatibility of $\hat u$ under the intermediate norms.

Represent points of $\mathcal N[m]$ by $(x,z)$ with $x\in L$, $z\in G(\bar K)$ and $mz=-\tilde u(x)$, modulo $(x,z)\mapsto(x+my,z-\tilde u(y))$. Then
$$
 (x,z)\longmapsto\hat u(x)+\pi^*z
 \tag{3}
$$
lands in $A_m$ and is killed by $m$. Applying $Y=t-1$ to (3) gives the torus element with coordinates $\zeta_m^{-s_i x_i}$, since deck pushforward carries the rigidifying vector to $\zeta_m^{-s_i x_i}v_i^{x_i}$. If (3) is zero these coordinates are diagonal, so $x$ is zero in $L/mL$ by the isomorphism $b$. After changing the representative $x=0$; pullback $G\to G'_m$ is injective. On its torus it is the identity; on the elliptic quotient injectivity follows from surjectivity on integral homology of norm $J(C_m)\to E$. This proves injectivity of (3).

In fact its image is exactly $\{Z\in A_m(\bar K):YZ\in T[m]\}$. The kernel of $Y$ on $A_m$ has order $m^6$, by its six copies of the augmentation ideal of $R_m$. As $Y$ is an isogeny of $A_m$ and $T[m]$ has order $m^4$, the indicated group has order $m^{10}$, equal to that of $\mathcal N[m]$. All these preimages are automatically killed by $m$: $Y^2$ kills them and $N_m=m(1+(m-1)Y/2)\bmod Y^2$ acts by zero on $A_m$. Equation (3) commutes with $G_K$ without choosing a root of unity, and the transition on the pairs under norm from $pm$ to $m$ is $(x,z)\mapsto(x,pz)$.

In the common rational Tate space the group just identified is $Y^{-1}S_B/S_A$. To keep its arithmetic action when multiplying by $Y$ use instead $Z_0=Y-Y^2/2$, which generates the same ideal over the $p$-adic group ring. It defines the same inverse lattice, and $gZ_0g^{-1}=\chi_{\rm cyc}(g)Z_0\bmod I^3$. The resulting relative error after division by $Z_0$ is in $I^2$, which acts trivially in $S_B/YS_A$. Thus multiplication by $Z_0$ identifies (3) with $(S_B/YS_A)(-1)$, including the twist. Now
$$
 S_B/YS_A=\mathcal B_p/(I^2\mathcal A_p+N_m\mathcal B_p)
          =(\mathcal B_p/I^2\mathcal A_p)/m .
$$
In the last step the odd-order formula for $N_m$ supplies the unit $1+(m-1)Y/2$. The compatible transitions just computed prove (2).

**The symmetric finite-field matrix.** Let $k=\mathbf F_\ell$ at an original admissible prime with a chosen residue embedding of the marks, $m=p^a\mid\ell-1$ and $p\nmid d=\#E(k)$. Choose $\zeta_m\in k$ and let $\operatorname{ind}_m:k^\times\to\mathbf Z/m$ be characterized by $t^{(\ell-1)/m}=\zeta_m^{\operatorname{ind}_m(t)}$. Then $T(k)/m\to G(k)/m$ is an isomorphism: both $E(k)[m]$ and $E(k)/m$ vanish and $H^1(k,T)=0$. Its inverse sends $z$ to $d^{-1}[d]z$ in $T(k)/m$. Define $H_\ell:L/m\to L^\vee/m$ by applying this inverse to the reductions of $\tilde u$ and applying $\operatorname{ind}_m$ in each torus coordinate.

There is a description preserving every leading coefficient. For a representative $x$ choose $f_x\in k(E)^\times$ with $\operatorname{div}(f_x)=d\sum_i x_i P_i$, which exists by the order of $E(k)$. Put $c_{x,i}=(f_x/w_i^{d x_i})(P_i)$. Dividing the line of $d\tilde u(x)$ by $f_x$ gives the six vectors $c_{x,i}^{-1}$. Hence
$$
 H_\ell(x,y)=-d^{-1}\operatorname{ind}_m
                  \left(\prod_i c_{x,i}^{y_i}\right).
 \tag{4}
$$
The product is independent of the scalar of $f_x$ since $y$ has degree zero. Descent with respect to both $s$-relations follows from the original map to $G$. Weil reciprocity for $f_x,f_y$ says that the ratio of the two products for $x,y$ and $y,x$, raised to $d$, is $(-1)^{d^2\sum x_i y_i}$. The sign has zero index for odd $m$, and $d$ is invertible modulo $m$. Hence (4) is symmetric.

At $m=p$ this fixed 1-motive already recovers the original coefficient $j_\ell$. In the full first logarithm module $\mathcal B_p/(I^2\mathcal B_p,p)$, the kernel of passage to (2) (with the indicated Tate normalization) is $(I^2\mathcal A_p/I^2\mathcal B_p)/p$, the twist of the elliptic two-space. It has no Frobenius eigenvalue one as $p\nmid d$ and $\ell\equiv1\bmod p$. Therefore passage to (2) is an isomorphism on the generalized residual $1$-eigenspace, a rank-four free module over $\mathbf F_p[Y]/Y^2$. The Tate twist has no effect at this Frobenius. In (3) its subspace is $T[p]$ and its top quotient is $L/p$. Indeed the intermediate elliptic eigenvalues are disjoint from one. For a lift of $x$ in the generalized $1$-eigenspace, the coordinate $z$ satisfies $pz=-\tilde u(x)$ and its elliptic part is the unique $k$-rational division of the elliptic image. The deviation of arithmetic Frobenius is therefore the **negative** of the local Kummer class $H_\ell(x)$. This follows either by applying $[d]$ and inverting $d$, or directly by adjustment in the prime-to-one elliptic eigenspace. Any two such lifts differ by a rational $T[p]$ point. On the same space $Y$ acts as $-b(x)$ by (3). The two signs cancel, giving first-order determinant $1+Y\operatorname{tr}(b^{-1}H_\ell)$ on this rank-four factor. The quadratic change $Y-Y^2/2$ agrees with $Y$ at this order.

The fixed determinant constant $C_U$ is the product of the six true leading units of $U$ in parameters normalized by the global invariant differential, as proved in the preceding source. Comparing the original boundary polynomial with this determinant gives
$$
 2304 j_\ell=\operatorname{tr}(b^{-1}H_\ell)-\operatorname{ind}_p(C_U)
                 \qquad\bmod p .
 \tag{5}
$$
The two parameter choices have distinct roles: $w_i=U^{s_i}$ fixes the algebraic lifts defining (1), and the invariant differential fixes the scalar $C_U$ in (5). Formula (4) exists at every depth and specializes to the stated original $j_\ell$ at depth one. This identifies the full boundary contribution on the same fixed global semiabelian points. It gives no specialization equating the rank-two Robert determinant scalar with the trace of (4).

**The projection commuting with complex multiplication.** The rational map $u:L_{\mathbf Q}\to E(K)_{\mathbf Q}$ is an isomorphism. Indeed put $A=12(P_2+\delta P_1)$ with $\delta^2=-3$. The marked triples are $A,\delta A,-(1+\delta)A$ and their conjugates. The four points $P_1,P_2,\delta P_1,\delta P_2$ are independent by their two conjugation signs and the independence of the two original rational points. They span by the rational rank two and the CM isogeny between the rational and anti-invariant spaces. Let $D=u^{-1}\delta u$ on $L_{\mathbf Q}$. The endomorphism $(D,\delta)$ of the original 1-motive $[L\to E]$ induces a rational endomorphism $D_G$ of $G$ by taking the Cartier dual of its negative. It acts on the elliptic quotient by $\delta$, since the Rosati conjugate of $-\delta$ is $\delta$, and on the cocharacters of $T$ by $-D^\top$. Its square is $-3$. This only uses the Cartier dual of the original 1-motive, so it does not assume a CM action on (1).

In the isogeny category define
$$
 \tilde u_{\rm CM}(x)=\tfrac12\left(\tilde u(x)-\tfrac13D_G\tilde u(Dx)\right),
 \qquad t(x)=\tilde u(x)-\tilde u_{\rm CM}(x).
 \tag{6}
$$
The first map still projects to $u$, and $\tilde u_{\rm CM}D=D_G\tilde u_{\rm CM}$. The second map takes its values in $T(K)_{\mathbf Q}$. These maps therefore specify a fixed CM 1-motive $[L\to G]_{\rm CM}$ up to isogeny and a fixed collection of multiplicative algebraic numbers. All denominators can be cleared once over $K$. At study primes outside this fixed finite set the decompositions apply to every $p^a$. For example, representatives for the four points and the maps may be taken on a finite-index sublattice of $L$ and then transported at $p$ by inverting that index. The inverse to $T(k)/m\to G(k)/m$ used in (4) is functorial for $D_G$, including its toric action. In the column convention for $H=H_\ell$, the matrix for the first map and the contribution of the second are consequently
$$
 H_{\rm CM}=\tfrac12(H+D^\top H D/3),\qquad
 H-H_{\rm CM}=\operatorname{ind}_m t .
 \tag{7}
$$
The second expression means evaluation of $t(x)$ against each character $y$ before taking the index. Both matrices are symmetric. This is a projection of the fixed marked points over $K$, before reduction at any auxiliary prime.

Here are the numerical factors in the surviving entry. Every element of $L_{\mathbf Q}$ has a unique representative in which the two triples each have sum zero. In the first triple write it as $(v,w,-v-w)$ and take coordinates $(a,b)=(2v+w,v+2w)$, doing the same in the second triple. Equivalently, through $u$ use the basis $A,\delta A,\bar A,-\delta\bar A$ with a simultaneous sign change on all four vectors harmless in the bilinear forms below. In these coordinates put $K_0=b^{-1}$ for the inverse of the symmetric matrix of $b$. Then
$$
 K_0=\operatorname{diag}(B,-B),\quad B=\begin{pmatrix}2&1\\1&2\end{pmatrix},
 \qquad D=\operatorname{diag}(J,-J),\quad J=\begin{pmatrix}0&-3\\1&0\end{pmatrix}.
$$
Since $D^\top H_{\rm CM}D=3H_{\rm CM}$, only $(K_0+D K_0D^\top/3)/2=\operatorname{diag}(4,4/3,-4,-4/3)$ contributes to its contraction. It follows that
$$
 \operatorname{tr}(b^{-1}H_{\rm CM})
 =8\{H_{\rm CM}(A,A)-H_{\rm CM}(\bar A,\bar A)\}
 =4608 H_{\rm CM}(P_2,\delta P_1).
$$
The last equality uses $A=12(P_2+\delta P_1)$ and $\bar A=12(P_2-\delta P_1)$. Define the fixed multiplicative element $\Xi\in K^\times\otimes\mathbf Q$ by the contraction of $t$ with $b^{-1}$ divided by $C_U$. Precisely, in any rational basis its multiplicative logarithm in the tensor space is $\sum_{i,j}(K_0)_{ji}\, t(e_i)(e_j)-C_U$, where the group law in that expression is additive. Combining (5) and (7) gives
$$
 j_\ell=2H_{\rm CM}(P_2,\delta P_1)+
                  \operatorname{ind}_p(\Xi)/2304 \quad\bmod p .
 \tag{8}
$$
Thus one fixed torus element accounts for the non-CM part at all admissible primes, and the remaining entry is the mixed evaluation of two fixed Mordell–Weil points in a fixed CM semiabelian 1-motive. The Heisenberg commutators of the original marked pairing can act on this entry even when the fixed torus Kummer characters vanish. Formula (8) computes the Frobenius row. A global comparison for the original Robert determinant multiplier would require additional information.
