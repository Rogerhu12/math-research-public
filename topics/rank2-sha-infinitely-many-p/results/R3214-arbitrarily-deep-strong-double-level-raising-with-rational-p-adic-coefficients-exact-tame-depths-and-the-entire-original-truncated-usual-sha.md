# R3214 — Arbitrarily deep strong double level raising with rational p-adic coefficients, exact tame depths and the entire original truncated usual Sha

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-arbitrarily-deep-strong-double-level-raising-with-rational-p-adic-coefficients-exact-tame-depths-and-the-entire-original-truncated-usual-sha.md)。以下保留全部证明正文。

# Arbitrarily deep strong double level raising with rational p-adic coefficients, exact tame depths and the entire original truncated usual Sha

Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. For **every** sufficiently large split study prime $p$, every $a\ge1$, and every $2\le m<p$, there are distinct good split primes $q_1,\ldots,q_m$ and one good inert prime $r$ with the following properties. Write $N=\operatorname{cond}(E)$. For each $q_i=q$ there are two characteristic-zero systems $g_{q,r}^\epsilon$ of level $Nqr$, weight two, trivial character and Steinberg signs $(U_q,U_r)=(1,\epsilon)$, $\epsilon=\pm1$. They are the unique congruent new systems for their signs over $\mathbf Q_p$. Their completed integral Hecke orders are $\mathbf Z_p$, and their stable lattices satisfy
$$
                 T_{g_{q,r}^\epsilon}/p^a \simeq E[p^a] .              \tag{1}
$$
In particular these are strong congruences with actual characteristic-zero newforms to the stated depth in the normalization $v_p(p)=1$. For every $q$ the $r$-monodromy has exact valuation $a$. For all but at most one $q$ the $q$-monodromy also has exact valuation $a$, on both signs. At those primes the two new rational $p$-component numbers are $p^a,p^a$ on sign $+$ and $p^a,1$ on sign $-$. Old primes contribute no $p$-component. The global signs are $\epsilon$.

For every chosen $q$, including the possible exception, (1) identifies the actual finite Selmer groups by
$$
       \operatorname{Sel}_{p^a}(T_{g_{q,r}^{+}}/\mathbf Q)
                  \simeq\Sha(E/\mathbf Q)[p^a],\qquad
 0\longrightarrow\mathbf Z/p^a\longrightarrow
       \operatorname{Sel}_{p^a}(T_{g_{q,r}^{-}}/\mathbf Q)
                  \longrightarrow\Sha(E/\mathbf Q)[p^a]\longrightarrow0 .      \tag{2}
$$
The groups on the left use the indicated single $p$-adic coefficient place of the modular variety. The maps into the old Kummer quotient depend only on the chosen residual identification; the two marked rational points account for the entire kernel in the second formula.

When both monodromies are primitive at this depth, the full integral image of each new representation is the inverse image in $\mathrm{GL}_2(\mathbf Z_p)$ of the split-Cartan normalizer modulo $p^a$ in the CM basis of (1). The special-linear principal subgroup at depth $a$ is generated topologically by conjugates of the actual two inertia groups.

The auxiliary primes here are obtained by Chebotarev with no size bound. The [short ordinary primes at depth one](../notes/2026-12-13-many-short-ordinary-reduction-primes-detecting-every-small-marked-point-and-reversing-the-usual-local-condition-in-a-bounded-wild-layer.md) and the [rational coefficient and image theorem](../notes/2026-12-13-both-signed-double-steinberg-deformation-rings-are-exactly-the-rational-p-adic-integers-and-their-galois-images-contain-the-entire-first-principal-congruence-subgroup.md) give the effective horizontal conductor range previously at $a=1$. Higher depth requires a new construction of the first-order adjoint classes, since a single Steinberg ring need not have principal maximal ideal if its unramified quotient has length greater than one.

## The balanced minimal problem

Let $A=\operatorname{ad}^0(E[p])$ and let $\mathcal L$ consist of minimal inertial type away from $p$, fixed-determinant finite-flat weight two at $p$, and the odd archimedean condition. The [fixed-level deformation argument](../notes/2026-12-13-a-unique-integral-steinberg-branch-at-many-short-primes-its-exact-residual-selmer-drop-and-independent-inner-twist-traces-at-every-precision.md), by minimal Taylor–Wiles and isolation of the old eigensystem at the fixed level, gives $R_{\mathcal L}=\mathbf Z_p$, whence $H^1_{\mathcal L}(\mathbf Q,A)=0$.

We also need
$$
                         H^1_{\mathcal L^\perp}(\mathbf Q,A^*(1))=0.     \tag{3}
$$
In the Greenberg–Wiles dimension formula the two global invariant terms vanish. The first is the scalar-endomorphism criterion for the absolutely irreducible residual representation and $p>2$; for the second use a residual scalar $zI$ with $z^2\ne1$, acting on the dual twist by $z^2$. Every finite place away from $p$ has local tangent dimension $h^0(A)$, since the prescribed inertia has fixed finite prime-to-$p$ image and its first-order differences are coboundaries on inertia. The real-place contribution is $-1$. At $p$ the fixed-determinant weight-two flat tangent dimension is $h^0(A)+1$. For clarity the original residual characters are the two distinct ordinary characters $u$ and $\omega u^{-1}$, with $u$ unramified. The flat ordinary tangent has one unramified diagonal parameter (determinant fixed) and one finite extension parameter from the étale to the connected character. The latter is the flat Kummer unit extension for the cyclotomic character with unramified twist $u^{-2}$. Its dimension is one: after the finite unramified extension killing $u^2$, the principal units modulo $p$ form the residue field additively, with each unramified character occurring once by the normal basis theorem. There are no old local infinitesimal flag parameters up to strict equivalence because the two inertia characters are distinct. Equivalently this is the fixed-determinant Fontaine–Laffaille tangent count for the two weights zero and one: its dimension minus that of trace-zero automorphisms is the one-dimensional flag variety dimension. The connected–étale sequence of a finite-flat self-extension of the split ordinary residual object has free rank-one connected and étale parts over the dual numbers, as is seen by applying its exact connected–étale functors to the underlying extension of the residual object by itself. This gives the same ordinary tangent calculation even when $u^2=1$, including $a_p(E)=-1$. Thus the local contributions sum to zero, and the dimension formula gives (3).

Consequently, for any finite set of new good places, passage from the minimal tangent space to the relaxed one identifies the latter with the sum of the chosen local quotients by unramified classes. This is the comparison sequence in finite Poitou–Tate using (3). At a good $v\ne p$, the full quotient by unramified classes is the space of compatible tame ramification matrices $M$, with $\bar F_vM\bar F_v^{-1}=vM$, since the residue field has $p$-cohomological dimension one. Prescribe a root direction by taking the preimage of its span in this local quotient. There is one global class for each prescribed normalized matrix and zero ramification at the other new places. These assertions involve only first-order deformations, without a level-raising assumption modulo $p^a$.

## The two types of adjoint class

At an ordinary split $q$ with $\bar F_q$ having CM eigenvalues $1,q$, $q\not\equiv\pm1\bmod p$, let $x_q$ have the root from the $1$-line to the $q$-line as its only new inertia. Its diagonal CM projection is zero. Indeed on $A$ the involution from the residual self-twist acts as $+1$ on the trace-zero diagonal and $-1$ on the two off-diagonal entries. It preserves the minimal conditions (twisting by the CM character, unramified at $p$, identifies the deformation problems). Its action negates the chosen $q$-inertia, hence negates the unique class with this ramification. In particular
$$
               D_q(x_q)=\operatorname{tr}(x_q(F_q)\bar F_q)=0:          \tag{4}
$$
the functional is unchanged by coboundaries and the Frobenius is diagonal.

At an inert $r$ with $\bar F_r=c$ up to conjugacy, let $x_r^\epsilon$ have the single root from the residual $\epsilon$-line to the $\epsilon r$-line. The diagonal CM projection of its restriction to $K$ is the unique nonzero order-$p$ ray character at $r$, up to scalar. At all places except $r$ it is unramified, including above $p$ by the fixed-weight ordinary tangent computation. At $r$ in the antidiagonal CM basis either root has opposite nonzero diagonal entries. Since $K$ has class number one and $p\nmid6(r-1)$, the order-$p$ quotient of the conductor-$r$ ray class group is the quotient of the norm-one group of $\mathbf F_{r^2}^\times$, for every $p^a\mid r+1$. With $\alpha_q$ the oriented Frobenius generator of the chosen prime of $K$ above $q$, this gives
$$
 D_q(x_r^\epsilon)
      = C_{r,\epsilon}(\alpha_q-\bar\alpha_q)
                          \log_r(\alpha_q/\bar\alpha_q),\qquad
                 C_{r,\epsilon}\in\mathbf F_p^\times.                  \tag{5}
$$
The logarithm denotes the coordinate in the order-$p$ quotient; the $p$th-power symbol with exponent $(r^2-1)/p$ reads it up to a common unit. Formula (5) also follows directly by taking the trace with diagonal $\bar F_q$.

## Choice of the auxiliary primes

The full ordinary CM inertia at the two study places gives all diagonal units modulo $p^{a+1}$ independently over $K$. At an ordinary split $q$ prescribe its two eigenvalues to be $1+p^a d$ with $d\ne0\bmod p$, and an arbitrary unit of residue different from $1,-1$. Then $p^a\Vert N_q=q+1-a_q(E)$ and $q\not\equiv\pm1\bmod p$. At the same time prescribe its single marked-point evaluation modulo $p$ to be $(1,0)$ for a fixed pair of independent rational points giving a basis modulo $p$. These prescriptions are compatible: the two Kummer translation groups over the mod-$p$ division field form $E[p]^2$ by residual irreducibility and prime-to-$p$ residual group order; a residual scalar acts on them by its scalar, but trivially on the CM congruence subgroup of the higher division field, which is diagonal. The finite fields therefore intersect only in the old mod-$p$ field. Chebotarev supplies any $m$ distinct such $q$. Alternatively choose different nonzero marked functionals if a common independent functional is retained. The hypotheses do not require the $q$ to be small.

Choose $r$ with original Frobenius $c$ modulo $p$, determinant $-1+p^a\bmod p^{a+1}$, and a marked-point functional independent of all the chosen ones (for example $(0,1)$). The determinant prescription can be made in the $p^{a+1}$ cyclotomic field; its $p$-extension over the mod-$p$ division field has trivial conjugation action and does not meet the marked Kummer translations. In this old Frobenius fiber impose also, for every chosen $q$,
$$
 D_r(x_q)\ne0,\qquad
 \frac{(\alpha_q-\bar\alpha_q)\log_r(\alpha_q/\bar\alpha_q)}
      {N_q/p^a}\ \text{nonzero and pairwise distinct modulo }p .       \tag{6}
$$
Here each $x_q$ is the actual first-order Galois representation $(1+\varepsilon x_q)\bar\rho$ over $\mathbf F_p[\varepsilon]/\varepsilon^2$. Its private tame inertia at $q$ gives an arbitrary root coefficient, and acts trivially on the old field and the other first-order representations. On the inert Frobenius coset this root changes the trace derivative by a nonzero linear functional. In the simultaneous radical extension adjoining $(\alpha_q/\bar\alpha_q)^{1/p}$ the same inertia gives a nonzero translation only on its own radical; the distinct radicals are independent by their valuations. Conjugating the inertia by a lift of a residual scalar $zI$, $z^2\ne1$, leaves its root coefficient unchanged and multiplies the radical translation by $z^2$. Hence the two readings can be prescribed separately. The initial inert Frobenius acts trivially on these radical translations since its mod-$p$ cyclotomic sign and its sign on the exponent are both minus one; squaring changes the Frobenius at the prime of $K$ by twice the chosen translation. This gives all the stated logarithms freely. The conditions are therefore realizable with any $m\le p-1$ distinct nonzero target residues. There are infinitely many such $r$ by Chebotarev. This argument extends the independent residue calculation in the [two-place theorem](../notes/2026-12-13-the-original-residual-tate-shafarevich-group-alone-on-a-doubly-level-raised-factor-with-primitive-monodromy-at-both-steinberg-places.md) using true first-order Galois classes instead of one-place eigenforms.

## Strong lifts and their exact inertia entries

For each sign impose the closed Frobenius eigenvalue and tame root conditions at $q,r$ used in the one-place theorem. The relative tangent of this ring maps into the two-dimensional space spanned by $x_q,x_r^\epsilon$, and the two trace conditions there have matrix
$$
       \begin{pmatrix}0&D_q(x_r^\epsilon)\\
                   D_r(x_q)&D_r(x_r^\epsilon)\end{pmatrix}.
$$
It is invertible by (4)–(6). A complete Noetherian local $\mathbf Z_p$-algebra with residue $\mathbf F_p$ and zero relative tangent is a quotient of $\mathbf Z_p$: its maximal ideal is generated by $p$ and successive lifting gives surjectivity. [Ribet's theorem and its preservation of one previously new prime](https://math.berkeley.edu/~ribet/Articles/dpp.pdf#page=3), followed by the $\chi_K$ twist reversing only the $r$-sign, give characteristic-zero modular points of both signs. Their old ramification is minimal by the uniform old-place argument in the one-place theorem. Thus each ring is $\mathbf Z_p$. Trace generation identifies it with the complete good-prime Hecke order.

The actual representation $E[p^a]$ satisfies both imposed signed conditions: its inertia is zero, its traces are $q+1$ and $\epsilon(r+1)$ modulo $p^a$, its determinants are $q,r$, and its Frobenius eigenvalues remain distinct modulo $p$. Hence it defines a point of each signed ring over $\mathbf Z/p^a$. There is only one such map from $\mathbf Z_p$. This proves (1) on the full Galois modules.

In compatible bases compare the actual signed lift with $\rho_E$ modulo $p^{a+1}$, dividing their difference cocycle by $p^a$. It is a fixed-determinant minimal first-order class away from the two new places, and has precisely the prescribed possible root lines at them. As for differences of two lifts in the depth-one proof, the local finite-flat and old-type conditions persist under this small-extension comparison. Write the class as $A_q x_q+B_q x_r^\epsilon$. Its two Frobenius traces give in $\mathbf F_p$
$$
  B_q D_q(x_r^\epsilon)=N_q/p^a,\qquad
  A_q D_r(x_q)+B_q D_r(x_r^\epsilon)=\epsilon(r+1)/p^a .              \tag{7}
$$
Consequently $B_q\ne0$ for all $q$, and the $B_q$ are pairwise distinct by (5)–(6). For a given sign at most one $A_q$ vanishes, since the right side of the second equation is nonzero and fixed. Twisting the actual positive form by $\chi_K$ gives the negative one, preserving $q$-monodromy exactly. Thus the possible exceptional prime is common to both signs. The entries $A_q,B_q$ test exactly whether the corresponding tame monodromies divided by $p^a$ remain nonzero. This proves all claimed depth statements.

## Exact finite local conditions at depth $a$

At $q$ the original local point group modulo $p^a$ is cyclic of order $p^a$, since just one CM Frobenius eigenvalue is one modulo $p$ and $p^a\Vert N_q$. At $r$ the original residual Frobenius has distinct eigenvalues $1,-1$ and $p^a\Vert\#E(\mathbf F_r)=r+1$, giving the same conclusion. The chosen rational plane maps onto the product at precision $p^a$ by its invertible residual matrix. Thus jointly relaxing the two original conditions changes nothing by finite self-dual Poitou–Tate.

For the new Steinberg lattice at $q$ or at $r$ with positive sign use its true Frobenius eigenbasis with eigenvalues $v,1$ and nonzero inertia entry $t_v$, divisible by $p^a$. Since $v-1$ is a unit, the full local invariants in the discrete module are $(t_v^{-1}\mathbf Z_p/\mathbf Z_p)e_2$. Their connecting image modulo $p^a$ is a cyclic group of order $p^a$, generated by the cocycle with Frobenius zero and inertia $p^{-a}e_1$ in the discrete model. It is complementary to the unramified condition on the identified module. At the negative $r$-place the Frobenius eigenvalues are $-r,-1$; the full local invariants are $(r+1)^{-1}\mathbf Z_p/\mathbf Z_p$ on the first line and give precisely the unramified cyclic group of order $p^a$. The good, bad and study residual conditions at all other places agree at every precision: the good conditions are unramified, the old additive local cohomology vanishes by prime-to-$p$ inertia and duality, and the finite-flat models at $p$ are uniquely identified over $\mathbf Z_p$ by full faithfulness. Thus the new positive Selmer structure imposes zero at both places on the original usual group, and the negative one imposes zero just at $q$. The rational point Kummer module has rank two over $\mathbf Z/p^a$ and maps isomorphically onto the two local groups. Quotient by it gives exactly (2).

The geometric component and rational Frobenius computations for $O/(t_v)$ in the two-place theorem give the stated actual Tamagawa factors. At an exceptional $q$ the depth is at least $a$, which suffices for (2). Root numbers are fixed by the two signed Steinberg types and the unchanged old types as in that theorem.

Finally at a nonexceptional $q$, the two inertia groups and their conjugates span $\mathfrak{sl}_2(\mathbf F_p)$ in degree $p^a/p^{a+1}$: the split prime supplies both root entries, and the inert prime supplies a nonzero diagonal projection. Successive $p$th powers and completeness give the whole special-linear principal subgroup at depth $a$. The residual image modulo $p^a$ is that of $E[p^a]$, the full normalizer of the diagonal units at that depth. Its abelianization is the product of the diagonal norm quotient and the order-two CM quotient; this follows by commuting an antidiagonal element with each diagonal one. Its intersection with the full $p$-cyclotomic field is therefore $\mathbf Q(\mu_{p^a})$, since the CM quadratic field is ramified at $3$. The determinant on the kernel of reduction contains $1+p^a\mathbf Z_p$. Matching reduction and determinant and using the special-linear principal subgroup gives exactly the asserted full integral image.

Each precision uses its own characteristic-zero forms. Determining that an actual positive branch has sufficiently small usual primary at infinitely many distinct study primes is still required for the original finiteness assertion.
