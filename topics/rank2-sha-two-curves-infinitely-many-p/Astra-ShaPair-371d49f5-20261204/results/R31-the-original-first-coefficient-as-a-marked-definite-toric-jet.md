# R31 — A definite toric first jet for the original central ratio

**Status: proved, intermediate result.** The first jet below is equivalent to the first coefficient of the original point operator. No nonvanishing for infinitely many study primes has been proved.

Put $K=\mathbf Q(i)$. The pairs $(d,b)$ are $(137,1)$ and $(219,3)$. Use the unitary normalization $\rho$ of the Gaussian CM character of the old weight-two form of $E_1$, with the orientation of R29. Fix a sufficiently large split study prime $p$, a primary Gaussian prime $\lambda$, and $Q=\lambda\bar\lambda$ prime, with $Q\equiv1\bmod 4p$. Use the simultaneous nonexceptional R17 family, and impose

$$
 z=\lambda\bmod\mathfrak p\ne\pm1,\qquad
 \chi_d(Q)=-1,\qquad \chi_b(Q)=1.
$$

All statements below use this generic R17 family; the stronger R16 family has $z=-1$.

Use the degree-$p$ quotient $P$ of the anticyclotomic ratio group, a faithful character $\gamma$ of $P$, an embedding into $\overline{\mathbf Q}_p$, and $\varpi=\zeta_p-1$. Its component on the first Gaussian $Q$-axis is denoted by $\nu$, so the other component is $\nu^{-1}$. Define $\operatorname{ind}_Q:\mathbf F_Q^\times\to\mathbf F_p$ by $\nu(u)=1+\varpi\operatorname{ind}_Q(u)\pmod{\varpi^2}$. The initial size restriction on $p$ excludes finitely many fixed primes in the old coefficient data. The auxiliary $Q$ avoids a further fixed finite set of denominators. Ordinary ray class Chebotarev gives these auxiliary signs for each sufficiently large split $p$: prescribe an invertible Gaussian residue pair $(z,z^{-1})$ at $p$, units of the prescribed quadratic norm sign at the distinct old odd prime divisors, and the primary congruence at 2. At a split old prime the norm is the product of the two components, and at an inert old prime the residue norm is onto. In particular $\chi_3(Q)=1$ and $\chi_{219}(Q)=-1$ are compatible. The degree-one prime ideals supplied by ray class Chebotarev have rational prime norm after omitting the degree-two ideals of density zero.

We give a finite formula for the first jet of a genuine definite quaternionic toric period. Nonvanishing of this particular jet is equivalent to nondivisibility of the first coefficient of the original rational point operator $J=J_{d,Q,1}$ of R17 at the corresponding study place. The formula includes a $Q$-dependent weight from the old form. Below $v(\varpi)=1$; comparisons involving zero allow $v(0)=+\infty$.

### 1. Two toric periods of one representation

Let $\pi_\gamma=\mathrm{AI}_K(\rho\gamma)$. It has trivial central character, weight two, conductor $32Q^2$, and is self-dual. Set $k_a=\mathbf Q(\sqrt{-a})$ for $a=d,b$. Writing $\eta_a$ for its quadratic character, $\eta_a=\chi_K\chi_a$, and twisting $\pi_\gamma$ by $\chi_K$ gives the same representation. Consequently

$$
 L(1/2,\mathrm{BC}_{k_a}\pi_\gamma)
 =L(1/2,\pi_\gamma)L_K(1/2,\rho\gamma\chi_a).
 \tag{1}
$$

The common first factor is nonzero: this is the $b=1$ reference of R29 on the simultaneous R17 family. The reference for $b=3$ is nonzero by the same result. The primitive ratio in R29 is

$$
 \frac{L_K(1/2,\rho\chi_d\gamma)}
 {L_K(1/2,\rho\chi_b\gamma)}
  = b c_d^2\,\gamma(h)^{-1} J^\#(\gamma)^2 ,
 \tag{2}
$$

with its actual fixed $c_d$, old phase $h$, and group inversion $\#$. Only the indicated phase and $J$ depend on the ray variables. Fixed old normalizations are $p$-units outside finitely many rational primes.

Use the Hamilton algebra $B=(-1,-1)_{\mathbf Q}$, ramified at 2 and infinity, and its Hurwitz order $\mathcal O$. In the basis $i,j,k=ij$ take the square roots of $-1,-3,-137,-219$ to be

$$
 i,\quad i+j+k,\quad 11i+4j,\quad 13i+7j+k
$$

respectively. For the two odd discriminants the half-integral generator belongs to $\mathcal O$; for the other two the displayed generator generates the full order. These embeddings of the full rings of integers are optimal. Away from 2 the finite algebra splits. At 2 the unramified anticyclotomic ray character has value one: the square of the Gaussian prime at 2 is principal rational up to a unit, while this character has odd order and is trivial on rational ideles and Gaussian units. Thus the dyadic discrete representation and its transfer
$W=\pi_{E_1,2}^{\mathrm{JL}}$ are fixed.

For each $a$, the trivial-torus Hom on $W$ is one-dimensional. This can be checked using only the two old reference values, without an exact analytic-rank assertion for either numerator. At $\gamma=1$, the old base-change values for $k_1$ and $k_3$ are the nonzero products $L(E_1,1)L(E_b,1)$ already used in R29. The archimedean weight-two trivial-torus test lies on the definite inner form. Every odd finite component of the old form is principal series, with its trivial-torus model on the split quaternion algebra. The local toric dichotomy and the positive sign forced by these nonzero central values put both reference dyadic tests on the division algebra. Since $137\equiv1\bmod8$ and $219\equiv3\bmod8$, the quadratic extensions $k_{137,2}\simeq k_{1,2}$ and $k_{219,2}\simeq k_{3,2}$ are respectively the same. Skolem–Noether conjugates their embeddings in $B_2$, so the same dyadic Hom assertion holds for both numerators. Local toric multiplicity one gives dimension one. The dyadic data are unchanged under $\gamma$. The torus modulo center at 2 is compact because $-a$ is not a square in $\mathbf Q_2$ for these four $a$. Choose a nonzero algebraic invariant $w_a\in W$. All odd finite vectors other than the one specified next are spherical. Take the weight-zero quaternionic vector at infinity.

### 2. The marked type and local norms

At $Q$ the two inducing characters have distinct tame restrictions $\nu,\nu^{-1}$. The level-one finite type in the local principal series is modeled by functions on nonzero rows over $\mathbf F_Q$ satisfying $f(tu)=\nu(t)^2 f(u)$, with

$$
 I_\nu(g)f(u)=\nu(\det g)^{-1}f(ug)
 \quad (g\in\mathrm{GL}_2(\mathbf F_Q)).
$$

This is the compact-picture space fixed by the principal congruence subgroup of level $Q$. A reversal of both axis labels uses $\nu^{-1}$ throughout. In the reduction of the chosen quaternion embedding put

$$
 q_a(u)=\det\binom{u}{u j_a},\qquad v_a(u)=\nu(q_a(u)),\quad \nu(0)=0.
$$

The binary quadratic has discriminant $-4a$ and $q_a(ut)=\det(t)q_a(u)$ for $t$ in its torus. For the nonsplit $d$-torus its support is all $Q+1$ projective rows; for the split $b$-torus it is the open orbit of $Q-1$ rows. In the split case the two closed orbit stabilizers act by the nontrivial characters $\nu^{\pm1}$, so there is no invariant on those rows. Thus in both cases this is the unique invariant of the respective integral compact torus in the finite type. The vector is determined using the actual embedding of the full quadratic order; it is not a spherical replacement.

Use the compact-picture Hermitian measure of total mass 1 on the projective line and give the compact unit torus modulo scalar units volume 1. In the nonsplit case the whole torus modulo center is compact and $\|v_d\|^2=1$. In the split case $\|v_b\|^2=(Q-1)/(Q+1)$. Translates by a nonzero valuation move the unit annulus to a disjoint annulus, so the full toric integral of the raw matrix coefficient is exactly $(Q-1)/(Q+1)$. Both base-change $L_Q$'s are one: the two inducing characters stay ramified in the nonsplit unramified extension since its residue norm is surjective. The ratio of the normalizing $L_Q(1,\eta_b)/L_Q(1,\eta_d)$ is $(Q+1)/(Q-1)$. It cancels the compact volume ratio exactly. The other normalizing $L_Q(1,\pi,\mathrm{Ad})/\zeta_Q(2)$ is common. Equivalently, one can divide each coefficient integral by the norm of its own test and restore the two norms in the global ratio. In particular no factor of $Q-1$ is lost.

At an old odd prime $v$ where $k_a$ is ramified write $l$ for its norm, $\alpha\beta=1$ for the spherical normalized Satake parameters of $\pi_\gamma$, possibly varying with $\gamma$. The ramified torus modulo the central scalars has two unit cosets, of Cartan distances zero and one. Maximality of the embedded order gives this assertion by using a quadratic uniformizer of determinant of valuation one. With compact units of mass one its raw matrix coefficient integral is

$$
 1+\frac{\alpha+\beta}{l^{1/2}+l^{-1/2}} .
$$

The inverse central base-change local factor contributes $1-(\alpha+\beta)l^{-1/2}+l^{-1}$. Their product is
$(1-\alpha^2/l)(1-\beta^2/l)/(1+1/l)$. Multiplication by $L_v(1,\pi,\mathrm{Ad})/\zeta_v(2)$ gives one. Unramified split or unramified nonsplit with spherical test are the unramified normalized identity. This handles the odd old places, including 137 and 73, even though individual Euler factors there can depend on $\gamma$. The 2 and infinite factors are fixed nonzero scalars by the chosen invariant lines. With toric periods $P_a$ taken as sums over the ideal classes (a fixed nonzero scalar per field) and the same global realization of $\pi_\gamma^B$, the product formula for the Waldspurger period now gives

$$
 \left|P_d/P_b\right|^2
 = C_{d,b}\frac{L_K(1/2,\rho\chi_d\gamma)}
                      {L_K(1/2,\rho\chi_b\gamma)} .                       \tag{3}
$$

Here $C_{d,b}>0$ is an old constant independent of $p,Q,\gamma$. The inner product of the actual global realization and its adjoint value cancel between the two tests. Fixed Haar conversion factors between ideal class sums and Tamagawa periods are algebraic in the ratio: the imaginary quadratic class-number formula cancels the common archimedean $\pi$; units, class numbers, discriminants and the compact torus integrals at the remaining fixed places are algebraic. Alternatively, if any numerator in this family is nonzero, algebraicity of the constant follows directly from (2) and (3) evaluated once there, since both class-sum periods can be evaluated in an algebraic realization of the same finite automorphic space. If all numerators vanish the valuation comparison below holds with both sides infinite. In particular excluding finitely many fixed primes is legitimate. The reference $P_b\ne0$ follows from the nonzero central factors and local tests in (3), or from the individual Waldspurger formula before taking its ratio.

### 3. Comparing valuations at one faithful character

No choice of square root across characters is needed. Fix complex conjugation $c$ on the algebraic coefficient field inside $\mathbf C$, using a normal closure when necessary. The fixed smooth representation $W$ factors through a finite group modulo its trivial central character. Its contragredient is $W$ by local JL and the self-duality of the old form. An invariant positive Hermitian form then gives $W^c\simeq W$; the linear equations for an intertwiner over $\overline{\mathbf Q}$ have an invertible algebraic solution. Fix $S:W^c\to W$ once. The fixed compact-torus line gives $S\overline{w_a}=s_a w_a$, with $s_a$ fixed and nonzero. Exclude the finitely many rational primes where some conjugate of these fixed scalars is not a unit. This does not require a rational model for the full representation at 2.

The intertwiner on the finite type at $Q$ can be taken to be

$$
 (Mf)(x)=\sum_{y\in\mathbf P^1(\mathbf F_Q)}
                 \nu^{-2}(\det(x,y))f(y),\qquad \nu^{-2}(0)=0 .
$$

Changing the representative of $y$ cancels by homogeneity. Changing $x$ gives the required output homogeneity. Changing variables in the sum proves $M I_\nu(g)=I_{\nu^{-1}}(g)M$ including the determinant cofactor. In characteristic zero the finite principal series is irreducible since $\nu\ne\nu^{-1}$; hence this nonzero intertwiner is the restriction up to scalar of the isomorphism from the full principal series to its conjugate with the inducing characters interchanged. Indeed the principal congruence invariants on each side are exactly these finite types, and the full intertwiner is invertible. Write $Mv_a=m_a\overline{v_a}$. Both $m_a$ are local units. Reduction of $M$ has entries 1 off diagonal and 0 on the diagonal. On the constant nonsplit vector it has multiplier $Q$, and on the split vector it gives $-1$ times the open-orbit indicator modulo $\varpi$, since $Q-1=0$ in the residue field.

The conjugate of the global JL realization is isomorphic to the same automorphic representation. At a split Gaussian prime the inducing Hecke values are mutual conjugates; inert traces vanish. Strong multiplicity one and JL give the assertion. Precompose the conjugate realization by $S^{-1}$ at 2 and by the full intertwiner restricting to $M$ at $Q$; at all other places identify the spherical or weight-zero lines. The resulting global map is one scalar times the original, by multiplicity one. Evaluation on the same torus class sum commutes with this operation, and complex conjugation commutes with the rational counting measures. Evaluating on the two tests cancels the common scalar and gives the algebraic identity

$$
  \overline{P_d/P_b}
   =(s_d/s_b)(m_b/m_d)\,(P_d/P_b).
$$

The unramified local normalizations used to identify the spherical lines are the same for the two tests, including at old places ramified in one of the two quadratic fields. The displayed algebraic identity shows equality of the valuations of the ratio and its conjugate at our one designated embedding. The place need not be fixed by $c$. Equations (2) and (3) imply

$$
 v(P_d/P_b)=v(J^\#(\gamma)).                                           \tag{4}
$$

When $P_d=0$, both are infinite by (2) and (3). This is a comparison for the same faithful character and suffices for the low-order application. It avoids inferring an identity of linear periods from independently chosen characterwise signs.

### 4. A vanishing before applying any varying global functional

The Hurwitz order is norm Euclidean and has class number one. For completeness, for a real quaternion choose its nearest integral-coordinate and half-integral-coordinate lattice points. If its coordinate distances to integers are $x_i\in[0,1/2]$, the two squared distances are $S=\sum_i x_i^2$ and $S'=\sum_i(1/2-x_i)^2$. Since $S+S'\le1$, one distance is at most $1/2<1$. Multiplicativity of the reduced norm now gives left and right Euclidean division and principal one-sided ideals. Let $\Gamma=\mathcal O[1/2]^\times/\mathbf Z[1/2]^\times$; this is finite. Multiplying a representative by a central power of 2 puts its norm at 1 or 2, giving the Hurwitz units or one translate of them by $1+i$, modulo central signs. In particular averaging over $\Gamma$ is integral away from a fixed set of primes.

Fix one finite idele $t_C$ in each ordinary ideal class $C$ of $k_a$, and choose $b_C\in B^\times(\mathbf Q)$ so that $k_{C,v}=b_C^{-1}t_{C,v}\in\mathcal O_v^\times$ at odd $v$. This is possible by class number one. The class representatives and generators are fixed before $Q$ is chosen, so $k_{C,Q}=b_C^{-1}$ away from their finite supports. Let $w_C=W(b_{C,2}^{-1}t_{C,2})w_a$, and for $g\in\Gamma$ write $w_{g,C}=W(g_2)w_C$. Local scalar choices in lifting projective classes are harmless because the central character is trivial. Away from the two distinguished places $2,Q$, all compact actions on the chosen vector are trivial. The choice of ideal classes gives the actual torus integral: both tests are invariant under the integral units of the corresponding torus at each finite place, and the infinite torus acts trivially. Its conversion to a counting measure is fixed for each $k_a$.

Evaluation at the identity of an automorphic realization, allowing the $2,Q$ inputs to vary, is a simultaneous $\Gamma$-invariant functional. By left rational invariance and the fixed class representatives, it evaluates on the following vector to give the actual $P_a$:

$$
 T_{a,\nu}
  =\frac1{|\Gamma|}\sum_{C,g}
      w_{g,C}\otimes I_\nu(g_Q k_{C,Q})v_a .                            \tag{5}
$$

The invariance in this assertion is for the diagonal action at $2,Q$. It does not assert that $W$ is a line.

In the unramified old level the same identity evaluation $\phi_0$ on $W$ spans $(W^\vee)^\Gamma$. Indeed a form spherical at all odd places is completely determined by its $2$-component using Hurwitz class number one; conversely a $\Gamma$-invariant linear form gives such a form. JL and newform theory identify the cuspidal multiplicity of this dyadic type with the old weight-two forms of conductor 32, a one-dimensional space (the classical $S_2(\Gamma_0(32))$). In fact the index is 48, there are eight cusps and no elliptic fixed points, so the genus formula gives $1+48/12-8/2=1$; there are no weight-two oldforms from the proper divisors of 32. Norm characters do not contain the dyadic transfer of this supercuspidal representation. The old eigenform thus gives a nonzero $\phi_0$. The pairing of $(W^\vee)^\Gamma$ with $W^\Gamma$ is perfect by averaging over the finite group. Normalize $\phi_0$ on a fixed invariant lattice and exclude its finite denominators.

For the nonsplit $k_d$ all $Q+1$ values of $v_d$ become 1 at $\nu=1$. All $g_Q k_{C,Q}$ are integral units. In the common compact-chart function model, the specialization in (5) is therefore constant as a function of the row $x$, with value

$$
 w=|\Gamma|^{-1}\sum_{C,g}w_{g,C}\in W^\Gamma .
$$

Pairing with $\phi_0$ gives the old toric period for $k_d$, which vanishes since $L(E_d,1)=0$ in the old Waldspurger formula. Perfection and one-dimensionality on the invariant spaces now imply $w=0$ in $W$ in characteristic zero. Thus the specialization of the entire vector in (5) vanishes at **each** projective row. This stronger vanishing is what removes any derivative of the $Q$-varying global JL functional.

For $H=g_Q k_{C,Q}$, put $F_{g,C}(x)=q_d(xH)/\det H$. This is the reduction of a fixed binary quadratic form over the chosen splitting field for each of finitely many $(g,C)$, with common discriminant $\Delta=-4d$. Coefficients here can equivalently be taken in the Gaussian splitting field of the chosen matrix realization, with the compatible reduction at $\lambda$; changing the local splitting basis conjugates all the tests and projective rows together. Take, for example, the fixed realization $i=\operatorname{diag}(i,-i)$, $j=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ over $K$. Formula (5) and $w=0$ give the following genuine residual vector:

$$
 t_{d,Q}(x)=(T_{d,\nu}/\varpi)(x)\bmod\varpi
   =|\Gamma|^{-1}\sum_{C,g}w_{g,C}\operatorname{ind}_Q F_{g,C}(x).
 \tag{6}
$$

Changing $x$ by a scalar adds $2\operatorname{ind}_Q$ of that scalar to every logarithm; its vector contribution vanishes because $w=0$.

With representatives $x=(u,1),(1,0)$ one has

$$
  \prod_{x\in\mathbf P^1(\mathbf F_Q)}F_{g,C}(x)=-\Delta .
$$

Indeed for $F(u,1)=A(u-r)(u-r^Q)$ nonsplit the leading $A\ne0$. The product over $u$, multiplied by $A$ at infinity, is $A^{Q+1}(r-r^Q)(r^Q-r)=-\Delta$. Consequently $\sum_{x}t_{d,Q}(x)=0$. This exact cancellation accounts for the spherical summand in the next calculation.

### 5. The residual global functional and its norm-$Q$ values

Use the full smooth normalized principal series $\Pi_{\nu,Q}$ at $Q$ and its usual integral compact-picture lattice. The inducing characters on both diagonal factors, including the unramified factors at a uniformizer and the modulus normalization, are $p$-units. The lattice consists of integral locally constant sections on the two compact projective charts. It is generated over the local group by finitely many sections: take the characteristic sections of residue balls with a fixed primitive-row lift on each chart. Integral unipotent translations and diagonal scalings subdivide them into arbitrary smaller balls and give their characteristic sections, up to units; for example on the chart with second coordinate normalized to 1 the associated affine changes have constant character multiplier. The Weyl element exchanges the two charts. This also proves the corresponding assertion for any fixed finite extension of coefficient fields. Reduction is the full smooth induction of the reductions of the two characters, since locally constant residue sections lift on a finite partition into these balls. At 2 choose a fixed stable lattice for $W$.

Realize the global representation as maps from $W\otimes\Pi_{\nu,Q}$ to algebraic automorphic functions, with all other local spherical vectors fixed. The definite quotient modulo center is compact. Each of the finitely many generators just described (tensored with a lattice basis of $W$) therefore gives finitely many values. Right translation just permutes adelic arguments. Scale one and the same global realization so that its values on the full lattice are integral and at least one generator has a unit value. Use a finite extension $\mathscr O$ of the valuation ring containing the local data and the algebraic automorphic realization, and write $\mathrm{red}$ for reduction modulo its maximal ideal. There is no need to assume that the extension is unramified over $\mathbf Q_p(\zeta_p)$: (6) computes the reduction of the already integral vector $T_{d,\nu}/\varpi$. A nonzero reduction of $P_d/\varpi$ implies $v(P_d)=1$ with $v(\varpi)=1$, independently of that ramification index. No normalization comparing the primitive realizations at different $Q$'s is needed.

In the residue field the tame characters become trivial. The residual unramified inducing characters have distinct values on the uniformizer, with ratio $z^{\pm2}$ up to reversing the two axes. Here primary $\lambda$ is used for $E_1$, and $Q=1\bmod p$. In particular their ratio is neither modulus character $|\,\cdot\,|_Q^{\pm1}$ in the residue field. The full residual smooth principal series is irreducible by Mínguez–Sécherre, Proposition 5.1 and (5.7): reducibility of the induction of two cuspidal characters requires their ratio to be $|\cdot|_Q^{\pm s}$ for the indicated positive integer $s$. Since $Q\equiv1\bmod p$, all these powers reduce to the trivial character, whereas the two residual inducing characters are distinct. This assertion is about the whole smooth induction, not its reducible finite-type restriction in residue characteristic $p\mid Q-1$. Hence the orbit of its nonzero spherical section $v^\circ=1$ generates the full residual representation. Primitivity implies that the reduced global map on $W\otimes v^\circ$ is nonzero: if it vanished identically there, equivariance and generation would kill the full map. Since this section is now spherical at every odd prime, its identity evaluation on $W$ is a nonzero scalar times $\overline{\phi_0}$. Indeed the odd-spherical space in this fixed type is identified with $\Gamma$-invariants as above, and its dimension remains one modulo $p$ by the prime-to-$p$ averaging idempotent and the fixed integral lattice. The full residual automorphic function attached to $w\otimes v^\circ$ is thus the actual reduction of the old one, times a single nonzero scalar $c_Q$.

For each $x\in\mathbf P^1(\mathbf F_Q)$ choose $h_x\in\mathrm{GL}_2(\mathbf Q_Q)$ in the elementary Cartan double coset of $\operatorname{diag}(Q,1)$ so that its exceptional primitive-row residue line is $x$. For the diagonal representative the lower row $(u_1,u_2)$ becomes $(Qu_1,u_2)$; it acquires a common factor $Q$ precisely on the residue line $u_2=0$. Integral left translates give every line. Writing $\alpha,\beta$ for the ordered residual values on a uniformizer in normalized induction gives the compact-picture identity

$$
 I_1(h_x)v^\circ=A v^\circ+B_0{\bf1}_x,\qquad
 A=Q^{-1/2}\alpha,\quad B_0=Q^{1/2}\beta-Q^{-1/2}\alpha\ne0 .
 \tag{7}
$$

This follows by extracting the displayed common factor of the lower row in Iwasawa decomposition. The p-unit $B_0$ is where the generic condition $z\ne\pm1$ is used.

Let $b_x$ be a rational quaternion generator for this actual norm-$Q$ right ideal, so $b_x^{-1}h_x$ is compact at every odd finite place (with $h_x=1$ away from $Q$). Hurwitz class number one permits choosing an integral generator of reduced norm $Q$. Define

$$
 \phi_x(w)=\overline{\phi_0}\bigl(W(b_{x,2}^{-1})w\bigr).
 \tag{8}
$$

Indeed the old spherical function at $h_x$ equals its identity value after left translating by $b_x^{-1}$; the odd local compact factors act trivially. Replacing the generator by another for the same right ideal multiplies it on the right by a Hurwitz unit, which does not change (8) by $\Gamma$-invariance. The definition works directly from the translated right coset and fixes the orientation of this neighbor unambiguously.

Write (6) as $\sum_x t_{d,Q}(x)\otimes{\bf1}_x$. Apply the primitive residual global map, then identity evaluation, to (7) at every row. Since $\sum_x t_{d,Q}(x)=0$, one obtains

$$
 \boxed{\quad
 \mathrm{red}(P_d/\varpi)
   =\frac{c_Q}{B_0}\sum_{x\in\mathbf P^1(\mathbf F_Q)}
                      \phi_x\bigl(t_{d,Q}(x)\bigr).
 \quad}                                                               \tag{8a}
$$

Here $P_d$ is the ideal-class sum in the same primitive global normalization used for $P_b$. Any fixed class-sum normalization used for both formulas changes the fixed factors already accounted for above. All $Q+1$ terms are actual old Brandt neighbors; no variable-level JL eigenfunction needs differentiation or computation.

### 6. The reference period is a unit in the same primitive normalization

Both reference fields $k_b=\mathbf Q(i),\mathbf Q(\sqrt{-3})$ have class number one. Take $t_C=b_C=1$ for their identity class. In the primitive model the reference vector reduces to $w_b\otimes(v^\circ-\mathbf1_{x_+}-\mathbf1_{x_-})$, before the redundant simultaneous $\Gamma$-average inside its invariant functional. Here $x_\pm$ are the two eigenflags of the split $k_b$-torus at $Q$. These two particular neighbors have generators in the actual embedded quadratic order. Indeed write $Q=\kappa\bar\kappa$ in $\mathcal O_{k_b}$ and view $\kappa,\bar\kappa$ in the Hurwitz order. Each has reduced norm $Q$, and its reduction is a rank-one matrix whose left kernel is one of $x_\pm$, the two kernels being distinct. An integral determinant-$Q$ local matrix lies in the same right coset as $h_x$ exactly when its left kernel is $x$. The two quadratic generators therefore represent the required right ideals. Their 2-components lie in the full $k_{b,2}^\times$-torus fixing $w_b$, giving

$$
  \phi_{x_+}(\overline w_b)=\phi_{x_-}(\overline w_b)
     =\overline{\phi_0(w_b)} .
$$

The last old scalar is nonzero and a unit at all sufficiently large study primes: with one ideal class it is the old $k_b$-period itself, and its Waldspurger value is the nonzero product $L(E_1,1)L(E_b,1)$ times fixed nonzero local factors. Applying (7) to the reference therefore gives, with $Q=1$ in the residue field and normalized residual $\alpha\beta=1$,

$$
 \mathrm{red}(P_b)
  =c_Q\,\overline{\phi_0(w_b)}
      \left(1-\frac{2(1-\alpha)}{\beta-\alpha}\right)
  =c_Q\,\overline{\phi_0(w_b)}\,
                 \frac{\alpha+\beta-2}{\beta-\alpha}\ne0.              \tag{9}
$$

Indeed $\alpha\ne\pm1$. Thus $v(P_b)=0$ in the very same primitive realization and (4) gives $v(P_d)=v(J^\#(\gamma))$.

Since $J$ is $p$-integral with augmentation zero, its faithful-character value modulo $\varpi^2$ reads, up to a nonzero unit and orientation, the coefficient of $I_P/I_P^2$ in $\mathbf F_p[P]$. Therefore (8a) is nonzero **if and only if** that original first coefficient is nonzero. In that case the original usual-bad hypothesis on this row, which by R17 forces $J\bmod p\in I_P^2$, is impossible. This equivalence uses the same original finite operator, its faithful-character ratio, and the same study place.

### Remaining arithmetic question

The matrices $g k_C$ and the embedded square roots of $-d$ in (6) belong to a fixed finite list. The assignment $x\mapsto\phi_x$ in (8) evaluates the actual norm-$Q$ generator at the fixed dyadic representation. It has finite range because that representation factors through a fixed finite group modulo center, but the assignment of its values to projective rows varies with $Q$. The unweighted projective product of every displayed quadratic is already the constant $-\Delta$. Thus obtaining a nonzero first jet requires controlling the weighted sum (8a), or an independent upper bound for the corresponding genuine period ratio. No density or nonvanishing of (8a) for infinitely many study primes is asserted.

Primary references used for the quaternionic and local formulas are J.-L. Waldspurger, *Sur les valeurs de certaines fonctions L automorphes en leur centre de symétrie*, Compositio Math. 54 (1985); [Cai–Shu–Tian, *Explicit Gross–Zagier and Waldspurger formulae*, §2 formula (2-1) and the toric integrals in §3](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf); [Mínguez–Sécherre, *Représentations lisses modulo $\ell$ de $\mathrm{GL}_m(D)$*](https://arxiv.org/abs/1110.1467); and [Voight, *Quaternion Algebras*, the Hurwitz order, §11](https://doi.org/10.1007/978-3-030-56694-4_11). The original point and $L$-value normalizations are [R17](R17-integral-augmentation-and-arbitrarily-deep-actual-paired-points.md), its [reference basis](R17-supplement-the-actual-reference-orbit-is-an-integral-basis.md) and [usual-control supplement](R17-supplement-usual-selmer-control-and-zero-companion-sha-in-the-actual-ray.md), and [R29, especially (2)](R29-the-undepleted-central-robert-grid-and-the-true-point-coordinate.md) in this session.
