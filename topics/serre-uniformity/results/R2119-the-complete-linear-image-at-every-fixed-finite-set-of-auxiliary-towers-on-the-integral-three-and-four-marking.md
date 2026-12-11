# The complete linear image at every fixed finite set of auxiliary towers on the integral three and four marking

Let $\Lambda$ be any fixed finite set of rational primes containing $2,3$. In this result $J=j(E)=t^3$ is an integral cube, $E/\mathbf Q$ is non-CM, and the projective image at four preserves a nonsplit Cartan. No equality of sign fields or bound on their conductors is required.

Use the following groups and signs in $\mathcal G=\prod_{\ell\in\Lambda}\mathrm{GL}_2(\mathbf Z_\ell)$.

* At four require membership in the full linear nonsplit normalizer. Write $\delta$ for the permutation sign on the three nonzero points modulo two.
* At three require preservation of the partition of the four lines defined by the rational pairing resolvent. Write $\kappa$ for the product of the sign on the four lines and the sign on the two blocks. This is the rotation sign of the projective dihedral group of order eight.
* Initially impose no other conditions, and call this open group $G_0$.

Write $D=\mathbf Q(\sqrt{J-1728})$, $K_3=\mathbf Q(\sqrt{-3(t^2+12t+144)})$. The actual characters $\delta,\kappa$ cut out $D,K_3$, respectively, by [the three-line calculation, §1](R2119-prescribed-positive-central-zeros-from-the-two-opposite-ternary-directions-of-a-rational-cube.md). Let $\psi$ be their product, regarded as a primitive quadratic Dirichlet character, possibly trivial.

**Theorem.** Outside a finite set of rational invariants depending on $\Lambda$, the actual simultaneous linear image on the $\ell$-adic Tate modules, $\ell\in\Lambda$, is
$$
\begin{cases}
 G_0 &\text{if the conductor of $\psi$ has a prime outside $\Lambda$},\\
 \{g\in G_0:\delta(g)\kappa(g)=\psi(\det g)\}
       &\text{otherwise}.
\end{cases}                                                     \tag{1}
$$
This holds for every quadratic twist and in particular at every sufficiently large actual exceptional prime $p$ on the stated family. The size threshold on $p$ is not claimed to be effective.

In the aligned Pell family the second alternative has $\psi=1$. More generally, for the marking $t=4s(4-s^3)$ of [the four-cover calculation](R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md), $\psi$ is the character of $3((s+1)^2+2)$. Thus (1) also describes all higher two- and three-power decorations on a fixed square class of $(s+1)^2+2$. The theorem concerns auxiliary primes fixed in advance, without a claim of uniformity in $\Lambda$.

## 1. The six order-two fixed cosets

Take $m$ supported on $\Lambda$ with $8\cdot9\mid m$. Enlarge its exponents later as needed. Work with
$$
 A=\mathrm{SL}_2(\mathbf Z/m),\qquad H=A\cap(G_0\bmod m),
 \qquad W=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
 T=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$
Let $\Sigma$ be the determinant-one part of the mod-$m$ image enlarged by $-I$. Thus $\{\pm I\}\subseteq\Sigma\subseteq H$. The original marking supplies an integral point on the modular curve of $\Sigma$ over $\mathbf Q(\zeta_m)$ with respect to the function $j$. Indeed a torsion basis over the algebraic closure has its Weil pairing in this base field, and its orbit modulo $\Sigma$ is rational there. Use the pairing component of the full modular curve corresponding to that value of the Weil pairing.

For fixed $m$ there are finitely many subgroups and components. By Siegel's theorem it suffices to analyze $\Sigma$ for which this curve has genus zero and at most two geometric cusps. Here the poles of $j$ are exactly the cusps. See [Bilu–Illengo, *Effective Siegel's theorem for modular curves*, §1, Theorems 1.1 and 1.2](https://arxiv.org/pdf/0905.0418), including the genus-one case.

The index of $H$ in $A$ is twelve. Indeed at four the projective geometric group is $S_4$, the marked stabilizer is $S_3$ and $W$ acts as a transposition with two fixed letters, by [the four-cover calculation, §1](R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md). At three the projective geometric group is $A_4$ and the stabilizer is its normal four-group, so $W$ fixes all three cosets there. No elliptic element of order three fixes a coset of the product because of the factor at three. Write $C$ for the conjugacy class of $W$ in $A$, and set
$$
      n=[H:\Sigma],\qquad \eta=\frac{|C\cap\Sigma|}{|C\cap H|}.
$$
The elliptic fixed count for $W$ on $A/\Sigma$ equals $6n\eta$, by counting conjugating elements. Writing $c$ for the cusp count, the genus formula gives
$$
        0=1+n-\frac{6n\eta}{4}-\frac c2,\qquad
                         \eta\ge\frac23 .                          \tag{2}
$$
All proportions below use the uniform measure on $C\cap H$. This set is a direct product of local conjugacy classes intersected with the respective conditions, by the Chinese remainder theorem.

## 2. All factors at five and above

For each $\ell\mid m$ with $\ell\ge5$ we show that the pure factor $A_\ell=\mathrm{SL}_2(\mathbf Z/\ell^{v_\ell(m)})$ is contained in $\Sigma$. Fix the other components $y$ so that at least two thirds of the local conjugates of $W$ give elements of $\Sigma$ when combined with $y$. This is possible by (2). In particular $y$, embedded with identity at $\ell$, belongs to $A_\ell\Sigma$. The three elements
$$
                  a_j=(y,T^jWT^{-j}),\qquad j=0,1,2,
$$
act on the orbit $A_\ell\Sigma/\Sigma$. Each fixes at least two thirds of this orbit, by conjugating with uniform elements of $A_\ell$. Their generated group contains $A_\ell$. In fact
$$
        W(TWT^{-1})(T^2WT^{-2})=-T^{-3},
$$
and $y^4=1$, so $(a_0a_1a_2)^4$ gives the pure element $T^{-12}$. This generates all upper unipotents at $\ell$, and conjugation by $a_0$ gives the lower ones. They generate the special linear group by elimination over the local ring.

If the three elements have a common fixed point, $A_\ell$ fixes it, so this transitive orbit is a singleton. Otherwise their moved sets cover the orbit, whence the sets are disjoint by the two-thirds bound. The three permutations commute. But $A_\ell$ is perfect, since conjugation by $\operatorname{diag}(2,1/2)$ multiplies upper parameters by four, and three is a unit, so all upper and lower unipotents are commutators. Again its action is trivial. This proves the assertion.

## 3. The first two residual groups

Write $B_2,B_3$ for the respective reductions of $H$ at four and three. Their orders are twelve and eight. The projective quotients are $S_3,V_4$ and $B_3$ is the quaternion group $Q_8$, since all its noncentral elements have order four. At four the projection of a random element of $C\cap H$ is uniform on the three projective transpositions, by conjugation inside $B_2$. At three the projective projection is uniform on the three nonidentity elements of $V_4$, by conjugation in the ambient special linear group. These choices are independent.

If either projective projection of $\Sigma$ is proper, at most one of the indicated three elements is available in that projection. This contradicts (2). Each linear projection onto $B_2,B_3$ is therefore surjective since $\Sigma$ contains $-I$. By the subgroup description for a product with surjective projections, its joint image is a fiber product over a common quotient. The quotient order divides four. The group $B_2$ has a normal subgroup of order three with cyclic quotient of order four. Indeed take the order-three Cartan subgroup and observe that a determinant-one element of the other coset squares to $-I$ by its trace zero. Any quotient of order four must consequently be cyclic, whereas $Q_8$ has no such quotient.

The only possible strict condition is an equality between $\delta$ and a nontrivial character of $V_4$. Normality of $\Sigma$ under the actual Galois image forces that character to be invariant under the action of a determinant-nonsquare at three. This acts by a transposition on the three nonzero elements of $V_4$, as is seen in the partition stabilizer $D_8\subset S_4$. Its unique invariant nontrivial character is the restriction of $\kappa$. Thus at the two residual groups the image is either the product or precisely the subgroup $\delta=\kappa$.

## 4. The higher kernels at two and three

Let $N_2,N_3$ be the pure principal kernels in $A$ at four and three. Their first layers are
$$
 N_2/N_2(8)=\mathfrak{sl}_2(\mathbf F_2),\qquad
 N_3/N_3(9)=\mathfrak{sl}_2(\mathbf F_3),
$$
where $N_\ell(b)$ denotes the kernel at modulus $b$. These identifications use $I+4X$ and $I+3X$, and all trace-zero first layers lift by elementary matrices and determinant-one diagonal matrices. Let $U_\ell$ be the image of $\Sigma\cap N_\ell$ in the corresponding first layer. By §3 it is stable under all of $B_\ell$.

At three the trace-zero space is the direct sum of the three distinct nontrivial sign lines of $V_4$. The three quaternion directions give a basis. Conjugation fixes its own line and negates the other two. If $U_3$ misses a line, then for two of the three possible projective involutions the difference of conjugation and identity has image not contained in $U_3$. For either choice average any element of $C\cap H$ having that projection over conjugations by $N_3$. At most a third can lie in $\Sigma$. Indeed in the first layer these conjugations shift the element by the image of the difference map, uniformly. Two resulting elements in $\Sigma$ must differ by a vector in $U_3$. Thus $\eta\le (1+2/3)/3=5/9$, impossible.

At two the trace-zero space is the direct sum of the scalar line and an irreducible plane. To see this, let $R$ be a generator of order three in the unramified quadratic order. Its conjugation invariants are the scalars by the trace condition and the irreducible minimal polynomial modulo two. Averaging over $\langle R\rangle$ splits off this line, and the complementary plane is irreducible already under $R$. On that plane each transposition acts nontrivially, since it inverts $R$. If $U_2$ misses the plane, the same conjugation averaging gives $\eta\le1/2$.

It remains to exclude $U_2$ equal to the plane. Fix one of the allowed **linear** reductions $\tau\bmod4$ of an element of $C\cap H$. Lift it to an element $\tau$ of the determinant-one normalizer over $\mathbf Z_2$, acting on the quadratic order by a multiplier followed by conjugation. Such a lift exists since the multiplier norm must be $-1$, and the norm on principal units at four surjects onto $1+4\mathbf Z_2$ by successive lifting with the surjective residue trace. We have $\tau^2=-I$ and $\tau R\tau^{-1}=\bar R$. Put
$$
         M=(1+4R)(3+2\tau)^{-1}.
$$
Both factors before inversion have determinant thirteen. Thus $M\in\mathrm{SL}_2(\mathbf Z_2)$, $M\equiv I\bmod2$, and
$$
 M\tau M^{-1}=(1+4R)(1+4\bar R)^{-1}\tau\equiv 5\tau\bmod8
$$
since $R-\bar R\equiv1\bmod2$. For every lift $z$ of this same reduction, conjugation by $M$ consequently has $MzM^{-1}\equiv5z\bmod8$, by writing $z=(I+4X)\tau$. Conjugating at two alone permutes this slice of $C\cap H$. An element and its conjugate cannot both belong to $\Sigma$, since their ratio would supply the missing scalar direction in $U_2$. This again gives $\eta\le1/2$.

The two first layers are therefore full. The $\ell$-th power of $I+\ell^aX$ gives $I+\ell^{a+1}X$ modulo $\ell^{a+2}$ for $a\ge2$ at two and $a\ge1$ at three. The successive layers of $\Sigma\cap N_\ell$ are all full and $\Sigma$ contains both kernels. With §2 and §3 this proves
$$
                  \Sigma=H\quad\text{or}\quad \Sigma=H\cap\{\delta=\kappa\}.
                                                                  \tag{3}
$$

## 5. The linear and infinite-level conclusions

Both groups in (3) contain a conjugate of $W$, since their fractions of $C\cap H$ are one and two thirds. Such an element or its negative lies in the actual image and its square is $-I$. Thus adjoining $-I$ lost nothing, and (3) is the actual determinant-one subgroup.

The determinant is surjective. The second case of (3) occurs precisely when $\delta\kappa$ factors through the determinant modulo $m$, equivalently when the primitive conductor of $\psi$ divides $m$. Indeed the kernel of the determinant on Galois elements fixes $\mathbf Q(\zeta_m)$, and the product character here is the actual one. In this case the full mod-$m$ group is precisely cut out by the indicated determinant relation. In the first case it is the whole reduction of $G_0$. These assertions follow by comparison of the cosets over each determinant.

Finally choose
$$
 m_0=8\cdot3\prod_{\ell\in\Lambda,\ \ell\ge5}\ell,\qquad
 m=m_0\prod_{\ell\in\Lambda}\ell .
$$
Every quadratic conductor supported on $\Lambda$ divides $m_0$. The group modulo $m$ just obtained contains the entire principal kernel over $m_0$ modulo $m$, now for general linear groups. The actual compact image intersected with the principal kernel over $m_0$ therefore fills its first layers. It contains each local component of each element of this intersection, by taking powers tending to one as exponents in $\mathbf Z_\ell$ and to zero at the other primes. The power calculation in §4, now for all matrices and all the indicated prime powers, fills every successive layer, hence the complete kernel by compactness. This proves (1).

For fixed $\Lambda$ there were only finitely many excluded invariants. For each fixed non-CM rational invariant Serre's open image theorem gives only finitely many exceptional primes, uniformly over the quadratic twists by invariance of the projective action. This gives the stated application at sufficiently large $p$.
