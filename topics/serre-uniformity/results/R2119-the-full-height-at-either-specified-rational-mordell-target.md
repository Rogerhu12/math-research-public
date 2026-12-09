# An archimedean bound for either specified rational Mordell target, including integral original invariants

Let $p>37$ be an attained exceptional prime of the non-CM elliptic curve $E/\mathbf Q$. Use either row entry of the [two specified rational Mordell twists](R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md), with its prime $p$, width $m=dp,\ d=3$ or 6, modular curve $A_s:y^2=x^3+s^2$, and specified rational target $A_{sJ^e}^{(D)}$. Here $J=j(E)$ may be integral. The rank-zero condition on that one target implies the absolute bound

$$
                  h(J)\ll p^2\log p,\qquad
           h(J)=\log\operatorname{den}J+\log^+|J|.             \tag{1}

$$
In particular there is an absolute $p_0$ such that for $p>p_0$ no such input can have three attained large-prime factors counted with multiplicity, all at least $p$. For instance the attained depth at $p$ is at most two, including for integral $J$. These statements apply to each of the explicit rank-zero branches in the [cube-sum and pure-cubic two-descent](R2119-cube-sum-and-two-selmer-obstructions-on-the-specified-rational-mordell-targets.md), and to the disjunction in the [reciprocal-target two-descent](R2119-two-dyadic-selmer-lines-in-the-common-cubic-field-of-the-specified-mordell-targets.md) when its class number is odd. For nonintegral $J$ the older one-pole test already gives attained depth one in these cases.

We prove (1) without a conjectural value of a Manin constant. We use an integral correspondence only to bound the periods of the normalized *split-level* newform. The geometric marking maps in the second part then take values in an elliptic curve, where the required three-type projection is an endomorphism after an absolutely bounded denominator. In particular the proof does not replace the two different cubic exponents in the original target table by a common exponent.

## 1. A lower bound for the normalized elliptic period lattice

Let $Y=X_0(m^2)$, $f=f_s$ the normalized rational newform of $A_s$, and $\omega_f=2\pi i f(z)\,dz$. Use the connected optimal quotient $B$ of $J_Y$ attached to $f$. Analytically its period lattice in this normalization is

$$
       \Lambda_f=\{\textstyle\int_\gamma\omega_f:
                                  \gamma\in H_1(Y,\mathbf Z)\}.

$$
We claim that every nonzero member has absolute value at least $\exp(-Cp\log p)$. We detail the dependence on $p$ since the number of all forms of level $m^2$ is of order $p^2$.

Use the full arithmetic modular curve of level $m$ modulo scalars, with all determinant-square components, and let $G=\prod_{\ell\mid m}\mathrm{PGL}_2(\mathbf F_\ell)$ act by changes of marking. The quotient by the diagonal split Cartans $T$ is $Y$, via the usual diagonal change of lattice. Write $r$ for this finite quotient. Its complex degrees, those of the covering of the $J$-line, and $|G|$ are $p^{O(1)}$. The single finite type $\rho$ in $r^* f$ is the one in the rational Mordell theorem: at 2 the sign if present, at 3 the two-dimensional cuspidal type with primitive fourth parameter, at $p$ either the cubic-parameter cuspidal type or the finite principal series with distinct reciprocal cubic characters. All have rational integral characters and fit together into a self-dual irreducible representation of $G$, of dimension at most $2(p+1)$. The split diagonal invariants are one-dimensional at every place. At 2 this is immediate, at 3 the split involution acts by a transposition in the standard $S_3$ representation. At $p$ the cuspidal character is zero on noncentral regular split elements and has dimension $p-1$. For the principal series, use the action on $\mathbf P^1$: the free split-torus orbit contributes one invariant and the two fixed points have nontrivial stabilizer characters. These computations use the full finite type on the full arithmetic curve rather than only its restriction to one determinant component.

There are $O(p)$ distinct complex Hecke systems in this type. Removing the three branch values gives a covering of a bouquet of two circles; its geometric generic fiber over $\mathbf C$ is one regular $G$-set, allowing the total space to have several components. The first cochains are two regular representations. Cohomology after compactification is a subquotient, so the multiplicity of $\rho$ is at most $2\dim\rho$. Each different system in the type contributes a copy. All such systems seen on $Y$ are new of conductor $m^2$: at any $\ell\mid m$ conductor exponent zero or one with trivial central character gives an unramified principal series or unramified Steinberg twist. Its principal-congruence invariants consist of the trivial and/or Steinberg finite types. None is our nontrivial cuspidal or regular ramified principal-series type. Equivalently this is the local newvector calculation in the rational Mordell theorem. No conductor exceeds $m^2$ on $Y$. Thus newform multiplicity one applies and each of these eigenforms has $a_n=0$ for every $(n,m)>1$, since the squared prime divides its exact level and the central character is trivial.

Here are the correspondence and the period estimate, following [R1928, §§3 and 5](R1928-one-torsion-projection-full-j-height.md). The integral endomorphism

$$
              B_\rho=r_*\!\left(\sum_{g\in G}\chi_\rho(g^{-1})g\right)r^*

$$
projects up to a nonzero scalar onto the type on $Y$, by character orthogonality; its Hodge operator norm is polynomial in $p$. The pull and push norms are bounded by the square root of the covering degree and the deck actions are isometries. It commutes with the good-prime Hecke operators. To separate the systems in this type, the weight-two Sturm bound at the actual $\Gamma_0(m^2)$ is $O(p^2)$, since $d$ divides 6. The coefficients needed to separate two forms all may be taken prime to $m$, by the preceding bad-prime vanishing. A combination $T=\sum_{(n,m)=1,\ n\le C p^2}t_n T_n$, with integral coefficients $0\le t_n\le C' p^2$, has distinct eigenvalues on these systems: each pair removes at most a fraction $1/(C'p^2+1)$ of the coefficient box. The Hodge operator norm of $T_n$ is at most the degree $\sum_{d'\mid n}d'$ by the finite pull-push formula, so $\|T\|\le p^{O(1)}$. Let $\lambda_g$ denote the eigenvalues on the distinct complex forms of this type and set

$$
             V=B_\rho\prod_{g\ne f}(T-\lambda_g).

$$
The polynomial has rational integer coefficients because the type character and $f$ are rational and Hecke eigenvalues are algebraic integers. Thus $V$ preserves the integral period lattice. It is self-adjoint, kills every other system, and acts on the holomorphic $f$-line and its antiholomorphic conjugate by the same nonzero scalar $\lambda$, with

$$
                        |\lambda|\le\|V\|\le\exp(Cp\log p).

$$
One has used only $O(p)$ factors. The holomorphic image on $Y$ is one-dimensional by exact level and multiplicity one.

In the dual Hodge norm, every nonzero integral cycle class on $Y$ has norm $\gg1/\mu$, where $\mu=[\mathrm{SL}_2(\mathbf Z):\Gamma_0(m^2)]\ll p^2$. This is the integral-period bound for a cover branched over the three fixed points in R1928 §5. Briefly, the lift of a fixed thickened bouquet admits generating cycles of length $O(\mu)$; their Poincaré duals have harmonic representatives of norm $O(\sqrt\mu)$. A nonzero integral class pairs nontrivially with at least one generating cycle. Also $\|\omega_f\|\gg1$, by the first Fourier coefficient one and the fixed cusp disk available at infinity on $Y$. For $\gamma$ with $\int_\gamma\omega_f\ne0$, $V\gamma$ is a nonzero integral cycle in the real two-dimensional $f$-space. Its norm there is a fixed absolute multiple of $|\lambda\int_\gamma\omega_f|/\|\omega_f\|$, by using the real and imaginary parts of $\omega_f$ as orthogonal equal-length coordinates. This proves the claimed normalized lower period bound.

## 2. Realizing the selected vectors by actual elliptic maps

The optimal $B/\mathbf Q$ is rationally isogenous to $A_s$. The standard map from $Y$ to $B$ has differential $\omega_f$ in the analytic normalization just used. Postcompose by a rational isogeny if comparing the rational Mordell theorem with the model $A_s$; rational torsion and zero after tensoring with $\mathbf Q$ are unchanged. Transport the action of $M=\mathbf Q(\sqrt{-3})$ on the rational endomorphism algebra along the isogeny, retaining the embedding on holomorphic differentials used in the marked calculation. The integer denominators involved in the finite cubic projector here are uniformly bounded. Indeed $\operatorname{End}(B)$ is an order in $M$ of class number one, since its $j$-invariant is rational. If its conductor is $c$, the ring class number formula gives $\varphi(c)\le3$, hence $c\le6$; multiplying by 60 realizes every needed Eisenstein unit as an integral endomorphism. All endomorphisms are defined over $M$.

Fix a full marking $x$ of $E$, the corresponding component, and one cusp $C$ of it. Take the split-quotient map, its deck translates, the specified width-3 cubic-type projector, and the averaging projector $e_{C_p}$ for the source nonsplit Cartan of order $p+1$. At 2 the type already acts by sign when required. For the cubic-type projector its two nonidentity coefficients are implemented by the corresponding order-three CM units in $\operatorname{End}^0(B)$, with the orientation on that component and at the cusp fixed just as in the rational Mordell theorem. Its complex holomorphic realization is the projector onto the one selected three-type line. Clearing the denominator $3$ and the bounded CM denominator gives an honest homomorphism, retaining its conjugate on antiholomorphic differentials. For each $g$ in the $p$-unipotent group first translate the starting split vector by $g$, then make these projections. Each resulting rational homomorphism $H_g$ of Jacobians becomes an actual map to $B$ after multiplication by a common positive denominator $k\le C(p+1)$. Its holomorphic differential before clearing that denominator will be denoted $\eta_g$. No $\zeta_p$ coefficient needs to be implemented on an elliptic curve.

For every $g$, the point $kH_g([x]-[C])$ is torsion if the specified rational target has rank zero (here $H_g$ denotes the map before the common clearing). To check this for *any* $J$, including an integer, take $Z(x)=h[x]-\sum_{C'}[C']$, summing over the cusps on its component with $h$ their number. The descent of the rational Mordell theorem on $Z(x)$ uses only the smooth noncuspidal marked point. Over $G_M$ the $p$-normalizer contributes its indicated quadratic sign, the selected cubic line contributes $\kappa_J^e$ and the dyadic sign contributes the indicated $d_2$. This applies to every starting translate before the $C_p$ projection. The twist then puts the tensor evaluation in the specified rational rank over $M$, which is zero since its $-3$ companion is rationally isogenous. For the honest cleared CM map, vanishing after tensoring at the chosen embedding yields torsion (base change of a vector space over $M$ is faithful). All cuspidal degree-zero classes are torsion by Manin–Drinfeld, giving the assertion for $[x]-[C]$. The denominator of $J$ enters only later in the original finite-place proof.

These torsion points before the final cubic and quadratic twist are defined over the Galois field $D=M(E[m])$. Indeed it contains the full markings, Weil pairing components and cusps and the CM endomorphisms. Its degree is $O(p^2)$, since the residual image at $p$ lies in the nonsplit normalizer of order $2(p^2-1)$, and $d\mid6$. Their orders are $p^{O(1)}$. For clarity one can use a rational isogeny of degree at most 163 from $B$ to $A_s$, by the Mazur–Kenku bound on rational cyclic isogenies: from any nonzero rational isogeny factor the maximal full scalar-torsion kernel, leaving a rational cyclic isogeny. Alternatively, extending the CM lattice of $B$ to its maximal order gives a Galois-stable kernel killed by its bounded order conductor. For $A_s$ itself the torsion assertion is elementary. If $P\in A_s(D)$ has order $u$, the subgroup $A_s(D)_{\rm tors}$ is stable under the full Eisenstein order and under complex conjugation. For each split prime, a primitive component of a primary point and its conjugate supply both local directions of that order. At an inert prime a primitive component generates the local quadratic-order module. At 3 the order is ramified of degree two and the loss in going from a point of order $3^a$ to the full torsion is at most one exponent. Consequently $D$ contains $\mu_{u/\gcd(u,3)}$ by the Weil pairing. Since $\varphi(v)\gg\sqrt v$, this bounds $u$ polynomially in $[D:\mathbf Q]$, as required.

## 3. The cusp disk and the attained depths

At the complex cusp write $X=\exp(2\pi i z/m)$ in its oriented Tate frame. The unit-disk radius can be taken at least $3/4$, since $\operatorname{Im} z>1$ embeds at the cusp and $m\ge3p$. The normalized translated differentials satisfy

$$
                    |\eta_g/dX|\le p^C\quad (|X|\le1/2)

$$
uniformly in the frame and $g$. Here one may use exactly the short matrix representatives in [R1928, §6](R1928-one-torsion-projection-full-j-height.md): on $|X|=1/2$, the slash transforms of the normalized split form $f(z/m)/m$ are bounded polynomially in $m$ by $|a_n(f)|\le2n$ and the estimate $\operatorname{Im}(\gamma z/m)\gg m^{-O(1)}$ for such representatives. Determinant components are adjusted by the split diagonal marking. Finite averages, the bounded small-level projectors, and the change to $dX$ retain a polynomial bound. Use the maximum principle for the smaller disk.

If $|X(x)|<\exp(-C_1p\log p)$ for a sufficiently large absolute $C_1$, each integral $\int_0^{X(x)}\eta_g$ is zero as a complex number. In fact after multiplying it by $k$ and by the torsion order above one obtains a member of $\Lambda_f$. This actual period has absolute value at most $p^{O(1)}|X(x)|$, less than the lower bound of §1. The same radial path and the same cusp are used for every $g$.

Now take the complex Fourier average of these zero integrals for the unipotent frequency $a\ne0$ of the first coefficient. Its differential is the original $e_{C_p}e_a$ differential, with its selected cubic projector. In the Tate frame its first coefficient is

$$
                  \tau_a=\frac{T_a}{p(p+1)},\qquad
         T_a=p(p+1)\operatorname{tr}(e_{C_p}e_a)>0.

$$
As the original theorem proves, $T_a$ is an algebraic integer of degree at most $(p-1)/2$, with its conjugates positive and bounded by $p(p+1)$. Its nonzero integral norm gives $\tau_a\ge\exp(-C_2p\log p)$, uniformly over all cusps and all relevant conjugacies. Changing the frame conjugates the original Cartan by an affine matrix, as follows from its transitivity on the lines, and relabels $a$; the projectors and the small-place cubic orientation are transported with that frame. Any unit phase in the choice of uniformizer has absolute value one. The Fourier average retains the upper bound $p^C$ on the disk, so its integral is $\tau_a X+O(p^C|X|^2)$, up to the common unit phase. It cannot vanish at nonzero $|X|<\exp(-C_3p\log p)$ for sufficiently large $C_3$. This contradicts the vanishing of all the actual integrals above.

In a fundamental domain the region of bounded imaginary part has bounded $|J|$; near its cusp $J=X^{-m}+O(1)$. It follows that $\log^+|J|\ll p^2\log p$. The one-norm finite-place estimate of the rational Mordell theorem supplies $\log\operatorname{den}J\le L(p)$ for nonintegral $J$. For an integral invariant the latter term is zero. This proves (1).

For the depth application use the actual period/isogeny bound [R1838, §1, equation (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md). It gives, for an attained product $P_T$ and the compositum degree $d_T$ of its quadratic rotation fields,

$$
   P_T\le\sqrt{10^7}\,d_T\bigl(\max\{h_F(E),985\}+4\log d_T\bigr),
             \qquad h_F(E)\le h(J)/12+2.38 .

$$
Three factors counted with multiplicity can be chosen with $d_T\le8$, even when the actual rotation fields are different. If each is at least $p$, then $p^3\le P_T\ll p^2\log p$, impossible for all sufficiently large $p$. This use of the global period bound is independent of the own-prime reduction type. It does not exclude an integral original curve at a single first or second layer within the height bound.