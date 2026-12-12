# Thirty-six individual finite theta-null masses over the original bitangent field

Let $E/\mathbf Q$ be non-CM, $p$ an actual sufficiently large exceptional prime, $K$ its Cartan field, $J=j(E)$ an integer and $H=\log |J|$. Then $H\gg p$ by the [all-height estimate](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md). Let $(A,\lambda)$ be one of the [rational principal polarizations on the exact $2p$ graph](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md). Use the periods, reduced minimum $r$, lengths $n,l_1,l_2$ and complex nome $Q$ of the [archimedean calculation](R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre.md). Write $L=p^{-1}\log|Q|^{-1}$. Keep $\min(n,l_1,l_2)>(\log p)^2$. The elementary divisor count there discards only $p^{o(1)}$ classes. No separation between the three lengths is needed.

**Theorem (proved).** For each even theta characteristic $m$ of $(A,\lambda)$ there is a nonzero number $W_{\lambda,m}$ defined over its own field $\mathbf Q(m)$, in particular over
$$
                  F=K\,\mathbf Q(E[2]),\qquad [F:\mathbf Q]\le12 .
$$
These numbers are Galois equivariant. For finite $v$ write $v(q)=1$ over the rational prime $q$ and use $d_v=[F_v:\mathbf Q_q]/[F:\mathbf Q]$. Then
$$
 \begin{aligned}
     v(W_{\lambda,m})&\ge-Cv(2),\\
     \sum_{v\ {\rm finite}}d_v\max(0,v(W_{\lambda,m}))\log q
                    &=2H+O(H/r+\log p).
 \end{aligned}                                                     \tag{1}
$$
The field is the same for all of these polarizations. In particular the product $W_\lambda=\prod_m W_{\lambda,m}$ belongs to $\mathbf Q^\times$ and satisfies
$$
             \log|W_\lambda|
                 =72pL-32(n+1+l_1+l_2)L+O(L+\log p).              \tag{2}
$$
This counts intersection multiplicities. For $q\nmid 2p$, a positive valuation of an individual number occurs exactly when its marked even theta characteristic has a vanishing theta-null on the geometric potentially good fibre. There are respectively $0,1,6,9$ such characteristics for a smooth nonhyperelliptic Jacobian, a smooth hyperelliptic Jacobian, a polarized product of an elliptic curve and an indecomposable surface, and a polarized product of three elliptic curves.

## 1. A normalization requiring only the characteristic

We detail the descent and integrality. On the moduli stack of principally polarized abelian threefolds with an even theta characteristic over $\mathbf Z[1/2,i]$, write $\mathcal L$ for the corresponding symmetric rigidified principal line bundle and $\pi_0$ for the universal abelian scheme. Rigidification and evaluation at zero give a section of $(\pi_{0*}\mathcal L)^{-1}$. Use [Candelori, *The algebraic functional equation of Riemann's theta function*, Theorem 5.0.1 and §6 of the preprint](https://arxiv.org/pdf/1512.04415). The inverse square of the line of sections is the Hodge determinant $\omega_A$ times the theta multiplier line, whose fourth power is trivialized. Thus the eighth power of the evaluation defines an integral algebraic form of weight four on this stack. Multiply that form by its conjugate for $i\mapsto-i$ to get a form $s_m$ of weight eight over $\mathbf Z[1/2]$. The conjugate here changes the constant base ring in the construction, leaving the input marked characteristic unchanged. Its evaluation has the same geometric zero condition. Formation of the line of sections commutes with base change for an ample principal bundle. Consequently at every odd prime the geometric vanishing of $s_m$ is exactly the indicated vanishing of the theta-null.

Analytically $s_m$ is a fixed nonzero constant times $\theta_m(0,\Omega)^{16}$ in the angular invariant differential convention. Indeed the evaluation in the analytic theta trivialization is the theta value by the same functional equation. The eighth power kills the multiplier and both choices give the same comparison up to constants. Alternatively their ratios to the corresponding analytic powers are holomorphic units on the even-characteristic moduli space, since evaluation is the same section in local trivializations. Such a unit is constant here by the Koecher principle in genus three and compactness of the Satake compactification (apply on a fixed fine level). The possible constants on finitely many level charts make only an absolute difference in the logarithms.

There is a uniform bound for the dyadic denominator, without any integral theta structure at two. Pull back the weight-eight form in characteristic zero to principally polarized varieties with an auxiliary full level three and a chosen even characteristic. Over $\mathbf Z_{(2)}$ with the third roots of unity added take the normalization of the full-level-three moduli scheme in that finite generic cover. This is finite over the scheme by excellence. The Hodge line pulls back, and the form on the generic fibre extends after multiplication by one fixed power of two, by clearing denominators on a finite affine cover. A potentially good local point extends on this normalization after finite extension: first use the abelian scheme and prime-to-two level over the valuation ring, then finiteness of the normalization. This proves the uniform bound in a primitive Hodge basis.

Fix a nonzero rational elliptic differential $\omega$. On $E^2\times E^K$ use its copies via the twisting isomorphism over $K$, and write $v_0$ for their top wedge. Take the top differential $\eta$ on $A$ with $\pi^*\eta=v_0$ for the original graph isogeny $\pi$. Put
$$
 s_m(A)=a_m\eta^{8},\qquad
 \Delta(E)=b\omega^{12},\qquad W_{\lambda,m}=a_m/b^2
$$
using tensor powers and the elliptic discriminant. Scaling cancels, as does the sign of the twisting isomorphism. The construction is equivariant by descent. The [bitangent field calculation](R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic.md) fixes every theta characteristic over $F$, since it fixes the rational odd characteristic and all of $A[2]$.

At each finite place pass to a field of good reduction for the factors and the threefold. This is possible by integrality of $J$ and the isogeny. Use a primitive elliptic differential, so $b$ is a unit. For a primitive threefold Hodge generator $\eta_0$ write $\pi^*\eta_0=d v_0$. Both the original isogeny and the complementary map factoring $[2p]$ extend on the good models. Taking determinants gives $0\le v(d)\le3v(2p)$. Thus $a_m=s_m(A,\eta_0)d^8$, proving the denominator bound and the geometric criterion at $q\nmid2p$. At $p$ the term $8v(d)$ is at most 24, with no corresponding assertion on the positive valuation of the form itself.

On an indecomposable geometric threefold over an algebraically closed field of odd characteristic the threefold is a smooth genus-three Jacobian. An effective even theta characteristic has at least two sections and degree two, hence gives a hyperelliptic pencil, unique if it exists. Each decomposable case follows from the product factorization of theta sections. For an elliptic curve exactly the one odd theta vanishes at zero. On a smooth genus-two Jacobian the six odd characteristics vanish and none of the ten even ones can be effective by Clifford (degree one and even parity). Thus there are six even vanishing constants in the $1+2$ case, and three choices of a pair of odd factors times three nonvanishing elliptic characteristics in the $1+1+1$ case. These arguments identify the support claimed in the theorem.

## 2. The 36 Fourier estimates

Use the archimedean calculation's additive periods $\tau=\Omega_{00}$, $w=\Omega_{01}$, $v=\Omega_{03}$, so $\Im\tau=L/\pi$, $\Im w=-\Im\tau/2$ and $v$ has order $p$ modulo $\mathbf Z$. For each even characteristic $[\alpha,\beta]$, sum its zeroth coordinate exactly. The remaining slots are $i\in\mathbf Z+\alpha_1/2$, $j\in\mathbf Z+\alpha_3/2$. Up to phases their terms are
$$
 \exp(-L((n+1)i^2+l_1(i-j)^2+l_2j^2)/2)\,\vartheta_{\alpha_0,\beta_0}(iw+jv),
$$
where the first factor shows absolute value and the omitted unit phases depend on $i,j$. For $(\alpha_1,\alpha_3)=(0,0),(0,1),(1,0),(1,1)$ the unique minimizing slot modulo simultaneous sign is respectively
$$
 (0,0),\quad (0,1/2),\quad(1/2,0),\quad(1/2,1/2).
$$
For instance the second case minimizes $i^2$ at zero and both remaining squares at one quarter. In the fourth case $i^2,j^2$ are minimal one quarters and the middle square vanishes. All three nonnegative squares attain their individual minima in each row. Any slot outside the indicated orbit increases at least one by $\ge1$ and the total by $\gg\min(n,l_1,l_2)$, and quadratically in the indices outside a bounded box. Equal opposite terms add because the whole characteristic is even. In the self-opposite row the elliptic characteristic is even.

The four coefficients are, respectively, an even $\vartheta(0)$, $\vartheta(v/2)$, $\vartheta(w/2)$ and $\vartheta((w+v)/2)$. The latter two have imaginary part $-\Im\tau/4$, separated from an elliptic half-period modulo the lattice. In the second case $v$ has exact odd order $p$. Thus all four are nonzero and have absolute values between $\exp(\pm C_c(L+\log p))$ by the elliptic Jacobi product used in the archimedean calculation. All other coefficients have upper bound $\exp(C_c(1+i^2)L)$ by the completed square. The gap, the positive lower bound for $L$ and the lower bound $(\log p)^2$ on all three lengths imply the tail is smaller than half the leading orbit, uniformly. Consequently each log absolute value is the negative exponent of its leading slot times $L/2$, up to $O_c(L+\log p)$.

For the four rows the numbers of even characteristics are $12,8,8,8$. Their leading quadratic values are $0$, $(l_1+l_2)/4$, $(n+1+l_1)/4$, and $(n+1+l_2)/4$. Summing gives
$$
 \log\left|\prod_{m\text{ even}}\theta_m(\Omega)\right|
        =-2(n+1+l_1+l_2)L+O_c(L+\log p).
$$
To compare the normalized form with the theta expression use the Tate differential $du/u$ on $E$ and its copies on the original elliptic source. The map to the intermediate cube has angular determinant $\pm2$. The odd isogeny identifies the angular tori and the character basis change is integral unimodular. Thus the discrepancy in top differential is an absolute factor of two, independent of $p$ and of the indexing form. The discriminant in this elliptic differential has absolute value $|Q|\prod_{k\ge1}|1-Q^k|^{24}$, up to an absolute constant for the analytic convention. Taking the sixteenth powers proves (2) and gives, at every archimedean embedding,
$
    \log |W_{\lambda,m}|=2pL+O((n+1+l_1+l_2)L+\log p).
$ Changing a level marking at an archimedean embedding permutes the characteristics and the common determinant factor cancels under the comparison to $\eta$, leaving the same uniform bound. Since $r\ll\sqrt p$ and $r+t\le 2p/r+5r/4$, the lengths have the asserted bound. Finally $pL=H+O(1)$, and the integral denominator bound and the product formula give the indicated masses.

## 3. Limits of the count and an added restriction

A single finite prime may carry high intersection multiplicity. The theorem as stated supplies neither an unweighted radical bound nor a bound on the portion at two or $p$. At a fixed odd place supporting hyperelliptic reduction, only one marked even characteristic vanishes. If the original threefold has good reduction and the two-division Frobenius of $E$ is a three-cycle, this cannot happen: a square of Frobenius realizes a nontrivial simultaneous three-cycle on the three copies of $E[2]$, with trivial swap sign. Its sole fixed theta characteristic is odd. At a smooth hyperelliptic reduction the unique effective even characteristic would be fixed. More generally the effective even characteristic must be fixed by the decomposition group acting on characteristics, since it is geometrically unique.

For a good odd prime of $E$ with indecomposable reduction of $A$, the odd ramification supports of the Torelli and contact characters are disjoint. After a stable extension the curve is smooth. A ramified Torelli character acts by the scalar $-1$ on its special Jacobian and therefore by the hyperelliptic involution on the curve. Each of the two distinct special Weierstrass points in the effective rational odd characteristic is individually inertia fixed in this case. Specialization of the pair of contacts thus makes its permutation character unramified. A smooth nonhyperelliptic special fibre forces the Torelli character unramified, and the contact can ramify there only if it specializes to a hyperflex. This last conclusion uses that $E$ itself has good reduction, which fixes the common scalar twist.

## 4. A uniform dyadic restriction

At any one place above two, the tenth-largest valuation among the 36 numbers $W_{\lambda,m}$ is bounded above by an absolute constant, for $v_2(2)=1$. To see this uniformly use the normalization of an integral toroidal compactification of the marked stack in its generic level-eight cover, restricted over the interior of the unmarked moduli stack. It is finite over that interior and every marked threefold with potentially good reduction gives an integral point there after finite extension. Multiply all the weight-eight sections by the same fixed power of two making them integral. For any ten distinct marked even characteristics their ten sections have no simultaneous zero after inverting two, by the geometric counts above in every odd characteristic and in characteristic zero. The coherent ideal they generate after trivializing their common Hodge line thus contains a fixed power of two locally, and the entire interior is quasi-compact. A finite affine cover, or a quasi-compact etale scheme atlas for the stack and pullback there, gives a common exponent. Only finitely many ten-tuples occur. Under specialization with good reduction, this implies that at least one of these ten sections has bounded normalized valuation with respect to a primitive Hodge differential. The graph differential correction changes it by at most $24v_2(2p)=24$, and the elliptic discriminant is a unit. This proves the assertion independently of the local field. A compactness argument on the finitely many bounded-degree local extensions that occur here gives the same conclusion. At any individual odd place away from the graph degree at most nine of the numbers can even have positive valuation. At $p$, at most nine can have normalized valuation exceeding an absolute constant. For a rational prime one must still account for conjugation of the characteristics among the places of the marking field.
