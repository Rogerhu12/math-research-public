# A supersingular function orthogonal to all inert CM vectors

Let $p>37$, $q=p^2$, $e=q-1$, $k=\mathbf F_q$, $W=W(k)$ and $\varphi$ the Witt Frobenius. Let $\mathscr S$ be the geometric supersingular invariants in characteristic $p$. For each $x\in\mathscr S$ use a short model $y^2=X^3+A X+B$ over $k$ with $q$-Frobenius $[-p]$, and any good short lift to $W$. Write
$$
 \beta=[X^{p-2}](X^3+A X+B)^{(p-1)/2}\pmod p,\qquad
 X(z)=z^{-2}+\sum_{r\ge4}(r-1)G_r z^{r-2},\quad dz=dX/(2y).
$$
For even $a,b\ge4$ with $a+b=p+1$ define
$$
 \begin{split}
 D_a&=\frac{(a-1)G_a+\varphi^{-1}G_{pa}}{pa}
                             -\frac{G_{e+a}}{e+a},\\
 h_a&=\overline{G_b D_a-G_a D_b},\qquad
 F_a(x)=\frac{\operatorname{Tr}_{k/\mathbf F_p}(h_a)}{2\beta}.
 \end{split}                                                        \tag{1}
$$

**Theorem (proved).** The functions $F_a:\mathscr S\to\mathbf F_p$ are well-defined, invariant under Frobenius and independent of all lifts and frames. At a rational supersingular invariant the original rational determinant is exactly $\beta F_a(x)$ in its chosen frame. At every geometric invariant the list $(F_a(x))_a$ satisfies the exact Steinberg period polynomial relations.

For every imaginary quadratic order $\mathcal O$ of conductor prime to $p$ in a field in which $p$ is inert, let
$$
        g_{\mathcal O}=\sum_{[\mathfrak a]\in\operatorname{Pic}(\mathcal O)}
                    [\,\overline{j(\mathbf C/\mathfrak a)}\,]
                    \in\mathbf F_p[\mathscr S] .
$$
The reductions use any one place above $p$. Multiplicities are retained, without dividing by the class number. Then
$$
                     \boxed{\quad F_a(g_{\mathcal O})=0.\quad}          \tag{2}
$$
Here and below extend the functions linearly to the free module. The entire span of the vectors $g_{\mathcal O}$ is stable under the prime-to-$p$ Brandt action. Thus (2) holds for all their Hecke translates and gives an upper bound on the rank of the map from supersingular classes to the zero-digit symbols by the corresponding codimension in the Frobenius coinvariants. This does not assume that the map itself intertwines the two Hecke actions.

## 1. Models and the scalar in the Weil pairing

We recall briefly the use of supersingular models. There is a supersingular elliptic curve over $\mathbf F_p$, for example by the existence theorem for elliptic curves of trace zero. Its $q$-Frobenius is $[-p]$. Every supersingular curve over $\bar k$ is linked to it by an isogeny of degree prime to $p$, by the supersingular isogeny theorem. Equivalently one may use the ideal description by invertible ideals of a maximal order in the definite quaternion algebra, choosing a representative prime to $p$. The kernel is stable by $[-p]$, so the quotient supplies the asserted model over $k$. All geometric morphisms between such models descend to $k$ since they intertwine the $q$-Frobenius morphisms. In particular the models of one invariant differ only by $k$-isomorphism. We use here the classical supersingular isogeny and ideal theorems, e.g. J. Voight, *Quaternion Algebras* (2021), Chapter 42.

Write $\omega=dX/(2y)$ and let $\phi:\bar E\to\bar E'$ be a prime-to-$p$ isogeny of degree $n$ between two such models, $\phi^*\omega'=u\omega$. Then
$$
                         u^{p+1}\beta'=n\beta.                       \tag{3}
$$
Indeed for a normalized isogeny this is the Cartier and Vélu computation in [R1763, §3](R1763-original-supersingular-Cartier-Kronecker-moments-and-four-marked-CM-Hasse-digits.md). Scaling the target coefficients by $(u^4,u^6)$ normalizes the isogeny and multiplies $\beta'$ by $u^{p+1}$. In particular all $\beta$ lie in $\mathbf F_p^\times$ by comparison with a rational model. Nonvanishing is also the Cartier formula for $X\omega$.

Choose $\lambda$ with $\lambda^e=p$. Over $\operatorname{Frac}(W)(\lambda)$ use the formal labelling $P_v$ of $p$-torsion by $v\in k$ for which
$$
                        t(P_v)/\lambda\equiv v\pmod\lambda,\qquad
                        t=-X/y.
$$
This is additive and bijective. Indeed in this coordinate $[p](t)\equiv-t^q\bmod p$ by the $q$-Frobenius hypothesis, so the parameter construction of [the zero-digit calculation](R2119-both-zero-digit-coordinates-and-the-divided-hurwitz-slope.md) applies over $W$. Fix $\tau\in k\setminus\mathbf F_p$ and write
$$
             \Gamma_E=\overline{(e_p(P_1,P_\tau)-1)/\lambda^{p+1}}.
$$
Then
$$
                          \Gamma_E=\kappa_\tau\beta                  \tag{4}
$$
for a single nonzero scalar $\kappa_\tau\in k$ with $\kappa_\tau^p=-\kappa_\tau$.

First, for a fixed special model the pairing does not change under varying the lift. For example take the two-variable closed disk of lifts $(A_0+pU,B_0+pV)$ over $\operatorname{Frac}(W)(\lambda)$. The coefficients of $[p](t)$ lie in the integral Tate algebra, and reduction modulo $p$ before extending by $\lambda$ gives $-t^q$ throughout the disk. The formal inverse construction $t(T)=T(([p](t(T))+t(T)^q)/(pt(T)))^{1/e}$ therefore has integral coefficients and converges at $T=[v]\lambda$ in the Tate algebra. These are analytic $p$-torsion sections, including their coordinates on the good equation for $v\ne0$. Their Weil pairing is a $p$th root of unity in a domain containing all such roots, so is constant. The leading coefficient of any primitive $p$th root is nonzero and has $p$th power equal to its negative, by the cyclotomic polynomial and $\lambda^e=p$.

Next lift $\phi$ by lifting its finite étale kernel, taking the quotient with the chosen identification of its special fibre. On the labels its reduction in first degree is multiplication by $u$. The determinant of multiplication by $u$ is $u^{p+1}$ over $\mathbf F_p$. By the Weil pairing formula for an isogeny,
$u^{p+1}\Gamma_{E'}=n\Gamma_E$. Together with (3) and the independence of the lifts, this proves (4).

## 2. The two local coordinates and the Frobenius transposes

The exact zero-digit calculation works over $W$ with
$$
             G_{pa}\equiv G_a^p,\qquad
             pG_{e+a}/(e+a)\equiv G_a \pmod p .                       \tag{5}
$$
To specify the change, its additive coordinates (2) are already written with $\varphi^{-1}$. The parameter estimate (3) needs only $[p](t)\equiv-t^q\bmod p$. In (4)–(5) there use the same integer multiple $j$ of the first point with $I_a\ne0$ modulo $p$. The unit logarithm has $pF_{pa}\equiv\varphi F_a$ and the integer factors $I_m$ are fixed by Frobenius. The argument with $I_{pa}-I_a\equiv a(I_{e+a}-I_a)\bmod p^2$ therefore gives (5) and the second coordinate $I_a D_a$ with precisely the inverse Frobenius in (1). It also gives integrality of both terms in (5) and of $D_a$. In general the pair of coordinates for a projected ratio is $I_a(-\bar G_a/a,\bar D_a)$ with the actual amplitude $I_a$ of its formal vector. The integer pair and its Cartan translates generate on this orbit as in that calculation.

Here are the Frobenius versions of the identities needed for variation, with integral coefficients reduced in the formulas:
$$
 \begin{split}
 (b-1)!G_b &=\beta^{b-1} G_a^p,\\
 G_{q-p+a}&=-(b-1)!\beta^{a-1}G_{1+(b-1)p},\\
 G_{p+a-1}&=b!\beta^{-b}\left(\partial G_b/b+\theta G_b\right)^p,\qquad
 \partial=6B\partial_A-\tfrac43 A^2\partial_B .
 \end{split}                                                        \tag{6}
$$
The first is R1763, §2 over a perfect field, applying Frobenius to $(b-1)!G_b^p=\beta^{b-1}G_a$. For the last use (6) there at index $b+1$ and $n=1$, and use $K_{1,b}=-\partial G_b/b-\theta G_b$ as in [the rational residue-disk calculation](R2119-the-zero-digit-determinant-is-constant-on-every-rational-supersingular-disk.md). For the middle identity use [the torsion-pole boundary calculation](R2119-the-divided-kronecker-boundary-and-all-positive-digit-angles.md) at odd index $j=b-1$. Its §§1–3 are unchanged over $k$ since the integer multiple and all simple residues of the auxiliary function are rational over $\mathbf F_p$. In §4 the coefficient read by Cartier at the first comparison now has an inverse Frobenius. Thus $\bar K_{j,p-1}=(\bar G_{1+jp})^{1/p}$, as $\beta^{p-1}=1$. The second comparison is $\bar G_{q-j}=-j!\beta^{-j}\bar K_{p-1,j}^p$, keeping the outer Frobenius of R1763, (6). The two powers cancel by symmetry of $K$ and give the middle identity since $q-j=q-p+a$ and $-j\equiv a-1\bmod p-1$.

## 3. Trace invariance, including the parameter invisible to differentiation

Over $W[t]$ vary the equation by
$$
             A(t)=A+6pBt,\qquad B(t)=B-\tfrac43p A^2t .
$$
Use $\delta f=f(t)-f(0)$ and the two separate reductions
$$
        R_a(t)=\overline{\frac{\delta G_{pa}}{pa}},\qquad
        S_a(t)=\overline{\frac{a-1}{pa}\delta G_a
                              -\frac{\delta G_{e+a}}{e+a}}.
$$
Both expressions are integral before reduction. We record the estimates in detail to distinguish a coefficientwise polynomial calculation from a calculation on Frobenius-fixed parameters. The following consequences of §§1–3 of the rational residue-disk theorem hold over $W$:
$$
 \begin{split}
 \deg R_a&\le a+1,\qquad \deg S_a\le p+1,\\
 [t^{p+1}]S_a&=-\beta^{p+1}\bar G_a,\qquad
 [t^p]S_a=\beta\bar G_{p+a-1}(0)/(a-1),\\
 R'_a&=-\beta\bar G_{(a-1)p+1}(t),\\
 S'_a&=-\overline{\partial G_a}/a+
                R_0(t)\bar G_a+\beta\bar G_{q-p+a}(t),
       \qquad R_0(t)=\overline{pG_{q+1}(t)} .
 \end{split}                                                        \tag{7}
$$
The last two equalities can be read pointwise at every $t\in k$. In particular no derivative of $\varphi^{-1}$ occurs here.

For verification, the logarithm truncation in §1 there uses only supersingularity and $[p](v)\equiv-v^q$ for $v=X^{-1/2}$, so the removed coefficient $c_q$ again satisfies $c_q\equiv-1$ and the conclusions including (7) there and integrality of $pG_{q+1}$ hold over $W$. The weight bounds of §2 there give $\deg G_{pa}\le a+1$ modulo $p^2$ and constancy of $G_a$ modulo $p$. By (5) the reduction of $G_{pa}$ is also constant as a polynomial, since it has degree $<q$ and is constant on $k$. Thus both $R_a$ and $S_a$ are defined, the latter by $pG_{e+a}\equiv(a-1)G_a$ coefficientwise. For their top terms the input change on inverting the integral truncated logarithm is still
$$
               z-\beta t z^p+\big((\beta t)^{p+1}-d_0t\big)z^q
                         \pmod{p,z^{q+p}}
$$
for a scalar $d_0\in k$. This follows from additivity below $q$ and the vanishing of the derivative of the change in characteristic $p$, exactly as in (8) there. The coefficients of $t^{p+1}$ and $t^p$ in the integral part of $X_{q+a-3}$ are therefore $\beta^{p+1}(a-2)X_{a-2}$ and $-\beta^p X_{p+a-3}(0)$. The removed term divided by $p$ has varying contribution of degree at most two at this weight, and $\beta^p=\beta$. This gives the degree and coefficient assertions in (7). Finally the two partial derivatives in §3 there, taken *before* summing the low and high pieces, are exactly the two derivative formulas in (7). The correction from the fixed to the moving tangent is still an integral tangent times $p^2$, which does not affect either piece since their derivatives in the two frame directions have denominator at most $p$.

Since $\varphi^{-1}$ reduces on $k$ to the $p$th power, $\delta\bar D_a=R_a(t)^p+S_a(t)$ at each $t\in k$. Moving the Frobenius across the trace gives
$$
 \operatorname{Tr}(\delta h_a)=\operatorname{Tr}(L(t)),\qquad
 L=G_bS_a-G_aS_b+G_b^p R_a-G_a^p R_b
$$
with coefficients reduced. By (7) the terms of degree $p+1$ cancel. By (6),
$$
               G_bG_{q-p+a}=-G_a^p G_{1+(b-1)p}.
$$
Hence the derivative of $L$ at every $t\in k$ is the constant
$$
                   \Psi=G_a\frac{\partial G_b}b-G_b\frac{\partial G_a}a.
$$
This is a polynomial identity since $\deg L\le p$. The remaining invisible coefficient is
$$
 [t^p]L
 =\frac{\beta G_bG_{p+a-1}}{a-1}
             -\frac{\beta G_aG_{p+b-1}}{b-1}=-\Psi^p
$$
by the first and third equations of (6), since $a-1\equiv-b\bmod p$. Thus
$$
                      L(t)=\Psi t-(\Psi t)^p .
$$
Its trace vanishes for all $t\in k$.

The argument for a scaling by $u\in1+pW$ is the same as for rational lifts. In particular $\varphi^{-1}(u^{pa})\equiv1\bmod p^2$, and the two possible terms from $G_a$ and $G_{e+a}$ cancel by (5). The variation direction and the scaling direction are a basis of the two tangent directions because the discriminant is a unit. Iterating with parameters in successive powers of $p$ and passing to the limit proves trace invariance on the whole disk. For a Teichmüller scale $u=[v]\in W^\times$, all three terms in $D_a$ scale as $u^a$, including the term with inverse Frobenius. Thus $h_a$ and $\beta$ scale by the same $v^{p+1}\in\mathbf F_p^\times$. This proves well-definedness and Frobenius invariance of $F_a$ in (1). For a rational model and rational lift it is $h_a/\beta$.

## 4. The period relations at nonrational invariants

For this assertion add the Hilbert exponents of a lift and its coefficientwise Frobenius conjugate on the *same formal labelled ratios*, using a common primitive $\zeta_p$ in $\operatorname{Frac}(W)(\lambda)$ to express both exponents. Write $\Gamma=\overline{(\zeta_p-1)/\lambda^{p+1}}$, so $\Gamma^p=-\Gamma$. At paired zero-digit orbits the result on amplitudes $I_a,J_b$ is, up to the fixed sign convention,
$$
              \operatorname{Tr}_{k/\mathbf F_p}
                       ((h_a+h_a^p)I_a J_b/\Gamma^p).
$$
This uses the two-coordinate calculation of §2 and the field calculation of [the complete local symbol theorem](R2119-the-complete-first-level-local-symbol-obstruction-on-rational-good-disks.md), §1.

We give the details explaining why the other pairs disappear in the *sum*. At positive digit weights write $m=i+pj$, $m'=j+pi$, $l=p(p+1)-m$, $l'=p(p+1)-m'$, with both digits in $[1,p-1]$ and outside the trivial and cyclotomic orbits. The local readings there are $L_m I_m$ with $L_m=-\bar G_m/m$ and $I_{m'}=I_m^p$. They follow over $W$ as in the divided boundary theorem, since these depths are prime to $p$ and the integral series estimates are unchanged. The transpose remains valid as an equality in $k$,
$$
                       m L_m L_l=m'L_{m'}L_{l'} .                   \tag{8}
$$
In fact the Kronecker identity giving the transpose is
$$
       \bar G_{i+pj}=-(p-i)!\,\beta^{i-p}
                                      (\bar K_{j,p-i})^p .
$$
For the interior it is (6) of R1763. In the extension at index $p-1$ the comparison is again valid at positive degree because only a constant can remain. For the other edges the outer $p$th power follows by §2 above, and the comparison up to exponent $p-1$ is valid as in the boundary calculation. In particular whenever $i=1$ or $j=p-1$ the indicated kernel is exactly the one computed there or its transpose. For $i=1$ the digit $j$ is odd and at least three, and for $j=p-1$ the digit $i$ is even and at least two. Symmetry and Wilson's identity give (8), since $\beta^{p-1}=1$ and the two digits have equal parity.

For $i\ne j$ the sum of the two coefficients of the first product in (8) for the two lifts is in $\mathbf F_p$. By (8) the same coefficient multiplies $I_mJ_l$ and $(I_mJ_l)^p$. Its trace after division by $\Gamma^p$ is zero. When $i=j$ the amplitudes already lie in $\mathbf F_p$ and the same conclusion holds. The trivial orbit disappears by the division-polynomial relation as in the complete local symbol theorem, §2. The orbit of $2$ disappears by the same Miller calculation: over $\operatorname{Frac}(W)$ the formal $[-p]$ is a Lubin–Tate series since it reduces to $T^q$. Thus its Tate module over this field has full integral Cartan structure, the only local input needed for that calculation.

Apply the Steinberg relation on each lift and add. With all other contributions now zero, the argument in [the exact Steinberg theorem](R2119-the-period-polynomial-space-of-all-three-term-coordinate-symbol-identities.md) applies to $h_a+h_a^p$, hence to $F_a$. In particular the function $x\mapsto (F_a(x))_a$ takes values in the restricted even period polynomial space after [the determinant transform](R2119-the-exact-parabolic-symbol-of-the-shallow-hilbert-determinants.md), and in the minus parabolic cohomology of the normalizer after [the explicit nonsplit injection](R2119-a-corrected-shallow-symbol-on-the-original-nonsplit-normalizer-curve.md).

## 5. The global CM sum

Let $K$ be the field of $\mathcal O$, $H$ its ring class field. By complex multiplication the $j$-values form a single simply transitive orbit under $\operatorname{Gal}(H/K)$. The inert $p$ is principal, prime to the conductor, and splits completely in $H/K$. Fix the identification of each $H_v$ over $p$ with $K_p=\operatorname{Frac}(W)$ extending the same identification of $K_p$. For a fixed CM $j\in H$ the reductions at the places $v\mid p$ are then exactly the terms of $g_{\mathcal O}$, with repetitions.

We may take a CM equation $E/H$ of this invariant having good reduction with $q$-Frobenius $[-p]$ at every $v\mid p$. Here is a justification including reduction to an elliptic invariant. Potential good reduction holds by integrality, and the reduction is supersingular by the CM criterion. Identify the geometric special curve with the model of §1. Choose $\alpha\in\mathcal O$ reducing to an element of $k\setminus\mathbf F_p$ at $p$. Its norm is prime to $p$, and its reduction acts over $k$ since the $q$-Frobenius is scalar. On the marked deformation space the quotient by the lifted kernel of this isogeny, using the special identification given by the isogeny, is an endomorphism over $W$. Its derivative on the special tangent is the ratio of the two eigenvalues on de Rham cohomology, in some order. They are the two distinct conjugate reductions of $\alpha$, since its characteristic polynomial has these roots. Equivalently, the derivative is the ratio of its scalar on the quotient by the Hodge line to its scalar on that line. This is the same Hodge filtration computation as in [the theorem on approximation of every good supersingular lift by odd-class-number CM points](R2119-odd-class-cm-points-approximate-every-good-supersingular-lift.md), §3. In particular the derivative is not one. The fixed lift is unique by Hensel's lemma and defined over $W$, also unique after any complete finite extension. Our original geometric CM lift is fixed, so this supplies a good local equation of its actual invariant over $W$ with the prescribed special model. Starting with an equation over $H$, we can match these local forms by weak approximation on twists, as the groups of local powers of exponent $2$, $4$ or $6$ appropriate to the invariant are open. All CM endomorphisms are defined over $H$ since their scalars on the invariant differential lie in $K\subset H$ and determine them in characteristic zero.

Let $L=H(E[p])$, choose a generator $P$ of $E[p]$ over $\mathcal O/p=k$, and take $\zeta_p=e_p(P,\tau P)$ with $\tau$ as in §1, identifying $\mathcal O/p$ with $k$ via the differential embedding. The Galois group over $H$ lies in $k^\times$. Locally $E[p]$ generates $\operatorname{Frac}(W)(\lambda)$ since all the labels lie there and $t(P)$ has valuation $1/e$. The degree is thus $e$ locally, hence globally. There is one place of $L$ over each $v\mid p$ of $H$.

At such a place write $u_v=\overline{t(P)/\lambda}$. For each $z\in k$ the local label of $zP$ is $u_v z$, by the differential of a CM representative of $z$. By (4), bilinearity and the determinant of multiplication by $u_v$,
$$
        \Gamma_v=\overline{(\zeta_p-1)/\lambda^{p+1}}
                       =u_v^{p+1}\kappa_\tau\beta_v .                \tag{9}
$$
In particular the leading scalar here uses the **same global** primitive root in every local symbol.

Use two global coordinate-ratio classes projected by the Cartan idempotents for the orbits of $a$ and $b$. Choose the formal amplitudes $I_a,J_b$ using the global labels $zP$. If $a=b$, (2) is automatic by antisymmetry. Otherwise these orbits are distinct and the amplitudes can be arbitrary in $k$ independently, by the integer-multiple construction and its translates in §2. These projections are taken modulo $p$ by integral products of powers of the ratios. The ratios are units at every finite place away from $p$. Indeed after a local extension to good reduction there, distinct nonzero $p$-torsion coordinates up to sign have distinct finite reductions by étaleness and the degree-two quotient by inversion. A change of equation cancels in the ratios. Two units have trivial $p$-Hilbert symbol away from $p$.

The only contributions in global reciprocity are therefore the places (9). Measured in powers of the chosen $\zeta_p$, their exponents are, up to one common sign,
$$
 \operatorname{Tr}_{k/\mathbf F_p}
   \left(\frac{u_v^a I_a\,u_v^b J_b\,h_a(E_v)}{\Gamma_v^p}\right)
   =\operatorname{Tr}_{k/\mathbf F_p}
   \left(\frac{I_a J_b}{\kappa_\tau^p}
                               \frac{h_a(E_v)}{\beta_v}\right).
$$
Here $u_v^{p+1}$ and $\beta_v$ belong to $\mathbf F_p^\times$, and $a+b=p+1$. Hence nondegeneracy of the trace pairing actually gives
$$
                    \sum_{v\mid p} h_a(E_v)/\beta_v=0\quad\text{in }k .
$$
Taking the half trace proves (2) by §3. There is no division by the order of a class group.

## 6. Brandt stability and the rank bound

Fix the field $K$, write $\mathcal O_c=\mathbf Z+c\mathcal O_K$, $g_c=g_{\mathcal O_c}$, $h_c=\#\operatorname{Pic}(\mathcal O_c)$ and let $\chi_K$ be its quadratic character. For $\ell\ne p$ the Brandt operator $B_\ell$ sends a geometric class to the sum over cyclic subgroups of order $\ell$, retaining multiplicities. Then
$$
 B_\ell g_c=[\mathcal O_c^\times:\mathcal O_{c\ell}^\times]\,g_{c\ell}
     +\begin{cases}
         (1+\chi_K(\ell))g_c,&\ell\nmid c,\\
         (h_c/h_{c/\ell})g_{c/\ell},&\ell\mid c .
       \end{cases}                                                  \tag{10}
$$
The multiplicities are integers before reduction. Indeed prime-to-$p$ cyclic subgroups specialize bijectively and formation of the quotient commutes with good reduction. On a CM lattice the subgroups correspond to index-$\ell$ overlattices. If $\ell\nmid c$, the lines stable by the maximal local order give the $1+\chi_K(\ell)$ horizontal isogenies, each acting by an ideal-class permutation. All other lines are generated locally by units and have target order $\mathcal O_{c\ell}$. If $\ell\mid c$ there is a unique ascending line with target the extension of the lattice to $\mathcal O_{c/\ell}$. This is immediate on a local basis $1,\ell^t\omega$ with $t=v_\ell(c)>0$ and $\mathbf Z_\ell[\omega]$ the maximal local order. The ascending line is generated modulo $\ell$ by $\ell^t\omega$ and all other lines are generated by units. The extension map on ideal classes is surjective by taking representatives prime to the conductor, giving the displayed fibre size. In both cases each descending target class occurs with multiplicity $[\mathcal O_c^\times:\mathcal O_{c\ell}^\times]$. Its reverse ascending subgroup is unique, so it determines a unique isomorphism class of descending isogenies. On a fixed source the possible kernels in this class form one orbit under its automorphisms, with stabilizer exactly the units preserving the overlattice. This proves (10).

Write $\mathscr B$ for the Frobenius coinvariants of $\mathbf F_p[\mathscr S]$, $\mathscr G$ for the span there of the $g_{\mathcal O}$ in (2), and $\mathscr P$ for the restricted period polynomial space of weight $p-1$. The map to determinants followed by the determinant transform factors as
$$
         \mathscr B/\mathscr G \longrightarrow \mathscr P
                       \hookrightarrow H^1_{\rm par}(\Gamma_N,\mathbf F_p)^- .
$$
In particular its rank is at most
$\min(\dim\mathscr B-\dim\mathscr G,\lfloor p/12\rfloor)$.
For example all rational supersingular classes lying in the indicated CM span have vanishing determinants. A nonzero value at a rational class forces that class to survive in the Brandt quotient by the CM span, independently of any Hecke-equivariance assertion on this last map.
