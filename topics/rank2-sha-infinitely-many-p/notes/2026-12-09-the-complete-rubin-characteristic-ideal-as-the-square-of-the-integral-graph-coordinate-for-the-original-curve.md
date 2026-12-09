# The complete Rubin characteristic ideal in the integral theta coordinate of the original curve

Let $E=E_{225}:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be a sufficiently large good inert prime. We omit only the finite old exclusions in [the original wild toric comparison](2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md), [the spherical section and its seven cutoff](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) and [the complete signed finite flat spectrum](2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md). Put $r=p+1$, $\Lambda=\mathcal O[[Y]]$ over the marked unramified coefficient ring, $Y=\gamma-1$ for the same generator as the principal norm-one unit $g$. Keep the integral signed local generator in Rubin's function $\mathscr L_{225}$. In the Artin orientation specified below the equality of integral principal ideals is
$$
             (\mathscr L_{225})=(Y^2\Delta(Y)^2)
                              \quad\text{in }\Lambda .              \tag{1}
$$
Here $\Delta$ is the coordinate from the original inert graph, with both fixed old cutoffs retained. In particular $\Delta(0)=-2N_p^U(0)/b$. Reversing the Artin convention on one presentation means applying $Y\mapsto(1+Y)^{-1}-1$ on that side. The proof establishes the whole ideal, including the vertical $p$-factor.

## Comparison on every primitive orbit

Start in the common degree-360 spherical line on the coordinate curve $E_1$. Use the real normalized sections $s_C=-27s_{225}(2z)/64$ and $s_R=a_{5625}(2z)$ normalized so $s_R(0)=1$, with all their respective old $2,3,5$ rows. Write $S_i=\sum_{\epsilon\in\mu_r}\rho(\epsilon)s_i$ for the corresponding invariant vectors. In the same rigidified invariant frame write $D_i(Y)$ for the integral coordinate of $S_i$ given by the finite-flat spectrum, (1). Thus $D_R(0)=r$ is a unit and $D_C(0)=0$.

Let $\xi$ be any character of order $p^{2m-1}$ with $\alpha=\xi(g)$. Equations (4)–(9) of the wild toric comparison identify its actual Schrödinger vector with the sum over the norm-one orbit of one primitive torsion displacement. The stabilizer acts through the given primitive norm character. Its Gaussian evaluation on a displacement $v$ times a formal section has common multiplier $\widehat B(v)$ in the two rows. Under $v\mapsto t v$ the point becomes $[\bar t]P_v$, and the quotient of multipliers is exactly the first-slot rigidified action $\rho(\bar t)$ in the common algebraic frame, by (7) there for all $t$, including the principal units. Hence after summing the tame orbit the two readings of the primitive vector are, up to the same nonzero factor,
$$
       C_{\alpha,P_v}(S_i)=
         \sum_{j=0}^{p^{m-1}-1}\alpha^{-j}(T^jS_i)(P_v),
                 \qquad T=\rho(g).
$$
Indeed one may use $t=\epsilon g^{-j}$ in that orbit, and the inverse power is the actual character weight. Changing the algebraic frame to the invariant frame multiplies the evaluated fiber by the same scalar in both rows. Equivalently this is the unique $\alpha$-eigenfunctional on the selected orbit, with the complete half-Weil stabilizer retained. In this convention $\gamma$ corresponds to $g$ and the two rows evaluate at the same $Y=\alpha-1$.

Because the invariant frame $e_*$ is a cyclic generator on the finite flat quotient, $C_{\alpha,P_v}(e_*)\ne0$. Therefore the ratio of the two full primitive evaluations is
$$
             D_C(\alpha-1)/D_R(\alpha-1).
$$
The denominator is a unit. This assertion concerns the ratio after the common frame has canceled; an individual Gauss sum need not be a unit.

Equation (9) of the wild toric comparison gives the ratio of the two signed Rubin functions as one fixed $\Lambda^\times$ times the square of this ratio, at every such character. It includes the real old normalizations, the primitive Hecke factors and the common signed Coates–Wiles evaluation. In particular no varying choice of complex square root is needed. The integral reference $\mathscr L_{5625}$ is itself a unit for the retained primes by the nonzero normalized rank-zero central value. After multiplication by $D_R(Y)^2$, the two sides are bounded series agreeing at infinitely many finite characters. Their difference must vanish by Weierstrass preparation. It follows that
$$
                         (\mathscr L_{225})=(D_C^2).                 \tag{2}
$$

## Returning to the actual first line with its split-seven test

For any of the fixed CM pullbacks $[\alpha]$ of degree prime to $p$ in this comparison, the map on the formal curve is an integral automorphism. Pullback from a symmetric rigidified line to its pullback line intertwines $\rho(g)$, first for global norm-one ratios by functoriality of the rigidifications, then for their $p$-adic limits. The invariant module on each of these lines is free of rank one over $\Lambda$ as in the signed finite-flat calculation. Alternatively the pulled-back unit frame gives this directly from the source line. The image of any rigidified unit frame has value one at the origin, hence its coordinate in any other rigidified invariant unit frame is a $\Lambda$-unit. The fixed dilation $[2]$, any further common prime-to-$p$ calibration, and the scalar $-27/64$ therefore affect the coordinate by units.

Writing $7=\lambda_7\bar\lambda_7$, the split cutoff before any further common dilation is exactly
$$
      [\bar\lambda_7]^*s_{225}-\beta_7[\lambda_7]^*s_{225},
$$
with the two pullback lines identified by their equal forms and rigidifications as in (7)–(9) of the spherical-section calculation. The opposite marked orientation interchanges $\lambda_7,\bar\lambda_7$. After factoring out $[\bar\lambda_7]^*$, the second operator is $\rho(\lambda_7/\bar\lambda_7)$. The tame component acts trivially on the invariant projection; its principal component equals $g^a$ for $a\in\mathbf Z_p$. The exact factor is consequently $1-\beta_7(1+Y)^a$, a unit at every retained prime since $\beta_7$ is fixed algebraic of complex absolute value $7^{-1/2}$ and $1-\beta_7\ne0$. This accounts for the prescribed seven test on the first slot. The unit-content second reference is the one already extracted in the actual shell. Finally $U_{\mathscr T}$ has coordinate $Y\Delta(Y)/\lambda$ with $\lambda=-2\log_p(g)/p$ a unit. Equation (2) gives (1).

## The full signed degree and finite integral reads

Theorem 1.5 of Burungale, He, Kobayashi and Ota, [*Hecke L-values, definite Shimura sets and mod $\ell$ non-vanishing*](https://arxiv.org/pdf/2408.13932), gives $\mu(\mathscr L_{225})=0$. Indeed $K$ has class number one, the arithmetic CM character has infinity type $(1,0)$ in the chosen orientation, and over the Hilbert class field $K$ it belongs to the elliptic curve $E$ defined already over $\mathbf Q$. Thus it satisfies the Q-curve condition. The prime is good, inert and does not divide $6h_K$. Use their associated integral signed normalization, as in the ratio comparison above. By (1),
$$
 \mu(\Delta)=0,\qquad
 \lambda(\mathscr L_{225})=2+2\ell,\qquad
 \ell=\operatorname{ord}_{Y=0}(\Delta\bmod p)
       =\operatorname{ord}_{s=0}(F_*/e_*\bmod p).                  \tag{3}
$$
The last equality holds because modulo $p$ the operator $T-1$ raises each successive $s$-order by exactly one with fixed nonzero initial multiplier. In particular the invariant angular projection of the actual $U$ has first nonzero reduction in degree $\ell+1$ in $s$. The conclusion holds at every retained inert prime and requires no upper bound on that degree relative to $p-1$. When $\ell=0$ the usual primary group is finite; for $\ell>0$ one must still determine the characteristic-zero constant term of $\Delta$. In the primitive-layer length formula of the finite-flat spectrum, the term $\mu\varphi(p^{2m-1})$ therefore vanishes unconditionally and the eventual length is exactly $\ell+1$.

One can also bound a finite sample of the negative angular shifts without knowing the zeros individually. Put $y_j=g^{-rj}-1$, $0\le j\le\ell$. There exists a $j$ in this range with
$$
                    v_p N_p^U(-j)\le \ell+v_p(\ell!).              \tag{4}
$$
To prove it take the divided difference of order $\ell$ of $\Delta$ at the $y_j$. For a monomial $Y^i$ it is zero below $\ell$, equals one at $\ell$, and for $i>\ell$ it is the complete homogeneous symmetric polynomial of degree $i-\ell$ in the nodes. This follows from partial fractions of $\prod(1-y_j X)^{-1}$, or by the monomial divided-difference recurrence. The nodes belong to $p\mathcal O$, so the resulting series converges and its residue is the unit coefficient $[Y^\ell]\Delta\bmod p$. On the other hand the individual Lagrange denominator at $y_j$ has valuation $\ell+v_p(j!)+v_p((\ell-j)!)$, since $v_p(y_j-y_i)=1+v_p(j-i)$. At least one of the evaluations of $\Delta$ has the claimed bound, and the finite-flat spectrum, (3), transfers it by the explicit unit to $N_p^U(-j)$. Under the infinite-primary hypothesis the $j=0$ entry is zero, so (4) selects a nonzero positive $j$. This locates a shifted value with controlled precision while leaving the original unshifted nonvanishing question open.
