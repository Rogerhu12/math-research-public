# A quarter-size denominator bound from the actual cubic CM row for arbitrary rotation field

**Proved.** Use the hypotheses and notation of [the cubic-support theorem](R2119-a-cubic-support-bound-for-the-actual-invariant-independent-of-the-rotation-field.md), in particular $E/\mathbf Q$ non-CM, $J=j(E)$, $p>37$ an actual exceptional prime, $\epsilon=\chi_{-3}(p)$, and
$$
   (x,h)=(J^{-\epsilon},1),\qquad
   (U^{-\epsilon},2),(V^{-\epsilon},2)\quad\text{if }k_2=\mathbf Q(\sqrt{-3}).
$$
For any one row suppose
$$
               w_x=+1,\qquad p>c_\eta(1+R_x)^{1+\eta}             \tag{1}
$$
for a fixed $\eta>0$ and sufficiently large $c_\eta$. There is no restriction on the factorization of $p-1,p+1$ or on the actual rotation field. For $d_q=-v_qJ$ at each pole,
$$
  4\sum_{q\ {\rm pole}}\left\lceil\frac{d_q}{hp}\right\rceil\log q
                          \le (p-1)\log\frac{p(p+1)}{p-1}.         \tag{2}
$$
In particular, with $H$ the absolute logarithmic height,
$$
      H(J)\le \frac h4 p(p-1)\log\frac{p(p+1)}{p-1}
                          +O(p\log(2p)).                          \tag{3}
$$

If $J$ is nonintegral put $g=\gcd_{q\ {\rm pole}}d_q$. Then
$$
              \frac gp\le\frac{h(p-1)\log(p(p+1)/(p-1))}
                                {4\log(2p-1)}<\frac{hp}{4}.       \tag{4}
$$
Thus $p^2\nmid g$ and **every other actual exceptional prime above 37 is less than $hp/4$**, since each divides $g$. In particular on the unrestricted binary-sign $J$ row the cutoff is $p/4$. These conclusions apply also if (1) is replaced by the vanishing of the actual point spaces of the indicated half orbit and $p$ is sufficiently large.

## 1. What the vanishing gives at one cusp

By the analytic part of the cited theorem and conjugation over $M=\mathbf Q(\sqrt{-3})$, (1) implies the required point-space vanishing for every $\theta$ of the prescribed exact order and cubic restriction. The [rotation-independent archimedean theorem](R2119-removing-the-actual-rotation-field-from-the-large-cusp-cm-comparison.md) gives $\log^+|J|\ll p\log(2p)$. We prove (2) without using that real bound.

Take a pole $q$. As in [the inert pole theorem, §6](R2119-a-cubic-support-bound-at-one-actual-pole-without-an-archimedean-threshold.md), $q\equiv\pm1\bmod p$, $q\ge2p-1$, $p\mid d_q$, and the true Tate chart of width $N=3hp$ has $v_q(t)=d_q/N$. All these statements use only the actual nonsplit normalizer. Fix an embedding into $\overline{\mathbf Q}_q$.

Let $G=\mathrm{PGL}_2(\mathbf F_p)$, $T$ the actual nonsplit torus, $P=P_T$ its normalized average and $B=P_{U_p,b}$ the unipotent projector for the first frequency of this chart in the actual $p$-type $R=R_\theta$. Both projectors have rank one, also in the split reference case. Write $w$ for the normalized seed after primitive additive projection at all factors, as in the archimedean theorem. Before physical projection its first coefficient is one. For **every** $s\in G$ apply $s$ to its $p$-factor, then $P$ and the stated low projections. The resulting first coefficient is
$$
              h^{-1}\operatorname{tr}_R(BP s).                  \tag{5}
$$
Indeed on the $p$-factor the coefficient functional factors through $B$, so $BP sB$ acts there by the displayed trace. The three-line projection retains the coefficient, and the binary one if present multiplies it by $1/2$.

Every one of these differentials has integral coefficients at $q$ and zero integral from $0$ to $t(P_0)$ at the original marking. The proofs of §6 just cited and [the split pole theorem](R2119-the-split-reference-cubic-support-bound-at-every-original-pole.md) apply to all these translates: the point space tested is unchanged because the physical $p$-projection is applied **after** the translate. No finite nonvanishing hypothesis from those papers is used. In particular one works in the coefficient-stable space of all such projected rows, where evaluation is torsion and the formal logarithm on the good disk is zero.

The retained $3$-line is still an eigenline for translation by $N/3$ of eigenvalue $\zeta_3$; all the other operators commute with it. Thus the indices of $\sum_{j\ge1}b_jt^j\,dt/t$ satisfy $j\equiv1\bmod3$. After dividing the integral by $t$, the noninitial terms have valuations at least $3d_q/N$: the first possible index is four, and for $j\ge7$ one has $v_q(j)\le(j-1)/(q-1)\le (j-4)d_q/N$ since $d_q/N\ge1/6$. Therefore with $a_q=\lceil d_q/(hp)\rceil$,
$$
                     v_q\big(\operatorname{tr}_R(BP s)\big)
                                           \ge a_q\quad(s\in G).  \tag{6}
$$
Rounding is justified since (5) lies in $\mathbf Q(\zeta_p,\zeta_{p-\epsilon})$, unramified at $q$.

## 2. Twice the valuation on the overlap

Normalize $T$ by an affine change preserving the cusp to the torus fixing $\pm\sqrt D$, for one fixed nonsquare $D\bmod p$ used for all poles. This only relabels $s$ and rescales the nonzero frequency $b$. The reflection $r=\operatorname{diag}(-1,1)$ preserves $T$ and interchanges $b,-b$. The character of $R$ is invariant under inversion of group elements by the finite character formulas, in either case. Thus applying inversion linearly to a group algebra expression does not change its trace. In particular
$$
 \operatorname{tr}_R(s^{-1}PB)
       =\operatorname{tr}_R(P_{U_p,-b}P s)
       =\operatorname{tr}_R(BP r s r^{-1}).
$$
The first step reverses the order of multiplication **without** conjugating the scalars. Both factors on the right of the following identity therefore satisfy (6):
$$
 \operatorname{tr}_R(BP)
     =\frac{\dim R}{|G|}\sum_{s\in G}
              \operatorname{tr}_R(BP s)\operatorname{tr}_R(s^{-1}PB).
$$
This is the matrix-coefficient orthogonality identity for the irreducible $R$ applied to $BP,PB$, using $P^2=P$, $B^2=B$. Since $q\nmid |G|$, it gives
$$
                          v_q(\operatorname{tr}_R(BP))\ge2a_q.    \tag{7}
$$
This argument obtains both factors at the **same** place. Taking the formal integral only on the original diagonal coefficient would lose a factor of two.

## 3. One norm for all poles

Let $\mathcal S$ be the **whole** exact-order character orbit, including both cubic restrictions, of size $s_0$. For the fixed normalized torus put
$$
          C_{\theta,b}=p(p+1)\operatorname{tr}_{R_\theta}(P_{U_p,b}P),
                 \quad \theta\in\mathcal S,\quad b\in\mathbf F_p^\times .
$$
These are algebraic integers by the projector character formulas. They are nonnegative real numbers by orthogonal projection, and are all nonzero: they form a single orbit as indexed values by independence of the $p$-th and $(p-\epsilon)$-th roots of unity, and some value is nonzero by the overlap estimate in the rotation-independent theorem. The same orbit description with repetitions makes their product a positive rational integer $I$.

For each pole (7) holds at its frequency $b$ for the entire prescribed half. Since $R_\theta\simeq R_{\theta^{-1}}$ it holds for all $\mathcal S$ at that same place. Also $C_{\theta,-b}=C_{\theta,b}$ by the reflection. Hence
$$
                        v_q(I)\ge 4s_0 a_q .
$$

For fixed $\theta$ the sum of the nontrivial additive projectors is at most the identity, and $P$ has rank one. The arithmetic-geometric mean inequality gives
$$
           I\le \left(\frac{p(p+1)}{p-1}\right)^{(p-1)s_0}.
$$
Comparison proves (2). Add the archimedean term for (3). Taking just one pole in (2) gives (4), since $p(p+1)/(p-1)<2p-1$ for $p>37$. The divisibility by any other exceptional prime follows by the same Tate argument applied to that prime.

This controls all pole orders together even in the remaining factorization ranges of the two unit-coefficient results. It does not rule out a single first-layer pole of bounded normalized depth.
