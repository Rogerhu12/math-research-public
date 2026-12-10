# A primitive rank jump on a fixed modular Jacobian over a quadratic field

Start with the cusp and residue hypotheses of the [cuspidal Tate pairing theorem](R2119-a-cuspidal-tate-pairing-and-mordell-weil-ranks-on-the-actual-full-level-twist.md). Keep $p,E,K,g,j$, the rational point $P$ on $X_E(p)$, and the detected point $Z_m=f_m([gP]-[P])$, where $b=(p+1)/2,\ m=(p+1)/\gcd(j,p+1)$, and $f_m=b e_m$ with $e_m$ the rational exact-order projector on the signed norm-one group. In particular $Z_m$ is nonzero modulo $p$ and torsion even after trivializing over the signed level field and adjoining all standard Jacobian $p$-power torsion. Write $F_{\rm pr}=\mathbf Q(\mathbf P E[p])$, $F_0=\mathbf Q(\mu_p)$, and $k_p$ for the quadratic subfield of $F_0$.

There is a **fixed** Jacobian $J_{\rm sc}(p)$ over $k_p=\mathbf Q(\sqrt{(-1)^{(p-1)/2}p})$, independent of $E,K,F_{\rm pr}$. Put $K'=Kk_p$, $H=\operatorname{Gal}(F_{\rm pr}/K')$. This is the signed norm-one group, cyclic of order $b$. For $d\mid b$ write $B_d=F_{\rm pr}^{H^d}$, so $B_d/K'$ is cyclic of degree $d$. Then

$$
  \sum_{d\mid m}\mu(m/d)\operatorname{rank} J_{\rm sc}(p)(B_d)
                         \ \ge\ (p-1)\varphi(m).

$$
The left side measures the primitive relative Mordell--Weil rank in the cyclic layer, removing all contributions from proper intermediate fields. The indicated point on $J_{\rm sc}(p)(B_m)$ is primitive modulo $p$ and torsion; its trace to every proper intermediate field of $B_m/K'$ is exactly zero. For $m>2$, $B_m/k_p$ is dihedral of order $2m$. For every reflection $s$ let $B_d^s$ denote its fixed field in $B_d$. Then

$$
  \sum_{d\mid m}\mu(m/d)\operatorname{rank} J_{\rm sc}(p)(B_d^s)
                         \ \ge\ \tfrac12(p-1)\varphi(m).

$$

For the certified upper cubic $p=131$ branches (actual $K$ inert at $787$, or inert at $523$ with $v_{523}(j(E))\ge0$), one has $k_p=\mathbf Q(\sqrt{-131})$, $m=33$ or $66$, and $\varphi(m)=20$ in every certified row. Thus the same **fixed** quadratic-base Jacobian has primitive rank at least 2600 in the indicated cyclic layer and at least 1300 in each indicated reflection subfield. The degree of $B_m/\mathbf Q$ is $4m$, that of $B_m^s/\mathbf Q$ is $2m$. These are necessary conditions on fields cut out by the original projective representation.

## Descent by the central scalars

In the usual full modular function field over $\mathbf Q(j)$, the algebraic constants are $F_0$ and the arithmetic basis-change group is $\mathrm{GL}_2(\mathbf F_p)/\{\pm I\}$. Let $Z=\mathbf F_p^\times/\{\pm1\}$ act through its central scalar matrices. On the constants the action is by the determinant, and $a\mapsto a^2$ identifies $Z$ with $\operatorname{Gal}(F_0/k_p)$. Thus the fixed function field has constants $k_p$, and extending constants back to $F_0$ recovers the original function field: the two fields have compositum of degree $|Z|$ over its $Z$-fixed subfield, by the faithful action on $F_0$. Let $X_{\rm sc}(p)$ be its smooth projective curve. Its base change is $X(p)_{F_0}$. The geometric deck group $D=\mathrm{PSL}_2(\mathbf F_p)$ commutes with every scalar; it descends as a group of $k_p$-automorphisms of $X_{\rm sc}(p)$. Set $J_{\rm sc}(p)=\operatorname{Jac}(X_{\rm sc}(p))$.

For the actual representation, the determinant image of the scalar subgroup consists of the squares, giving $F_{\rm pr}\cap F_0=k_p$. The signed level field $F=\mathbf Q(E[p])^{\{\pm I\}}$ is $F_{\rm pr}F_0$: the two fixed groups (scalars and determinant kernel in the signed normalizer) have trivial intersection. The Cartan field $K$ is unramified at $p$, so $K\ne k_p$. The projective normalizer over $\mathbf Q$ is dihedral with rotation group of order $p+1$. Its rotation elements of square determinant are exactly those represented by norm-one matrices, up to sign after scaling to determinant one. They constitute $H$ of order $b$. The subgroup over $k_p$ also contains a reflection (for instance an exterior sign inertia element of determinant one) and acts on $H$ by inversion. This gives the asserted cyclic and dihedral descriptions and their degrees.

## The point and its exact tracing relations

Fix a basis $\alpha:\mathbf F_p^2\to E[p]$ over the full division field. On the coarse modular curve its simultaneous sign does not change the point, so $P_0=(E,\alpha)$ is defined over the signed field. Use the **left** geometric action $d_A(E',\beta)=(E',\beta A^{-1})$, which satisfies $d_A d_B=d_{AB}$; make the same convention on the original twist with the source $E[p]$. Write the residual matrix in the basis $\alpha$, so $\sigma\alpha=\alpha\rho(\sigma)$. On the determinant-one subgroup the Galois action on $P_0$ therefore equals $d_{\rho(\sigma)^{-1}}P_0$. On a scalar $aI$, the Galois change of the chosen Weil pairing is $a^2$ and the frame changes to $\alpha a$, precisely the scalar arithmetic descent above. Thus $P_0$ yields a point $P_{\rm sc}\in X_{\rm sc}(p)(F_{\rm pr})$: actual Galois elements acting as scalars on the mark precisely perform the semilinear descent action on standard functions. Equivalently, use the corresponding point on the fixed function-field model, where all scalar-invariant functions have $F_{\rm pr}$-values at that mark. All statements can be verified after the common base change to $F=F_{\rm pr}F_0$.

On the cyclic group $H$ one has exactly $\tau_h P_{\rm sc}=d_{h^{-1}}P_{\rm sc}$ in this convention. To check this, any $h\in H$ has a norm-one lift to $\mathrm{SL}_2(\mathbf F_p)$; the Galois element on $F$ with that signed image fixes $F_0$, so on the standard curve it changes only the marked basis by that lift. Descending to $F_{\rm pr}$ gives the assertion. Since the deck actions commute with base-field Galois over $k_p$, the same assertion holds on

$$
                 Y=f_m([gP_{\rm sc}]-[P_{\rm sc}]).

$$
Here $g$ means the left deck transformation $d_g$ in the transported basis. The comparison map sends a point $(E',f:E[p]\to E'[p])$ to $(E',f\alpha)$, so transports the left deck transformation on the original source to precisely the corresponding $d_A$ on the standard mark. Over $F$ the displayed $Y$ is therefore exactly the image of $Z_m$. If $Z_m$ was initially written using right precomposition by $g$, replace the matrix $g$ throughout by $g^{-1}$; this is one simultaneous relabeling, not a change of the Galois action. In particular it is nonzero modulo $p$ and torsion over $F$.

On the image of $f_m$, every element of $H^m$ acts identically and the norm of every nonidentity subgroup of $H/H^m$ acts as zero. These are equalities of integral group-ring operators after multiplying by the already included factor $b$, since they hold in every character over $\mathbf Q$ and the integral group ring is torsion-free. This shows actual descent of $Y$ to $B_m$ and actual vanishing of its intermediate traces. Primitivity over the larger field $F$ implies primitivity in $J_{\rm sc}(p)(B_m)$.

Let $W$ be the $\mathbf Q$-span of all $D$-translates of $Y$ in $J_{\rm sc}(p)(B_m)\otimes\mathbf Q$. Write $\tau$ for a generator of $\operatorname{Gal}(B_m/K')$. Since the $\tau$-action on $Y$ has only primitive order-$m$ deck characters and $\tau$ commutes with $D$, one has $\Phi_m(\tau)W=0$. Moreover $\tau Y=d_{h^{-1}}Y$ for a corresponding $h\in H$, so $\tau W\subset W$. Consequently $W\ne0$ is a $\mathbf Q(\zeta_m)$-linear $D$-module. Its $D$-action is nontrivial: otherwise $gY=Y$, contradicting $(1+\cdots+g^{t-1})Y=0$ and the infinite order of $Y$, where $t=|g|$. A nontrivial $D$-action contains a nontrivial order-$p$ operator because the elementary unipotents generate $D$. Its minimal polynomial over $\mathbf Q(\zeta_m)$ contains $\Phi_p$, irreducible there since $p\nmid m$ and $\varphi(pm)=\varphi(p)\varphi(m)$. Thus the primitive cyclic component of $J_{\rm sc}(p)(B_m)\otimes\mathbf Q$ has dimension at least $(p-1)\varphi(m)$. Möbius inversion on the cyclic tower gives exactly the first left-hand expression.

For any reflection $s$, this full primitive component is stable under $s$ since inversion preserves the exact-order projector. When $m>2$, the operator $\tau-\tau^{-1}$ is invertible on it and interchanges its two $s$-signs. Its $s$-invariants thus have half its dimension. Taking $s$-invariants on each rational cyclic summand and applying the same Möbius inversion gives the second inequality. These rank statements do not supply an upper bound on the primitive Mordell--Weil ranks over varying original dihedral fields.


The standard marked curve and its basis-change descent are the full-level moduli model; see Cais--Conrad, [§2 and Appendix A](https://math.stanford.edu/~conrad/papers/J5final.pdf). The scalar fixed-field construction and the original-field rank and trace assertions above are proved here. The 131 coverage and the original input parameters are [recorded in the complete residue consumer](R2119-an-ordinary-plane-detected-at-787-for-every-upper-cubic-131-fiber.md); no additional residue computations are used.
