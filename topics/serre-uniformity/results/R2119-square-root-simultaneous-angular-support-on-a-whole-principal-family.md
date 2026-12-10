# Square-root simultaneous angular support common to an entire principal family from one true pole

**Proved.** Let $p$ be a sufficiently large actual exceptional prime of the non-CM rational $E$, and assume $J=j(E)$ has at least one pole. Write $C=\mathbf F_{p^2}^\times$ in the original marking and put $\eta=\chi_{-3}$. Let $\alpha$ be any odd character modulo $p$ of order greater than two. Use any one of the following situations.

1. $J$ is a rational cube with $K_p\ne K_3$, and $f$ is any non-CM normalized newform of weight two, level $3p$, character $\alpha\eta$, as in [the all-principal theorem](R2119-all-individual-principal-systems-of-level-three-p-on-original-rational-cubes.md).
2. $K_p=\mathbf Q(\sqrt{-3})$, and $f$ is any of the same forms as in [the spin recombination theorem](R2119-recombining-the-true-dihedral-inductions-in-the-eisenstein-noncube-case.md).
3. $E$ has good reduction up to local quadratic twist at 3 and $p$, and $f$ is any of the level $9p$ forms of [the two odd central types theorem](R2119-two-odd-central-types-and-a-positive-triple-product-zero-for-every-individual-form.md).

For each $f$ let $\mathcal A_f$ be the subset of the $p+1$ characters $\phi$ of $C$ extending $\alpha$ for which at least one of the indicated triple-product central values vanishes. In cases 1 and 3 use $R=\operatorname{Ind}_{K_p}\phi$ with either allowed three-type $S$; in case 2 use $\operatorname{Ind}_{K_p}(\phi\psi^{\pm1})$ and either spin, with $\psi$ the original cubic partition character. Inductions here use pullback to the actual Galois group. Take the intersection $\mathcal A=\bigcap_f\mathcal A_f$ over the **entire family at the given character and level** in the chosen row. Then
$$
     \{\phi_1\phi_2:\phi_1,\phi_2\in\mathcal A\}
                =\{\chi\in\widehat C:\chi|_{\mathbf F_p^\times}=\alpha^2\}.
                                                                  \tag{1}
$$
In particular, if $a=|\mathcal A|$, then
$$
              a(a+1)/2\ge p+1 .
$$
The same $p$-angles work for **all** these $f$ at once, not just separately. In case 1 both three-types work simultaneously for every angle obtained from the Fourier support, and in case 2 one may also fix a common cubic direction on that support, as proved below. In case 3 we still allow the three-type to depend on the form. They require at least $a/2$ distinct unordered $p$-Cartan pairs. We count labels, without assuming distinctness of all the resulting $L$-functions after induction and possible twisting. In particular the fixed-field obstruction of case 1, equation (2) there, has its right hand side at least $2a$, rather than just eight when $a$ is large. The residue argument below also gives the corresponding support statement for actual nonzero Kummer localizations in level $9p$ without any good-twist hypotheses, using the same-point hypotheses for a pole only.

## 1. An integral first coefficient on the Cartan

Fix one genuine pole $q$. Put $N=3p$ and take the actual full $N$-marking $P$. As in the level $9p$ theorem, normalize the class $D_P$ by the degree of the canonical divisor on its component, writing $D'_P=D_P/(2g_0-2)$. For logarithms one can replace $D'_P$ by $[P]-[\mathfrak c]$ for the cusp in its Tate disk. Indeed the sixth power of the canonical sheaf has a meromorphic section with divisor supported on cusps, by the weight-twelve discriminant times $(d\tau)^6$. Thus the normalized difference between the chosen cusp and the canonical divisor is a degree-zero rational combination of cusps, torsion after clearing denominators by Manin–Drinfeld. This argument is on a geometric full-level component, a congruence modular curve. The rationalized abelian logarithm kills that class.

Keep a three-marking whose quotient is transverse with fixed affine slope zero, and vary only the $p$-marking. Write the Tate labels at $p$ as $(j,a)$ for $\zeta_p^j T^{a/p}$, with $T$ the Tate parameter, horizontal vector $(1,0)$. After choosing a compatible norm form for $C$, the actual identification up to scaling has the form
$$
                  (j,a)\longmapsto j+\lambda a+\sqrt\beta\,a,
                              \qquad \chi_p(\beta)=-1.
$$
Indeed scale the first basis vector to 1 and split the image of the second into its trace and trace-zero parts. Use $( -\lambda,1)$ as the initial transverse vector. For $z=x+y\sqrt\beta\in C$ let $m_z$ be the label map of the corresponding level theorem after multiplying both $p$-vectors by $z$, keeping the three-labels unchanged.

In a fixed embedding at $q$ take the logarithmic pairing of $m_z(D'_P)$ with the normalized $f$-differential. Divide by $t=T^{1/N}$ and by a nonzero constant independent of $z$, normalizing the transverse formula at the initial choice. The values are integral and their reductions $w_f(z)$ are
$$
        w_f(z)=
          \begin{cases}
            \alpha((x^2-\beta y^2)/x)\,\zeta^{\beta y/x},& x\ne0,\\
            0,&x=0 ,
          \end{cases}                                               \tag{2}
$$
where $\zeta$ is a primitive $p$-th root in the residue field, independent of $z$ and $f$.

To verify the formula, after multiplication by $z$ the transverse vector has coordinates $(\beta y-\lambda x,x)$ and the generator vector has coordinates $(x-\lambda y,y)$. For $x\ne0$, the quotient line thus has slope $\beta y/x-\lambda$, and the generator modulo this line has horizontal coordinate
$$
                 x-\lambda y-y(\beta y/x-\lambda)
                            =(x^2-\beta y^2)/x .
$$
The first change replaces the standard quotient parameter $(\tau+b)/N$ by the one with $b$ specified by that slope modulo $p$ and zero modulo three. The Chinese remainder theorem gives the indicated phase after removing the constant phase of $-\lambda$. The second change is exactly the diamond on the target generator. The 9-part, if present, has unchanged dual image in the three-label; any change of lift is invisible to the nebentype. The constant is the same for every transverse label, since the normalized differential in that frame has first coefficient one before the phase and diamond. In the $9p$ case the sum over lifts just introduces a constant factor three.

When $x=0$ the quotient kernel at $p$ is horizontal. In the 3-transverse frame the target elliptic curve now has parameter $p\tau/3$ up to translation. At its marked cusp the width is at most $3p$ for level $3p$, and also at most $3p$ for level $9p$ in this frame: the 9-generator has horizontal 9-part, since its dual image was horizontal on the original and all three lifts differ by the horizontal order-three kernel. Thus translation by $3p$ fixes the marked generator (indeed translation by $p$ suffices in a horizontal 9-frame). The map has ramification index at least $p^2/(3p)=p/3>1$ from the original parameter $t$. Hence the linear coefficient vanishes.

The higher coefficients are integral at $q$ in the same normalization. One way to check the possibly different cusp is to use the smooth proper $X_1(3p)$ or $X_1(9p)$ over the unramified splitting ring at $q$. The normalized differential is integral by its standard Fourier expansion: a vertical pole on the geometrically irreducible good fiber would already give a denominator in that expansion. Pullback along the marked quotient maps preserves regularity ($q$ is prime to the level and the Tate expansions are in the cusp parameters). The transverse normalization uses only roots of unity and factors of the level and three. Since $v_q t\ge1/3$ and $q\ge2p-1$, integration and division by $t$ leave only the linear term upon reduction: for $i>1$, $(i-1)/3>v_q(i)$. This proves (2), including its zero.

## 2. From a nonzero Fourier coefficient to the attached triple

Use Fourier coefficients $\sum_{z\in C}\phi(z)^{-1}w_f(z)$, identifying complex roots of unity of order dividing $p^2-1$ with their reductions through the same embedding. This identification is injective since $q\ge2p-1$ is prime to $p^2-1$. A nonzero coefficient lifts, by the common normalization, to a nonzero logarithmic pairing of the corresponding Cartan projector in characteristic zero. In this convention $m_z$ is the translate of $m_1$ by $z$ on the labels, so that the lifted projector has weight $\phi$. The translation of the canonical degree adjustment is Galois equivariant as in the cited level theorems.

The marking maps come from the product of the two label spaces. In the span of maps detected on the $f$-differential we may take the equivariant section used in the level $9p$ proof: changing representatives by maps with zero differential in that coordinate does not change any of these logarithms. The sum of the $\phi,\phi^p$ weight spaces is stable under the actual normalizer. Thus a nonzero pairing forces at least one individual contribution within **that pair**, with an allowed three-type. In case 2, the exact decomposition with $W\otimes T$ and the absorption of $\psi^{\pm1}$ are made only after retaining this pair. The logarithm transport and the strict-localization contradiction of the respective theorem now give the vanishing counted in $\mathcal A_f$. Neither the other Cartan pairs nor the other forms enter. Hence
$$
                   \operatorname{supp}\widehat w_f\subset\mathcal A_f.
$$

In (2) every dependence on the form has disappeared after the normalization. We fix the same embedding and the same marking for the entire family. Thus the very same Fourier support works for **all** $f$, and is contained in the intersection $\mathcal A$. This order of quantifiers is essential.

## 3. Reciprocal coefficients on the same residue disk

Take the conjugate form $\bar f$ in the same marking, with the same root of unity $\zeta$ and the same embedding at $q$, now with diamond character $\alpha^{-1}$ at $p$. Inversion of $z$ replaces $(x,y)$ by $(x,-y)/(x^2-\beta y^2)$. Directly from (2),
$$
               w_f(z)w_{\bar f}(z^{-1})
                  =\alpha(Nz)\,\mathbf1_{x\ne0},\qquad Nz=x^2-\beta y^2.
                                                                  \tag{3}
$$
This uses inversion of the label, **not** an action by complex conjugation on the local residue field.

The right side has Fourier support exactly all extensions of $\alpha^2$. In fact the missing line $x=0$ is a single coset of $\mathbf F_p^\times$. Untwist by $\alpha\circ N$ to work on the quotient of order $p+1$. The function $1$ minus a point mass has transform $p$ at the identity and a negative root of unity at every other character. None is zero in characteristic $q$, and lifting back contributes the unit $p-1$.

By complex conjugation of the complete triple functions, $\mathcal A_{\bar f}$ is the inverse of $\mathcal A_f$: dualizing all the finite labels preserves the allowed set, including the two possible signs in case 2. Inversion in the argument of the second function in (3) thus puts both Fourier supports inside the intersection $\mathcal A$. Fourier transform of a pointwise product is normalized convolution; $|C|$ is invertible in the residue field. This proves (1). The number of unordered products is at most $a_f(a_f+1)/2$, as asserted.

For the purely arithmetic version define $\mathcal A_f$ using nonzero logarithmic detection on an algebraic vector of the map span in the indicated $\{\phi,\phi^p\}$ block, at **some** finite-place embedding. Such a label gives a Kummer summand with nonzero localization at every embedding by the transport theorem. For this definition the same conjugation identity holds: apply complex conjugation to the algebraic maps, coefficients and point and use the original finite embedding composed with the inverse conjugation. This preserves the numerical nonzero pairing while changing the coefficients to the conjugate ones. The marking of the conjugated point differs by the actual representation of complex conjugation; reindexing the maps to evaluate again at $P$ preserves the entire paired block since the marking change belongs to the true normalizer at $p$. The three-factor ranges over the full allowed label maps. Thus the conjugate assertion here does not require algebraicity of any complex central value. The computation of (3) still uses only one fixed residue disk at $q$.

The conclusion does not require a large prime factor of $p+1$ or a bound on the number of its factors. It does require a pole; a first coefficient at a smooth elliptic contact is not given by (2).

## 4. Simultaneous low labels in level $3p$

One can keep the three-label as well. At this level let the quotient lines and generator labels vary independently at both primes. The preceding transverse formula factors as the product of (2) and its three-analogue with character $\eta$ and a fixed primitive cube root. Indeed the two slopes give independent phases by the Chinese remainder theorem, and the generator multiplier is the product of the two diamond factors. If either line is horizontal the linear coefficient is zero: the quotient Tate parameter in $t$ has exponent at least the square of the product of the horizontal primes, and the order of the nonhorizontal generator part at the target divides the product of those primes. Concretely, with product $d$ of horizontal primes, the target parameter on the upper half-plane is $d(\tau+b)/(3p/d)$ and the generator becomes horizontal after multiplication by $d$, so the width divides $d$. Thus the local ramification index is at least $d$.

In case 1 take the actual order-eight torus at 3. The three-analogue has Fourier support of size at least three since otherwise its reciprocal product, exactly as in (3), would have at most three frequencies instead of four. Here the function for the conjugate form is the **same** at 3 as $\eta^{-1}=\eta$. Hence its support meets each of the two pairs of odd-centered characters of that torus. Projecting independently gives both three-inductions for every $\phi$ in the support of (2), on every $f$. All calculations are in the label space before restriction to the joint Galois image, so intersections between the division fields cause no loss.

In case 2 use the four-dimensional three-label space $P_3=W\otimes T$ from the spin recombination theorem. Here we can work on the abstract induced label space, with one generator per line subject to the diamond relation, before passing to any quotient. Fix the spin $W$ and split $T$ into its two cubic lines on the inverse image of $A_4$. Choose an algebraic vector on one of $W\otimes\psi^{\pm1}$ on which the three-coefficient functional is a unit. Such a vector exists with integral coordinates: the matrices of an algebraic splitting and its inverse have denominators at only a fixed finite set of rational primes, and the three-coefficient functional is nonzero on reduction. Enlarge the absolute lower bound for $p$ to avoid that set at $q$; all three-label spaces and their group actions here belong to a fixed finite group. This choice is independent of $f$ and the $p$-weight. Pairing with the $\phi$-line and allowing simultaneous reflection now gives exactly the tensor with $\operatorname{Ind}_M(\phi\psi^a)$ for that chosen sign $a$. Its nonzero coefficient gives (1) of the spin recombination theorem with this common direction throughout the Fourier support.
