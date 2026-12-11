# The two integral lattices, the ramification criterion and the one binary factor for all actual detections

Use the hypotheses, Frobenius basis and trace ring $R$ of [the trace-ring theorem](R2119-a-single-totally-ramified-fundamental-eisenstein-orbit-even-at-wieferich-auxiliary-levels.md), with nonempty list. Write $\pi$ for a uniformizer and $e=v_\pi(p)$. Then

1. There are exactly two homothety classes of stable full lattices, under scalars in $\operatorname{Frac}R$. Their residual extensions are the nonzero cyclotomic unit extension of $\mu_p$ by $\mathbf F_p$ and the Kummer extension of $\mathbf F_p$ by $\mu_p$ given by $[r]$, up to endpoint scalars.
2. One has the equivalence
$$
                    e>1\quad\Longleftrightarrow\quad
                    p^2\mid r^{p-1}-1 .                            \tag{1}
$$
3. At $r=2$ the actual localized Tate lattice of $J=J_Y$ has the first orientation. Its residual module modulo $\pi$ has quotient $\mu_p$ that realizes exactly the actual cuspidal evaluation. **One factor $A_f$ works simultaneously** for all nonzero binary standard detections, all the previously constructed real and imaginary quadratic CM detections and all nonzero standard cubic CM detections at this ideal. This holds for every $p>67$, even when (1) gives ramification.

## 1. Classification of the integral representations

After diagonal rescaling the modules of matrix entries in the trace-ring theorem are
$$
                           B=R,\qquad C=\pi R.
$$
Indeed they are principal with product the maximal ideal. Every full Galois-stable $\mathbf Z_p$-lattice is already $R$-stable. For each $g$ the scalar trace acts by $\rho(g)+\epsilon(g)\rho(g)^{-1}$ by Cayley–Hamilton, and the lattice is closed. The two integral projectors from the Frobenius lift at $r$ split this lattice as $I_1\oplus I_2$ with $I_i$ fractional ideals of $R$. Stability is equivalent to
$$
                           \pi I_1\subset I_2\subset I_1.
$$
This gives $R\oplus R$ and $R\oplus\pi R$ up to homothety.

The two injections in §3 of the trace-ring theorem have nonzero one-dimensional source. Hence on the first lattice the upper extension is the generator of the $\mathbf F_p(-1)$ line computed in §§3–4 of [the explicit residual calculation](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md). On the second lattice the lower extension is the nonzero Kummer multiple of $[r]$. This also identifies the lower-left class visible modulo $\pi^2$ of the first lattice, on dividing its lower entries by $\pi$ and reducing. These statements concern reduction modulo the coefficient uniformizer even when $R/p$ is nonreduced.

## 2. A locally split lower extension forces ramification

If $v_p(r^{p-1}-1)=1$, the [Brandt multiplicity theorem](R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level.md) gives $R=\mathbf Z_p$.

Assume $p^2\mid r^{p-1}-1$. The rational unit $r$ is a $p$-th power over $\mathbf Q_p$ by the principal unit logarithm. Thus the second lattice has locally split reduction. Write $e_1,e_2$ for the basis on the first lattice. The second lattice has basis $e_1,\pi e_2$, and the local splitting supplies a lift $e'_1=e_1+\pi t e_2$, $t\in R$, of an invariant generator in its reduction. For $g\in G_{\mathbf Q_p}$ one has
$$
          \rho(g)e'_1-e'_1\in\pi R e'_1+\pi^2 R e_2.
$$
Consequently the first lattice modulo $\pi^2$ has a stable local line $(R/\pi^2)e'_1$ with trivial residual character.

If $e=1$ this line is cyclic of order $p^2$ as an additive group. It has a finite flat model over $\mathcal O_U$ with both special fibers connected as in §1 of the trace-ring theorem. Here one only needs the local Galois subgroup: take the flat closure of the line after base change to $U$. Section 2 of that theorem excludes such a model by the Frobenius and Verschiebung argument, even with nontrivial action modulo $p^2$. This proves (1).

## 3. The actual binary lattice and its integral functional

Let $\mathfrak m$ be the binary Eisenstein ideal, $e_{\mathfrak m}$ its idempotent and $D=\operatorname{div}(t)/p$ with $t=\lambda(1-\lambda)$. The Tate summand $T=e_{\mathfrak m}T_pJ$ is one lattice of §1. Indeed the single coefficient place and orbit are given by the trace-ring theorem. Its rational multiplicity is one by newness at two, the one-dimensional normalizer invariant of the finite cuspidal type at $p$, and automorphic multiplicity one. The completed algebra acting here is $R$, since $w_2=-1$ on the summand. In particular $T$ is free of rank two over $R$.

The line of $D$ is killed by the maximal ideal and lies in
$$
          (T/pT)[\pi]=\pi^{e-1}T/pT\simeq T/\pi T .
$$
It is a trivial submodule, so §1 forces the first orientation. Write $G=T/\pi T$. The order-$p$ Weil pairing of $J$ with $D$ on $T/pT$ is nonzero by the perfect pairing on the summand, since the Hecke idempotent is self-adjoint. The functional kills $\pi T/pT$ because the completed good operators are self-adjoint and $\pi D=0$. It therefore induces
$$
                    0\longrightarrow \mathbf F_p
                       \longrightarrow G\longrightarrow\mu_p
                       \longrightarrow0 .                        \tag{2}
$$
Here the identification of the first term with the line of $D$ uses multiplication by $\pi^{e-1}$. When $e>1$ the image of $D$ under the **quotient** $T/pT\to G$ is zero. The functional still descends and is surjective. This distinction avoids trying to restrict the order-$p$ Weil pairing to a possibly isotropic submodule.

For a field $L$ write $\delta_p$ for the ordinary Kummer map. On composing $e_{\mathfrak m}\delta_p$ with reduction to $G$ and (2) one gets exactly the $D$-pairing in $L^\times/L^{\times p}$, up to inversion by convention. In particular nonvanishing forces primitivity modulo $\pi$ in the localized Mordell–Weil module whenever the indicated type has no localized torsion. Indeed multiplying by $\pi$ kills the displayed composite. Self-adjointness also makes all other components invisible to the pairing.

## 4. Simultaneous support

The standard $S_3$ terms have no such torsion by §5 of [the two-detection calculation](R2119-two-actual-kummer-detections-share-an-eisenstein-newform.md). The nontrivial quadratic terms for fields unramified at $p$ have the same exclusion by §3 of [the real unit construction](R2119-a-shared-fundamental-eisenstein-factor-for-the-original-binary-detection-and-every-real-quadratic-unit.md). Every one of these nonzero detections therefore has nonzero free projection on the same $A_f$. This is an assertion for the entire collection at fixed $p$.

In particular, [the horizontal trace theorem](R2119-the-untwisted-central-value-and-all-split-imaginary-twists-from-horizontal-binary-traces.md) with $K=\mathbf Q(\sqrt{-7})$ gives nonzero untwisted central values for **every embedding** of this orbit and finiteness of its full rational Tate–Shafarevich group. For every imaginary quadratic field $K$ unramified at $p$ with $p\nmid|\operatorname{Cl}(\mathcal O_K[1/2])|$, the order at the center on this orbit is one when two splits, zero otherwise. The arithmetic rank over the coefficient field of the twist equals that order and its full Tate–Shafarevich group is finite. For split two this is the same horizontal theorem. For nonsplit two the localized class-number condition agrees with $p\nmid h_K$ since the dyadic class has order at most two. Use [the paired theorem](R2119-paired-twists-for-arbitrary-real-and-imaginary-quadratic-fields-with-one-dyadic-place.md) with $F=\mathbf Q(\sqrt5)$. That theorem also supplies rank and central order one and full finiteness on every real twist in its range, using $D=\mathbf Q(\sqrt{-3})$ there.

The conclusions obtained from these three character calculations do not bound the multiplicity of the standard representation in a varying two-division field with a large localized class group.
