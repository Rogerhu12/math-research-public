# Joint supersingular reflections through arbitrary dyadic depth

**Proved.** Let $E/\mathbf Q$ be non-CM, with $\bar\rho_{E,2}$ of image $S_3$. Let $\Delta$ denote the discriminant squareclass, so that $\mathbf Q(\sqrt\Delta)$ is its sign field. Fix any product of attained odd nonsplit Cartan normalizer levels at exceptional primes $p_i>37$, allowing the empty product. Write $H$ for the actual joint projective image at these levels and $L$ for its fixed-kernel field. Let $c$ be a complex conjugation. Assume one of

* $\Delta>0$;
* $\Delta<0$ and $\sqrt 2\notin L(i,\sqrt\Delta)$.

For any $a\ge1$, $m\ge1$ there are infinitely many good primes $q\nmid 2m\prod_i p_i$ with integer trace zero, $-q$ a square unit modulo $m$, and Frobenius conjugate to $c$ in the **joint projective image** at the odd levels and at $2^a$. One conjugator works throughout. In particular, at empty odd level this applies to every negative discriminant with sign field different from $\mathbf Q(\sqrt{-2})$, and all positive discriminants under the image hypothesis. The case of the positive discriminant also works for mod-two image $C_3$.

Only the odd-level assertion and the bare square condition were part of the [real-isogeny supersingular construction](R2119-genuine-supersingular-frobenius-in-the-joint-complex-conjugation-class-of-the-original-levels.md). This proof uses that construction with a larger cyclic marking; it does not assume Frobenius equidistribution within the supersingular primes.

## Initial simultaneous marking and the congruence spaces

Include $8$, the conductor of the sign field, $m$, $2^{a+1}$ and the odd levels in the integer $N$ of the cited construction. Its proof produces infinitely many such $q$ and, after one Galois conjugation, a Frobenius preserving the real cyclic line $E(\mathbf R)^0[N]$. Call that element $g$. Its image in $H$ is exactly that of $c$, by the projective line stabilizer argument there. The sign at two is the sign of $c$ by the negative-square condition. Since $g$ preserves the particular nonzero mod-two vector fixed by $c$, both elements agree modulo two: the stabilizer has just two elements, of different signs.

In the Tate module choose a basis extending a generator of the real connected Tate line. At any required finite precision $2^b$ up to $2^{a+1}$, write $t$ for the unit by which $g$ acts on the real cyclic subgroup. Trace zero and $g^2=-qI$ give
$$
 C=\rho_2(c)=\begin{pmatrix}1&u\\0&-1\end{pmatrix},\qquad
 F=t^{-1}\rho_2(g)=\begin{pmatrix}1&v\\0&-1\end{pmatrix}\pmod{2^b}.
$$
Here $\rho_2$ denotes the full 2-adic representation. Use any integral lifts of the displayed off-diagonal entries to obtain exact trace-zero involutions of determinant $-1$. In a projective calculation $F$ is the image of $g$ to that precision; we never assume that $tI$ is in the dyadic image.

Let $\Gamma$ consist of the dyadic matrices arising from the kernel of the odd projection to $H$. It is normal in the dyadic image. The leading class in layer $s\ge1$ of a projective matrix scalar modulo $2^s$ is the class of $A\bmod2$ in $M_2(\mathbf F_2)/\langle I\rangle$ on writing the matrix up to scalar as $I+2^s A$. Leading classes add and conjugation acts by the mod-two conjugator. The trace-zero subspace of this quotient is
$$
                       W=\langle E_{12},E_{21}\rangle .
$$
It is irreducible under a 3-cycle: the three nonzero classes are cyclically permuted, as is seen by representing them by the three nonzero square-zero matrices. If the leading classes of $\Gamma$ in layer $s$ contain $W$, they do so in every higher layer. Indeed squaring gives $A$ in the next layer for $s\ge2$, and $A+A^2$ for $s=1$; in trace zero, $A^2$ is scalar modulo two. These observations concern projective congruence subgroups, with no choice of a consistent scalar lift required.

## Positive discriminant

Here $C,F$ reduce to $I$. First $\Gamma\bmod2$ contains a 3-cycle. Indeed in $H$ let $D$ be the intersection with the product of projective Cartans. Then $D$ is abelian, $H/D$ is elementary abelian of exponent two, and $c$ inverts $D$ since it is a reflection at each actual odd level. No map from $H$ onto $S_3$ or $C_3$ can kill $c$: such a map kills the odd part of $D$ and has 2-group image. If the normal subgroup $\Gamma\bmod2$ did not contain a 3-cycle it would be trivial, giving exactly such a quotient map. Take $k\in\Gamma$ lifting a 3-cycle.

Write $C=I-2P,\ F=I-2Q$ with rank-one idempotents (use the displayed integral lifts). In an integral eigenbasis of $C$, $P$ is diagonal with entries $0,1$. A rank-one projector over $\mathbf F_2$ is determined by its ordered pair of image and kernel lines; replacing $F$ by $-F$ interchanges the two lines of $Q$. The 3-cycle is transitive on unordered pairs, so a power of $k$ conjugates $P$ to $Q$ modulo two after this possible change of sign.

The elements $k^j C k^{-j}C^{-1}$, $j=1,2$, belong to $\Gamma$ and have layer-one classes $E_{12},E_{21}$ in some order. For example conjugate the diagonal projector by the two powers of $\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)$ and subtract it; the differences are $I+E_{12},I+E_{21}$. Hence every layer contains $W$. Suppose the current conjugate of $P$ agrees with $Q$ modulo $2^s$, $s\ge1$, and call the difference divided by $2^s$ modulo two $B$. The idempotent equations give $PB+BP=B$ using the current projector modulo two, so $B$ is off-diagonal in its eigenbasis. Conjugating this projector by a member of $\Gamma$ with leading class $B$ at $s$ changes it by $2^s[B,P]$ modulo $2^{s+1}$; $[B,P]=B$ modulo two. Induction proves the required projective conjugacy. In particular no assumption on the index of the full dyadic image is needed.

## Negative discriminant: a determinant correction

Here $u,v$ are odd. If $F=C$ to the desired precision we are done. Else let $n=v_2(u-v)<a$, necessarily at least one. The class $FC^{-1}$ is represented by an upper unipotent whose off-diagonal entry is $u-v$. It is obtained projectively from a member of $\Gamma$, namely $gc^{-1}$ on the dyadic representation. Thus the leading classes of $\Gamma$ contain $E_{12}$ in layer $n$. Normality and irreducibility give all of $W$ at $n$ and higher.

We claim the leading classes of $\Gamma$ also contain a class of trace one at every $s\ge2$. By the extra field hypothesis take a Galois element fixing $L,i,\sqrt\Delta$ and negating $\sqrt2$. Its dyadic determinant is $5\bmod8$ by the Weil pairing. Its mod-two reduction is even; cubing it gives $h\in\Gamma$ reducing to identity, still of determinant $5\bmod8$. Its layer-one class $A$ has trace zero since the determinant is $1\bmod4$. If $A\ne0$, choose $k$ in the full dyadic image lifting a 3-cycle; the commutators $k^j h k^{-j}h^{-1}$, $j=1,2$, belong to $\Gamma$, have determinant one and layer-one classes $k^j A k^{-j}-A$. These two span $W$ since the three nonzero classes sum to zero. Multiplying $h$ by suitable such commutators therefore makes it scalar modulo four while preserving the determinant. This also holds without adjustment if $A=0$. Divide by an odd scalar to write the resulting representative as $I+4B$. Odd squares are one modulo eight, so $\operatorname{tr}B=1\bmod2$. Squaring lifts this trace-one class to every higher layer. Together with the preceding paragraph this gives the full projective matrix space for $s\ge\max(2,n)$.

The final induction uses **linear** congruences of the two chosen involutions, not just projective congruences. Suppose the current conjugate $C'$ of $C$ matches a fixed choice of sign of $F$ modulo $2^s$. Write that signed $F$ times $(C')^{-1}$ as $I+2^s B$ modulo $2^{s+1}$. Since both involutions have determinant $-1$ and trace zero,
$$
        \operatorname{tr}B=0,\qquad \operatorname{tr}(BC_0)=0
            \quad\bmod2,\qquad C_0=I+E_{12}.
$$
Thus $B$ lies in the span of $I,E_{12}$. Conjugating $C'$ by a matrix in layer $s$ of leading class $A$ adds to $B$ the matrix
$$
     A-C_0 A C_0^{-1}
       = A_{21} I+(\operatorname{tr}A+A_{21})E_{12}\quad\bmod2 .
$$
At $s\ge\max(2,n)$ this ranges over the required span, giving a linear match one layer further. If $n=1$, start instead with $B=E_{12}$ at $s=1$. Choose $A=E_{21}$ available in $W$, leaving $B=I$, and replace $F$ by $-F$ once, making $B=0$ modulo two. Thereafter the sign is fixed. This proves the joint assertion.

The determinant correction matters: projective commutation with $C_0$ alone gives $\operatorname{tr}A=A_{21}$, not a separate vanishing of both entries. Also, a scalar giving a projective match modulo $2^s$ need not have square one modulo $2^{s+1}$. The induction chooses the initial sign once and uses actual linear conjugations thereafter. We make no general assertion for $\Delta<0$ when the indicated field contains $\sqrt2$. Even in the proved cases the constructed primes have the same quadratic values as $c$, so in particular they are inert in every selected rotation field. No bound on the least such prime or on the exceptional levels follows here.
