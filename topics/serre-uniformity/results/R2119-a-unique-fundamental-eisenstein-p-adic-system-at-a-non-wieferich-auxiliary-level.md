# A unique fundamental Eisenstein p-adic system at a non-Wieferich auxiliary level

**Proved.** Let $p>7$ and $r\ne p$ be primes such that
$$
                  r\not\equiv1,-1\pmod p,\qquad
                         v_p(r^{p-1}-1)=1.                      \tag{1}
$$
Fix an embedding of algebraic coefficients into $\overline{\mathbf Q}_p$. Put
$$
 G=\mathrm{PGL}_2(\mathbf F_p),\qquad
 T=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times,\qquad
 \theta(a)=\operatorname{Teich}(a/a^p),
$$
and let $\pi_\theta$ be the corresponding finite cuspidal representation of $G$. The characters $\theta$ and $\theta^{-1}$ specify the same representation.

Among the characteristic-zero Hecke systems of weight two, trivial central character and exact level $rp^2$ that are new at $r$, have this fundamental cuspidal type at $p$, and satisfy
$$
                              a_\ell\equiv1+\ell\pmod{\mathfrak p}
                                   \quad(\ell\nmid rp),         \tag{2}
$$
there is exactly one system with coefficients read in $\overline{\mathbf Q}_p$. It has
$$
                                      a_r=1,\qquad w_{p^2}=1.    \tag{3}
$$
The completed integral good-Hecke image on this localized fundamental cuspidal part is $\mathbf Z_p$.

This is a statement about one $p$-adic reading of the coefficients. Its global coefficient field need not be $\mathbf Q$. In particular it is compatible with the real cyclotomic subfield forced by the finite type.

## 1. The full projective Brandt module

Let $D/\mathbf Q$ be the definite quaternion algebra ramified at $r$ and infinity. At the finite primes other than $p$ take maximal-order units. At $p$ retain a full projective frame. Work first over a complete finite splitting $p$-modular system $(K_0,\mathcal O,k)$ for the finite group, enlarging it when needed.

Choose maximal-order ideal classes $I_i$ with representatives prime to $p$, and write
$$
                         \Gamma_i=\mathcal O_L(I_i)^\times/\{\pm1\}.
$$
The weight-two Brandt lattice with full projective frame is
$$
                               P=\bigoplus_i\mathcal O[\Gamma_i\backslash G].
                                                               \tag{4}
$$
The groups $\Gamma_i$ have order prime to $p$. This follows either from the possible automorphism groups of supersingular elliptic curves, or the finite unit groups of definite rational quaternion orders, whose orders divide numbers with prime factors only two and three. Thus each summand in (4) is projective over $\mathcal O[G]$.

Let $\mathbf T$ be the integral algebra of the good operators $T_\ell$, $\ell\nmid rp$, and let $\mathfrak m$ denote the residual system in (2). The local factor $P_{\mathfrak m}$ is an integral idempotent direct summand, so it remains projective. Write $\overline P_{\mathfrak m}=P_{\mathfrak m}\otimes k$.

For a simple $k[G]$-module $W$, the number of copies of its projective cover in $\overline P_{\mathfrak m}$ is
$$
                             d_W=\dim_k\operatorname{Hom}_{k[G]}
                                                    (\overline P_{\mathfrak m},W).
$$
Brauer reciprocity expresses the characteristic-zero multiplicity of $\pi_\theta$ in terms of these numbers and its decomposition numbers. The fundamental cuspidal representation has reduction
$$
                       \overline\pi_\theta^{\,\mathrm{ss}}
                                =\mathbf1\oplus\sigma,\qquad
                       \sigma=\det\otimes\operatorname{Sym}^{p-3},
                                                               \tag{5}
$$
with both factors occurring once. This is the special case of Conrad–Diamond–Taylor, Lemma 3.1.1, used in Section 4 of
[the original fundamental detection theorem](R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md).

It is therefore enough to prove
$$
                                       d_{\mathbf1}=1,\qquad d_\sigma=0 .
                                                               \tag{6}
$$
No claim about every other finite type is needed for this argument.

## 2. Arithmetic weights and the auxiliary-prime newspace

Frobenius reciprocity identifies the relevant weight space with
$$
                                      \bigoplus_i W^{\Gamma_i}.
$$
For $W=\det^a\operatorname{Sym}^b$, use the arithmetic Brandt normalization. In an edge of norm $\ell$ from one ideal class to another, the representing quaternion has reduced norm
$$
                                  \ell\, n_i/n_j,\qquad n_i=\operatorname{Nrd}(I_i),
                                                               \tag{7}
$$
under one standard ideal convention. The opposite convention reverses the ratio. All $n_i$ are $p$-units. Changing the basis at vertex $i$ by the corresponding power of $n_i$ removes these ratios from the determinant twist. Consequently $\det^a$ multiplies the good Hecke eigenvalue by exactly $\ell^a$ after this change of basis.

The arithmetic action of the norm-$\ell$ quaternion on $\operatorname{Sym}^b$ gives the usual Fourier normalization in weight $b+2$. Pizer's Definition 4.1, Definition 4.3, Remark 4.4 and Section 5, equations (24)–(25), specify these matrices and their Hecke action. In a unitary normalization one must restore the factor $\ell^{b/2}$, together with the corresponding vertex change of basis. Here $b$ is even.

Since $|\Gamma_i|$ is a $p$-unit, reduction of integral invariants surjects onto the invariants in characteristic $p$. A residual system in a positive weight therefore lifts by the eigenvalue-lifting lemma to a characteristic-zero system. The weighted quaternionic correspondence gives a cusp form of weight $b+2$, trivial character, and exact prime level $r$. At $r$, maximal-order invariants on $D_r^\times$ correspond to an unramified character times reduced norm. Its Jacquet–Langlands image is an unramified twist of Steinberg, which proves the required newness. For $b=0$ one also has the scalar constant functions.

For the scalar weight, a putative cusp system has residual semisimplification $\mathbf1\oplus\omega_p$. At $r$, its Steinberg Frobenius pair is
$$
                                       \{a_r,ra_r\}=\{1,r\}\pmod{\mathfrak p}.
$$
The assumption $r^2\not\equiv1\pmod p$ gives $a_r\equiv1$. In weight two, $a_r=\pm1$, so $a_r=1$.

For $\sigma$, the determinant factor in (7) changes the residual good traces to
$$
                                  a_\ell(g)\equiv\ell^{-1}+1 .
$$
The lifted cusp form has weight $k=p-1$ and residual semisimplification
$\mathbf1\oplus\omega_p^{-1}$. Its Steinberg pair at $r$ gives
$$
                              \{a_r(g),ra_r(g)\}=\{1,r^{-1}\}
                                                        \pmod{\mathfrak p},
$$
and consequently
$$
                                         a_r(g)\equiv r^{-1}\pmod{\mathfrak p}.
                                                               \tag{8}
$$
These comparisons use the semisimplification of the local representation. They do not require its residual monodromy to be nonzero.

## 3. The scalar weight has exactly the constant system

The mass for the groups $\Gamma_i$ in (4) is
$$
                              \sum_i\frac1{|\Gamma_i|}=\frac{r-1}{12}.
$$
If full automorphism groups are used instead, the mass is $(r-1)/24$. Either expression is a $p$-unit by (1). The weighted average therefore splits the constant line integrally from the scalar Brandt module. That line gives one copy of the residual system.

We exclude any cusp system in its complement with a direct modular-form argument. Let
$$
 G_2(q)=-\frac1{24}+\sum_{n\ge1}\sigma_1(n)q^n,\qquad
 E(z)=G_2(z)-rG_2(rz).
$$
Although $G_2$ alone is quasimodular, $E$ is a holomorphic modular form of weight two and level $r$. It has $U_r$ eigenvalue one and constant term $(r-1)/24$, a $p$-unit.

If a normalized weight-two cusp eigenform $g$ had (2), its coefficients for all $n$ prime to $p$ would agree with those of $E$ modulo $\mathfrak p$. This follows from the good-prime recurrence, multiplicativity and its already determined value $a_r=1$. Thus $h=\overline g-\overline E$ has $q$-expansion involving only powers $q^{pn}$.

Pass to a prime-to-$p$ fine level so the modular curve is smooth and the Hodge bundle is a line bundle. Let $A$ be the Hasse invariant of weight $p-1$. Its $q$-expansion is one and it has simple zeros at the supersingular points. If $h\ne0$, then
$$
                                    U=h^{p-1}/A^2
$$
is a rational function with zero differential, because its $q$-expansion involves only powers $q^{pn}$. Over the perfect residue field it is a $p$th power in the function field. At a supersingular point, with $v=v(h)\ge0$, this implies
$$
                             (p-1)v-2\equiv0\pmod p,
                       \qquad v\equiv p-2\pmod p .
$$
Hence $v\ge p-2$ and $U$ has no pole there. It has no pole anywhere else either. It is therefore constant on the proper connected curve. A nonzero constant would require
$(p-1)v=2$ at a supersingular point, which is impossible for $p>3$. Thus $h=0$.

This contradicts the nonzero constant term of $\overline E$, since $\overline g$ is cuspidal. There is no additional scalar cusp system, proving $d_{\mathbf1}=1$.

## 4. The companion weight is excluded by the nonzero Fermat quotient

Suppose $d_\sigma>0$ and take the weight-$k$ form $g$ of Section 2, with $k=p-1$. Put
$$
 G_k(q)=-\frac{B_k}{2k}+\sum_{n\ge1}\sigma_{k-1}(n)q^n,\qquad
 E(z)=G_k(z)-G_k(rz).
                                                               \tag{9}
$$
The constant term of $E$ at infinity is zero and its positive $q$ coefficients are $p$-integral. On the good integral modular model at $p$, the $q$-expansion principle therefore makes $E$ integral. One can justify this on the same fine cover. A possible vertical pole would occur on the geometrically connected smooth special fibre and would also appear in the expansion at the chosen cusp.

The $U_r$ eigenvalue of (9) is $r^{k-1}\equiv r^{-1}\pmod p$, in agreement with (8). Hence $\overline g-\overline E=h$ again has only $q^{pn}$ terms. Now $h/A$ is a rational function with zero differential and so a $p$th power. Its only possible poles are simple poles at the supersingular points. Since valuations of a $p$th power are divisible by $p$, it has no poles and is constant. Its constant term at infinity is zero, so $h=0$.

Apply the normalized Fricke operator at $r$ to (9). Its constant term at infinity is
$$
                    -\frac{B_k}{2k}
                                 \left(r^{k/2}-r^{-k/2}\right).
                                                               \tag{10}
$$
The von Staudt–Clausen theorem gives $v_p(B_{p-1})=-1$. On the other hand, the factor in parentheses has valuation one by (1). The constant in (10) is therefore a $p$-unit.

This contradicts the equality $\overline g=\overline E$, since $g$ vanishes at every cusp. Thus $d_\sigma=0$, completing (6).

## 5. The unique characteristic-zero system and its signs

Equations (5)–(6) and Brauer reciprocity show that $\pi_\theta$ occurs exactly once in $P_{\mathfrak m}\otimes\overline K_0$. The good Hecke operators commute with $G$, so Schur's lemma gives a single scalar Hecke character on this copy.

It comes from a cuspidal automorphic representation. A one-dimensional quaternionic automorphic character cannot have the finite cuspidal type $\pi_\theta$. The local correspondence in Section 2 makes the resulting weight-two form new at $r$. Its depth-zero cuspidal type at $p$ has conductor exponent two. This gives exact level $rp^2$. The same Steinberg comparison as in the scalar weight gives $a_r=1$.

The type has an invariant under the nonsplit normalizer, so it also occurs on the normalized fibre product
$$
                             Y_r=X_{\mathrm{ns}}^+(p)
                                             \times_{X(1)}X_0(r).
$$
Indeed the restriction of its character to $T$ is the regular character minus $\theta$ and $\theta^{-1}$, so $\dim\pi_\theta^T=1$. In the other coset of the normalizer, half the involutions are split and have trace zero. The other half are nonsplit and have trace
$$
                             -2\theta(t_0)=2,
$$
where $t_0$ is the unique order-two element of $T$. Averaging over the whole normalizer gives $\dim\pi_\theta^{N(T)}=1$. This uses the local correspondence directly and does not extend beyond its stated range any small-auxiliary-level Jacobian isogeny theorem.

For completeness, the local root number at $p$ can also be computed directly. The Weil–Deligne representation is induced from the unramified quadratic extension with its tame character given by $\theta$ and its uniformizer value equal to $-1$, as required by the trivial central character. For a conductor-zero additive character, sum the finite Gauss sum along the $\mathbf F_p^\times$-lines of $\mathbf F_{p^2}$.

The unique trace-zero line is $t_0$ and contributes $p-1$ to the additive sum. Every other line contributes $-1$. Since the sum of $\theta$ over all these lines is zero, the Gauss sum is
$$
                                  p\theta(t_0)=-p .
$$
The unramified quadratic induction factor is one and the uniformizer value contributes the sign $-1$. The normalized root number is therefore $+1$. This proves $w_{p^2}=1$ and completes (3).

## 6. The precise p-adic coefficient assertion

The $p$-adic Galois group acts on $\theta$ through $\theta\mapsto\theta$ or $\theta^{-1}$. These give isomorphic finite cuspidal representations. It preserves the residual system (2). By uniqueness it fixes the resulting good Hecke character, whose values thus lie in $\mathbf Q_p$. They are algebraic integers, so they lie in $\mathbf Z_p$.

The completed scalar image contains $\mathbf Z_p$ and is contained in $\mathbf Z_p$, hence is exactly $\mathbf Z_p$. After an extension of coefficient DVRs its scalar image is the extended DVR. This assertion concerns the specified localized fundamental part. No assertion that the entire global coefficient field is rational is involved.

The
[uniform auxiliary-prime theorem](R2119-a-surjective-interval-with-non-wieferich-auxiliary-primes-for-every-integral-original-point.md)
provides primes satisfying (1), of size $(\log p)^{2+\varepsilon}$, that have full mod-$r$ image for every actual integral original curve. The present theorem removes the ambiguity among fundamental $p$-adic systems at each such chosen level. A uniform height or local-depth estimate for the actual points on this system is still required.

## Sources

* B. Conrad, F. Diamond and R. Taylor, *Modularity of certain potentially Barsotti–Tate Galois representations*, Journal of the American Mathematical Society **12** (1999), 521–567, Lemma 3.1.1. [Authors' text](https://math.stanford.edu/~conrad/papers/cdtmaster.pdf).
* A. Pizer, *An algorithm for computing modular forms on $\Gamma_0(N)$*, Journal of Algebra **64** (1980), 340–390, Definition 4.1 on page 349, Definition 4.3 and Remark 4.4 on page 350, Theorem 4.10 on page 352, and Section 5, equations (24)–(25), on page 355. [Article](https://wstein.org/msri06/refs/Pizer-An_Algorithm_for_Computing_Modular_Forms_on_Gamma0N.pdf).
* The full projective Brandt construction and fundamental finite-type normalization agree with Section 4 of [the original detection theorem](R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md). The present argument treats arbitrary prime auxiliary level, including its multiple ideal classes.
