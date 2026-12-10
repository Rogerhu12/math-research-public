# A single Gross curve in the original field and a relative cubic ring-class layer

**Proved.** Let $p>37$, $p\equiv3\bmod4$, be an actual exceptional prime for a non-CM $E/\mathbf Q$. Use its projective field $L$, rotation field $K$ and binary sign $\delta$. Put
$$
  k=\mathbf Q(\sqrt{-p}),\quad h=h(k),\quad n=p+1,\quad
          b_n=(\sqrt{8n+1}-1)/2.
$$
Let $H$ be the Hilbert class field of $k$, let $A=A(p)$ be Gross's canonical elliptic curve, viewed over $H$, and for $p\equiv3\bmod8$ let $H_2$ be the ring class field of conductor two of $k$. These are attached to the actual coefficient prime. Put $D=kK$, a biquadratic subfield of $L$.

If $J=j(E)$ is nonintegral, then on **one elliptic curve**
$$
  \operatorname{rank}\frac{A(HL)}{A(HD)}\ \ge\ h(b_n-2),\qquad
  \operatorname{ord}_{s=1}\frac{L(A/HL,s)}{L(A/HD,s)}
                    \ \ge\ h(b_n-2).                             \tag{1}
$$
If $p\equiv3\bmod8$, on the single twist $A'=A^\delta$ one also has
$$
 \operatorname{rank}
   \frac{A'(H_2 L)}{A'(HL)+A'(H_2 D)}
       \ \ge\ 2h(b_n-2).                                         \tag{2}
$$
The same lower bound holds for the central order of
$$
                 \frac{L(A'/H_2 L,s)L(A'/HD,s)}
                      {L(A'/HL,s)L(A'/H_2D,s)} .
$$
These are lower bounds $\gg_\epsilon p^{1-\epsilon}$ by Siegel's class number theorem, with its usual ineffectivity. Formula (2) takes only growth in the cubic step **and** away from the biquadratic subfield.

For any $J$, integral or otherwise, if some $q\ge5$, $q\ne p$, has $v_qJ>0$ not divisible by three, the same assertions hold with $b_n-2$ replaced by 2. Under this last contact assumption the denominator fields in (1) and (2) may even be taken with $D$ replaced by $L^{T[3]}$ where $T=\operatorname{Gal}(L/K)$. The two enhancements (full difference set and full ternary part) are asserted separately.

## 1. Disjointness and ramification

On the projective group the determinant-square character gives the rational quadratic field $k$ by the Weil pairing. It is nontrivial on $T$ by the norm description of determinant. Thus $D=L^{T^2}$ and $\operatorname{Gal}(L/k)$ is dihedral with rotation subgroup $T^2$; in particular its abelianization has exponent two. The class number $h$ is odd by genus theory since $-p$ is a prime discriminant. When $p\equiv3\bmod8$ the prime two is inert, and the ring class exact sequence gives
$$
 [H_2:k]=3h,\qquad
 \operatorname{Gal}(H_2/H)\simeq
 (\mathcal O_k/2)^\times/(\mathbf Z/2)^\times\simeq C_3 .
$$
Indeed the units $\{\pm1\}$ make no further identification. Consequently $H\cap L=k$ and also $H_2\cap L=k$ when applicable. This uses both oddness and the exponent-two bound on the abelianization.

In particular $HL/L$ is unramified abelian of degree $h$. If $p\equiv3\bmod8$ and the ramification index in $L$ at two is divisible by three, even $H_2L/L$ is unramified abelian of degree $3h$. The only possible new ramification is at two, of tame order three. On adjoining the maximal unramified local field the unique tame cubic extension is already present in the local compositum with $L$: the normal wild inertia is a two-group and the tame quotient is cyclic of order divisible by three. This proves the claim. Thus the cubic growth in (2) can occur wholly within an unramified abelian extension of the actual field.

## 2. One rational product per ring conductor

Use B. Gross, *Arithmetic on Elliptic Curves with Complex Multiplication* (1980), §§9–11 and 15, and S. D. Miller and T. Yang, [*Non-vanishing of the Central Derivative of Canonical Hecke L-functions* (2000 manuscript), §6, especially (6.1) and Lemmas 6.1–6.2](https://sites.math.rutgers.edu/~sdmiller/milleryang/milleryang.pdf#page=16). For a canonical character $\phi$ of $k$ of infinity type $(1,0)$ the Gross curve over $H$ has character $\phi\circ N_{H/k}$. The character has finite conductor the prime over $p$; explicitly on principal ideals prime to $p$ the sign in the canonical character is the quadratic symbol of the generator modulo that prime, cancelling the unit $-1$. The theta series of $\phi$ has weight two, conductor $p^2$, and trivial nebentypus. We use the CM character in algebraic normalization.

For $H_c=H$ or $H_2$, take all $\lambda$ of the ring class group of conductor $c$ ($c=1,2$). The theta series of $\phi\lambda$ are pairwise distinct: equality of induced characters requires equality or conjugation on $k$, and the two infinity types distinguish conjugation. They are closed under coefficient conjugation as a collection over all embeddings, since the canonical embeddings differ by class characters up to conjugation, and conjugation preserves the two ring conductors. These series have trivial nebentypus since the additional characters are trivial on rational ideles. Their exact levels are $p^2$ for the $h$ characters through $H$, and $4p^2$ for the $2h$ others. In the latter case the local character at two on units reduces to a nontrivial character of $\mathbf F_4^\times$, giving the sign type. These facts also follow from the theta series theorem, H. Hida, *Hilbert Modular Forms and Iwasawa Theory* (2006), Theorem 2.71, and the induction conductor formula. For $\lambda$ of conductor two, multiplying by an ordinary class character cannot lower this conductor.

Let $B_1$ be the rational modular product over the first set, and $B_2$ that over the second set, each rational orbit taken once. Their dimensions are $h$ and $2h$. Over $k$ there are isogenies
$$
    \operatorname{Res}_{H/k} A \sim (B_1)_k,\qquad
    \ker\big(\operatorname{Tr}:\operatorname{Res}_{H_2/k} A
                         \to\operatorname{Res}_{H/k}A\big)^0
                           \sim (B_2)_k .                           \tag{4}
$$
For a direct proof, inducing the two CM lines from $H_c$ to $k$ gives the sum over all $\lambda$ of $\phi\lambda$ and $\bar\phi\lambda$ in the corresponding Tate convention. These are exactly the lines of the listed theta series restricted to $k$, since inversion permutes $\lambda$. The trace kernel cuts out precisely the $\lambda$ nontrivial on the cubic group. This verifies (4) by Faltings' isogeny theorem. Twisting by $\delta$ commutes with both identifications. In particular one does not count a separate copy of an elliptic curve for each embedding.

For any $k\subseteq M\subseteq L$, disjointness makes the base changes on the left restrictions from the actual fields $HM$ or $H_2M$. Thus the first relative rank of (1) equals that for $B_1(L)/B_1(D)$. In (2) the quotient over the rationals is the nontrivial cubic part of $A'(H_2L)$ modulo that of $A'(H_2D)$, by averaging over the cubic group. This yields the corresponding relative rank for $B_2^\delta(L)/B_2^\delta(D)$. The same identifications give the indicated analytic quotients by Artin formalism.

## 3. Counting the new part

In $L/D$ one keeps precisely the rotation characters of order greater than two. By [the individual supercuspidal support theorem](R2119-rotation-differences-at-every-individual-supercuspidal-form-including-the-quartic-type.md) and its [principal and Steinberg counterpart](R2119-a-full-rotation-difference-set-for-each-individual-principal-or-steinberg-form-at-one-original-pole.md) each specified coefficient embedding in the nonintegral case supplies at least $b_n-2$ such characters. There is no division by two on passing to $L$: each inverse pair occurs with multiplicity two as a dihedral constituent of the regular representation. Equivalently compute over $K$ and take all the characters of $T$ individually. Each gives a true point coordinate and a vanishing analytic factor, using the CM proof in [the individual theorem, §5](R2119-every-individual-form-over-the-original-projective-field-with-inertia-forcing-and-no-auxiliary-attachment.md). They contribute independently to the relative rank and with their natural multiplicities to the analytic order. All factors thus counted are holomorphic. Summing over the two respective lists proves (1) and (2).

For a positive nontriple contact outside $6p$, §4 of the same individual theorem gives a nontrivial restriction to $T[3]$ and hence both characters of one inverse pair at every embedding. Those are both new over $L^{T[3]}\supset D$, proving the remaining assertions. These relative estimates make no claim of low rank after the varying dihedral base change.
