# R3562 — All simultaneous Hecke-neighbor division paths have exactly the ordinary face sums as geometric monodromy relations

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-all-simultaneous-hecke-neighbor-division-paths-have-exactly-the-ordinary-face-sums-as-geometric-monodromy-relations.md)。以下保留全部证明正文。

# All simultaneous Hecke-neighbor division paths have exactly the ordinary face sums as geometric monodromy relations

Let $\varphi:X_0(N)\to E$ be a nonconstant modular parametrization over $\mathbf Q$ of a modular elliptic curve, sending $\infty$ to zero. Write $f$ for its normalized weight-two newform and $a_v=a_v(f)$. Take a sufficiently large prime $p$ of good reduction such that $E[p]$ is irreducible over $\mathbf Q$, the integral homology image of $\varphi$ has index prime to $p$, and $\varphi^*\omega_E=c f(z)2\pi i\,dz$ has $c$ a $p$-unit for a minimal differential. For a fixed parametrization only finitely many $p$ are excluded by the index and differential conditions. The usual CM image gives irreducibility at all sufficiently large $p$ for the original $E_{41}/\mathbf Q$. Put $M=p^a$.

Choose any finite set $\mathcal P$ of distinct primes $q\nmid Np$ with $q=1\bmod4$ and $p\nmid(q+1)$. Set $Q=\prod_{\mathcal P}q$. On a connected component of the modular curve with full $Q$-level frame and the original $\Gamma_0(N)$ structure, consider all the maps
$$
 P_{S,\mathbf i}=\varphi(\text{quotient by the lines }i_q,\ q\in S),
 \qquad S\subseteq\mathcal P,\qquad
             i_q\in\mathbf P^1(\mathbf F_q).
$$
The marked $N$-subgroup is carried through each prime-to-$N$ quotient. The empty-set map is the original base-point map. For each map choose a local branch of its $M$-division. The geometric monodromy acts by simultaneous translations $t_{S,\mathbf i}\in E[M]$, independently of the initial branches.

**Theorem.** Its image on this full array is precisely the set of solutions of
$$
 \sum_{i_q\in\mathbf P^1(\mathbf F_q)} t_{S,\mathbf i}
            =a_q\,t_{S\setminus\{q\},\mathbf i_{\widehat q}}
       \qquad(q\in S,\text{ all remaining labels}).                  \tag{1}
$$
With every proper face held fixed, the geometric degree of the remaining top-face choices is $M^{2\prod_{q\in\mathcal P}q}$. Without fixing faces it is $M^{2\prod_{q\in\mathcal P}(q+1)}$. No invertibility of an $a_q$ is required. The statement is about continuation over a modular curve with the labels fixed, and does not assert a Galois image of this size at a particular CM point.

For example on the original $E_{41}[M]$-identity progression of the [Fricke-reversed loop](../notes/2026-12-14-a-real-quadratic-unit-on-the-original-two-point-branch-detects-the-quadratic-symbol-on-one-marked-loop-and-all-its-cm-endpoints-are-locally-divisible.md), (1) for one $q$ reads $\sum_i t_i=a_q t_*$. Even with the division at the base fixed, the shifts of all $q+1$ neighboring divisions range over the entire sum-zero group. At the actual fixed Fricke CM point their elliptic endpoints have zero reduction at $q$, as shown below.

## Trace and decomposition of the face equations

Over the upper half-plane the $q+1$ quotient maps may be taken as $D_\infty z=qz$ and $D_b z=(z+b)/q$ for $b\in\mathbf F_q$. Their differential trace is the genuine Hecke relation
$$
       \sum_i D_i^*(f(z)\,dz)=(T_qf)(z)\,dz=a_q f(z)\,dz .
$$
For disjoint primes one uses the corresponding maps on the framed modular curve. The sum over any one set of neighbor lines with other lines held fixed is the same relation after the other quotients. Continuation along closed paths gives (1). A lift of a closed path for a given division adds the image of its period in $\Lambda_E/M\Lambda_E=E[M]$. Cusp stabilizers have zero periods, so the image agrees on the smooth compact curve.

Write $V=E[p]$ and $X_q=\mathbf P^1(\mathbf F_q)$. Over $\mathbf F_p$ the permutation module on $X_q$ is the direct sum of constants and the augmentation space $D_q$ of vectors whose coordinate sum is zero. The projection to constants divides the sum by $q+1$, which is a unit. On each face the part constant in one coordinate is prescribed by the smaller face via (1). Thus all arrays satisfying (1) have the direct-sum description
$$
       \bigoplus_{S\subseteq\mathcal P}D_S\otimes V,\qquad
       D_S=\bigotimes_{q\in S}D_q,\qquad D_\varnothing=\mathbf F_p.   \tag{2}
$$
The summand for $S$ is the part of that face with all its coordinate means subtracted. All the other parts of that face are recovered from proper faces. The same description, as free modules, works over $\mathbf Z/p^a$ with $E[M]$ and sum-zero modules over that ring. This proves the degree assertions once surjectivity is known, since $\operatorname{rank}D_q=q$.

## The simple permutation constituents

The framed geometric group over the old modular curve acts on the line labels through $\prod_q\mathrm{PSL}_2(\mathbf F_q)$, and its full product action occurs by reduction of the old congruence group and the Chinese remainder theorem. Scalar signs in a component with full frame have no effect on these line labels. This group permutes the elliptic quotient maps and acts trivially on the constant geometric group $V$. Hence its action preserves the simultaneous monodromy image.

For $q=1\bmod4$, $D_q$ is absolutely simple in the required characteristic. Here is a short proof that also works when $p\mid q-1$. Over an algebraic closure of $\mathbf F_p$, double transitivity of $\mathrm{PSL}_2(\mathbf F_q)$ gives a two-dimensional endomorphism algebra for the full permutation module, since there are two orbits on ordered pairs. As constants split off, $\operatorname{End}(D_q)$ has dimension one. The dot product restricts nondegenerately to $D_q$. Every element of $\mathrm{PSL}_2(\mathbf F_q)$ is conjugate to its inverse: interchange the two split eigenlines with a determinant-one matrix; for a nonsplit torus use field conjugation composed with a multiplication of prescribed norm to correct the determinant; and for a nontrivial unipotent use that $-1$ is a square in $\mathbf F_q$. It follows from the Brauer characters on $p$-regular elements that every simple module is self-dual. If $D_q$ had a nonzero proper simple submodule, dualizing its inclusion and using both self-dualities would produce a nonzero endomorphism of $D_q$ of smaller rank. This contradicts the scalar endomorphism ring.

Consequently the outer tensor products $D_S$ in (2) are absolutely simple and pairwise nonisomorphic for the product group. In particular the entire ambient module is semisimple, even when the group order is divisible by $p$. Every geometric monodromy submodule is therefore a direct sum $D_S\otimes A_S$ with coefficient subspaces $A_S\subseteq V$.

Over $\mathbf Q(\mu_Q)$ the component and all the line maps are defined after choosing the symplectic frame convention. The geometric monodromy image is stable under arithmetic conjugation and these maps have fixed labels over this field. Translation terms in the choice of division branches disappear when conjugating a geometric translation. Thus each $A_S$ is stable under $\operatorname{Gal}(\overline{\mathbf Q}/\mathbf Q(\mu_Q))$. Its image on $E[p]$ is the original one over $\mathbf Q$: the division field is unramified at the good primes dividing $Q$, whereas the inertia groups there generate $\operatorname{Gal}(\mathbf Q(\mu_Q)/\mathbf Q)$. Their intersection is trivial. Irreducibility implies that $A_S$ is either zero or the whole $V$.

## A genuine differential rules out every missing summand

Suppose first $S\ne\varnothing$. If its pure sum-zero summand were absent, applying the product of the mean-subtraction operators to the monodromy of this face and then evaluating at $i_q=\infty$ for every $q\in S$ would give zero. By (1) that evaluated translation equals
$$
 \sum_{T\subseteq S}(-1)^{|S\setminus T|}
        \left(\prod_{q\in S\setminus T}\frac{a_q}{q+1}\right)
          t_{T,\boldsymbol\infty}.                                  \tag{3}
$$
This argument is unaffected by possibly vanishing $a_q$. Choose integer lifts $c_q$ of $a_q/(q+1)\bmod p$. The same linear combination with these lifts, now of the actual maps $z\mapsto\varphi((\prod_{q\in T}q)z)$ rather than their translations, is a morphism $g$ from the framed curve to $E$. At the cusp $\infty$ the chosen lines are the ordinary dilation maps for every subset simultaneously. Vanishing of (3) along all loops would make $g$ divisible by $[p]$ over $\mathbf C$, by the covering-space criterion for the isogeny of complex tori. The lifted map is algebraic over $\overline{\mathbf Q}$: equivalently the finite étale algebraic pullback of $[p]$ has a degree-one connected component. Constant terms in the pointed maps cause no obstruction over this algebraically closed field.

Both the modular curve with the stated frames and $E$ have good reduction at $p$ (one may take a further fixed auxiliary neat frame if needed for a coarse integral model; for the nonempty full $q$-frame with $q\ge5$ the level is already neat in the needed sense). A division morphism extends over a finite local extension by the Néron mapping property from the smooth model. Thus its $[p]$-multiple has zero pulled-back differential on the special fiber. In contrast the $q$-expansion of $g^*\omega_E$, expressed first with $x=e^{2\pi iz}$, is $c$ times the weight-two differential with series
$$
                  \prod_{q\in S}(q V_q-c_q)\, f,\qquad
                             V_q f(z)= f(qz).
$$
Let $n_0$ be the product of the $q\in S$ for which $a_q=0\bmod p$. At $x^{n_0}$ only the term with exactly those dilation factors contributes modulo $p$: all other nonvanishing terms introduce a further prime into the Fourier index. The coefficient is a unit since $a_1(f)=1$. Passing to the actual full-frame parameter at $\infty$ replaces $x$ by the appropriate prime-to-$p$ power and multiplies $dx/x$ by that same unit. This contradicts vanishing of the differential. The empty summand is also present, by the same argument with the empty product and the original nonzero differential. For the empty prime set the fixed integral homology-index condition suffices directly.

It follows that every $A_S=V$. Finally (2) over $\mathbf Z/p^a$ gives a free module of solutions whose reduction is the full solution space just studied. The monodromy at depth $a$ projects onto its mod-$p$ image since it is obtained by reducing the same integral periods. Nakayama's lemma gives equality with the full solution module at that depth. This proves the theorem.

## The fixed CM fiber and its marked winding

For the one-prime application, put $z_*=i/\sqrt N$ and take $q=5\bmod8$ as in the real-quadratic construction. Even the unreduced complex period from $\infty$ to $z_*$ is zero, since $W_Nz_*=z_*$, $W_N^*\omega=-\omega$ and
$$
              -2\int_\infty^{z_*}\omega=\int_0^\infty\omega=0 .
$$
In particular $\varphi(z_*)=0$. At $q$ its CM elliptic curve is supersingular because $q$ is inert in $\mathbf Q(\sqrt{-2})$. After passing to a good integral model, any cyclic $q$-isogeny from that point has in the special fiber the unique subgroup of order $q$ of the supersingular elliptic curve, the kernel of relative Frobenius. The prime-to-$q$ cyclic $N$-subgroup is transported by that same Frobenius. Consequently all the points $\varphi(D_i z_*)$ reduce to the origin, strengthening the common $2$-torsion bound from the preceding calculation.

In the analytic branch chosen by the paths from $\infty$, for any $z$ in the upper half-plane put $Z_i(z)=\int_\infty^{D_i z}\omega$. The differential Hecke relation gives the exact complex equality $\sum_i Z_i(z)=a_q\int_\infty^z\omega$, by evaluation at the initial cusp. At $z_*$ all its neighboring analytic $M$-divisions therefore sum to zero. The individual winding of the fixed original even modular symbol comes from the sums of the two divisions with affine labels $u$ and $-1/(Nu)$ as in the preceding note. The theorem shows precisely why the total sum and the fixed base division leave this weighted combination undetermined. In fact the labels form pairs without fixed points since $-N$ is a nonsquare. When $j(2)=j(41)=0$, the weights $j(u)^2$ agree on each pair; extend the weight by zero at $0,\infty$. This weight takes the values $0$ and $1$ on affine nonzero labels modulo $p^a$. With the base division held fixed, shifting two neighboring divisions by $t,-t$ at labels of these two respective weights gives an arbitrary value in $E[M]$ for the change in the weighted sum (and the symmetrized version has the unit factor two). Every such paired shift occurs by geometric monodromy over the framed curve.

The original symbol selects the specific paths from $\infty$. The freedom just proved concerns different continuations with the same underlying elliptic endpoints; it is not an arithmetic variation of the canonical symbol. An argument from these endpoint fields or Hecke sums to the original coefficient still has to distinguish its specified analytic division branches.
