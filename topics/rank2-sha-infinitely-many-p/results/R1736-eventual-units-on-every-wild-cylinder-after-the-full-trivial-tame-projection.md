# R1736 — Eventual units on every wild cylinder after the full trivial tame projection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-eventual-units-on-every-wild-cylinder-after-the-full-trivial-tame-projection.md)。以下保留全部证明正文。

# Eventual units on every wild cylinder after the full trivial tame projection

At every sufficiently large fixed split prime $q=\pi a$, push each of the two actual ordinary measures $\mu_C,\mu_V$ on the units forward by $x\mapsto\langle x\rangle\in1+q\mathbf Z_q$. Denote these measures by $\nu_C,\nu_V$. Thus the fiber sum includes **all** Teichmüller labels at the study prime. The sections, old coefficients, opposite sigma frames and invariant differential are those of the [original cylinder Wronskian](../notes/2026-12-10-a-fixed-wronskian-reads-every-ordinary-cylinder-of-the-original-and-reference-measures.md), with $d=90$. For $h\ge1,\ n=q^h$ and $b\in1+q\mathbf Z_q$ put $D_b=b(1+n\mathbf Z_q)$. Then for all sufficiently large $h$ (depending on $q$), on **every** such cylinder
$$
 \nu_C(D_b),\qquad \nu_V(D_b),\qquad
 \det\begin{pmatrix}
 \nu_C(D_b)&\nu_V(D_b)\\
 \displaystyle\int_{D_b}\frac{y/b-1}{n}\,d\nu_C(y)&
 \displaystyle\int_{D_b}\frac{y/b-1}{n}\,d\nu_V(y)
 \end{pmatrix}
 \quad\text{are native units}.                                      \tag{1}
$$
The reduced bottom row is unchanged if $(y/b-1)/n$ is replaced by $\log(y/b)/n$. Replacing $b$ by another center of $D_b$ preserves the reduced determinant. The proof uses the two original measures jointly. Their Mellin quotient involves convolution on $1+q\mathbf Z_q$.

## The algebraic orbit of the opposite theta marks

Work over $k=\overline{\mathbf F}_q$ and set $E=(E_1)_k$, $L=\mathcal O_E([O])$ in its original rigidification. Use the punctured **dual** theta line so a vector $v$ evaluates the canonical section $s$ to a scalar $x=v(s)$. Over $E\setminus\{O\}$ this is a fiber coordinate. For each primitive opposite division point the canonical algebraic marking reduces to such a vector. For $m\ge1$ prime to $q$, the map over $[m]$ sends the vector to its $m^2$-th power by the cubical isomorphism. In this coordinate the map is $x\mapsto\psi_m(P)x^{m^2}$.

Two compatibilities here concern the actual phase at every level. The [exact opposite-ray transform](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) proves $s_a(P)\in K(P)$ by division-function identities fixing $P$, with the same rational expression on the full ray of that level. Its multiplication law is $s_a([m]P)=\psi_m(P)s_a(P)^{m^2}$. The old invariant differential fixes the scalar in this identity. Arithmetic Frobenius over the native residue field acts as $[\pi]$ on the **points**, and by Galois equivariance takes the value $s_a(P)$ to $s_a([\pi]P)$. Reduction thus gives $s_a(P)^q=s_a([\pi]P)$ in the specified frame. This use of Frobenius on marks follows from their algebraic descent; it does not require choosing a root in a special-fiber division formula. A finite extension of constants handles all old coefficients.

Take representatives $t_1,\ldots,t_r$ for $\mu_{q-1}/\mu_6$ in $\mathbf Z_q^\times$, acting on the étale $q$-primary group through the completion at $a$. Write $\Gamma$ for the subgroup $(t_1X,\ldots,t_rX)$ for all $X\in E[a^\infty]$ and $A$ for its Zariski closure in $E^r$. This is a connected abelian subvariety: the subgroup is divisible and has zero image in any finite group of components. Denote its coordinate projections by $p_i:A\to E$. They are all surjective. Over $A$ take the product of the punctured line bundles $p_i^*L^\vee$; its fiber torus is $T=\mathbf G_m^r$. For a tuple in $\Gamma$ use the actual opposite theta vector in each coordinate.

Suppose a fixed algebraic closed locus in this space contains such marked tuples at arbitrarily large primitive depths. Its field of definition is finite. Over an extension $\mathbf F_{q^f}$ fixing its equations and frames, Frobenius acts by $\pi^f$ on the étale Tate module. The closure of its cyclic subgroup contains $1+q^s\mathbf Z_q$ for some $s$. Indeed $\pi$ is a $q$-adic unit at $a$, and cannot be a root of unity since its complex norm is $q$. Fix $m=1+q^s$. At each finite level $[m]$, and every positive iterate of it, agrees on the entire marked tuple with a power of Frobenius over the field of definition. Take the Frobenius orbit of each chosen tuple. Its base projection contains a coset of $\Gamma_{h-s}$ at primitive depth $h$, where $\Gamma_i$ is the image of $E[a^i]$ in $\Gamma$. This follows since the multiples $(1+q^s\mathbf Z_q)X$ are exactly the coset $X+E[a^{h-s}]$.

The Zariski closures of the unions of orbits with depth above a threshold stabilize. Their base closure is all of $A$: more explicitly, for any fixed $i$, at large $h$ each full projected orbit is a union of $\Gamma_i$-cosets, and the stabilized base closure is invariant under every $\Gamma_i$. The stabilized marked closure is preserved and mapped onto itself by the cubical $[m]$, which permutes the points within each orbit. Some irreducible component $W$ dominates $A$ and is preserved by a positive iterate. One may take a component of maximal dimension among those dominating $A$; on the finite set of such components the finite map is then a permutation. Replace $m$ by the corresponding power in the following argument.

## Which fiber weights can coincide on an invariant component

Put $b_0=\dim A$ and $u=\dim W-b_0$. Its stabilizer under translations of the fiber torus has dimension $u$. To see this, compactify the space by the product of the bundles $\mathbf P(\mathcal O\oplus p_i^*L^\vee)$ over $A$. The map over $[m]$ extends by taking both homogeneous fiber coordinates to their $m^2$-th powers with the cubical identification. It pulls each tautological $\mathcal O(1)$ back to its $m^2$-th power. Tensor their product with a sufficiently ample symmetric bundle from the base to get an ample polarization of weight $m^2$. Thus the degree of the $j$-fold map on the closure of $W$ is $m^{2j(b_0+u)}$. On the open torus bundle the ambient map is finite étale since $q\nmid m$. Its restriction is generically separable, as seen on smooth points of the source and target, so this degree counts geometric generic preimages. There are at most $m^{2jb_0}$ choices of base preimage.

Two preimages with the same base coordinate differ by a member of $T[m^{2j}]$. If both are in $W$ over the generic target, this translation preserves $W$: every intersection with a different torus translate is a proper closed locus, and only finitely many translations are involved for fixed $j$. Thus $\#\operatorname{Stab}_T(W)[m^{2j}]\ge m^{2ju}$. Comparing growth in $j$ gives dimension at least $u$. The reverse inequality follows by acting in a generic fiber of dimension $u$.

Let $v=(v_i)\in\mathbf Z^r$ be a character trivial on the connected stabilizer. Then necessarily
$$
                     \sum_i v_i c_1(p_i^*L)=0
                                    \quad\text{in }\operatorname{NS}(A)_{\mathbf Q}.
\tag{2}
$$
Indeed evaluate the monomial of the marked vectors in the punctured line $L_v=\bigotimes_i(p_i^*L^\vee)^{v_i}$. The closure $W_v$ of this image is generically finite over $A$: the connected components of a generic fiber of $W$ are cosets of the stabilizing torus, by the equality of dimensions. The fixed map preserves the image. Its fiber stabilizer in $\mathbf G_m$ is finite. Quotient it out by a fixed power map on the fibers, replacing $L_v$ by a positive tensor power. The resulting multisection has trivial geometric fiber stabilizer. In detail, the inverse image of its geometric generic fiber under this power consists of the original fiber, which was invariant under the whole finite group. A further stabilizing root of unity would therefore lift to an additional stabilizer of the original multisection. Here it suffices to use geometric points and the order of the reduced finite subgroup.

On the resulting multisection the fiber map over a generic $P$ sends the distinct generic fiber values bijectively to those over $[m]P$. A collision would be a translation by an $m^2$-th root of unity preserving the multisection, by the same generic-intersection argument. The two finite fibers have equal cardinality. Form the product of their values as a rational section $s_0$ of a positive tensor power of $L_v$ on $A$, with inseparable multiplicities if necessary, equivalently by the field norm. The bijection, with equal generic multiplicities, gives $[m]^*\operatorname{div}(s_0)=m^2\operatorname{div}(s_0)$. The support of any nonzero divisor satisfying this equality would be stable under translations by all $A[m^j]$. These torsion subgroups are Zariski dense: their orders are $m^{2jb_0}$ and the torsion counts in any proper closed algebraic subgroup have a strictly smaller exponent. A proper divisor cannot be invariant under all translations of $A$. Thus the divisor is zero, proving (2).

The fiber characters $e_i$ of the individual coordinates are distinct on the connected stabilizer. Also $2e_i$ is distinct there from every $e_j+e_k$ except $j=k=i$. In fact the corresponding equality in (2) would assert equality of the nef classes $2p_i^*c_1(L)=p_j^*c_1(L)+p_k^*c_1(L)$. Restricting to the connected kernel of $p_i$ shows that $p_j,p_k$ are constant there. Otherwise the sum has positive intersection with a curve there, since both classes are nef. Hence each map is a rational endomorphism multiple of $p_i$: $A/\ker(p_i)^0$ is isogenous to $E$. Since $E$ is ordinary with CM, $\operatorname{End}^0(E)=K$. On the full graph the ratio $t_j/t_i$ would equal the embedding of an element of $K$ in $K_a=\mathbf Q_q$; clear denominators in the rational endomorphism identity before acting on the Tate module. This ratio is a root of unity and $K$ contains only $\mu_6$, so $j=i$. The identical argument gives $k=i$ and also applies to $e_i=e_j$. Positive common multiples of these weights stay distinct on the connected torus.

## Applying the weight separation to the complete tame projection

Take $P=P_{h+1,1}$ in the true opposite Fourier labeling and write $X_i=[t_i b]P$, with $x_i=s_a(X_i)$ in the rational frame. Put $U_i=[a]X_i$ and $W_0=[n]P$. The Frobenius of the two cylinder rows is the sum over Teichmüller scalars of the two entries in the [individual cylinder formula](../notes/2026-12-10-a-fixed-wronskian-reads-every-ordinary-cylinder-of-the-original-and-reference-measures.md), equation (2). For the common relative wild digit here the child points are $X_i+[j t_i b]W_0$. Up to one unit $u_S$ per column, the two contributions for section $S$ are
$$
 \begin{split}
   &x_i^{qd}\psi_a(X_i)^d\,\widetilde R_S(U_i),\\
   &\frac{x_i^{qd}\psi_a(X_i)^d}{t_i b\,\gamma(W_0)}
       \left(-\frac H d(D\widetilde R_S)(U_i)-J_a(X_i)\widetilde R_S(U_i)\right).
 \end{split}                                                          \tag{3}
$$
The tilde conjugates the old coefficients by $q$-Frobenius and $H=a\bmod\pi$. The exact multiplication formula $s_a([a]X_i)=\psi_a(X_i)x_i^q$ explains the shared power; the kernel of the reduction of $[a]$ is étale, so this is a nonzero rational factor. The six actual rotations of each displayed term agree. Explicitly an old rotation $\epsilon$ acts on $X_i$ by $\epsilon$, whereas its scalar on the opposite ray has residue $\bar\epsilon=\epsilon^{-1}$ at the native place. The two functions $D\widetilde R_S,J_a$ acquire $\epsilon^{-1}$ and the factor $1/t_i$ cancels it. The full $d$-th power of the theta marking is unchanged. Thus each sum acquires the same nonzero factor six.

Strip off the common nonzero $b\,\gamma(W_0)$ from the denominator of the bottom row. The resulting coefficient functions of $X_i$ in (3) are fixed rational functions on $A$ at the specified $q$, independent of $h$ and $b$. The same holds for either mass and the determinant of the two sums. All evaluations are in the rational-frame open: $X_i$ has order $q^{h+1}$ and $U_i$ has order $q^h$. For a mass the individual terms have distinct connected-torus weights $qd e_i$ by (2). Each has a nonzero rational coefficient on $A$, since $p_i$ is surjective. The sum therefore cannot vanish identically on any of the invariant components $W$: translation inside its generic fiber separates the distinct torus characters.

In the determinant the pure diagonal of weight $2qd e_i$ is likewise isolated from every other term. After removing its nonzero constant, its rational coefficient is
$$
  t_i^{-1}\psi_a(X_i)^{2d}
 \bigl(\widetilde R_V D\widetilde R_C-\widetilde R_C D\widetilde R_V\bigr)(U_i).
$$
This is nonzero on $A$ by surjectivity and the fixed Wronskian whose marked expansion starts with $210z^5$. Consequently the determinant does not vanish identically on $W$. A zero at arbitrarily large depths would have supplied just such an invariant component by the Frobenius-orbit argument. This proves all three assertions in (1). The argument gives an eventual-depth statement for each fixed prime; it does not bound the starting depth uniformly in $q$.

