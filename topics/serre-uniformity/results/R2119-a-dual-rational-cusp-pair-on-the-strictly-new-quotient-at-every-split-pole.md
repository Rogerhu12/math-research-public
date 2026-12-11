# Two rational cusps on opposite sides of the new quotient

Keep all notation, signs and hypotheses of [the extra-layer theorem](R2119-the-entire-extra-cuspidal-layer-at-each-split-denominator-prime.md). In particular
$$
 C=b(Z_\infty-Z_0),\quad D=p^a C,\quad h=(p-1)/2,\quad
 F:J_Y\longrightarrow B=J_Y/\pi^*J_0(q).
$$
Identify Jacobians with their duals using the canonical polarizations. Use the Tate evaluation convention in which a function with divisor $mD'$ evaluates the pairing against $D'$ modulo $m$-th powers.

**Claim.** The point $D$ belongs both to $\pi^*J_0(q)$ and to $F^\vee B^\vee[p]$. Write $F^\vee d=D$ and $\bar C=F C$. Then $\bar C,d$ are rational points of exact order $p$ on $B,B^\vee$ respectively and
$$
                 \delta^B_{d,p}(\bar C)=[q]^{12 b h}.
$$
With the inverse convention all exponents change sign. The detection of every actual line difference in the extra-layer theorem is by this same $d$. In particular $d$ restricts nontrivially to the dual of the abelian subvariety spanned by the actual Hecke images up to torsion.

**Proof.** The inclusion in the embedded dual and the order of $D$ were proved in Section 4 of the extra-layer theorem. Since $\pi^*((\infty)-(0))=p(Z_\infty-Z_0)$, even $p C$ lies in the classical subvariety. Thus $p\bar C=0$ and $D$ belongs to that subvariety. Functoriality gives for any extension $K$ of $\mathbf Q$ and $z\in J_Y(K)$
$$
     \delta_{d,p}^B(Fz)=\delta_{D,p}^{J_Y}(z)
     =\delta_{C,p^{a+1}}^{J_Y}(z)\pmod {K^{\times p}} .
$$
Both right-hand tests use $u=q^{12}\Delta(qz)/\Delta(z)$.

At a cusp of $Y$ choose a uniformizer over its residue field. Replace $u$ by its leading coefficient in this uniformizer. This gives the evaluation on a divisor meeting the support modulo $p^{a+1}$-th powers: changing the uniformizer multiplies the coefficient by such a power, and moving the divisor by a function gives the same class by tame-symbol reciprocity (signs are odd powers). On $X_0(q)$ the leading coefficients at infinity and zero are $q^{12}$ and $1$, using the parameter at infinity and its pullback under $w_q$, since $w_q^*u=q^{12}/u$. Passing upstairs multiplies each by a $(q-1)$-st power of a parameter coefficient. To see that the extra factor of $p$ causes no error, use the actual parameter at a cusp of the marked curve. After adjoining the $p$-th roots of unity the Tate parameter downstairs has a $p$-th root at the cusp upstairs: on the full projective $p$-level cover it is the usual Tate parameter to exponent $1/p$, and the map to the normalizer quotient is unramified there with split cusp after adjoining $\zeta_p$. Equivalently the stabilizer of a full projective cusp in the normalizer over the cyclotomic field is trivial, since the cusp inertia group has order $p$. At zero one uses the lift of $w_q$ transporting the marking. The field extension adjoining $\zeta_p$ has degree prime to $p$ over each residue field, so the coefficient is a $p$-th power already there. Taking norms gives
$$
             \delta_{C,p^{a+1}}^{J_Y}(C)=[q]^{12 b h}.
$$
Its order over $\mathbf Q$ is $p^{a+1}$ by the $q$-valuation. The mod-$p$ assertion follows and proves the exact order of $\bar C$.

For the last restriction assertion take the smallest rational abelian subvariety containing the Hecke span up to torsion. In the quotient by it, the actual augmentation maps into torsion. On the Eisenstein localization its reduction contributes no copy of the simple augmentation by exactly the cyclic Frobenius test of the extra-layer theorem, which applies to every Hecke quotient. More explicitly the equivariant map to that localized torsion vanishes: the same generator acts with $g-1$ invertible on the source and nilpotent on the target. Thus in the localized $p$-adic group the differences lift from the subvariety by left exactness of rational points and flatness of completion on finitely generated groups. If the restriction of $d$ were zero, functoriality would annihilate their pairing, contrary to detection. Here the Hecke span and its localization can use just the commutative good operators, with the subvariety defined as the identity component of the Zariski closure of the span of the actual differences and their conjugates.

**Local depth.** At $p$, $\log(q)$ has valuation $a$, and the logarithm identifies $1+p\mathbf Z_p$ with $p\mathbf Z_p$. The displayed higher pairing has order exactly $p^2$ in $\mathbf Q_p^\times/\mathbf Q_p^{\times p^{a+1}}$, and order $p$ after reduction to exponent $p^a$. In particular the new mod-$p$ pairing at the two rational cusps is locally nonzero precisely for $a=1$. Its global nonvanishing persists for all $a$. None of this bounds the number of true poles or their depths.
