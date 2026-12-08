# R1334 — 高斯扭曲对角单位及原 Rankin 提升障碍

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-gaussian-twisted-diagonal-unit-and-its-original-rankin-obstruction.md)。以下保留全部证明正文。

# The nonzero twisted-diagonal Beilinson–Flach unit for the two outer Gaussian curves

For $C_n:y^2=x^3-n^2x$ put $E=C_{34}$, $B=C_3$, $K=\mathbf Q(i)$ and $F=\mathbf Q(\sqrt{102})$. Write $\chi$ for the real quadratic Dirichlet character of conductor $408$ cutting out $F$. Then $B\simeq E^{(\chi)}$ over $\mathbf Q$: the rational quadratic twist by $102$ sends $C_{34}$ to $C_{3468}$, and $3468/3=34^2$. In particular, for the normalized weight-two newform $f=f_E$, the automorphic twist by $\chi$ is the newform for $B$. The coefficient twist $\sum \chi(n)a_n(f)q^n$ is a particular old vector at the common level; we keep precisely that vector below.

## The graph and the unit

Set $M=N_f\cdot408^2$ and let $X=X_1(M)$. Use the construction in Dasgupta, §7, with $(f,\psi,\beta)=(f_E,\chi,1)$. Here $\psi$ and $\beta$ have relatively prime conductors and the same parity as required in §7.2. No coprimality between $N_f$ and the conductor of $\psi$ is required in that construction. In particular the twist need not be a newform at level $M$. In the notation of (60), the correspondence $Z_{f,\chi}$ uses the coefficient twisting map, the normalized Atkin–Lehner operator, the Hecke idempotent for $f^*=f$, and normalized trace back to level $M$, with the horizontal and vertical components removed. Let $\Xi_{1,M}$ be the original class of §6.1. Their higher-Chow intersection is
$$
 b=\langle\Xi_{1,M},Z_{f,\chi}\rangle .
 \tag{1}
$$
By Proposition 7.4 this lies in the $\chi$-eigenspace of the unit group of the indicated cyclotomic field tensored with $\overline{\mathbf Q}$. Taking invariants of the kernel of $\chi$ identifies this eigenspace, over $\overline{\mathbf Q}$, with $(\mathcal O_F^\times\otimes\overline{\mathbf Q})^\chi$. Indeed the Galois norm divided by the finite group order realizes the descent on the tensor product. Dirichlet's theorem makes it one-dimensional; the norm-one unit $\epsilon=101+10\sqrt{102}>1$ spans it. It remains to verify the coefficient of that unit is nonzero.

By Theorem 7.5 the archimedean regulator of (1) equals the derivative at $s=1$ of the incomplete Rankin function $L_M(f,f,\chi,s)$ divided by $2\pi i\langle f,f\rangle_M$ and multiplied by the explicit factor (57). The Gauss sum of $\beta=1$ is one; at each prime $\ell\mid M$ the twist coefficient $a_\ell(f\chi)$ is zero because $\chi(\ell)=0$. Indeed the only bad primes of $E$ are $2,17$, and both divide $408$. Thus (57) equals one. Outside $2,3,17$ the ordinary degree-four tensor factors give
$$
 L_M(f,f,\chi,s)=
 L_M(\chi,s-1)\,L_M(\chi\epsilon_K,s-1)\,
 L_{K,M}\bigl(\psi_1^2(\chi\circ N_{K/\mathbf Q}),s\bigr).
 \tag{2}
$$
Here $\psi_1$ is the weight-one CM character of $C_1$ in the arithmetic normalization $|\psi_1(\mathfrak a)|=(N\mathfrak a)^{1/2}$. To see (2), $V_E$ is $V_{C_1}$ twisted by the quadratic character for $34$, which disappears on taking its tensor square. The exterior square contributes the cyclotomic character and the symmetric square decomposes as $\operatorname{Ind}_K^{\mathbf Q}(\psi_1^2)$ plus the cyclotomic character times $\epsilon_K$. This proves (2) for the stated incomplete product with no unknown Euler polynomial.

All three incomplete values on the right can in fact be replaced by their primitive versions. The even $\chi$ and the odd $\chi\epsilon_K$ have quadratic fields of discriminants $408$ and $-408$, so both ramify at all three excluded primes. The character $\psi_1$ is unramified at the odd primes. The base change of $\chi$ to $K$ is ramified at the primes above $3$ and $17$, which are unramified over $\mathbf Q$. At $2$, both rational characters $\chi_2$ and $\chi_2\epsilon_{K,2}$ have conductor exponent three. For $K_2=\mathbf Q_2(i)$ the induction formula applied to $\chi_2\circ N$ gives
$$
 a_{K_2}(\chi_2\circ N)=a_{\mathbf Q_2}(\chi_2)+a_{\mathbf Q_2}(\chi_2\epsilon_{K,2})-v_2(\operatorname{disc}K)=4 .
$$
The conductor of $\psi_1$ at $1+i$ has exponent three, since $C_1$ has conductor $32$ and $|d_K|=4$, or by its description on primary Gaussian generators. Consequently $\psi_1^2$ has conductor exponent at most three. Twisting by this shallower character cannot cancel a conductor-four restriction. These checks show that the primitive degree-two factor has no local Euler factor at any of $2,3,17$.

The first Dirichlet factor of (2) has a simple zero at $s=1$, since the primitive nontrivial even Dirichlet function has a simple zero at zero. The second Dirichlet factor has nonzero value there, since its primitive nontrivial character is odd. Both statements follow from the functional equation and nonvanishing at one. The remaining Hecke character $\lambda=\psi_1^2(\chi\circ N)$ has infinity type $(2,0)$, so its completion uses $\Gamma(s)$, finite and nonzero at $s=1,2$. Its functional equation relates $L_K(\lambda,1)$ to a nonzero constant times the complex conjugate dual value on the line $s=2$. The latter is at $s=1$ for the unitary normalization $\lambda/N$, a Hecke character of nonzero infinity type. The classical nonvanishing theorem for unitary Hecke characters on the line one gives $L_K(\lambda,1)\ne0$. It follows that the derivative in Theorem 7.5 is nonzero. In the one-dimensional unit space,
$$
 b=\beta_0\,\epsilon,\qquad \beta_0\in\overline{\mathbf Q}^{\times},
 \tag{3}
$$
in additive tensor notation. Both the class and the constant in (3) are fixed independently of $p$. For any embedding into $\overline{\mathbf Q}_p$ and each completion at $p$, the logarithm of $\epsilon$ is nonzero, since this unit has infinite order. Hence the regulator of $b$ at every such completion is nonzero.

At each good ordinary $p$, Proposition 7.2 specifies the cohomological test for (1) as
$$
 \eta^{\rm ur}_{f\chi}\otimes\omega_f
     -\omega_{f\chi}\otimes\eta^{\rm ur}_f .
 \tag{4}
$$
Here $\omega_{f\chi}$ and $\eta^{\rm ur}_{f\chi}$ are pulled back by the same twisting correspondence in (60)–(63). This is the Tate component for the two named curves, including their old-vector normalization. Theorem 5.4 compares its syntomic intersection to the local Kummer logarithm in that unit line. Thus (3) uses the actual weight $(2,2)$ motivic class and both Frobenius slots of its graph.

[Dasgupta, *Factorization of p-adic Rankin L-series*, Theorem 5.4, Corollary 6.2, (57), (60)–(64), Propositions 7.2 and 7.4, Theorem 7.5](https://services.math.duke.edu/~dasgupta/papers/Factorization.pdf). [Tian, *Congruent numbers and Heegner points*, Gaussian CM curve of conductor 32](https://archive.ymsc.tsinghua.edu.cn/pacm_download/232/8762-35_Ye_Tian_Congruent_Numbers_and_Heegner_Points.pdf).


## The copy of the Tate line in the original four-dimensional coefficient

Put $A:y^2=x^3-102x$ and $\rho=\operatorname{Ind}_{K}^{\mathbf Q}\eta$ as in the preceding D4 construction. Then $W=V_A\otimes\rho=V_E\oplus V_B$. Its exterior square has the decompositions
$$
 \bigwedge\nolimits^2 W=
 \bigl(\operatorname{Sym}^2 V_A\otimes\det\rho\bigr)\oplus
 \bigl(\det V_A\otimes\operatorname{Sym}^2\rho\bigr)
 =\det V_E\oplus (V_E\otimes V_B)\oplus\det V_B .
 \tag{5}
$$
The standard two-dimensional representation of $D_4$ has $\det\rho=\epsilon_K$ and $\operatorname{Sym}^2\rho=1\oplus\chi\oplus\chi\epsilon_K$. The symmetric square of $V_A$ has a one-dimensional summand $\epsilon_K(1)$ and a two-dimensional summand of nonzero CM infinity type, irreducible over $\mathbf Q$ with algebraically closed coefficient field. Hence the multiplicity of $\chi(1)$ in (5) equals one. In the second decomposition of (5) it necessarily lies in $V_E\otimes V_B$. The geometric test in (4) spans its dual up to the specified twist. Thus the two constructions do concern the same unique determinant *constituent*.

The four weight-one specializations of the class for $(A,\rho)$ belong to $H^1_f(\mathbf Q,V_E)$, since their singular projection and their $B$ component vanish. The tensor $V_E\otimes V_E$ has no $\chi(1)$ quotient: its two one-dimensional summands are $1(1)$ and $\epsilon_K(1)$, and the other summand is irreducible of dimension two. Therefore any cup of two bottom classes has zero projection to the distinguished Tate summand. This also follows directly by projecting (5) onto its middle term. The nonzero unit in (3) would have to be connected through genuinely higher information, such as a class involving an off-diagonal or derived $B$ component; simply pairing two of the bottom classes does not produce it. Even the cohomological degrees differ for an arbitrary cup and for the Kummer class of (1).

For the completely split good primes $p>3$ of the D4 packet there is a further integral check. The semisimplified inertia characters at $p$ of the two whole coefficients $V_A\otimes\rho$ and $V_E\otimes V_B$ modulo $p$ have multisets $\{1,1,\omega,\omega\}$ and $\{1,\omega,\omega,\omega^2\}$, respectively, with $\omega$ the mod-$p$ cyclotomic character. This is the ordinary good-reduction filtration and the unramified weight-one Artin representation. Their multiplicities remain unequal after any scalar Tate or Dirichlet twist. Thus these two complete unmodified arithmetic specializations cannot themselves be congruent in a single integral Hida family at this residual maximal ideal. This restriction concerns the full linear coefficient at the two weights; it allows other exterior, higher-cycle and derived comparisons.

For the fixed rank-two candidate $E$, neither (3) nor (5) identifies its original Selmer-detecting Euler class with a nonzero multiple of the unit. Such a comparison, with its coefficient for infinitely many primes, remains open.


## A nonzero connecting image of the complete class

Continue with a prime splitting completely in $D$, and fix either of the two $K'$-CM branches and the nonsplit residual sequence from its change of lattice,
$$
 0\longrightarrow V_B\longrightarrow R_0\longrightarrow V_E\longrightarrow 0 .
 \tag{6}
$$
This time we will apply (6) to the full étale class on the product, not merely compare its coefficient with (5). The twist isomorphism over $F$ gives an invertible map $\phi:V_E\to V_B$ spanning a copy of $\chi$ in $\operatorname{Hom}(V_E,V_B)$. Write $J=[i]$ on $V_B$. The action on $J$ is $\epsilon_K$. The class of (6) belongs to the sum of the two lines spanned by $\phi$ and $J\phi$. Indeed it was constructed by inducing the upper triangular extension between the two $K$-characters $\psi_A\eta^{-1}$ and $\psi_A\eta$. Under restriction to $K$, this is the extension between the corresponding, equally oriented CM eigenlines and its complex conjugate. Both homomorphisms commute with $J$. The diagonal endomorphisms of a CM plane are precisely the span of $1,J$. Restriction in characteristic zero is injective for the extension of degree two, so no part of the non-diagonal two-dimensional constituent survives.

Moreover $H^1(G_{\mathbf Q,S},L(\chi))=0$ for any fixed finite set $S$ containing the ramified primes and $p$. In fact this is the anti-invariant summand of continuous additive homomorphisms over the real quadratic field $F$. Away from $p$ such homomorphisms vanish on units, since inertia has finite abelian pro-$p$ quotient after removing the unramified factor. At the two split $p$-places their values on local units are $a\log_p$ and $-a\log_p$ after using the conjugacy to identify the completions. The global relation on the norm-one unit $\epsilon$ forces $2a\log_p\epsilon=0$. The homomorphism then factors through the ideal class group, a finite group. Therefore (6) has class $\lambda J\phi$ with
$$
 0\ne\lambda\in H^1(G_{\mathbf Q,S},L(\chi\epsilon_K)).
$$
At the chosen place of $K$ over $p$, $\lambda$ restricts, up to an invertible scalar, to the ordinary tangent from the $K'$-CM family. On principal units it is a nonzero multiple of the local logarithm, as shown by the explicit $rc$ eigenbasis in the nonsplit-lattice construction. The odd character here matters globally even though $\chi$ and $\chi\epsilon_K$ agree on $G_K$.

Let $z_{EB}$ denote the étale Abel–Jacobi image of the original class $\Xi_{1,M}$ in the projected coefficient $V_E\otimes V_B$, using the two old maps in (60)–(63). Equivalently write this coefficient as $\operatorname{Hom}(V_B,V_E)(1)$ using the polarization. By compatibility of product, cycle class and trace, projection to the scalar-twist line by (4) gives the Kummer class of $b$, up to an invertible fixed normalization. This compatibility is the diagram in Dasgupta, proof of Theorem 5.4; the algebraic intersection and its étale Kummer image commute with base change to each completion. The local identity alone suffices here. Tensor (6) by $V_B^\vee(1)$. The global cohomological connecting map is composition and cup product with $\lambda J\phi$,
$$
 \partial:H^1(\mathbf Q,\operatorname{Hom}(V_B,V_E)(1))
       \longrightarrow H^2(\mathbf Q,\operatorname{End}(V_B)(1)).
 \tag{7}
$$
Multiplying on the left by $J$ interchanges the scalar and $J$ lines in $\operatorname{End}(V_B)$ and preserves the subspace of endomorphisms anticommuting with $J$. Therefore after projection of the target to the $J$ line the only contribution of $z_{EB}$ is its $\chi(1)$ component. In local cohomology at $p$ it follows that
$$
 \operatorname{pr}_{J}\operatorname{loc}_p\partial(z_{EB})
   =c_0\,\operatorname{loc}_p(\lambda)\cup\operatorname{Kum}_p(b)
   \ne0,\qquad c_0\in L^\times .
 \tag{8}
$$
The equality permits the fixed choice of twist maps, trace, and reciprocity sign. Nonvanishing uses (3) and the local Tate evaluation of $\lambda$ on the class of $\epsilon$. All other components of the *complete* original class disappear under this specified projection. Globally the value has coefficient $\epsilon_K(1)$. On restriction to $K$, the two $p$-place invariants have opposite signs, as reciprocity requires. Equation (8) proves that the full $(2,2)$ class cannot lift to $H^1(\mathbf Q,R_0\otimes V_B^\vee(1))$ on either of these two branches. This is a cohomological comparison using the actual extension (6) and the actual original class in (1). It gives no converse for $H^1_f(\mathbf Q,V_E)$ in weight $(2,1)$.

There is a precise degree-one twisting issue as well. At either split CM place, $\chi(1)\psi_B^{-1}=\chi\overline\psi_B=\overline\psi_E$ on $G_K$. This is an equality of characters. To twist a cohomology *class* by $\psi_B^{-1}$ one needs a suitable norm-compatible class over the full $\psi_B$-division tower. A bounded norm-compatible unit having $b$ as its augmentation does not exist on the ramified single CM-place $\mathbf Z_p$-tower at the present totally split primes. Indeed at a place above the ramified CM prime, the local norm of any element of a finite layer has trivial Artin image in that layer's Galois group. In the inverse limit its Artin image in the local $\mathbf Z_p$-quotient must be trivial. Tensoring with $L$ only permits one common scalar denominator and hence preserves the vanishing of the logarithmic Artin functional. This functional does not vanish on $b$ by (3). This calculation is at the completely split primes of (6), and concerns bounded norm-compatibility with this actual augmentation. One may still seek a derived or improved system, or study primes with a different local character; either requires separate control of the residual tame eigenspace in the twist.
