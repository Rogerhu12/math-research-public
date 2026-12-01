# Exact Gaussian Katz valuation at every positive tame depth

**已证明。** 设研究素 $p$ 在 $\mathbf Q(i)$ 和 $\mathbf Q(\sqrt{-7})$ 完全分裂，满足 $(137/p)=-1$，并排除固定有限集。对每个 $a\ge1$，可在同一条双惰辅助素射线上选择 $p^a\parallel q+1$，使 $E_7,E_{959}$ 两个原始高斯临界 Katz 阵列在每个非平凡角的赋值都恰为一个圆分素元。这个结论包括 $a=1$，无需限制两个有理点的局部对数指数。于是两个阵列在整个整群环中各生成增广理想；在 $a=1$ 时可与同一素数的 cyclotomic 整商合用。尚待确定的是原 $137$ 属迹的角度导数。

Use the split ordinary study primes and the simultaneously prescribed auxiliary primes in [the two Gaussian first moments](R1082-two-simultaneous-gaussian-katz-first-moments-on-the-complete-double-inert-circle.md). Write $I=\mathbf Q(i)$, $G=C_{p^a}$ for the entire Gaussian tame $p$-ray quotient at $(q)$, $C$ for its field, $R=R_0[G]$ for the integral group ring over the completed maximal unramified integer ring at $p$, and $X=Z-1$ for a generator $Z$ of $G$. The Gaussian primes $\mathfrak p,\mathfrak p^*$ above $p$ split completely in $C/I$. Take $q$ so the reductions of $P_D,iP_D$, for each $D=7,959$, form a basis of the residual two-dimensional local Kummer space at $(q)$. These are the same primitive finite prescriptions used for the true relative norm kernels. The additional reference derivative over $\mathbf Q(\sqrt{-7})$ can be retained. Write $F_D=\mu_{\mathfrak p^*,\mathfrak f_D(q)}(C;\psi_{D,\mathfrak p^*})$. At $\mathfrak p^*$ use the embedding $i_{\mathfrak p^*}$, so $\epsilon^{-1}(F_D)$ evaluates the ideal character $\epsilon\psi_D^{-1}$. For every $\epsilon$ of order $p^j$, $1\le j\le a$, we prove
$$
 \operatorname{ord}_{\epsilon(Z)-1}\epsilon^{-1}(F_D)=1.
 \tag{1}
$$

### The coherent coefficient lattice

Let $O=\mathbf Z_p[\epsilon(G)]$, $L=\operatorname{Frac}(O)$ and $\varpi=\epsilon(Z)-1$. Take the rank-one $O$-lattice $T=(T_{\mathfrak p}E_D)\otimes O(\epsilon^{\pm1})$ and its Cartier dual lattice $T'=\operatorname{Hom}_O(T,O(1))$. Here either sign of the angular exponent is allowed throughout. Write $A=(T\otimes L)/T$ and analogously $A'$. The possible inverse accounts for left action versus character evaluation. Replacing $\epsilon$ by its inverse preserves the conductor, the two usual-Selmer statements below and the valuation.

For clarity, the required finite-level input is the integral vanishing
$$
 \operatorname{Sel}_f(I,A)=\operatorname{Sel}_f(I,A')=0.
 \tag{2}
$$
It applies to every nontrivial angle, with no depth inequality. At the level-$j$ subfield $C_j\subset C$, the kernel of $\operatorname{Res}_{C_j/I}E_D\to\operatorname{Res}_{C_{j-1}/I}E_D$ has coefficient ideal $(Z^{p^{j-1}}-1)\mathbf Z_p[C_{p^j}]\simeq O$. The isomorphism is integral because the annihilator of the displayed generator is $\Phi_{p^j}(Z)$; it costs no projector denominator. Both its Gaussian summands give the lattices above, permitting the inversion automorphism of $O$. In the two fields the completed point lattices are the same two constant generators, and the upper usual $\Sha[p^\infty]$ is zero. The trace on the common point lattice is $p$. Its two-dimensional cokernel injects into the residue group modulo $p$ at the unique totally ramified prime over $q$ by the reduction hypothesis on $P_D,iP_D$. The exact sequence of the relative norm kernel therefore gives zero $p$-primary points modulo the divisible Kummer convention and zero usual $\Sha[p^\infty]$ for the kernel. This is precisely (2). The constant lattices and the vanishing of $\Sha$ here are the preceding integral Gaussian tower theorem, applied also to $C_{j-1}$. Equivalently they follow at each level by the residual invariant test with these two points and exclusion of a longer Jordan block by reduction on the unchanged residue curve. The full relative proof is in [the actual Gaussian three-representation calculation](R1082-a-gaussian-diagonal-triple-with-the-fixed-rank-two-summand-and-zero-auxiliary-usual-selmer-groups.md). Its relative-kernel argument uses the whole-field invariant-Selmer proof at every level; it does not use that document's separate deep-angle analytic nonvanishing input.

### Localization and the sole length-one group

Let $S$ contain the primes over $p\mathfrak f_D(q)$ and the infinite place. Both $H^0(I,A)$ and $H^0(I,A')$ vanish, as is already seen from the respective nontrivial residual Gaussian character. At the two $p$-places the local residual invariants of both characters also vanish: the connected residual character is nontrivial on inertia and the étale Frobenius eigenvalue is nonanomalous. The twists at $p$ are trivial in the prescribed circle. Thus local $H^1$ for the lattice is free of rank one by the local Euler characteristic and duality. At $\mathfrak p$ its entire $H^1$ is the usual condition; at $\mathfrak p^*$ the compact usual subgroup is zero. These assertions are the two ordinary connected/étale Kummer conditions and are unchanged by extension of coefficients. At each fixed prime dividing $\mathfrak f_D$ a prime-to-$p$ inertia element acts by a nonidentity Gaussian unit of order dividing four, or by the ramified quadratic sign. Thus both local rational and integral cohomology in positive degree vanish there (take prime-to-$p$ inertia invariants, then the tame $p$-part and Frobenius). The same residual vanishing kills $H^0(A')$ there.

At $(q)$ the whole inertia acts on $T$ by a primitive character of order $p^j$. Its invariants in $A$ are exactly $A[\varpi]$. Frobenius acts trivially on this line since the Gaussian character on $(q)$ has value $-q\equiv1\bmod p$; the angular character is trivial modulo $\varpi$. Identical statements hold for $A'$. Local Euler characteristic and duality give $H^i(I_{(q)},T\otimes L)=0$ for $i=0,1,2$. Consequently the exact sequence of the lattice and Cartier duality give
$$
 H^1(I_{(q)},T)=A^{G_{I_{(q)}}}\simeq O/\varpi,\qquad
 H^2(I_{(q)},T)\simeq (A'^{G_{I_{(q)}}})^\vee\simeq O/\varpi .
$$
The compact finite condition at $q$ is all this $H^1$, the inverse image of the zero rational group. Its discrete orthogonal on $A'$ is zero. Pontryagin and $O$-Cartier duals agree for lengths, since the $O$-dualizing lattice is a free fractional ideal of rank one; one can choose a generator of the inverse different throughout.

Using (2) in Poitou–Tate, relaxing the compact usual condition at $\mathfrak p^*$ gives the integral isomorphism
$$
 H^1(G_{I,S},T)\ \xrightarrow[\operatorname{loc}_{\mathfrak p^*}]{\sim}\
 H^1(I_{\mathfrak p^*},T).
 \tag{3}
$$
Indeed all other local conditions are already full on $T$, and the cokernel maps into the dual of $\operatorname{Sel}_f(I,A')=0$. The compact usual kernel vanishes by (2) for $A$ and $H^0(I,A)=0$: it is the inverse limit of the finite usual Selmer groups under multiplication by $\varpi$, with the Kummer local conditions of the genuine abelian coefficient. The fine subgroup for $A'$ is a subgroup of its zero usual Selmer. The last part of Poitou–Tate and $H^0(I,A')=0$ now give
$$
 H^2(G_{I,S},T)\simeq\bigoplus_{v\in S}H^2(I_v,T)\simeq O/\varpi.
 \tag{4}
$$
Only the single Gaussian prime $(q)$ contributes. Over the separate idempotents this is one copy per chosen character, even though the full induced representation has two lines over $I$.

### Integral specialization of the elliptic-unit determinant

Use the imprimitive $S$-cohomology of Johnson-Leung and Kings, with their full ray algebra $\Omega$ for $\mathfrak f=\mathfrak f_D(q)$ and both $p$-adic directions. Their Lemma 4.3 makes $C_\Omega=R\Gamma(\mathcal O_I[1/p\mathfrak f],\Omega(1))$ perfect. Derived change of coefficients specializes it to $R\Gamma(G_{I,S},T)$ under the arithmetic character giving $T$ (their inverse left-regular convention and the cyclotomic $(1)$ are included). This is the coefficient-change statement of Fukaya–Kato 1.6.5(3) as used in their Lemma 4.4 and equation (21). Their actual input is $\mathfrak J_\Omega\zeta(\mathfrak f)\to C_\Omega[1]$, with $\zeta(\mathfrak f)$ obtained from the norm-compatible Robert units at that modulus. Choose the smoothing ideal $(11)$ as in the Gaussian first-moment theorem. Its smoothed multiplier has image $\pm132$ at the residual point (the two signs correspond to the order of the subtraction). Hence in the residual local factor containing our specialization the ideal is the unit ideal and the smoothed class is a generator of the same zeta line.

By their equivariant main conjecture, Theorem 5.7 and Corollary 5.12 in the linked version, the zeta element trivializes the actual integral determinant of $C_\Omega[1]$. All sufficiently large $p$ here split in $I$, so the required $\mu$ vanishing is a theorem in that result. The equality is one of invertible determinant lattices inside the total quotient line (their Lemma 7.4); retaining the ray $p$-part throughout is essential. Derived specialization of this equality gives an $O$-basis of the specialized determinant. To identify its rational vector with the specialized smoothed class, localize on the generic fiber at the chosen character. Equations (3) and (4) show that the perfect complex there has fiber cohomology only in degree one, of dimension one. Splitting off the invertible differentials in a local free representative makes it a single free rank-one module locally. In this neighborhood the determinant and $H^1$ are identified, and the integral trivialization is represented by the actual smoothed Robert class, as in the defining map of Theorem 5.7. Specialization therefore carries this vector to the specialized smoothed class $c_\epsilon$, up to a unit coming from smoothing. In particular there is no division by the order of $G$ when passing to $O$.

The determinant of a complex with free rank-one $H^1$ and finite $H^2$ identifies its inverse determinant lattice inside $H^1\otimes L$ with $\operatorname{Fitt}_O(H^2)H^1$. This follows directly by diagonalizing a two-term free representative over the DVR. Equations (3) and (4) now give
$$
 O\,c_\epsilon=\varpi H^1(G_{I,S},T),\qquad
 O\,\operatorname{loc}_{\mathfrak p^*} c_\epsilon=\varpi H^1(I_{\mathfrak p^*},T).
 \tag{5}
$$
[Johnson-Leung and Kings, *On the equivariant main conjecture for imaginary quadratic fields*, J. reine angew. Math. 653 (2011), pp. 75–114, author's version §§4.2, 5.3, 7.1](https://arxiv.org/pdf/0804.2828)

Apply the integral semilocal Coleman comparison of the first-moment theorem. In detail, Agboola–Howard Proposition 2.3.1 identifies the full ray local lattice, after the Gaussian twist and unramified coefficient extension, with the twisted smoothing ideal. The prime-to-$p$ quotient of the tame ray acts through an integral idempotent; keep its entire $p$-quotient $G$. At the chosen split study prime the resulting semilocal tower is the direct sum of the regular translates of the fixed local tower. Their local-duality argument in Lemma 2.3.3 gives integral descent of each copy at $\mathfrak p^*$, since the dual residual invariants vanish in the pro-$p$ towers. The twisted smoothing ideal contains a unit. The resulting free integral $R$-lines and the compatible Coleman map therefore specialize to an isomorphism on the character lattice in (5), sending the localized smoothed Robert unit to $\pm132\,\epsilon^{-1}(F_D)$. Equivalently the integral regular semilocal module can be tensored with $O$ first, because its local cohomology complex is a free line in degree one on the residual factor. No normalized character idempotent is required. Equation (5) proves (1). [Agboola–Howard, §§2.2–2.3](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf)

At the trivial character the critical value is zero by the negative central sign of $E_D$ at the bottom, also after adding the imprimitive Euler factor at $q$. Hence $F_D=XU_D$ with $U_D\in R$. Taking an angle of order $p$ in (1) shows that $U_D$ is a unit at the unique maximal ideal $(p,X)$ of $R$. Thus $(F_7)=(F_{959})=(X)$, and $F_7F_{959}=X^2 U$ for a unit $U$. At the same $q$ with $a=1$ this supplies precisely the two primitive critical factors accompanying the [integral cyclotomic quotient](R1082-an-integral-cyclotomic-quotient-on-the-full-tame-gaussian-circle-of-order-p.md). Its $137$ numerator at a nontrivial angle remains an independent, forced-odd cyclotomic derivative.
