# All elementary divisors of the actual undivided translation image

Work over the field $F$ of [the translation lattice theorem](R2119-the-exact-joint-translation-lattice-of-the-whole-ball-over-all-original-torsion.md), with its simultaneous list of auxiliary primes, and fix one of them. Write $n=p+1$, $w=w_N$, $M\ge1$, $S_i=\operatorname{Sat}(\mathcal U_i)$ for the saturation of the full ball up to radius $i$, including the root. Put $S=S_M$ and $\mathcal U=\mathcal U_M$. The degree computed below uses the **original** markings. In particular it does not include division of extra points introduced by saturation.

Use three integer sequences, per unit of sibling rank. Set
$$
  c_t=\begin{cases}0&t\le0,\\ p-2&t=1,\\
              (p^2-1)p^{t-2}-2&t\ge2,\end{cases}
 \qquad
  h_t=\begin{cases}0&t\le0,\\ (p-1)p^{t-1}-1&t\ge1.\end{cases}
$$
Define for $i\ge0$
$$
 \begin{array}{ll}
  d_0=np^M-2-c_M,& b_0=np^{M-1},\\
  d_i=c_{M-2i+2}-c_{M-2i},&
  b_i=h_{M-2i+2}-h_{M-2i}\qquad (i\ge1).
 \end{array}                                                        \tag{1}
$$

**Theorem.** The actual translation subgroup in $\operatorname{Hom}(\mathcal U,T)$ has the following complete list of elementary divisors, with multiplicities added for coincident powers. For each $i\ge0$ take
$$
              p^i\ \text{with multiplicity } (d_i+b_i)w,
        \qquad p^{i+1}\ \text{with multiplicity }(d_i-b_i)w .         \tag{2}
$$
Thus the base-$p$ logarithm of the degree at $p^a$ over $F$ is
$$
          w\sum_{i=0}^{a-1}
                        \big((2(a-i)-1)d_i+b_i\big).                \tag{3}
$$
For several auxiliaries add their formulas at the individual depths. For instance the reduction of the translation group already has dimension $(d_0+np^{M-1})w$. At positive divisibility grades $i$ even the two orientations have explicit, generally different multiplicities.

## 1. The flag of multiplicative images

Write $D_t=S_t/\mathcal U_t$ and use zero for nonpositive indices. These groups are nested, with $pD_t=D_{t-2}$ by [the simultaneous elementary divisors](R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice.md). Let $\mu$ also denote the multiplicative projection of the reduction of a point. All the images may be taken over the common projective field, by §3 of that theorem. We have for $t\ge1$
$$
        D_t/D_{t-1}\simeq \mu(S_t)/\mu(\mathcal U_t),
       \qquad \dim_{\mathbf F_p}D_t/D_{t-1}=h_t w.                   \tag{4}
$$
Indeed $\mu(S_{t-1})$ lies in $\mu(\mathcal U_t)$ by the invariant boundary description in §2 of the simultaneous elementary divisors. The map is onto. If a class maps to zero, subtract an element of $\mathcal U_t$ to get a representative of zero multiplicative projection. Formula (3) of [the two-step bound](R2119-a-two-step-bound-for-every-higher-elementary-divisor-of-the-actual-ball.md) places this representative in $S_{t-1}+\mathcal L_t$, where $\mathcal L_t$ is the outer undivided sphere. This proves injectivity. For the dimension use $(2p^t-1)w$ for the saturated image and $np^{t-1}w$ for the undivided one, by the translation lattice theorem and the boundary relations.

Inside $S/pS$ consider the increasing flag $F_i$ of reductions of $S\cap p^{-i}\mathcal U$, $i\ge0$. The increase in dimension at step $i$, starting with the zero subspace at $-1$, is $d_i w$ by the elementary divisors of $\mathcal U\subset S$. We claim the increase after applying $\mu$ is $b_i w$. In fact by (4)
$$
   \mu(S)/\mu(F_i)\simeq D_M/(D_{M-1}+D_M[p^i])
             \simeq p^iD_M/p^iD_{M-1}
             =D_{M-2i}/D_{M-2i-1}.                               \tag{5}
$$
Here $D_M[p^0]=0$. The first isomorphism uses exactly the preimage of $D_M[p^i]$ in $S$, and the second is multiplication by $p^i$. Thus the deficiency is $h_{M-2i}w$, proving the claim.

## 2. An integral basis adapted to both conditions

Choose a residual basis adapted simultaneously to the flag and $A=\ker\mu$ in $S/pS$. At step $i$ first extend the basis of the intersections with $A$, then extend the basis of images under $\mu$ and lift these new image vectors within $F_i$. Lift each residual basis vector added at step $i$ to $e\in S\cap p^{-i}\mathcal U$. Together these form an integral basis of $S$. The elements $p^i e$ form a basis of $\mathcal U$ since they belong to that lattice and have exactly its index in $S$, by the known $d_i$.

Of the $d_iw$ vectors added at this step, $b_iw$ allow arbitrary independent translations of $e$ in $T$ by the translation lattice theorem. The remaining $(d_i-b_i)w$ allow arbitrary independent translations in the index-$p$ lattice $T'$. Restriction to $p^i e$ in the first case gives exponents $i,i$, and in the second gives $i,i+1$. This is (2), and reduction of the image in the ambient Tate coordinates modulo $p^a$ gives (3). The subgroup being computed consists of the translations on a basis of the actual lattice, equivalently the simultaneous translations determined by **all** its original generators since these span over $\mathbf Z_p$.
