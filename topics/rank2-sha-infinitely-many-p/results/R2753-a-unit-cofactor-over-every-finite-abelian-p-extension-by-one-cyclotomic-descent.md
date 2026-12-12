# R2753 — A unit cofactor over every finite abelian p-extension by one cyclotomic descent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-unit-cofactor-over-every-finite-abelian-p-extension-by-one-cyclotomic-descent.md)。以下保留全部证明正文。

# A unit cofactor over every finite abelian p-extension by one cyclotomic descent

Take $E=389\mathrm a1$. For every sufficiently large prime $p$, including anomalous ordinary and supersingular primes, let $F/\mathbf Q$ be any finite abelian $p$-extension unramified at $389$. Allow **wild** ramification at $p$. Put $T=T_pE$, $G=\operatorname{Gal}(F/\mathbf Q)$ and $R=\mathbf Z_p[G]$. Let $S$ contain infinity, $p,389$ and exactly the other primes ramifying in $F$. For the inverse tautological action use the ordinary full global complex
$$
      C_{F,S}=R\Gamma(\mathbf Z[1/S],T\otimes R).
$$
In free bases this has a two-term model $D:R^{d+1}\to R^d$ in degrees one and two. For the real-period Kato class $z^{\rm Kato}_F$ of [Bullach–Honnor, (2.8)](https://dominikbullach.github.io/MazurTate.pdf) one has
$$
                       z^{\rm Kato}_F=u_F V(D),\qquad
                       u_F\in R^\times,                            \tag{1}
$$
where $V(D)$ is the column of signed maximal minors. This holds also after restoring the Euler factor at $389$. The theorem concerns the vector before localization. In particular, it gives the unit assertion of [R2737](../notes/2026-12-12-a-unit-kato-cofactor-on-unsieved-tame-group-rings-and-the-integral-sum-over-all-imprimitive-faces.md) without an ordinarity or nonanomaly restriction, and with no need for a primitive auxiliary vertex. The integrality of a preimage is already Bullach–Honnor (3.6). We use their theorem at finite levels and the ordinary or supersingular main conjecture on the **single** cyclotomic line to obtain a basis.

## The two determinant inputs

Enlarge the fixed exceptional set so that $p>3$, the residual image is full, the integral image contains $\mathrm{SL}_2(\mathbf Z_p)$, and $p$ avoids the Manin factor, the real component number and $389(389^2-1)$. This is possible by Serre's open image theorem and the fixed choice of parametrization. The conductor is the prime $389$. In particular all fields here are real and have no residual invariants. The free model follows from perfect base change, cohomological dimension two, residual invariants zero and Euler characteristic, as in [R2721](../notes/2026-12-12-the-integral-kato-cofactor-and-the-usual-selmer-determinant-on-the-whole-silent-tame-group-ring.md). This part uses no local condition at $p$.

1. By Bullach–Honnor (3.6) the vector is the image of an integral element in the inverse determinant line. To identify conventions, use their triangle immediately before (3.6) with last free archimedean summand $(T^+_{F/\mathbf Q})^*[-2]$. It splits in the derived category since the source of the connecting map is a shifted projective and the global complex has zero third cohomology. Trivialize this summand by their basis. Their determinant map (Definition B.2) then contracts the top exterior power by the rows of $D$, giving exactly $V(D)$ up to a basis unit. This can also be checked on each rational character: if the rows have full rank it is exterior contraction on the one-dimensional kernel; if the rank drops the contraction is zero. The resulting identity holds in the integral kernel since it embeds in the free module. Thus (1) holds with an integral multiplier at every finite level, without yet knowing that it is a unit.

2. Write $\mathbf Q_\infty/\mathbf Q$ for the cyclotomic $\mathbf Z_p$-extension, $\Gamma$ for its group, $\Lambda=\mathbf Z_p[[\Gamma]]$, and $S_0=\{\infty,p,389\}$. On this line the corresponding $H^2$ is $\Lambda$-torsion and the compatible real Kato class is the image of a **basis** of the inverse determinant line. For the precise input see [Castella–Sano, §2.1.1, Conjecture 2.2.2, Proposition 2.2.3 and the proof of Theorem B](https://web.math.ucsb.edu/~castella/Kurihara.pdf). Their Theorems A and B imply this determinantal main conjecture: the hypotheses of surjectivity and the Manin condition have been imposed, and the supersingular alternative requires squarefree conductor. The torsion assertion is the cyclotomic weak Leopoldt theorem of Kato used there.

For the normalization in this second input, first restore the fixed bad Euler factors. On the cyclotomic line both systems use the explicit reciprocity law with the Euler factor at $p$ deleted and the real Néron period, by Bullach–Honnor (2.8)(b,c) and the normalization of Castella–Sano (2.1), following Kataoka (6.1). Taking the trace from the full cyclotomic field to its $p$-part preserves the character-weighted sum by inflation. At any nontrivial finite character the dual exponentials therefore agree, up to the fixed real-period convention (a unit). Use the inverse tautological action on both sides, as in Castella–Sano §2.1.1. Restoring or deleting the fixed bad factor multiplies by an Iwasawa unit since $1-a_{389}/389$ is a $p$-unit. One can verify equality of the restored classes from these character formulas alone. The global kernel is of rank one over $\Lambda$ and torsion-free. The specialization of the Castella–Sano class has nonzero dual exponential at all but finitely many characters by Rohrlich nonvanishing, as used in their §2.1.1. Clear a nonzero denominator in the fraction-field comparison of the two classes, then apply these evaluations. A nonzero element of $\Lambda$ can vanish at only finitely many finite characters by Weierstrass preparation, so the restored classes agree up to the indicated unit. This prevents an unnoticed nonunit factor in changing systems.

## Pulling the unit back through a ramified compositum

Let $\mathbf Q_n$ have degree $p^n$ and choose $n$ sufficiently large that the cyclotomic cofactor at $S_0$ is nonzero on at least one character through $\mathbf Q_n$. Indeed the $\Lambda$-matrix has full row rank over its fraction field, so one nonzero minor suffices. Write $R_n=\mathbf Z_p[\operatorname{Gal}(\mathbf Q_n/\mathbf Q)]$. Reducing the $\Lambda$ model in input 2 to $R_n$ gives a cofactor generator for the $S_0$ class with multiplier a unit. No injectivity of the finite determinant map is asserted.

Take $L=F\mathbf Q_n$. Its ramification set with the fixed places is exactly $S$. Apply input 1 at $L$ and project the matrix and vector **to $\mathbf Q_n$ retaining the set $S$**. Derived coefficient change gives the full global complex there, and on vectors this is corestriction by Shapiro. Put $A=S\setminus S_0$. By (2.8)(a) the projected class is the $S_0$ class times
$$
        P_A=\prod_{\ell\in A}
            (1-a_\ell\ell^{-1}\sigma_\ell^{-1}
                         +\ell^{-1}\sigma_\ell^{-2})\in R_n
$$
included by inflation to the larger ramification set. With the same conventions, the projected cofactor is the embedded $S_0$ cofactor times $P_A$ up to an $R_n$-unit. Here are the details of this comparison. The singular quotient at $\ell$ is the unramified complex on $T(-1)\otimes R_n$ shifted into degrees one and two. The differential has determinant
$$
      \det(1-\ell^{-1}\operatorname{Fr}_\ell\sigma_\ell^{-1}\mid T\otimes R_n)
          =1-a_\ell\ell^{-1}\sigma_\ell^{-1}
                         +\ell^{-1}\sigma_\ell^{-2}.
$$
The triangle admitting extra ramification is represented by a block upper triangular differential with the old differential first and the direct sum of the singular differentials second. Its signed maximal minors are the old ones times the determinant of this square block, followed by zeros. Comparing this model with the projected free model changes the cofactor only by a unit and the induced identification of kernels: one can remove contractible unit pairs and change bases in the minimal models over the local ring. This also proves the claim when the singular block is far from invertible integrally.

Each factor of $P_A$ is nonzero at **every** finite character, since the complex Frobenius eigenvalues have absolute value $\sqrt\ell$. Hence the projected cofactor is nonzero at the chosen character. At that character the two expressions for the projected class determine the same multiplier, up to the basis unit just described. Its value is a unit in the integer ring of the character field by input 2. Any nonunit of the local $p$-group ring at $L$ maps to the maximal ideal under that character, since the augmentation generators map to differences of $p$-power roots of unity and one. The multiplier at $L$ must therefore be a unit.

Finally project from $L$ to $F$. There are **no** additional primes in the ramification set, even if $p$ was unramified in $F$, since $p$ belongs to the set from the outset. Thus there is no Euler multiplier and the unit descends. This proves (1). The proof uses a nonzero cyclotomic specialization only as a test of a unit; no division by an Euler factor in a finite integral group ring is needed.

At a nonanomalous $p$ the remainder of R2737 and the comparisons of R2725, R2741 and R2749 now apply also to supersingular $p$ for this curve. In fact the singular row in the unramified-at-$p$ fields there only uses $p\nmid\#E(\mathbf F_p)$, and the silent point prescription of R2694 is geometric. At anomalous $p$ an additional integral determinant calculation at the residue characteristic is needed to pass from (1) to the same symbol comparison. The vector statement alone gives no upper bound on the rational Selmer corank.
