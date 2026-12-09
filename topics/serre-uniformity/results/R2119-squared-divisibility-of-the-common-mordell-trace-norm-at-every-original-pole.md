# Squared local divisibility at every actual pole of a rank-zero Mordell target

Let $E/\mathbf Q$, the attained prime $p>37$, $J=j(E)$, the row $s$, $m=dp$ and its specified rational elliptic curve $B_s=A_{sJ^e}^{(\delta)}$ be as in the [two rational Mordell targets theorem](R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md). Assume $\operatorname{rank}B_s(\mathbf Q)=0$. Let $D_J$ be the positive reduced denominator. Keep the mother's positive real-cyclotomic integer

$$
 T_a=p(p+1)\operatorname{tr}(e_a e_C),\qquad
 {\cal N}=\big|N_{\mathbf Q(\zeta_p)^+/\mathbf Q}T_a\big|,\qquad
 L(p)=\tfrac12p(p-1)\log\frac{p(p+1)}{p-1}.

$$
Then

$$
                    D_J^2\mid {\cal N}^{\,p},\qquad
                       \log D_J\le \tfrac12 L(p).                 \tag{1}

$$
Here ${\cal N}$ is one integer for *all* poles; the square on the left is additional to the previously proved first-power divisibility. For integral $J$ this divisibility is vacuous. If $D_J>1$ and $N$ is a product of attained prime powers, the original Tate condition gives $N\mid-v_qJ$ at each pole. Thus

$$
 \frac Np \le\frac{p-1}{4}\,
       \frac{\log[p(p+1)/(p-1)]}{\log(2p-1)}<\frac{p-1}{4}.

$$
If every pole order is divisible by $6N$, the upper bound on $N/p$ becomes $(p-1)/24$. In the fixed $[J]_3$, $\delta=1,-3$ rank-zero cases this further assertion follows when $N$ is taken with primes $>37$, since there each pole order is even and divisible by three. The same numerical deductions apply to the reciprocal two-Selmer disjunction once either of its two specified ranks vanishes. No auxiliary restriction is placed on which original pole is used, its residue degree in a marking field, or the number of poles.

## 1. All the translated first coefficients at one and the same place

Write $G=\mathrm{PGL}_2(\mathbf F_p)$, let $\rho$ be the irreducible finite type of the modular quotient on the selected row at $p$, and let $V$ be its characteristic-zero representation space. It is self-dual, has dimension $p-1$ or $p+1$, and is unitary over $\mathbf C$. In the physical Tate frame at a given pole $q$ let $C\subset G$ be the actual rotation Cartan, $U$ the unipotent subgroup fixing the labeling cusp, and $a$ the nonzero first additive frequency. In a splitting field use the projectors $e_C,e_a$ as in the rational theorem. Both have rank one. Put $v=e_a f$ for the split starting vector in this local type, with the other components unchanged and the specified cubic projection at 3. The normalized first coefficient functional $\ell$ has $\ell(v)=1$ and $\ell=\ell e_a$. Thus $e_a=v\ell$ on this local copy.

For *each* $g\in G$, use the input $\rho(g)v$ before the final projection $e_C$. Translates of the split marking, followed by this projection and the original small-prime projections, are exactly the allowed modular homomorphisms in the descent of the rational Mordell targets. The finite Fourier sum forming $e_a$ may be taken on the input after using torsion on each of its individual translates; it is not required to act in the endomorphism ring of an elliptic curve. The rational rank hypothesis makes each resulting local integral zero. The true normalized first coefficient on the common Tate frame is

$$
          \ell(e_C\rho(g)v)=\operatorname{tr}(e_a e_C\rho(g)).
                                                                    \tag{2}

$$
All the translated differentials have integral expansions at $q$, because the maps were made with the full good modular model and every projector denominator divides $6p(p+1)$, prime to $q\ge 2p-1$. The translations used here act only at $p$, so the small-place character still forces every later index to be $1+dj,\ j\ge1$. The original local integration argument (including the denominators $1+dj$) applies independently to every $g$ with this *same* place, frame and valuation. In the normalization $v_q(q)=1$, it gives

$$
       v_q\bigl(\operatorname{tr}(e_a e_C\rho(g))\bigr)
                    \ \ge\ u,\qquad
                     u=(-v_q J)/p\in\mathbf Z_{>0}.              \tag{3}

$$
Elements $g$ in (2) may be arbitrary geometric changes of the input marking: the final projection and its Galois character remain fixed. This argument imposes no assumption that those elements occur in a decomposition group.

## 2. Integral Schur inversion and the reflection at the cusp

Fix a $q$-adic splitting field with valuation ring $\mathcal O$ containing the needed roots of unity, and let $R=\sum_{g\in G}\mathcal O\,\rho(g)\subset\operatorname{End}(V)$. It is a ring, and traces of its elements are integral because each $\rho(g)$ has finite order. In the absolutely irreducible representation, matrix coefficient orthogonality gives for every endomorphism $A$

$$
      A=\frac{\dim V}{|G|}\sum_{g\in G}
                  \operatorname{tr}\big(A\rho(g^{-1})\big)\rho(g).
                                                                    \tag{4}

$$
Indeed the matrix-entry identity follows by averaging a matrix unit under conjugation, whose average is its trace times $1/\dim V$. No simple reduction property of $V$ modulo $q$ is needed. Since $q>p+1$ and $|G|=p(p-1)(p+1)$, (3) and (4) imply

$$
                          e_a e_C\in q^u R.

$$

Let $B$ be the Borel subgroup stabilizing the cusp of $U$. The group $C$ acts simply transitively on the projective lines. Its normalizer has order $2(p+1)$, so its stabilizer of this line has order two; denote the nonidentity element by $w$. In the affine group $B$ any nonidentity involution has slope $-1$, since the translation subgroup has odd order $p$. Therefore $w e_C w^{-1}=e_C$ and $w e_a w^{-1}=e_{-a}$. This supplies $e_{-a}e_C\in q^uR$ at the *same* $q$-adic place.

Self-duality gives an invariant nondegenerate bilinear form in characteristic zero, and its transpose on endomorphisms sends $\rho(g)$ to $\rho(g^{-1})$ and fixes scalars, including $\zeta_p$. It preserves $R$ and its reversal sends $e_{-a}e_C$ to $e_C e_a$. This does not require an integral perfect bilinear form: stability of the group span under the reversing map already suffices. Hence $e_C e_a\in q^uR$ as well. Their product $e_a e_C e_a$ lies in $q^{2u}R$. Its trace equals $\operatorname{tr}(e_a e_C)$ by idempotence. We have proved $v_q(T_a)\ge2u$. In particular the second copy of the valuation does not require arithmetic conjugation to fix the chosen place, including at split poles $q=1\bmod p$.

Changing the Tate frame at any pole acts by affine relabeling of the unipotent parameter, so the integer norm is the same ${\cal N}$ for all $q\mid D_J$. Since $T_a$ is everywhere integral and $q\ne p$, its rational norm has $v_q({\cal N})\ge2u$. This proves the divisibility in (1). The previously proved trace sum $\sum_{a\ne0}T_a\le p(p+1)$ gives $p\log{\cal N}\le L(p)$ by arithmetic-geometric means, proving the height assertion at all finite places.

The reflection is also responsible for why the two rank-one products can be compared at a single place. Knowing only the scalar estimate for $\operatorname{tr}(e_a e_C)$ does not give the operator divisibility (4); it is the freedom to translate the input on this same target that gives the entire set of coefficients (3).
