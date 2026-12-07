# One fixed-field Heegner divisor and the native Siegel-unit regulator

For the Gaussian pair $A=C_5,E=C_{34}$, the complete $p^h$ second cup is a generalized-Jacobian Kummer pairing on a single modular curve at each depth. Its CM divisor is defined over one number field independent of $p$ and the depth. The same divisor has a fixed toric quotient with nonzero value.

## Putting every term on one modular curve

Use the notation and actual twisting vectors of the [two-field transfer](2026-12-07-the-full-gaussian-second-coefficient-as-a-transferred-symbol-on-one-weil-fibre.md). Write $N=p^m$, $h\le n<m$, $l=340N$ for sufficiently large inert $p$. Keep the two original smoothings $7,11$. Set
$$
 F=K(C[340]),\qquad M=K(l),\qquad k=F(\mu_N),\qquad
            k_0=\mathbf Q(\mu_{340}),\quad k_l=\mathbf Q(\mu_l).
$$
Here $K=\mathbf Q(i)\subset k_0$, $F=K(340)$, $M=K(C[l])$, $k_l\subset k\subset M$. Indeed the Hecke character of $C:y^2=x^3-x$ chooses the primary generator at $(1+i)^3$, which divides the tame level. The original $M/K$ group is $H\times G_N$ with $H=H_A\times H_E$ the independent primary old groups and $G_N=(\mathbf Z[i]/N)^\times$. Weil pairing on $C[N]$ sends the latter group to the cyclotomic Galois group by the norm. In particular
$$
          H_p=\operatorname{Gal}(M/k)=\ker(N:G_N\to(\mathbf Z/N)^\times).
$$

Fix a primitive $\mathbf Z[i]/l$-generator $V_l$ of $C[l]$ using the compatible frames and choose the component of $Y(l)$ with Weil pairing $e_l(V_l,iV_l)$. This curve is defined over $k_l$. Every point of $C[l]$ now has a pair of integer coordinates modulo $l$. Using these **same** coordinates on the universal elliptic curve gives a torsion section $W$ and a modular unit $g_r(W)=W^*\theta_r$ whenever the section avoids the $r$-torsion. See [Kato, §1, Proposition 1.3](https://www.numdam.org/item/AST_2004__295__117_0.pdf). This construction uses theta units with their original normalization. In all the terms below the $p$-component is primitive, hence all sections avoid the forbidden divisor. The fixed CM point $x$ of this full-level curve is $(C;V_l,iV_l)$ and is rational over $M$.

Use the two old generators $T_A,T_E$ of the transfer note *including* the $p^{-m}$ factors, with complex conjugation on the first leg. Use the two bare $N$-points $Y_A=[\bar f_A^{-1}]Y_m$ and $Y_E=[f_E^{-1}]Y_m$. Form the following single class on $Y(l)_{k_l}$, where the braces are the Kummer cup in $H^2_{\rm et}(-,\mu_{p^h}^{\otimes2})$, and extend coefficients by $\mathcal O/p^h$:
$$
 S=\sum_{\tau\in G_N}\sum_{a\in H_A,b\in H_E}
      \eta_A(a)\eta_E(b)\tau^{-1}{i_n(\tau)\choose2}
       \{g_7(aT_A+Y_A),g_{11}(bT_E+[\tau]Y_E)\}.                    \tag{1}
$$
The entries in (1) are integer-coordinate sections (in the CM fibre the brackets denote Gaussian multiplication); an endomorphism by $\tau$ on the universal elliptic curve is not needed. The two-field Mackey identity and the average over $H$, with its action on the twisting vectors, give
$$
 C_2=[t^2]\mathcal C^{7,11}=\frac1{|H|}
           \operatorname{Cor}_{M/K}\bigl(x^*S\otimes v_h\bigr)
                        \pmod {p^h}.                                   \tag{2}
$$
No average over a moving group of $p$-power order appears. The old averaging denominator is prime to $p$.

A tangential full-level Tate cusp defined over $k_l$ has a value for $S$ in $H^2(k_l,\mu_{p^h}^{\otimes2})$, by the corresponding tangential section. Every such value contributes zero after the twist and transfer in (2). Indeed $K(\sqrt{170})$ is not contained in $k_l$: the primitive quadratic conductor of $\mathbf Q(\sqrt{170})$ is $680$, whereas $v_2(l)=2$. Explicitly take $\sigma\in H$ equal to $-1+2i$ modulo $4$, equal to one modulo $85$ and with trivial $G_N$-component. Its norm is one modulo $l$, hence it fixes $k_l$; the norm of the dyadic lift is $5\bmod8$, hence $\eta(\sigma)=-1$. It has order two ($(-1+2i)^2=1\bmod4$). It sends $v_h$ to $-v_h$ since the cyclotomic character is trivial on it. Corestriction invariance and invertibility of $2$ give the claim on each such specialization.

## Non-split Cartan descent

Let $Y_m$ classify the same full level $340$ on the chosen Weil component over $k_0$, and at $p$ an ordered $N$-basis modulo the **whole** non-split Cartan $G_N$ of the Gaussian module. Its determinant (the norm) is onto, so there is one geometric Weil component over the fixed old component. Over $k$ the natural map from our chosen full-level component is
$$
                  \pi:Y(l)_k\longrightarrow (Y_m)_k
$$
with group $H_p$. Full level $340$ removes automorphisms of geometric elliptic curves with that marking. The map is finite étale on the open moduli curves and the $H_p$ action is free. The point $x_m=\pi(x)$ is rational over $F$: each element of $G_F$ acts on the $N$-basis of $C$ by a Gaussian unit modulo $N$, and its action on the old marking is trivial. Base extending $x_m$ to $k$ gives exactly the closed fibre $\operatorname{Spec}M$ with its original point $x$; this follows from the stated Galois group and freeness. Proper base change for the finite étale transfer gives
$$
          x_m^*\pi_*S=\operatorname{Cor}_{M/k}x^*S .
$$
Define the class
$$
     \mathcal K_{p,h}
       =|H|^{-1}\operatorname{Cor}_{k/F}
                    \bigl((\pi_* S)\otimes v_h\bigr)
       \ \in H^2_{\rm et}((Y_m)_F,\,T_h),
         \qquad T_h=(\mathcal O/p^h)(1)\eta.                           \tag{3}
$$
On $k$ the factor $v_h$ trivializes the extra inverse-cyclotomic twist with its actual tame character; on $F$ the character $\eta$ is trivial but its descent action must still be retained. Transfers in (3) are along the indicated base change of curves. In particular $C_2=\operatorname{Cor}_{F/K} x_m^*\mathcal K_{p,h}$. The $\sigma$ above, now restricted to $F$ and extended trivially on the $p$ coordinate, fixes the geometric modular data from $k_l$, commutes with all transfers and negates $v_h$. Therefore $\sigma\mathcal K_{p,h}=-\mathcal K_{p,h}$ under the actual coefficient action. Without choosing a cusp, one obtains
$$
    C_2=\tfrac12\operatorname{Cor}_{F/K}
          \left(x_m^*\mathcal K_{p,h}
                     -(\sigma x_m)^*\mathcal K_{p,h}\right).             \tag{4}
$$

## The exact Kummer pairing

Let $J_m$ be the generalized Jacobian of the smooth proper completion of $Y_m$ with reduced modulus the set of its cusps. Both points in (4) are interior. Put
$$
                     D_m=[(x_m)-(\sigma x_m)]\in J_m(F).
$$
For a smooth geometrically connected affine curve $Y$ over a number field $F$, with rational points $x,x_0$ and finite $p$-primary coefficient module $T$ pulled back from $F$, one has
$$
       x^*\alpha-x_0^*\alpha
       =\mathrm{edge}(\alpha)\smile
                     \kappa_{p^h}([(x)-(x_0)])                         \tag{5}
$$
for $\alpha\in H^2(Y,T)$ killed by $p^h$. Here the Hochschild–Serre edge has values in $H^1(F,H^1(\bar Y,T))$ since $\bar Y$ is affine and $H^2(\bar Y,T)=0$. The pairing evaluates a homomorphism on the geometric abelian fundamental group modulo $p^h$. This is $J_{\partial}[p^h]$, using the generalized Jacobian for the reduced boundary in characteristic zero.

For completeness choose the section $s_0$ defined by $x_0$ and a geometric path to $x$, giving $s_x(g)=d(g)s_0(g)$. The extension representing $\alpha$ splits on the geometric fundamental group $\Pi$; use its splitting $j$ and lifts $\tilde s_0(g)$. Define $a(g)$ by the conjugation rule $\tilde s_0(g)j(z)\tilde s_0(g)^{-1}=j(gz)\cdot a(g)(gz)$. This is the sign convention for the edge in (5). Multiplying the lifts $j(d(g))\tilde s_0(g)$ shows that the two specialized cocycles differ by $a(g)(g d(g'))$. Passage to the geometric abelian group modulo $p^h$ identifies the path cocycle with the Kummer cocycle of $[(x)-(x_0)]$, by the Abel–Jacobi map for a curve with boundary. Thus (5) includes the torus part and all integration constants; the two sections cancel the base-field Brauer term. The geometric fundamental group computes this cohomology since the open curve is an étale $K(\pi,1)$ in characteristic zero. Reversing the convention for both edge and path changes the paired signs together.

Combining (4) and (5) gives
$$
      \boxed{\displaystyle
        C_2=\tfrac12\operatorname{Cor}_{F/K}
         \bigl(\mathrm{edge}(\mathcal K_{p,h})
                         \smile\kappa_{p^h}(D_m)\bigr).}                \tag{6}
$$
The regulator in (6) is the actual étale edge of the complete pair of Siegel units (1), including its non-split Cartan transfer and the original twists. No eigenform projection is assumed.

## A fixed nonzero coordinate of this same divisor

For the natural forgetting map $Y_{m+1}\to Y_m$ the CM points and their dyadic conjugates map to the corresponding points at level $m$. The pushforward on generalized Jacobians with reduced boundary is defined by the norm (a function equal to one at all upper cusps has norm equal to one at all lower cusps). Consequently $D_{m+1}$ pushes to $D_m$ integrally, with no degree factor for the two $F$-rational points.

On the full level-$340$ modular curve with old marking alone, take the modular unit
$$
          F_\eta=\prod_{z\in(\mathbf Z[i]/340)^\times}
                      g_{11}(T(z))^{\eta(z)}.
$$
The symbols $T(z)$ here are the fixed two integer-coordinate sections determined by the old marking. Its divisor is supported on cusps. It therefore defines a homomorphism from the generalized Jacobian to $\mathbf G_m$, by evaluating $F_\eta$ on degree-zero divisors away from the cusps. If two divisors differ by $\operatorname{div}f$ with $f=1$ at all cusps, Weil reciprocity gives $F_\eta(\operatorname{div} f)=1$. Pull this character to each $J_m$ via the forgetting map. By [R1271, equations (2)–(3)](../results/R1271-the-two-gaussian-elliptic-units-and-a-nonzero-fixed-boundary.md), $F_\eta(x_0)$ at the old CM point (here denoted $x_0$ for level zero) is its same nontorsion real quadratic unit $U$ in the line of $13+\sqrt{170}$. The action of the fixed $\sigma$ on the old labels gives $F_\eta(\sigma x_0)=U^{-1}$. Hence
$$
                          F_\eta(D_m)=U^2\quad\text{for every }m.       \tag{7}
$$
In particular these fixed-field generalized-Jacobian points are genuinely nontorsion. Formula (6) still requires nonvanishing of their pairing with the specified edge; (7) alone neither determines the other components nor identifies this edge with the pullback of a class along $F_\eta$.

## An exact-order cuspidal class in the proper Jacobian

Let $X_m$ denote the smooth compactification, $J_m^0=\operatorname{Pic}^0(X_m)$ its ordinary Jacobian, $d_m=(x_m)-(\sigma x_m)$ the actual divisor, and $P_m$ its image in $J_m^0(F)$. At every cusp the ramification index of $X_m\longrightarrow X(340)$ is exactly $N=p^m$. In fact an old primitive cusp translation of width $340$ acts at $N$ by a conjugate of a unipotent matrix with upper-right entry $340$. If a power belongs to the nonsplit Cartan, the corresponding Gaussian unit fixes a primitive vector of its free rank-one $(\mathbf Z[i]/N)$-module. Such a vector is a unit since $p$ is inert. The Gaussian unit is thus one, so the exponent of the translation is divisible by $N$. Conversely the $N$-th power is trivial at $N$. The full old level excludes the sign ambiguity. This proves that
$$
 B_m=N^{-1}\operatorname{div}_{X_m}(F_\eta),\qquad
 \xi_m=[B_m]\in J_m^0(F)[N]                                             \tag{8}
$$
are an integral rational cuspidal divisor and torsion point. For the map $\varrho:X_{m+1}\to X_m$ one has $\varrho^* B_m=p B_{m+1}$.

Use the Weil pairing convention $e_N(B,D')=f_B(D')/f_{D'}(B)$, where $\operatorname{div}(f_B)=NB$ and $\operatorname{div}(f_{D'})=ND'$. Then globally in $H^1(F,\mu_N)$ one has
$$
                e_N(\xi_m,\kappa_N(P_m))=\kappa_N(U^2).                 \tag{9}
$$
Indeed choose a degree-zero geometric divisor $Z$ whose class divides $P_m$ by $N$, and $G$ with $\operatorname{div}G=NZ-d_m$. Choose disjoint representatives as required for evaluation. Reciprocity gives $G(B_m)^N=F_\eta(Z)^N/F_\eta(d_m)$. The quotient $w=F_\eta(Z)/G(B_m)$ is an $N$-th root of $U^2$. For every Galois element $s$ the ratio $s(w)/w$ is $F_\eta(s Z-Z)/(sG/G)(B_m)$, the asserted Weil pairing. Equivalently the Kummer class of $F_\eta$ on the open curve extends over $X_m$ because all its orders are divisible by $N$. Its restriction to the geometric proper curve is the class of $B_m$ under Kummer theory, up to the line-bundle convention paired in (9).

As $U$ is a nontorsion unit in the **fixed** number field $F$, $U^2$ is outside $(F^\times)^p$ for all sufficiently large rational primes $p$. This uses finite generation of its unit lattice and integrality of every possible global root. For each such inert $p$ and every $m$, (9) gives exact order $p^m$ for $\xi_m$ and for the image of $P_m$ in $J_m^0(F)/p^m$. This is an assertion about the global finite quotient. The corresponding Kummer cover $w^N=F_\eta$ over $X_m$ is étale and geometrically connected, since its geometric class has exact order $N$. Replacing $N$ by $p^h$ in (9) uses $p^{m-h}\xi_m$ on the proper Jacobian; its Kummer character is the restriction of precisely the same modular unit.

## Complete cusp trivializations and the anticyclotomic cover

The restriction of the extended Kummer character of $F_\eta$ to every cusp of $X_m$ vanishes in its actual residue field, for all sufficiently large $p$, at every depth $h\le m$. To check this, use the Tate cusp at level $340N$. Each $g_{11}$ has the Siegel product leading term, up to a root of unity of order bounded entirely by the old level. For a section with nonzero first Tate coordinate modulo $340$, the leading coefficient is such a root of unity. For zero first coordinate and second coordinate $b/340$, the extra factor is
$$
          (1-\zeta_{340}^b)^{121}/(1-\zeta_{340}^{11b}).
$$
This follows directly from the product for the Siegel function and the smoothed exponent $121-[11]^*$; the old level is prime to $11$. At each cusp the Gaussian residues $z$ with zero first coordinate form a primitive cyclic line $tW$ in $(\mathbf Z/340)^2$. It contains Gaussian units precisely if $W$ is a Gaussian unit and $t$ is an ordinary unit. In that case the second coordinate runs once through all ordinary units, and $\eta(tW)=\eta(W)$ because $N(t)=t^2$. Thus the entire extra product equals one, by $\Phi_{340}(1)=1$. The leading coefficient of $F_\eta$ is a root of unity of bounded order prime to $p$.

This computation also holds on the lower cusp, without applying restriction to a field of $p$-divisible degree. Over the chosen old base $F$, the full level with its cyclotomic components has Galois group $G_N$ over the non-split Cartan curve. At a Tate cusp its decomposition group is contained in a conjugate of the mirabolic matrices $\bigl(\begin{smallmatrix}a&b\\0&1\end{smallmatrix}\bigr)$ modulo $N$: the component map of the marked $N$-torsion to $\mathbf Z/N$ is fixed, while roots of unity and the choice of $q^{1/N}$ may vary. The old full marking removes the simultaneous sign. The intersection of this mirabolic with $G_N$ is trivial. In the trace-dual Gaussian module its primitive fixed covector is a generator, so its stabilizing Gaussian unit is one. Thus the full-level map is split at every closed cusp above $F$, including its residue fields and local parameters. In the full Tate parameter the power of the parameter is divisible by $N$ by (8). Changing parameter changes its regularized leading term by an $N$-th power. One obtains a lift of the geometric Kummer character to compactly supported cohomology by trivializing the cusp fibres; the finite-order leading terms have a distinguished $p$-power root in their prime-to-$p$ subgroup relative to the Tate parameter.

The anticyclotomic coordinate $i_n$ gives a true étale cyclic subcover of this proper Cartan cover since the inertia groups just calculated are trivial. The geometric character of this cyclic cover pairs to zero with the geometric proper Kummer character of $F_\eta$ under Poincaré duality. Indeed the determinant-one **geometric** old diamond $s=-1+2i\bmod4$, $s=1\bmod85$, with identity $p$ coordinate, commutes with the Cartan covering and fixes its character. It acts by $-1$ on the class of $F_\eta$, by reindexing the $\eta$-weighted primitive old sections. Invariance of the proper duality pairing and invertibility of $2$ give zero. This observation does not replace the two old signed characters in (1), whose product itself has sign $-1$ under this old diamond.

## Exact stabilization with the binomial and both moving arguments

Denote by $\mathcal K_{m,h}$ the class (3) at auxiliary $m\ge h+1$, using $n\ge h$ and $m\ge n+1$. Modulo $p^h$ the full weight $\tau^{-1}\binom{i_n(\tau)}2$ depends only on $\tau\bmod p^{h+1}$: on the pro-$p$ part, the anticyclotomic exponent modulo $p^h$ factors through $(1+p\mathcal O)/(1+p^{h+1}\mathcal O)$, and $2$ is invertible. The same holds for $s\tau^{-1}\binom{i_n(\tau/s)}2$ with the fixed change of frame, including its lower-binomial terms. In particular one may take $n=h$ at every auxiliary level. For $m\ge h+2$,
$$
                 \mathcal K_{m,h}=\varrho^*\mathcal K_{m-1,h}
                 \quad\text{on the open curves over } F.                \tag{10}
$$
To see this integrally combine the full-level map and the cyclotomic base extension in (3). Over $(Y_m)_F$ this is the finite étale $G_N$-cover by the full $p^m$-level with all its Weil components. Put $I=1+p^{m-1}\mathcal O\pmod{p^m}$. Its quotient cover is the pullback of the full $p^{m-1}$-level cover of $(Y_{m-1})_F$ (the group on both is $G_{N/p}$ and both fibres parameterize the same lower basis). In each coset of $I$ in the $\tau$-sum, both the full coefficient and $v_h$ are constant. For one pair of old marks write $a,b$ for the corresponding Kummer classes of the two Siegel units on the full cover, choosing one $\tau$ representative for $b$. The actual integral transfer from the cover to its $I$-quotient is
$$
       \operatorname{Cor}_{I}\left(a\smile\sum_{j\in I} j b\right)
                        =(\operatorname{Cor}_I a)\smile(\operatorname{Cor}_I b).
$$
This is restriction after corestriction and the projection formula on the finite étale cover; no division by its order occurs. For each slot the $I$-conjugates of its primitive $p$-point run once through every lift by $E[p]$, because the primitive vector generates the Gaussian module. Kato's exact distribution under multiplication by $p$ makes the norm precisely the corresponding lower Siegel unit. The old point also moves correctly: multiplying $p^{-m}T_j$ by $p$ gives $p^{1-m}T_j$. Tensoring by $v_h$, unchanged on $I$ since $m-1\ge h$, and transferring over $G_{N/p}$ proves (10) by base change. This argument concerns the class on the curve before taking any CM evaluation. At the last level $m=h+1$ the anticyclotomic exponent generally varies on $1+p^h\mathcal O$, so the same substitution is unavailable. The two original weights on that kernel and the arithmetic edge at this depth remain in (6).

## The actual last-degree correction on two cyclic isogenies

At the smallest level in (10), $m=h+1$, put $I=1+p^h O\bmod p^{h+1}$ and $J=1+p^h\mathbf Z_p\bmod p^{h+1}$, using $O=\mathbf Z_{p^2}$. The characters $\tau^{-1}$ and $v_h$ are constant on $I$. The anticyclotomic exponent is exactly constant on $J$, so the whole weight is constant on $J$, including at $h=1$. On an $I$-coset fix a representative $\tau_0$. Write $\bar a=\operatorname{Cor}_J a$ and $\bar b=\operatorname{Cor}_J(\tau_0 b)$, for the individual first and second Siegel-unit classes from (1). Again restriction after corestriction and the projection formula express the complete coset contribution as
$$
 \tau_0^{-1}\operatorname{Cor}_{I/J}\left(\bar a\smile
       \sum_{k=0}^{p-1}\binom{x+p^{h-1}\lambda k}{2}\,g^k\bar b\right).
                                                                       \tag{11}
$$
Here $g$ generates $I/J$, $x=i_h(\tau_0)$ and $i_h(g)=p^{h-1}\lambda$ with $\lambda\in\mathbf F_p^\times$. With the shifted weight in (10) use $x=i_h(\tau_0/s)$ and multiply (11) by $s$. Surjectivity of the anticyclotomic exponent on this last trace-zero quotient follows from the isomorphism of the principal unit group with $pO$ via logarithm and the choice of a primitive generator of $\Gamma$. The outer lower-level transfer and original old character sums are unchanged.

Each of $\bar a,\bar b$ is an explicit cyclic-isogeny modular unit. The first is the Kummer class of the theta function on the quotient of the universal curve by $\mathbf F_p[p^h]Y_A$, evaluated at the image of its whole old-plus-new section. The second uses the quotient by $\mathbf F_p[p^h\tau_0]Y_E$. These subgroups and quotient curves are defined on the $J$-quotient of the full cover. The $J$-orbits are precisely these fibres, so this follows from the norm identity for general isogenies of degree prime to the smoothing in Kato, Proposition 1.3(4). The two cyclic kernels coincide exactly when $\tau_0\nu_E/\nu_A\bmod p$ is in $\mathbf F_p^\times$, where $Y_i=[\nu_i]Y_m$. All the other directions give two different kernels. This uses two different quotient curves inside their actual symbol over the same base modular curve.

Set $D_r\bar b=\sum_{k=0}^{p-1}\binom{k}{r}g^k\bar b$, with $D_0$ the full trace. At $h=1$ the full sum inside (11) is
$$
 \binom{x}{2}D_0\bar b+
 \left(\lambda x+(\lambda^2-\lambda)/2\right)D_1\bar b+
                    \lambda^2 D_2\bar b.
$$
For $h\ge2$ it is
$$
 \binom{x}{2}D_0\bar b+
                 p^{h-1}\lambda(x-1/2)D_1\bar b\pmod {p^h}.
$$
Both identities are integral polynomial identities after reduction. They exhibit the last obstruction to replacing the two moving arguments by complete multiplication-by-$p$ norms. The class in (11), its corestriction and its pairing in (6) are still required. A degree-one trace of a function of the difference of its two arguments is a different arithmetic operation.
