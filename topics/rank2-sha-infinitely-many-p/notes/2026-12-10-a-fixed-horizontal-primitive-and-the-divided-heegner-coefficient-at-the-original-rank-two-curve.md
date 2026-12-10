# A fixed horizontal primitive and the divided Heegner coefficient at the original rank-two curve

Let $C:y^2=x^3+225$ and $R:y^2=x^3+5625$ with their marked CM actions by $K=\mathbf Q(\sqrt{-3})$. For sufficiently large $p\equiv-1\bmod360$ keep the character $b_A=[\psi_A^c/\psi_A\bmod p]$, the marked coefficient prime, and the fixed old test maps of the [conductor-one tangent calculation](2026-12-10-the-primitive-reference-heegner-point-and-the-first-tangent-of-the-inert-conductor-one-orbit.md). Put $e=p+1$. The local residue measures $p$-divisibility of the actual Gross--Zagier point of $C$ after dividing it once. We express it both through one Hecke polynomial and through one sequence of algebraic numbers attached to a single characteristic-zero differential. In particular the second description uses the same sequence as $p$ varies.

Take the fixed base CM point $x$ of conductor zero on the neat old Shimura curve, its algebraic tangent $v$, and the old collection of labeled points $x_a$. Choose the coherent fixed old angular character $\epsilon$ at $x$ as in the tangent comparison. Changing all data to complex conjugates is allowed provided the coefficient prime is transported too. On the framed deformation of this object, write $g_a$ for the fixed old level change and $f$ for the rational elliptic map of $C$. The differential
$$
                      \alpha=\sum_{a}\epsilon(a)^{-1}g_a^*(f^*\omega_C)       \tag{1}
$$
is algebraic on a fixed neat cover. The local primitive with constant zero will be denoted by $G$. The coefficients in (1) are roots in $\mu_6$; they also act by genuine endomorphisms on the original elliptic curve. Thus $G$ is the elliptic logarithm of the old projected morphism based at its value at $x$. Its first derivative at $x$ is zero in characteristic zero since the angular central product includes $L(C,1)=0$. The differential is not identically zero: otherwise the projected elliptic morphism would be constant in characteristic zero, and every further nontrivial tame projection giving the known nonzero Gross--Zagier point would vanish.

Use the following horizontal parameter $z$ at $x$. In characteristic zero take the two-dimensional de Rham module of the elliptic object in the split case, or its rank-two factor for the quaternionic object. For the latter choose an auxiliary finite splitting field of the fixed quaternion algebra, a matrix idempotent after splitting, and the corresponding Morita factor. This choice and its denominators are fixed, and its good-place realization is isomorphic to the height-two local factor. At the CM center the Hodge line and its complementary CM eigenline are defined over a fixed number field. Extend a basis of these lines horizontally in the formal neighborhood for Gauss--Manin, and take the projective coordinate of the moving Hodge line, vanishing at the center. Normalize $dz(v)=1$. The normalization is possible by Kodaira--Spencer for the Shimura curve: its deformation after rigidifying old level is exactly the deformation of the Hodge line in this rank-two factor. Equivalently over $\mathbf C$ it is the period parameter on the uniformizing disk with the marked CM point and its conjugate eigenline as the two origins of the projective axes. Define the fixed numbers
$$
                         G(z)=\sum_{j\ge1} H_jz^j,\qquad H_1=0.                \tag{2}
$$
They all belong to a single number field. Formal horizontal transport with algebraic initial conditions solves the algebraic connection recursively in that field, and formal integration gives (2). The same argument applies to its conjugate at $x^\sigma$, where $\sigma$ is the arithmetic Frobenius on the fixed old data.

Let $B_C$ denote the finite marked group of the rank-zero companion $\theta(\psi_C b_C)$ of the [index theorem](2026-12-10-the-index-between-two-actual-heegner-points-on-the-same-cubic-twist-line-at-an-inert-study-prime.md). The following is an all-prime statement on the specified inert progression, outside the fixed finite exceptional set:
$$
     H_{p+2}\ \text{is integral at the marked place},\qquad
     \overline H_{p+2}\ne0
         \quad\Longleftrightarrow\quad
     v_{\rm MW}(P_C)=1
         \quad\Longleftrightarrow\quad \operatorname{length} B_C=2.           \tag{3}
$$
A nonzero residue gives $\mathrm{Sha}(C/\mathbf Q)[p^\infty]=0$ by the comparison for the original signed ideal. Neither nonvanishing of $P_C$ in characteristic zero nor nonvanishing of $H_{p+2}$ as a number suffices in (3).

## An integral tame parameter for the entire orbit

Work over the completed unramified integer ring $W$ at the chosen place and first at $x^\sigma$, the lift of the common special fiber of the first neighbors. It is a conductor-zero canonical lift with its conjugate CM type. Use the framed deformation disk of its height-two $p$-divisible group. Its action by the Teichmüller units $\mu_{p^2-1}$ in $\mathcal O_{K,p}^\times$ fixes the canonical lift. It comes from changing the identification on the special fiber in the universal deformation functor. The scalar $\mu_{p-1}$ acts trivially because a scalar acts on every deformation.

This action gives precisely the orbit of the actual neighboring deformations. In the conductor-zero source the full $\mathcal O_{K,p}$ acts on the canonical $p$-divisible group. A Teichmüller unit $a$ carries any one of its lines of order $p$ to the corresponding rotated line. Its action induces an isomorphism of the two quotient deformations, and its change of framing on the quotient special fiber is $F a F^{-1}$ in the isocrystal, with $F$ the relative Frobenius. Thus at the target the induced $\mu_{p^2-1}$ action is transported by $a\mapsto a^p$. This exchanges the two reciprocal projective characters. It also shows why one cannot simply transport the character at the source without the Frobenius twist. The old markings are prime to $p$ and are held in the common framed deformation throughout this argument.

Write $T_p$ for the resulting projective tame group of order $e$. Its action on the tangent at the canonical lift is by a character $\rho$, with reduction given by the actual inertia action on the first graded piece. One direct proof is to evaluate any local coordinate at a chosen first neighbor and use the local uniformizer property and the transitivity just proved. The tangent at the closed point must transform by the same faithful character as that uniformizer modulo its square. Lifting this order-$e$ character to $W$ gives its unique Teichmüller lift, also the character on the generic tangent at the fixed lift. Label the group by the neighbors, with this convention for $\rho$. An integral parameter $u$ satisfying $t^*u=\rho(t)u$ exactly is obtained by starting with an integral parameter vanishing at $x^\sigma$ and averaging $\rho(t)^{-1}t^*$ over $T_p$. Its linear term is still a unit. Normalize the initial parameter to be dual to $v^\sigma$; the averaging preserves this normalization. Write $u_0$ for its value on one chosen first neighbor. All the others have values $\rho(t)u_0$, and
$$
                        u_0^e=p\eta,\qquad \eta\in W^\times.                 \tag{4}
$$
Indeed $u_0$ is a uniformizer of the tame extension of degree $e$ and its $e$th power is inertia invariant. The same parameter transports to every old marking. The [fixed Waldspurger selections](2026-12-10-the-two-fixed-waldspurger-values-in-the-first-differential-of-the-actual-heegner-parametrizations.md) give the same transported old character for the angular test and the point. The inverse convention for the arithmetic reciprocity map only exchanges the two projectors; the coefficient conjugation comparison on the marked prime is the same as for the first tangent.

The characteristic-zero horizontal parameter $z^\sigma$ is an eigenparameter for this action, too. To see this, the horizontal trivialization in the completed disk is uniquely determined by its value at the CM center. The crystal of the height-two group is its rank-two de Rham factor with Gauss--Manin connection. Changing the frame acts on the horizontal trivialization through its action on the fiber at the center and carries the Hodge filtration to the new filtration. On the two CM eigenlines this finite group acts diagonally. Their projective coordinate therefore transforms by a scalar; its differential is nonzero, so that scalar is $\rho$. This is the local germ description of the equivariant étale crystalline period map of [Gross--Hopkins, Theorem 1](https://arxiv.org/pdf/math/9401220). Identifying the crystalline and Gauss--Manin descriptions uses the Dieudonné crystal of the universal abelian scheme (or its Morita factor); evaluating at the canonical lift identifies its Hodge and complementary CM lines with the same two de Rham lines used in (2). It follows in the characteristic-zero *formal* disk that
$$
         z^\sigma(u)=c u+u^{e+1} B(u^e),\qquad c\in W^\times.                \tag{5}
$$
With the matching tangent normalization $c=1$. The coefficients of $B$ may have denominators. We will use (5) only for a Taylor coefficient, with no evaluation of the horizontal coordinate at the boundary of its integrality disk.

## Fourier projection and the second digit

Write $G^\sigma(u)=\sum d_nu^n$ in the integral coordinate. The differential in (1) extends over $W$ on this smooth disk for every retained $p$. Thus $n d_n\in W$ for all $n\ge1$. In particular the expansion converges at $u_0$, where it is the local formal elliptic logarithm. The reduction of the old angular projector is coordinated with the moving character as in the tangent comparison. Up to the fixed old unit normalization, the actual projected formal logarithm is consequently
$$
 \frac{\log_C P_C}{e u_0}
        =\sum_{j\ge0}d_{1+je}(p\eta)^j.                                    \tag{6}
$$
Here $\log_C P_C$ means the local evaluation using the CM coefficient embedding selected by the actual nonzero reference first tangent; conjugate the external coefficients simultaneously if necessary. At the marked inert prime this change preserves valuations. The isomorphism between the original curves over the fixed cubic twist field respects the local CM actions and scales the invariant differential by a unit away from $3,5$.

The constant $d_1$ in (6) is exactly zero. The $j=1$ denominator $p+2$ is a unit. For $j=2$ the denominator $2p+3$ is a unit. For every $j\ge3$ and $p>5$, $1+j(p+1)<p^{j-1}$, so $v_p(1+je)\le j-2$. Every term with $j\ge2$ is therefore in $p^2W$. In (5) only the linear and the $(e+1)$st term of (2) can contribute to the coefficient of $u^{e+1}$. The former has zero coefficient in (2), so $d_{e+1}=c^{e+1}\sigma H_{e+1}$. We obtain
$$
    \frac{\log_C P_C}{e p u_0}
           \equiv \eta c^{p+2}\,\sigma H_{p+2}\pmod p                       \tag{7}
$$
with a common old unit if probability projectors are used. All identifications involve bounded old data and the same moving prime. In particular the fixed number-field embedding selected by $\sigma$ preserves the $p$-adic valuation.

For the actual point of the reference curve (6) has unit constant term by the first tangent theorem and its remaining terms are divisible by $p$. Thus $v_p(\log_R P_R)=1/e$. There is an equality $P_C=k_p\iota P_R$ in the marked coefficient line by the index theorem; if external coefficient conjugation was used then the scalar is $\bar k_p$, of the same marked valuation. Transporting the logarithm through the fixed cubic isomorphism gives $v_p(\log_C P_C)=1/e+v_p(k_p)$. The absolute index theorem identifies $v_p(k_p)$ with both $v_{\rm MW}(P_C)$ and $\tfrac12\operatorname{length} B_C$. This proves (3) and shows why the stronger local test reads the specified Mordell--Weil index.

## Computing the same residue using the algebraic Hecke correspondence

One can also compute (7) without passing to horizontal coordinates. Take an algebraic parameter $X$ at $x^\sigma$ dual to its chosen tangent, integral at all retained primes, and write $X_t$ for its value at each first neighbor. The polynomial
$$
      \mathcal P(X)=\prod_{t\in T_p}(X-X_t)=X^e+pA(X),\qquad
                  A(X)\in W[X],\quad A(0)\in W^\times                         \tag{8}
$$
comes from the entire $T_p$ Hecke fiber at the fixed source and fixed old marking. It is Eisenstein: the $X_t$ are conjugate uniformizers and have distinct first residues after division by one of them. All non-leading coefficients have positive integral valuation and the constant term has valuation one. Put $D(X)=A(X)/A(0)$. The integral change $w=X/D(X)^{1/e}$ has derivative one and takes the first orbit to the $e$ roots of $w^e=-pA(0)$. Choosing $w_0$ at the chosen neighbor once again yields the labeled values $\rho(t)w_0$; equality follows from their first residues because all resulting ratios are $e$th roots of unity.

Let $\alpha=g(X)\,dX$ denote the differential (1) at the conjugate center, with all markings transported. Lagrange inversion in $X=wD(X)^{1/e}$ gives
$$
                   [w^n]G(X(w))
                =\frac1n[X^{n-1}]g(X)D(X)^{n/e}.                            \tag{9}
$$
In fact $g(X)=O(X^3)$. For this fixed vanishing order, act by a diagonal global unit $\zeta\in\mu_6$ on the old level. Identifying the old labels after rotation acts on the local CM deformation tangent by a character of order three. Since the matched old character of the elliptic map is the one which admits the linear term (the reference fixed angular selection), its image parameter and the input tangent transform by the same cubic character. Equivalently the fixed $\mu_3$ average defining (1) on old labels selects precisely the powers congruent to $1\bmod3$ in the horizontal coordinate. This assertion uses the coherent extremal-weight projection in (1), regardless of the vanishing of the central value for $C$. Consequently the vanishing of the linear coefficient makes the primitive start in degree at least four in every regular parameter.

In (9) for $n=p+2$, one has $n/e\equiv 2-p\bmod p^2$. Through degree $p+1$ the reduction of $D^{n/e}$ equals that of $D^2 D^{-p}$: exponents congruent modulo $p^2$ in $\mathbf Z_p$ give identical reductions through degrees $<p^2$ for an integral series of constant term one. The difference of $D^{-p}$ from one starts in degree $p$ modulo $p$. Because $g(X)$ starts in degree three, this difference does not enter the requested coefficient. Thus (3) also has the denominator-free test
$$
       v_{\rm MW}(P_C)=1
                   \quad\Longleftrightarrow\quad
                  [X^{p+1}]\,\overline{g(X)}\,\overline{D(X)}^{\,2}\ne0.     \tag{10}
$$
The factors suppressed in passing from (9) to (10) are $1/(p+2)$, the unit $-A(0)$ and the uniformizer scale. Formula (8) needs the Hecke polynomial one digit beyond its reduction $X^{p+1}$. Formula (2) instead uses one fixed modular differential and one fixed Gauss--Manin parameter. The arguments establish the equality of the tests for each sufficiently large prime in the specified progression; they do not establish the distribution of their nonzero residues.
