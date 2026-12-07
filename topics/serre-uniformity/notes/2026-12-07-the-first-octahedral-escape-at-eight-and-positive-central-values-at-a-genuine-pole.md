# The first octahedral escape at eight and the two positive central factors at a genuine pole

Let $E/\mathbf Q$ be non-CM and $p>37$ an original nonsplit-Cartan-normalizer prime. Let $K$ be its actual quadratic Cartan field. Suppose the sign field $k$ of $E[2]$ equals $K$, and $\mathbf Q(E[2])/k$ is unramified at $p$. Suppose the mod-four image lies in a nonsplit normalizer, and that eight is the first escape, in the sense of the original dyadic escape theorem: the image does not lie in the corresponding normalizer modulo eight, in any compatible frame. We use the actual surjective $S_4$ quotient at this first escape. The hypothesis at $p$ implies that every projective prime-to-$p$ division marking is unramified there. Indeed $K$ is unramified at $p$ and the entire mod-two inertia is trivial. At $p>37$ potential good geometric inertia has order $1,2,3,4$ or $6$. An element of order three acts faithfully on two-torsion and one of order four acts by a transposition. The remaining scalar inertia fixes each cyclic subgroup.

Write $\delta$ for the quadratic character of $k$, $\eta_8=(2/\cdot)$, $T$ for the standard three-dimensional representation on the four letters of the escape quotient, and $H$ for the splitting field of the cyclic eight-lines. Both $k$ and $\mathbf Q(\sqrt2)$ are in $H$. The former is seen modulo two and the latter by the Weil determinant, since scalar determinants at level eight are $1\bmod8$.

For $\alpha:\mathbf F_p^\times\longrightarrow\mathbf C^\times$, $\alpha^2\ne1$, let $j_\alpha=0$ when $\alpha(-1)=+1$, and $j_\alpha=1$ otherwise. Consider trivial-central-character weight-two eigenforms $g$ of exact level $p^2$ with the principal-series pair $\{\alpha,\alpha^{-1}\}$ at $p$. Define
$$
 R_\alpha=T\otimes\eta_8\delta^{j_\alpha},\qquad
 \chi_\alpha=\det R_\alpha=\eta_8\delta^{1+j_\alpha}.
$$
The two factors
$$
 L(g\otimes\chi_\alpha,1),\qquad L(g\otimes R_\alpha,1)                   \tag{1}
$$
both have positive root number. If $J=j(E)$ is nonintegral, there are at least
$$
 \frac14\sqrt{p-2+(-1/p)}-O(1)
$$
distinct unordered pairs $\{\alpha,\alpha^{-1}\}$ for which **every** such $g$ has
$$
 \operatorname{Hom}_{G_{\mathbf Q}}
       (R_\alpha,A_g(H)\otimes\mathbf Q)\ne0,\qquad
 L(g\otimes\chi_\alpha,1)L(g\otimes R_\alpha,1)=0.                      \tag{2}
$$
We omit $\operatorname{ord}(\alpha^2)\le2$ in this count. The geometric assertion on an active pair gives a genuine nonzero three-dimensional Artin representation, with the action of the Hecke field of $g$ on its multiplicity space. The analytic assertion specifies a product. Its two factors need not vanish separately.

## The summand on the twelve actual eight-lines

Use the unramified quadratic order $\mathcal O=\mathbf Z_2[\zeta_3]$ to label the two-dimensional module. In $G^*=\operatorname{red}_4^{-1}N_{\rm ns}(4)$ modulo eight set $K_*=1+4M_2(\mathbf F_2)$ and $N'=1+2\mathcal O$ modulo eight. The escape quotient is
$$
 G^*/N'=(M_2(\mathbf F_2)/\mathbf F_4)\rtimes S_3
      =\operatorname{AGL}_2(\mathbf F_2)=S_4 .
$$
The two-dimensional translation group will be called $V_4$. The actual image surjects onto this quotient by the first-escape theorem. In particular $T$ and all its quadratic twists are absolutely irreducible for the actual Galois group. Its determinant is $\delta$, the sign already read on the three nonzero mod-two vectors.

Take the stabilizer $B$ of the line of $1$ in $\mathcal O/8$. The twelve lines are transitive under the Cartan. In $G^*$, $|B|=32$ and $B\cap N'=(\mathbf Z/8)^\times$ acts by scalars. Its image of order eight in $S_4$ is a square group $D_8$, containing $V_4$. On $K_*\cap B$, $X$ in $1+4X$ is upper triangular in the basis $1,\zeta_3$ and
$$
       \eta_8(\det(1+4X))=(-1)^{\operatorname{tr}X}.
$$
This is nontrivial and kills the kernel of the projection to $V_4$: the only upper triangular element of the embedded $\mathbf F_4$ other than zero is the scalar $1$. It is the unique nontrivial character of $V_4$ fixed by the transposition in $B/V_4$ (with the notation here taken in the image of $B$). On the affine plane the transposition given by $\sigma:z\mapsto\bar z$ fixes $0,1$ and exchanges the other two points. In $D_8$ it preserves both opposite pairs. Consequently the alternating coloring of the square gives the unique one-dimensional summand of $T|_{D_8}$, with value $+1$ on $\sigma$. Also $\eta_8(\det\sigma)=\eta_8(-1)=1$. A product of a scalar, an element of $K_*\cap B$ and $\sigma^i$ accounts for all of $B$ by counting. Thus $T\otimes\eta_8$ has a $B$-fixed line. It occurs once over $\mathbf Q$ in $\mathbf Q[\mathbf P^1(\mathbf Z/8)]$.

More explicitly, on the four lifts of any nonzero mod-two line $\ell=\mathbf F_2v$ the character of $K_*$ on the difference of two lifts of a mod-four line is
$$
            \nu_\ell(1+4X)=(-1)^{\det(v,Xv)} .
$$
These give the three distinct characters of $K_*$ on $T\eta_8$. To check the labels, $\det(v,Xv)=\operatorname{tr}X$ on the embedded field $\mathbf F_4$, for each $v\ne0$. Adding $\operatorname{tr}X$ therefore gives the three nontrivial characters of $M_2/\mathbf F_4$. Each of the corresponding one-dimensional rational eigenspaces in $T\eta_8$ is supported entirely on the four lifts of its own $\ell$. The group $N'$ is transitive on those four lifts (its stabilizer is the rational scalar group) and acts on this summand through $\eta_8\circ\det$. Its four coefficients may be normalized to signs. The element $1+4z$, for $\bar z\in\mathbf F_4\setminus\mathbf F_2$, pairs lifts above the same mod-four line and has value $-1$. In particular all such vectors have degree zero. This is a construction with all twelve actual kernels; it requires no prescribed single orbit of Galois on labeled bases.

## The two physical signs and their central factors

Take the original $p$-Cartan direction over $K$. To a cyclic eight-line $L$ associate the point $P_L$ on $X_{\rm ns}(p)$ of the quotient $E/L$ with the projective $p$-mark transported by the isogeny. Under $s\in G_{\mathbf Q}$ the result is $P_{sL}$ followed by the Cartan reflection precisely when $\delta(s)=-1$. The actual $C$-invariant line of the principal series $V_\alpha$ has reflection eigenvalue $\alpha(-1)$. Thus the image of the rational eight-line summand in the $A_g$ factor transforms through $R_\alpha$. The homomorphisms may equivalently be taken on the full arithmetic level, using the two independent cyclic $p$-kernels, trace to the Cartan and ordinary Hecke projection. This is the Cartan identification with the $p^2$-new factor used in R1932 and R2071. The finite $H$ just defined contains the point fields since $K=k\subset H$. On a degree-zero vector there is no ambiguity from the base cusp.

Complex conjugation gives a transposition on the four escape letters: its sign on the three mod-two points is negative, and its order is two. We have $w(g)=-\alpha(-1)$ and $\chi_\alpha(-1)=-\alpha(-1)$. The two conductors in each tensor product are coprime. The coprime conductor formula for the twist by an orthogonal Artin representation of dimension $n$ gives $w(g)^n\det R(-p^2)$ in this trivial-central-character case. Equivalently the square of the global Artin root number drops out for a real representation. Hence both signs in (1) are positive.

The rank implication used here is
$$
 L(g\chi_\alpha,1)L(g\otimes R_\alpha,1)\ne0
       \ \Longrightarrow\ 
 \operatorname{Hom}_{G_{\mathbf Q}}(R_\alpha,A_g(\overline{\mathbf Q})_{\mathbf Q})=0.
                                                                         \tag{3}
$$
For clarity, choose an odd octahedral weight-one lift $\vartheta$ of the rotation representation $\delta T$ as in R1933 §§2 and 4. Its projective image is unramified at $p$, and a scalar inertial character there can be removed by a Dirichlet twist. Then
$$
 \vartheta\otimes(\vartheta^\vee\chi_\alpha)=\chi_\alpha\oplus R_\alpha .
$$
Both weight-one systems are odd even when $\chi_\alpha$ is even. Their nebentypus product is one and both their levels are prime to the level $p^2$ of $g$. An auxiliary ordinary coefficient place with separable weight-one Hecke polynomials exists as in R1933: take a non-scalar Artin Frobenius away from the zero-density trace-zero set of the non-CM $g$. At least one coefficient place is ordinary by the bound on every conjugate of its Hecke eigenvalue. The hypotheses of Bertolini–Seveso–Venerucci, Assumption 1.3 and Theorem B, give strict localization zero if the product is nonzero. The rational model of $R_\alpha$ and the real-multiplication analytic subgroup argument of R1933 §2 give (3) for the actual Mordell–Weil component. For the remaining high $\alpha$, $g$ cannot be CM: its only possible inducing imaginary quadratic field has discriminant supported at $p$ and is ramified there, whereas a principal-series induction from that local quadratic field has inertial ratio of order at most two. These steps apply for either value of $j_\alpha$.

## One genuine pole and its residue scalar

Fix any prime $q\mid\operatorname{den}J$ and a place over it. The original Tate criterion gives $q>p+1$ and $p\mid v_q(\operatorname{den}J)$. The nonsplit Cartan normalizer modulo four also gives $4\mid v_q(\operatorname{den}J)$: the mod-four Tate unipotent, if nontrivial and trivial mod two, has rank-one nilpotent first term, which cannot lie in the embedded residue field of the Cartan. Alternatively use the denominator computation in R1933 §3 directly from the rational $N_{\rm ns}(4)$ parametrization, before applying its $p\bmod4$ sign law. In the present case $k$ is unramified at $q$ (the Tate valuation is even), so $K=k$ is unramified there.

Over an extension giving the Tate presentation write its parameter as $Q$. In a full frame the eight kernels transverse to the multiplicative line are
$$
     L_b=\langle\zeta_8^b Q^{1/8}\rangle,\qquad b\bmod8.
$$
The target parameter is $Q_b=\zeta_8^bQ^{1/8}$. Choose an integer $c$ with $cp\equiv1\bmod8$. Then
$$
            t_b=\zeta_8^{cb}Q^{1/(8p)},\qquad t_b^p=Q_b,\qquad
            t_b^8=Q^{1/p}.
$$
Thus the original transported projective $p$ frames use the **same** diagonal change by $8$ at every one of these kernels. This is essential for a common finite frequency. Choose either of the two transverse mod-two lines. Its four lifts correspond to $b_0,b_0+2,b_0+4,b_0+6$. The normalized rational vector of the first section has coefficient signs $1,e,-1,-e$ in this order, with $e=\pm1$. Its exact dyadic multiplier in the first term is
$$
          2\zeta_8^{cb_0}(1+e\zeta_8^{2c}),
$$
a unit at every odd $q$. The four terms specialize to the same cusp in the transported $p$ frame and their coefficients add to zero.

As in R2071 §§2–4, use the full-level first coefficient of a normalized eigenform, $a_1(g)=1$, and the $C$-fixed vector on its $p$ principal series. If the eight-line sum in this factor were torsion, its local abelian logarithm would vanish. All finite type group denominators and the primitive Gauss normalization are $q$-units. The formal parameter has absolute valuation $v_q(\operatorname{den}J)/(8p)\ge1/2$. For $n\ge2$ the inequality $(n-1)/2>v_q(n)$ makes the first term decisive whenever its coefficient is a unit. The resulting necessary vanishing in the fixed residue algebraic closure is
$$
 \sum_{x\in\mathbf F_p}\bar\alpha^{-1}(x^2-d)\zeta_p^{a x}=0,
 \qquad (d/p)=-1,\quad a\ne0 .
$$
This uses the same marking, $d,a,\zeta_p$ for all $\alpha$, for both parities and for every $g$ in the specified type. Multiplying by a nonzero scalar or inverting every label makes no difference. The normalized eigenform can be used on the differential side without an integral projector onto its Hecke eigenspace: over characteristic zero factor through $A_g$ first, then take its normalized finite-type vector. This is the local integration argument of R2057 and R2071.

Set $F(v)=\sum_{x^2=d+v}\zeta_p^{a x}$ on $\mathbf F_p^\times$. Its Mellin support over the fixed residue field has size at least $\sqrt{(p-2+(-1/p))/4}$. Indeed for a nonsquare $b$ put $S(u)=1+bu$ and restrict $u,v$ to the elements for which both $u,S(u)$ are nonzero squares. The Hadamard product of the matrices $F(-du/v)$ and $F(-dS(u)/S(v))$ is the identity: off the diagonal the two quadratic fiber parameters have opposite square classes, and on it $F(-d)=1$. Each matrix has rank at most the Mellin support size. The index set has $(p-2+(-1/p))/4$ elements by the elementary quadratic character sum. This argument is valid in the fixed characteristic $q>p+1$. Remove the bounded small orders and group labels $\alpha,\alpha^{-1}$. For each remaining active pair the actual rational summand cannot map to torsion in any of the indicated $A_g$. This proves both conclusions of (2) by (3). The principal-series spectral packets at sufficiently large $p$ are nonempty, for instance by the weight-two dimension formula at level $p$ with primitive nebentypus $\alpha^2$ followed by the Dirichlet twist by $\alpha^{-1}$.

R1933 treats the four-line difference representation, which has a forced negative constituent on the nonfull-four branch in its stated range. The present eight-line summand is irreducible and uses the next genuine escape quotient. This gives forced simultaneous restrictions on the two positive factors for nonintegral original points. An absolute exclusion still needs a nonvanishing estimate on their actual packets.

References: [R1932](../results/R1932-original-four-isogeny-monomial-full-height.md), [R1933](../results/R1933-original-octahedral-rank-bridge-and-forced-zero.md), [R1934](../results/R1934-integral-cubes-on-eight-Cartan-and-six-CM-values.md), [R2071](../results/R2071-all-prime-integrality-and-exclusion-in-the-eisenstein-cubic-conductor-window.md), [Bertolini–Seveso–Venerucci, Assumption 1.3 and Theorem B](https://www.uni-muenster.de/FB10/mjm/vol_13/mjm_vol_13_09.pdf#page=4).
