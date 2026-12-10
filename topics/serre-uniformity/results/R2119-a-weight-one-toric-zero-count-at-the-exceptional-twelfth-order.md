# A weight-one toric zero count at the exceptional twelfth order

**Proved.** Let $E/\mathbf Q$ be non-CM, $J=j(E)$ and $p>37$ an actual exceptional prime with $p\equiv3\bmod4$. Write $K$ for the normalizer quotient and $T$ for the rotation group of order $n=p+1$. Suppose the image of inertia at $p$ in $T$ has index three. Write $d=|\operatorname{disc}K|$ and outside $6p$ put
$$
 U_0=\prod_{\substack{v_qJ>0\\3\nmid v_qJ}}q,\qquad
 V_C=\prod_{\substack{v_q(J-1728)>0,\ 2\nmid v_q(J-1728)\\I_q\ \mathrm{in\ the\ Cartan}}}q,\qquad
 S=\prod_{\substack{v_qJ<0\\2\nmid v_qJ}}q .
$$
Then for every $\epsilon>0$,
$$
        d\,U_0\,V_C^{\mathbf1_{p\equiv3\bmod8}}
                                  \gg_\epsilon p^{1/4-\epsilon}.          \tag{1}
$$
There is **no factor from any pole**, even at odd widths. In particular if $p\equiv7\bmod8$, all positive odd shifted contacts in the Cartan disappear as well. For $p\equiv3\bmod8$, unless two is inert in $K$, the projective inertia at two has order three and the binary sign is unramified there, we also have
$$
                         d\,U_0 S\gg_\epsilon p^{1/4-\epsilon}.          \tag{2}
$$
The constants may be ineffective. No restriction on the number of primes dividing $n$ or on the height is imposed.

The argument trades the order-four part of the rotation for a quadratic character of $k=\mathbf Q(\sqrt{-p})$. The resulting modular form has **weight one**. Vanishing for every ideal class twist would give too many zeros at full level. This is related to the horizontal toric approach of A. Burungale and H. Hida, [*André–Oort conjecture and nonvanishing of central L-values over Hilbert class fields* (2016)](https://doi.org/10.1017/fms.2015.30). We give the varying-level count and local vectors directly.

## 1. The dihedral change of induction

The full group is the actual projective normalizer by [R1](R1-exact-remaining-image.md). The twelfth-power signature of [R21](R21-twelfth-power-signature-and-cm-twists.md) on the projective tame units, after orientation, makes the exponent $a$ satisfy $12(a-1)\equiv0\bmod n$. The determinant modulo squares is nontrivial on inertia, so $a$ is odd. The index assumption implies $3\mid n$ and $9\nmid n$. Consequently $12\mid n$, $p\equiv 2\bmod3$, and $3$ splits in $k$.

Take a character $\nu$ of $T$ of exact order twelve, considered over $K$. Write $\nu=\nu_4\nu_3$ with exact orders four and three. Then $\nu_3$ is unramified at $p$ while $\nu_4$ has full order four there. The projective field cut out by $\ker\nu_4$ over $\mathbf Q$ has dihedral group of order eight with rotation $r$ of order four. It contains $k$ since the determinant modulo squares cuts out $k$ and on rotations equals $\nu_4^2$. Its subgroup over $k$ is a Klein four group $\langle r^2,s\rangle$, with $s$ a reflection. Choose a quadratic character $\theta$ of that group with $\theta(r^2)=-1$ and inflate to $G_k$. Thus on $G_{kK}$ it agrees with $\nu_4$. Moreover
$$
               \theta|_{\mathbf A_\mathbf Q^\times}=\chi_k\chi_K .
$$
Indeed the transfer of $r$ to the index-two subgroup is $r^2$, and the transfer of $s$ is $srsr^{-1}=r^2$. The product character on the right is negative on each.

Let $\phi$ be the canonical Gross character of $k$, taken in unitary normalization. For (1) use $e=0$ and $\lambda_*=1$. For (2) use $e=1$ and one ring class character $\lambda_*$ of exact conductor two in $k$. Write $\delta$ for the binary sign. Set
$$
       g=\operatorname{AI}_{K/\mathbf Q}\nu_3,\qquad
       \Psi=\phi\lambda_*\theta\,(\delta^e\circ N_{k/\mathbf Q}).
$$
The form $g$ is a cuspidal holomorphic weight-one dihedral form with central character $\chi_K$: the cubic character is anticyclotomic and distinct from its inverse. Also $\Psi$ restricts to $\chi_K$ on rational ideles, since $\phi$ restricts to $\chi_k$. At infinity it has angular weight one up to sign. For every ordinary class character $\lambda$ of $k$, induction in stages from $kK$ gives the identity of central values
$$
     L((f_{\lambda_*\lambda})_K,\nu\,\delta^e|_{G_K},1)
                        = L(1/2,g_k\otimes\Psi\lambda).                \tag{3}
$$
On the left we use the original algebraic normalization. In the induced tensor product the two expressions pull back the same characters to $kK$ because the quartic and quadratic factors agree there. This proves the identity including the ramified places.

Both $g$ and $\Psi$ are unramified at $p$. For $g$ this follows from the index three. The ramification group of order four in the dihedral quotient intersects the Klein subgroup in $\langle r^2\rangle$. Thus $\theta$ has the unique quadratic tame unit character on $k_p$, cancelling that of $\phi$. The extra binary pullback is unramified since the local norm squares residue units in the ramified quadratic extension. This removes $p$ from the level cost below.

## 2. A compact unit eigenvector

Let $R$ denote the left side of (1) or (2), according to the chosen $e$. Use an integral embedding $\mathcal O_k\hookrightarrow M_2(\mathbf Z)$ by its action on a basis. We claim that at finite places the representation of $g$ has a nonzero pure tensor fixed by the principal subgroup of some level
$$
                   M\ll R,\qquad p\nmid M,
$$
which on $\widehat{\mathcal O}_k^\times$ transforms by $\Psi_f^{-1}$. In this assertion use the unitary character, and the inverse corresponds to integrating against $\Psi$. Only a compact group is specified.

At primes $q\nmid6p$ the local data are as follows.

* A pole gives no projective inertia. The Tate twisting sign is scalar and the unipotent part vanishes in the prime-to-$p$ image. The extra binary factor for $e=1$ can ramify exactly at odd widths.
* At a cubic contact the inertia in $T$ has order three. Its fourth-order character is trivial there, and the cubic component may enter $g$. At a linear odd shifted contact the inertia is $T[2]$. Its value under $\nu_4$ is $(-1)^{n/4}$. The binary character has value $-1$ there, so this ramification cancels for $e=1$ and is absent also for $e=0$ when $8\mid n$. These assertions use the tame automorphism orders on a good model and the squareclass $J-1728$.
* Reflected contacts are included in $d$. At such a prime the image on inertia is a reflection, and over $K$ the cubic character is unramified. All characters at the moving primes are tame.

These cases exhaust the ramification, by the local calculation of [the external support theorem](R2119-the-weighted-external-rotation-support-and-the-height-of-the-original-invariant.md). In particular outside $6p$ only primes dividing $R$ need be included, to exponent one. We detail existence of the vector; having just a conductor bound would not suffice.

If $k_q$ is split its unit torus is diagonal up to integral conjugacy. If inert the reduction of its units is the nonsplit torus. At $q\nmid6p$ where $g$ is principal series its principal-level-$q$ invariants contain the corresponding finite induction, by restriction to the maximal compact and the Iwasawa decomposition. This includes the unramified case. The induction contains every unit-torus character of the right central restriction: for the nonsplit torus its action on the projective line is transitive with central stabilizer, and for the split torus the open orbit has this stabilizer. A ramified $K_q$ gives a principal series here since an unramified cubic character of a ramified quadratic field trivial on rational scalars is trivial (its value on a uniformizer squares to one). If $g$ is cuspidal locally, $K_q$ is unramified quadratic and the inducing residue character is nontrivial cubic. Its principal-level-$q$ invariants contain the finite cuspidal of that label by the tame local correspondence, as used in [the finite type argument](R2119-rotation-differences-at-every-individual-supercuspidal-form-including-the-quartic-type.md). The split torus contains every central-compatible weight in this restriction; the nonsplit one omits just the two inverse cubic labels, by the finite cuspidal character formula. Our unit character has order at most two at these primes. Where both data are unramified just take the spherical vector, including at $p$.

At three the torus of $k$ splits, so the required compact unit character occurs by the Kirillov model: use a compactly supported function on $\mathbf Q_3^\times$ supported on units and transforming by the prescribed character in the ratio coordinate. Central compatibility supplies the scalar action. At two, when the torus splits use the same argument. For an unramified quadratic torus and a principal series, restriction of the induction to the torus acts on a transitive projective line with central stabilizer, giving every compatible unit character. Indeed the local field torus is rational scalars times its units. For $K_2$ ramified the cubic character is unramified because the residue field has two elements, hence trivial as above. For $K_2$ split the induction is principal as well. The only remaining case is inert $K_2$ with a ramified cubic. In that case the cyclic projective inertia in $T$ then has order three, since the geometric automorphism group modulo sign in characteristic two is cyclic of order dividing three or contained in $A_4$, and the potentially multiplicative case has trivial projective inertia. In (1) this same fact makes $\nu_4$ unramified on this inertia, so $\theta$ is unramified at two as $k_2$ is unramified. The level-two cuspidal type of $g$ is the sign of $\mathrm{GL}_2(\mathbf F_2)$, trivial on the nonsplit torus of order three, as required.

For (2) in this last case $\delta_2$ must be ramified. Its pullback to the unramified quadratic field has the same conductor exponent $a\ge2$, since the norm is onto on each unit filtration. The order-three ring character does not change this exponent and $\theta$ is unramified as above. We give an explicit compact-unit projection. Take $w$ a unit vector of the sign type of $g_2$ on $\mathrm{GL}_2(\mathbf Z_2)$. Its matrix coefficient is zero off the center times that compact group: by Cartan decomposition it suffices to check $\operatorname{diag}(2^j,1)$ for $j>0$, where conjugating one elementary unipotent of odd off-diagonal entry makes the entry even, giving opposite eigenvalues. Put $l=a-1$ and translate $w$ by $h=\operatorname{diag}(2^l,1)$. Write $\mathcal O_{k,2}=\mathbf Z_2[\omega]$ in the regular basis, with $\omega$ a primitive cube root. For a unit $u=A+B\omega$, the matrix $h^{-1}uh$ is integral exactly when $2^l\mid B$. On that subgroup its sign modulo two is $(-1)^{B/2^l}$. The prescribed character on these units is the same: it kills rational units, is trivial at depth $l+1$ and nontrivial on the quotient of the depth-$l$ residue space $\mathbf F_4$ by $\mathbf F_2$. Hence the squared norm of the prescribed character projection of $g_2(h)w$ is the positive measure of this subgroup by the matrix coefficient calculation. This supplies the remaining vector.

The costs at two and three are absolutely bounded. There are finitely many local quadratic algebras, and the finite-order characters on their units and uniformizers of the indicated bounded orders range over finite sets by the structure of local multiplicative groups. Only unit restrictions of $\Psi$ are needed. The integral regular embeddings are conjugate for each such algebra. Smoothness therefore gives a common principal level at the two fixed primes. Enlarge the exponent at two if necessary to have $M\ge3$.

## 3. A full set of ordinary twists and the count of zeros

Suppose the right side of (3) vanishes for every $\lambda$. Then the toric periods against $\Psi\lambda$ of every vector of $g$ vanish. We use J.-L. Waldspurger, *Sur les valeurs de certaines fonctions L automorphes en leur centre de symétrie* (1985), in the general central character form of X. Yuan, S.-W. Zhang and W. Zhang, *The Gross–Zagier Formula on Shimura Curves* (2013), Theorem 1.4, also stated in L. Cai, J. Shu and Y. Tian, [*Explicit Gross–Zagier and Waldspurger formulae*, §2, (2.1)](https://arxiv.org/pdf/1408.1733#page=13). Indeed if a period were nonzero, all local Hom spaces for this split algebra would be nonzero, giving the local sign hypotheses there by the Tunnell–Saito criterion. Pair a pure tensor of nonzero period with its complex conjugate to obtain a nonzero central value. This implication is for cuspidal representations and requires no regular discrete-series weight.

Take the finite vector of §2 and a weight-one lowest-weight vector at infinity, choosing the complex orientation so that the infinity character cancels $\Psi_\infty$. Explicitly conjugate the real torus to the scalar rotations by an archimedean translate. The weight-one type and its opposite under a negative determinant allow the choice of either sign. Denote this automorphic vector by $v$. Regard the underlying lowest-weight vector on the modular curve, evaluating at the upper half-plane point fixed by $k^\times$ (or its conjugate in the opposite orientation). Its value vanishes exactly when the translated vector vanishes at that adele. In the antiholomorphic description the same zero count follows by conjugation.

The products $v(t)\Psi(t)$ on the torus are invariant under its finite integral units, its archimedean factor and the rational idele center. The quotient by these and $k^\times$ is exactly the ordinary class group, since rational ideals are principal. Hence the toric periods, up to a common nonzero measure factor, are the Fourier coefficients of this function on $\mathrm{Cl}(k)$. All vanish, so $v$ vanishes on every class and **every unit marking**.

On the principal-level-$M$ modular curve each class supplies
$$
                  |(\mathcal O_k/M)^\times|/2
$$
distinct marked CM points in total. Indeed the lattice of the ideal has endomorphism ring $\mathcal O_k$, its automorphisms are exactly $\{\pm1\}$, and multiplying a full marking by a residue unit fixes it only modulo those automorphisms. Distinct classes give distinct underlying elliptic curves for the fixed embedding. The determinant labels the $\varphi(M)$ components and changes by the residue norm, surjective since $p\nmid M$ and $k$ has discriminant $-p$. Thus **each** component has at least
$$
                h(k)|(\mathcal O_k/M)^\times|/(2\varphi(M))
                      \ge h(k)\varphi(M)/2
$$
of these zeros. This count does not require choosing a nonvanishing value of $v$ on a preassigned component.

On some component the form is not identically zero. There its weight-one valence bound is $O([\mathrm{SL}_2(\mathbf Z):\Gamma(M)])=O(M^3)$, for example by raising to the twelfth power and using the discriminant form. Therefore total central vanishing would imply
$$
                           h(k)\ll_\alpha R^{2+\alpha}                 \tag{4}
$$
for every fixed $\alpha>0$.

## 4. The actual curve

If the order twelve occurs on the corresponding Gross system, [the common-order theorem](R2119-one-rotation-order-for-all-ideal-class-twists-of-the-gross-system.md) gives precisely the vanishing of the left sides of (3) for all ordinary $\lambda$. Every $\lambda_*\lambda$ in the second case has exact conductor two. This is an allowed order, distinct from four and greater than two.

If $R\le p^{1/4-\epsilon}$ then in particular $d\le p^{1/4}$, so the [trace-plane theorem](R2119-a-trace-plane-and-a-near-linear-discriminant-bound-for-every-nonprincipal-rotation-field.md) forces class number one for $K$ once $p$ is large. By [full height and the fixed-field lower bound](R2119-full-absolute-height-from-a-single-missing-cm-rotation-for-every-actual-field-and-either-congruence-class.md) the order twelve must occur. But (4) contradicts $h(k)\gg_\alpha p^{1/2-\alpha}$ by Siegel's theorem for sufficiently small $\alpha$ in terms of $\epsilon$. This proves (1)–(2). In particular (1) prices neither the number nor the widths of poles, even when the binary sign is ramified at many of them.
