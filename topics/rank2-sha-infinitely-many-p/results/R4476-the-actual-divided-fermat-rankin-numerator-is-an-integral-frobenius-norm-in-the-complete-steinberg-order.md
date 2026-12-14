# R4476 — The actual divided Fermat Rankin numerator is an integral Frobenius norm in the complete Steinberg order

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-actual-divided-fermat-rankin-numerator-is-an-integral-frobenius-norm-in-the-complete-steinberg-order.md)。以下保留全部证明正文。

# The actual divided Fermat Rankin numerator is an integral Frobenius norm in the complete Steinberg order

Use the original cubic label $q=19$ or $37$, a sufficiently large clean inert prime $p$, and the normalized trace
$$
 H^\#={\rm Tr}_{27q^2p/3q^2p}^{\rm av}
 \left(f_\eta V_p\frac{V_9(V_{q^2}W-q^{-1}V_qW)}{1-q^{-1}}\right).
$$
The quadratic fixed order $A$, its involutive extension $\mathbb T=A[U]/(U^2+p)$ and the free rank-one Fourier lattice $S=\mathbb T^\vee$ are those of the [integral primitive twist theorem](../notes/2026-12-14-the-integral-primitive-quadratic-twist-splits-the-entire-fermat-steinberg-hecke-order-and-forces-the-opposite-rankin-product-to-vanish-modulo-p.md). They descend to $\mathbf Z_p$ since the character and residual good traces are rational. Write $O=\mathbf Z_{p^2}$, $\sigma$ for its unramified Frobenius, and $z^\dagger=\iota(\sigma z)$ on $\mathbb T_O$. Here $\sigma$ fixes the rational Hecke operators and the primitive quadratic twist $\iota$ fixes $A$ and negates $U$.

There is a rank-one free $\mathbb T_O$-lattice of marked crystalline vectors and an element of it from one end of the genuine CM shell. Write $z$ for its coordinate in any generator using the adjoint Hecke action, as specified in (7). For a generator $L$ of $S_O$ over $\mathbb T_O$,
$$
                     eH^\#=U zz^\dagger L.                              \tag{1}
$$
All factors absorbed into $L$ are units. Changing the crystalline generator multiplies $z$ by a unit and makes the inverse adjustment in $L$. Thus the $p$-content of $eH^\#$ in $US_O$ equals that of $zz^\dagger$ in $\mathbb T_O$, including infinity for zero. The trace at $3$ and the difference at $q$ are included before passage to eigenlines.

## The compact old tests at unit determinant

Use the [original integral shell](../notes/2026-12-14-both-cm-torus-ends-annihilate-the-actual-weight-three-fermat-rankin-product-modulo-a-clean-inert-prime.md). Put $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, $B=K+Kj$ with $j^2=-p$, $jt=\bar t j$, and $s(a)=D((a))\nu^{-1}((a))/a$. At $\beta=a+bj$ the norm and harmonic coefficient are $Na+pNb$ and $a$. The original factor is $1/36$. It suffices in the compact calculations to use determinants prime to $3q$.

At $q$ the off-diagonal entries are the two components of $b$ times units. The first test selects the inverse image $C$ of the diagonal torus modulo $q$, the second the inverse image $B_0$ of one Borel. The same $s$ extends to the Borel by its diagonal. With maximal compact volume one, the local difference is
$$
 {\operatorname{vol}(C)\over1-q^{-1}}(e_{C,s}-e_{B_0,s}),             \tag{2}
$$
where $e_{J,s}$ equals $s/\operatorname{vol}(J)$ on $J$ and zero elsewhere. Indeed $[B_0:C]=q$. The difference of these nested projectors is an idempotent, self-adjoint for inversion combined with $\sigma$ on coefficients. The multiplier is a fixed $p$-unit.

At $3$ set $\mathfrak o=\mathcal O_{K_3}$, $v_\delta(\delta)=1$. The finite character $s_3$ has conductor $\delta^2$ since $27=3N(\delta^2)$ and $\nu$ is locally trivial there. Extend it by zero off the units. The initial Schwartz function is $s_3(a){\bf1}_{b\in\delta^2\mathfrak o}$. Representatives of $K_0(27)\backslash K_0(3)$ are the lower unipotents with lower-left entry $3h$, $h\bmod9$. On the Fourier transform the normalized trace multiplies by the indicator of $Q(a',b')\in3^{-1}\mathbf Z_3$. The two Fourier Weil indices cancel. This uses the unipotent and Weyl formulas in [Du–Yang, *Quaternions and Kudla's matching principle*, §2](https://people.math.wisc.edu/~tonghaiyang/2013-Du-YangFinal.pdf).

The inverse different is $\delta^{-1}\mathfrak o$. The primitive Gauss transform in $a$ has support $v_\delta(a')=-3$ by the exact character conductor. The transform in $b$ is constant on $\delta^{-3}\mathfrak o$ and zero elsewhere. Write $b'=t a'$. The norm constraint is $1+pNt\equiv0\bmod9$. Fourier inversion in $a'$ returns $s_3(a+p\bar t b)$ with its zero extension. The additive $t$-measure gives $\mathfrak o$ mass one: removing the cutoff and evaluating at $(1,0)$ gives one. The cutoff Fourier data are translation invariant by $\mathfrak o^2$, since changing $\delta^3a'$ or $\delta^3b'$ by $\delta^3\mathfrak o$ changes its norm by a multiple of nine. The result is supported on $a,b\in\delta^{-1}\mathfrak o$.

Choose $\xi\in\mathfrak o^\times$ with $N\xi=-p$ (this is a square in $\mathbf Z_3^\times$), and let $\beta(h)=ah+b\xi\bar h$. The allowed $p\bar t/\xi$ give the six norm-one residues modulo $1+\delta^3\mathfrak o$: the eighteen unit residues have norm image $\{1,4,7\}\bmod9$, and the six roots of unity are distinct in the kernel. Ratios $\bar h/h$ for unit $h$ give the three reducing to $+1\bmod\delta$; $h=\delta$ times a unit gives their negatives. On the proved support, a change by $\delta^3$ does not alter $s_3(a+p\bar t b)$. Each triple has additive mass $1/9$. Consequently the traced local function on this support equals
$$
 \frac19\sum_{i=0}^1\int_{\mathfrak o^\times}
         s_3\left(\frac{\beta(\delta^i h)}{\delta^i h}\right)dh,        \tag{3}
$$
with probability measure on $\mathfrak o^\times$.

For unit determinant each summand, with the Fourier support just established, is the extension by zero of a matrix coefficient on $J_i=\operatorname{Aut}_{\mathbf Z_3}(\delta^i\mathfrak o)$. If both coefficients are integral, $\beta$ preserves both lattices. If the smaller valuation is $-1$, unit determinant forces both to have valuation $-1$, and $\delta a$ has the same residue as either $\delta b\xi$ or its negative. The pole cancels on the basis of one of the two lattices, hence $\beta$ preserves it. For example $\beta(1)=a+b\xi$ and $\beta(\delta)=\delta(a-b\xi)$ for the first lattice. The determinant being a unit gives equality. If only $\mathfrak o$ is preserved, the line $\delta\mathfrak o/3\mathfrak o$ maps off itself, so $\beta(\delta h)/(\delta h)$ has valuation $-1$ for every unit $h$. This kills the other summand. Conjugation by $\delta$ handles the other lattice. Conversely stabilization of either lattice implies $v_\delta(a),v_\delta(b)\ge-1$ by solving from the images of $1,\delta$ using denominator $2\delta$.

On the nonzero vectors of $\delta^i\mathfrak o/3\delta^i\mathfrak o$ use the function equal to $s_3(h)$ at $\delta^ih$ for a unit $h$ and zero on the remaining line. Its scalar character on $\mathbf F_3^\times$ is nontrivial. Such scalar-equivariant functions form the four-dimensional finite principal series induced from the distinct characters $1,\epsilon_3$, hence irreducible. Each integral in (3) is the corresponding matrix coefficient against itself, normalized to be one at identity. By finite Schur orthogonality it is a rank-one orthogonal projector in this finite type up to the volume divided by four. All denominators are fixed $p$-units. The two terms yield identical global series: rational conjugation by $\delta$ sends $b$ to $-b$ while preserving $a$, the norm and the $q$ mask, and exchanges the two $3$-adic tests. Keep $i=0$ with multiplier two.

Let $P$ be the product of the two resulting finite group algebra projectors, using $i=0$ at $3$ and the difference in (2) at $q$. Transposing the choice of left versus right convention conjugates $P$ throughout. On the old type of the primary block the $q$ projector has rank one. In fact the two local characters on inertia are $\nu_q,\nu_q^{-1}$, distinct. In the finite principal series for these characters the diagonal torus has two fixed flags and one free orbit modulo its center on the remaining flags. The specified torus weight occurs on the open orbit and at exactly one of the fixed flags, so has multiplicity two. The corresponding Borel character has multiplicity one. This proves the rank assertion. The $3$-type just computed also occurs with multiplicity one per minimal local representation.

These are the same old multiplicity spaces as the minimal classical newvectors. At $3$ the latter is the appropriate Borel-character line in the same finite principal series. At $q$ conjugating $K_0(q^2)$ to the midpoint of its length-two segment gives the diagonal subgroup modulo $q$, with trivial character; its unique invariant line is on the open orbit. Fixed matrix units interchange the minimal line and the lines selected by $P$. Their denominators can be taken prime to all sufficiently large $p$, since these are representations of two fixed finite groups. For detail on exhaustiveness, representations with a principal-level-one fixed vector have inertial types among the finite principal, special and depth-zero cuspidal types. The two distinct ordered characters above at $q$ are fixed under $q$th powering, so the special and cuspidal alternatives cannot reduce to this pair. All the finite type orders are prime to large $p$. The selected finite principal series with distinct diagonal characters forces conductor exponent two at $q$ and exponent one at $3$. Equivalently this follows directly by the compact induced model after restriction to its maximal compact. All assertions concern the $P$-part at the localized good system; its occurrence in the full regular representation at old level can have larger multiplicity elsewhere.

## The two Frobenius maps and the crystal lattice

Use a fixed fine full old cover to implement (2)–(3), with the usual automorphism masses or descent through its fixed level group. Form the direct sum of $H^1_{\rm cris}(E_y)$ over the marked supersingular points and use the bare, contravariant isogeny sums. Apply $P$ and the good Hecke projector $e$; denote the resulting integral lattice by $M$. It suffices to take coefficients in $O$: choose supersingular models over $\mathbf F_{p^2}$ with square Frobenius $[-p]$. All homomorphisms between these models are defined over $\mathbf F_{p^2}$, as follows from the identical scalar Frobenius. The full prime-to-$p$ markings themselves are geometric labels; they need not be rational over this field. The matrices on the cohomology of the underlying curves and the finite character coefficients are defined over $O$.

The bilinear cup pairing summed with the stack masses is perfect on opposite old types. Indeed it is perfect on the initial sum and the denominators of the masses and of $P$ are $p$-units. The transpose of $P$ is $\sigma P$ by the finite orthogonality just computed. The transpose of a good bare operator is its quadratic twist: the dual isogeny gives the reversed correspondence with the central diamond. Thus $e$ is self-adjoint, since $\sigma=\operatorname{Ind}\nu$ as an Artin system is unchanged by the quadratic twist. Here and below the unramified scalar automorphism denoted by $\sigma$ is distinguished from this Artin representation by its argument.

There are two maps.
- The unique integral local ideal of norm $p$ gives the *linear* relative Frobenius correspondence $U_B$; it permutes the markings $y\mapsto y^{(p)}$ and uses the pullback for $E_y\to E_y^{(p)}$. Twice gives $-p$ with old central marking $[-p]$, which acts trivially since $\epsilon_K(-p)=1$. Its adjoint is $pU_B^{-1}=-U_B$.
- The *semilinear* crystalline Frobenius $\Phi$ on the fiber $H^1_{\rm cris}(E_y)$ is induced by the absolute Frobenius of $E_y$, a morphism over base Frobenius. This is an internal semilinear map at each index. It is natural for all homomorphisms over the perfect base, so commutes with the relative correspondences and carries $P$ to $\sigma P$. It requires no identification of an old marking with its Frobenius translate. At the actual $E_0$, for an integral CM basis $e_1,e_2$ with $e_1$ holomorphic, $\Phi(e_2)$ is a unit times $e_1$, whereas $\Phi(e_1)$ is $p$ times a unit times $e_2$. This follows from the two CM characters, supersingularity, and the integral Hodge and conjugate lines.

We recall the arithmetic normalization of $U_B$. In characteristic zero the coefficient system above is the standard two-dimensional algebraic representation of the definite quaternion algebra after splitting. One obtains it by choosing quasi-isogenies from $E_0$ and applying crystalline pullback; changing any such isogeny changes the frame by the standard quaternion action. Thus good operators have their weight-three Brandt normalization. Under Jacquet–Langlands, a unitary local $\mathrm{St}\otimes\mu$ transfers to $\mu\circ{\rm nrd}$; its integral ideal at a uniformizer gives $\mu(p)$ in the unitary normalization. The degree-one harmonic coefficient restores $\sqrt p$, the same norm factor as in the bare good operators. Hence it acts by $\sqrt p\,\mu(p)=a_p(g)$ in the arithmetic normalization. Equivalently the harmonic Brandt matrix coefficient has Fourier coefficient at $p^j n$ obtained by inserting the unique local ideal to the $j$th power: all isogenies of $p$-power degree between supersingular elliptic curves factor through the corresponding relative Frobenius. This checks the $U$ convention on both roots. The opposite ideal convention multiplies both conjugate uniformizer eigenvalues by the same sign and has no effect on the unit in (1). Strong multiplicity one and the preceding minimal old types identify the characteristic-zero block with the four weight-three new packets counted with their embeddings. The bad $U_3$ acts integrally by its expression in good operators from the fixed-tame transfer, and $U_q=0$. Consequently the full integral Fourier Hecke order acts on $M$ with $U=U_B$ in the stated convention.

Both $\Phi$ and $U$ have reduced image the Hodge line on each supersingular fiber. For $U$ this is the conjugate-filtration description with its permutation of indices. Each image contains $p$ times the target lattice, by Verschiebung or $U^2=-p$. These assertions descend to matching projected lattices since the operators commute with the projectors, with $\sigma P$ on the target for $\Phi$. Hence
$$
 \Phi M=U\overline M,\qquad J=U^{-1}\Phi:M\xrightarrow{\ \sim\ }
                    \overline M\quad\hbox{semilinearly},                \tag{5}
$$
where $\overline M$ uses $\sigma P$. Equality follows from the common image modulo $p$ and the containment of $p\overline M$. Thus $(v,w)\mapsto\langle v,Jw\rangle$ is perfect and $\sigma$-semilinear in the second variable.

The module $M$ is free of rank one over $\mathbb T_O$. The old matrix units at $3,q$ carry the marked Hodge block to the minimal supersingular weight-one Artin space. On this space the good operators, with the degree correction converting to weight three, give the same representation as on $US/pS$. This is the full tame identification by Hasse restriction, multiplication by the Kodaira–Spencer version of $d{\rm Hasse}$, and the integral level trace in the primitive twist theorem; it includes the divided CM vector. With the bare degree on weight one, the correction is already present. On $US/pS$ the good image is the full $A/pA$: the full ring is generated by the good operators, the good-integral $U_3$, and $U$, and modulo $U$ the latter contributes zero. Since $S$ is free over $\mathbb T$, $US/pS$ is its regular module over $A/pA$. Applying $U$ gives an isomorphism of good modules $M/UM\simeq UM/pM$. The right side is the Hodge block. Thus $M/UM$ is cyclic over $A_O/pA_O$. Nakayama gives a generator over $\mathbb T_O$, as $U$ lies in its maximal ideal. Both modules have the same rank four over $O$, so the surjection is an isomorphism. This also applies to $\overline M$.

## The actual one-ended vector

At a chosen old frame of the CM curve take a delta with value $e_2$ in its underlying crystalline fiber. Apply the old projector and primary idempotent to obtain $r\in M$. More explicitly, if $P_s$ denotes the old convolution putting the displayed mask on the right of the unprojected endomorphism sum, use $P=P_s^t=\sigma P_s$ on the delta with value $e_2$. Then $\Phi(P\delta_{e_2})=P_s\Phi(\delta_{e_2})$, and moving $P$ from the left inserts $P_s^2=P_s$ on the right. This fixes the phases without changing the Fourier numerator. By (2) and (3), for each $n$ prime to $3qp$,
$$
                 a_n(eH^\#)=c\,\langle r,T_n\Phi r\rangle,             \tag{6}
$$
with $c\in O^\times$ independent of $n$. Indeed the cup pairing with $e_2$ selects the $e_1$ component of $\beta^*e_1$. Starting with unprojected deltas gives the endomorphism sum with the full-frame stabilizer convention. Moving the self-adjoint finite idempotents across the bilinear cup conjugates their coefficients, exactly as does $\Phi$ on the second delta. Thus projecting both endpoints inserts one copy of each projector in the shell. This represents the actual lower-level trace, since (3) traces the original theta kernel with its norm mask. Its support condition at $3$ applies to the same quaternion at both ends. The normalization only involves $1/36$, fixed stabilizers and old volumes, the displayed trace and matrix coefficient scalars, the CM pairing, and the unit in $\Phi(e_2)$. All are units outside fixed primes. If using the dual harmonic convention gives $\bar a$, conjugating both indices, their characters and the old prime above $q$ gives the original series.

Both sides extend to integral functionals of $T_n$ on the full order. The good operators span its total characteristic-zero algebra: over a splitting field any two of the minimal eigensystems are separated by good traces by strong multiplicity one, and their polynomials are linear combinations of good index operators. Thus the functionals agree on the whole order. This requires no integral generation by good operators at $U$.

Write $r=z_0v$ for a generator $v$ of $M$. For $t\in\mathbb T_O$ the bilinear mass-cup adjoint is $\iota(t)$: this was checked on rational good operators and extends by their characteristic-zero generation and linearity. Also $J(tv)=(\sigma t)Jv$. Hence
$$
 a_1(t\,eH^\#)=c\,\langle v,\ tU\,\iota(z_0)(\sigma z_0)\,Jv\rangle.  \tag{7}
$$
The functional $t\mapsto c\langle v,tJv\rangle$ generates the full integral $\mathbb T_O$-dual because the two paired cyclic lattices are perfect duals. Write the one-ended coordinate in the adjoint convention $z=\iota(z_0)$; then (7) gives exactly (1). For the standard-action coordinate the factor is $\iota(z_0)\sigma(z_0)$. The assertions on contents apply in either convention.

## The first allowed digit

Choose a trace-zero generator $x$ of $A$ with $x^2=d\in p\mathbf Z_p$. Indeed subtract half the algebra trace from a generator of an integral basis with $1$. Its reduction is a nonzero nilpotent since $A/pA$ is the dual-number algebra and $p$ is odd. Write
$$
                 z=a_0+a_1x+U(b_0+b_1x),\qquad a_i,b_i\in O .
$$
The primitive twist theorem gives $eH^\#\in pUS_O$. Now (1) implies $zz^\dagger\in p\mathbb T_O$, hence $a_0\in pO$ by scalar reduction. In $O/pO$ it also implies
$$
                   b_0\,\sigma(a_1)=a_1\,\sigma(b_0).                  \tag{8}
$$
Indeed $zz^\dagger=a\sigma(a)+p b\sigma(b)+U(b\sigma(a)-a\sigma(b))$ for $a=a_0+a_1x,\ b=b_0+b_1x$. The coefficient of $Ux$ gives (8). After dividing by $p$ the maximal residue of this product is
$$
       {zz^\dagger\over p}\bmod(p,x,U)
       ={d\over p}\,a_1\sigma(a_1)+b_0\sigma(b_0)\ \in\mathbf F_p.     \tag{9}
$$
Consequently if $v_p(d)=1$ and $-d/p$ is a nonsquare in $\mathbf F_p$, the original first allowed quotient $eH^\#/(pU)$ generates the Fourier lattice over the full local Hecke order precisely when the two coordinates $a_1,b_0$ are not both zero modulo $p$. For $a_1\ne0$, (8) puts $b_0/a_1$ in $\mathbf F_p$, giving the nonsquare test. For $a_1=0$ the remaining norm is nonzero exactly when $b_0\ne0$. Division by $U$ uses its injectivity on the torsion-free lattice. Changing the generator changes the residue by a unit. Switching the adjoint convention negates $b_0$ and leaves (9) the same. Cleanness by itself gives no hypothesis on $d/p$. If (9) is zero, the other coefficients in the nonreduced special fiber still enter the exact equality of contents.

This locates a possible nonzero first quotient on a single genuine toric vector and the quadratic order. The arithmetic needed to control its two coordinates or to establish the indicated discriminant behavior at infinitely many study primes remains to be supplied. No conclusion about the entire usual primary groups follows from the norm identity alone.
