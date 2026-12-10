# Forcing any wild cubic weight simultaneously from one original pole

**Proved.** Keep the notation of [the octahedral sign theorem](R2119-the-unique-local-sign-obstruction-on-original-octahedral-three-types.md): $p$ is a sufficiently large exceptional prime of a non-CM rational elliptic curve, $J$ is not a rational cube, and $f$ ranges over **all** weight-two newforms of level $9p$ and character $\alpha\chi_{-3}$ with $\alpha$ odd of order greater than two at $p$. Suppose $J$ has a pole. Let $e$ be the order of the image of inertia at 3 on $E[p]$. There is one Cartan weight $\phi$ extending $\alpha$ such that **for every** $f$ there is a detected spin $W_f$ with
$$
                \operatorname{ord}_{s=1}L(f\otimes R_\phi^\vee
                                             \otimes W_f^\vee,s)\ge2,
                                                               \tag{1}
$$
and the triple has positive sign, with just one excluded local situation:
$$
        e=4,\qquad W|_{G_{\mathbf Q_3}}\text{ tame irreducible}.   \tag{2}
$$
Here either spin may be used to test (2). In (2) every label has negative sign. If $3\mid e$ the conclusion (1) always holds, even if the two original wildly ramified representations give the identical cubic kernel on wild inertia. There is no condition on the height, on the depth of the pole or on the factorization of $p+1$.

## A three-term projector with no modular cancellation

When $3\mid p+1$, write $H$ for the order-three subgroup of $C=\mathbf F_{p^2}^\times$. For **each** character $\xi$ of $H$ there is a single extension $\phi$ of $\alpha$ with $\phi|_H=\xi$ detected for every $f$ (with some spin). In particular it is the *same* weight across the family before the choice of spin. This assertion about detection holds independently of (2).

Use the actual Tate frame and the common normalized first-coefficient formula in [the simultaneous angular support theorem, §§1–2](R2119-square-root-simultaneous-angular-support-on-a-whole-principal-family.md). Thus over the residue field at a pole $q\ge 2p-1$ the function on $C$ is
$$
 w(x+y\sqrt\beta)=
 \begin{cases}
 \alpha((x^2-\beta y^2)/x)\,\zeta_p^{\,\beta y/x},&x\ne0,\\
 0,&x=0 ,
 \end{cases}
$$
with $\beta$ a nonsquare and $\zeta_p$ primitive. Its Fourier support consists of extensions of $\alpha$; every weight there yields detection in the corresponding pair for every $f$. Here Fourier projectors are valid because $q\nmid p(p^2-1)$.

Take $z_0=\sqrt\beta$ and a generator $t$ of $H$. The three points $z_0,tz_0,t^2z_0$ lie on distinct scalar lines since $3\nmid p-1$. Thus
$$
                      \sum_{u\in H}\xi(u)^{-1}w(uz_0)
$$
has just two nonzero terms. Their phase ratio has exact order $p$ since the two finite slopes are distinct. All other factors in their ratio, including a putative minus sign, have order dividing $3(p-1)$. Hence the sum is nonzero. Fourier inversion proves the assertion. No lifting of zero Fourier coefficients and no nonvanishing of a complex exponential sum is needed.

## Choosing the sign

The two spins have identical projective action up to equivalence: they differ by the determinant twist at three. Indeed twisting preserves cuspidality and the odd center, and cannot fix one of them, since a quadratic self-twist would split the restriction to the inverse image of $A_4$. Thus they give the same tame/irreducible tests.

If $3\mid e$, wild inertia at 3 on $E[p]$ is a group of order three. It lies in $C$ since the index of $C$ in the normalizer is two, and has determinant one since the $p$-cyclotomic character is unramified there. Hence $3\mid p+1$ and the image is exactly $H$. If the spins are wild prescribe $\xi=1$ to make $R_\phi$ tame. If the spins are tame prescribe either nontrivial $\xi$ to make $R_\phi$ wild. In both cases neither negative test is possible.

If $3\nmid e$ then $e\in\{1,2,4\}$ since inertia is now tame cyclic inside the good special automorphism group in characteristic three. For $e\le2$ its action is scalar by determinant one, so $R_\phi$ is reducible locally. For $e=4$ let $g$ generate the inertia image; $g^2=-I$ by determinant one. Since $\det R_\phi$ is unramified and the center is odd, $R_\phi(g)$ has the two distinct eigenvalues $\pm i$. Frobenius sends $g$ to $g^3$ and exchanges these lines, so $R_\phi$ is tame irreducible for all $\phi$. This proves precisely (2). In these cases use any weight in the nonempty common Fourier support.

In fact if $3\nmid e$ outside (2), **all** detected labels have positive sign. The full common set of labels for (1) then obeys the two-sum conclusion of the simultaneous angular support theorem, in particular has cardinality $a$ with $a(a+1)/2\ge p+1$, by its arithmetic assertion and the sign theorem above. We do not claim the same count for the subcollection cut out by a prescribed cubic restriction.
