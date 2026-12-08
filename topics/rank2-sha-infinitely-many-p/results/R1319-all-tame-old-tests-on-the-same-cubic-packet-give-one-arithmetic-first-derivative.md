# R1319 — 同一原立方包的全部旧水平测试

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-all-tame-old-tests-on-the-same-cubic-packet-give-one-arithmetic-first-derivative.md)。以下保留全部证明正文。

# All tame old tests on the same cubic packet give one arithmetic first derivative

Keep $K=\mathbf Q(\sqrt{-3})$, $A=E_{-72}$, $E=E_{-648}$, the definite quaternion algebra of discriminant three, and the fixed decomposable test $f$ for the chosen cubic character $\eta$ (or throughout its inverse) in [R1289](R1289-the-signed-quaternionic-first-moment-of-the-original-cubic-cup.md). For a good inert study prime $p$, keep precisely the same local point at $p$ at each conductor, group parameter, odd-layer signed normalization, archimedean weight two, and tame central character. Let $g$ be a smooth finite-level vector obtained by changing any finite number of components outside $p$ in this same automorphic representation. Sums of such pure tensors and homomorphisms from a $\mathbf Q$-isogenous realization are allowed. The comparison concerns the entire signed distributions including their zeros.

At a nonsplit finite place away from $p$, the varying ring-class character is trivial. Indeed the anticyclotomic extension is unramified there, and a fixed prime of $K$ has Frobenius fixed by conjugation and inverted by anticyclotomicity, hence trivial in the pro-$p$ group for $p$ odd. Write $\lambda_\ell$ for a nonzero functional with the prescribed tame torus character. It is unique up to scalar and is nonzero on the chosen local reference $f_\ell$. Thus the multiplier for a local change there is the constant $\lambda_\ell(g_\ell)/\lambda_\ell(f_\ell)$, allowing zero. This includes all of $2,3$. The torus at three is the full torus modulo center, including the ramified uniformizer class.

A split prime $\ell$ of $K$ is good for $A$ since $N_A=2^6 3^5$, so the reference is spherical. In the Bruhat--Tits tree choose the apartment of the split torus as the diagonal apartment, and choose the origin at the reference vertex. Choose the orientation so a step $k\mapsto k+1$ multiplies a toric functional by
$$
 z=\eta(\mathfrak l)\,\theta(\operatorname{Fr}_{\mathfrak l})
$$
for the chosen place $\mathfrak l$ and reciprocity convention (inversion changes both the orientation and $z$). A vertex has nearest apartment vertex $k$ and distance $r\ge0$. The torus units act transitively on vertices with fixed $k,r$: at $k=0$ and $r>0$ those primitive slopes modulo $\ell^r$ leaving the apartment are parametrized by $(\mathbf Z/\ell^r)^\times$, on which diagonal units act transitively. Translation gives the other $k$. Both characters are unramified at $\ell$. The reference spherical vector and all its translates can therefore be evaluated by the following recurrence:
$$
  P_\theta(g_{k,r} f_\ell)
        = z^k C_{\ell,r}(z+z^{-1}) P_\theta(f_\ell),\qquad
 C_{\ell,0}(X)=1,\quad C_{\ell,1}(X)=\frac{a_\ell(A)-X}{\ell-1},
$$
$$
 \ell C_{\ell,r+1}(X)=a_\ell(A)C_{\ell,r}(X)-C_{\ell,r-1}(X)
 \quad(r\ge1).
$$
The reference adjacency eigenvalue in weight two in this unnormalized sum of neighbors is $a_\ell(A)$. Its two apartment neighbors give $z,z^{-1}$ and the other $\ell-1$ give the same first off-apartment value. At positive distance one neighbor goes towards the apartment and $\ell$ go farther away. These identities apply to the actual linear functional in the global period with the other local inputs fixed; the proof does not divide by that period. Every smooth vector in this irreducible local representation is a finite linear combination of translates of its spherical vector. Thus even an arbitrary change at a split old place yields a Laurent polynomial, with fixed scalar coefficients, in $z$. Algebraic tame vectors may be expanded over a finite algebraic coefficient field (the spanning identity is a finite linear system); any localization at a fixed study prime suffices for the following identities.

Replacing $\theta(\operatorname{Fr}_{\mathfrak l})$ by the actual group-like element $[\operatorname{Fr}_{\mathfrak l}]\in\mathcal O[[\Gamma]]^\times$ gives the multiplier on the whole anticyclotomic family. More precisely let $M_g$ be the product of these Laurent polynomials and the nonsplit scalars, extended linearly over a finite sum of tensors. The finite matched odd-layer toric period of $g$ equals $M_g(\theta)$ times that of $f$ by the preceding linear local computations. The root and signed normalizing factors at $p$ agree. The bounded signed theta elements therefore satisfy $Q_g=M_g Q_f$ in $\mathcal O[[\Gamma]][1/p]$. This follows by Weierstrass preparation, since both sides agree at every sufficiently high matching finite conductor. Alternatively the displayed recurrence and the tame projections operate on each finite group-ring coefficient before signed division. In particular no moving denominators were introduced, and all fixed coefficient denominators can be cleared. Since $Q_f(1)=0$,
$$
                     Q_g'(1)=M_g(1)Q_f'(1).                                \tag{1}
$$
This includes all finite old test vectors with these local characters for this automorphic representation. The span of the resulting first derivatives has dimension at most one over the common coefficient field, and is nonzero exactly when the reference derivative is nonzero. A rational isogeny preserves the automorphic representation; its fixed scale does not change (1).

One concrete first off-apartment case illustrates a higher derivative which still recovers just the same row. For $\ell=19$ a count on $A:y^2=x^3-72$ gives $a_{19}(A)=-1$, and $3^6=7\bmod19$, so the cubic Kummer character there is $\epsilon=\omega$ or $\omega^2$. The embedding at any inert study prime different from $19$ sends the Frobenius at $\mathfrak l$ to $\gamma^h$, where $h\ne0$: in the anticyclotomic $\mathbf Z_p$-quotient it is proportional to $\log_p(\pi_{19}/\bar\pi_{19})$, for a generator $\pi_{19}$ of $\mathfrak l$; this number is nonzero since the quotient of the two distinct conjugate prime generators is not a root of unity. This uses class number one and the usual local-unit realization of the anticyclotomic quotient (and either consistent orientation). Hence
$$
 M_{19,\rm off}(t)=\frac{-1-\epsilon(1+t)^h-\epsilon^{-1}(1+t)^{-h}}{18},
 \qquad [t^2]Q_{19,\rm off}=-\frac{\epsilon-\epsilon^{-1}}{18}\,h\,Q'_f(1).
$$
Its simple Euler zero raises the central order by one and the actual quadratic coefficient returns the original derivative. It supplies no second independent necessary equation on the two separate weight limits.
