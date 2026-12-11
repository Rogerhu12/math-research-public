# The full ternary marking fixes the trace Kummer class

**Proved.** Keep the actual B1 hypotheses and $p\equiv5\pmod{12}$ of [the half-Hecke-trace construction](R2119-an-actual-half-hecke-trace-forces-a-specified-eisenstein-quartic.md). Put
$$
 d=3k,\qquad D_K=-k,\qquad w/2=x/y,\quad (x,y)=1,
 \qquad x^4-3x^2y^2+3y^4=d h^2.
$$
Here $x,y,h$ are nonzero integers. Define
$$
 M=\mathbf Q(\sqrt{-3}),\quad
 \omega=\frac{-1+\sqrt{-3}}2,\quad
 \alpha=1-\bar\omega=\frac{3+\sqrt{-3}}2,\quad
 \lambda=x^2-\alpha y^2.
$$
For $A_{dp}:Y^2=X^3+(dp)^3$, use the full two-descent algebra $\mathbf Q\times M$, with coordinates
$$
                     X+dp,\qquad X+\bar\omega dp.
$$
The actual point $Q_B$ constructed by the half trace has full Kummer class
$$
                                 ([d],[\lambda]).                \tag{1}
$$
In particular its associated two-cover is the intersection of the two quadrics
$$
 \begin{split}
 U^2&=-k F(A,B),\\
 pV^2&=-k G(A,B),                                                 \tag{2}\\
 F(A,B)&=x^2(A^2-3B^2)-6(x^2-2y^2)AB,\\
 G(A,B)&=y^2(A^2-3B^2)-(4x^2-6y^2)AB.
 \end{split}
$$
It has a rational point for the actual exceptional representation.

All its local solubility, however, already follows from the existing local conditions
$$
                   (p/r)=(3/r)\qquad(r\mid k).                   \tag{3}
$$
Those conditions themselves follow from the original normalizer representation. Thus a proposed nontrivial Rédei factorization in this construction gives no further condition on the actual $K$. The genuine additional assertion is the vanishing of the particular global torsor class represented by (2).

## 1. The local Frobenius condition already fixes the prime signs

All primes $r\mid k$ are at least five and split in $M$. Indeed $N_{M/\mathbf Q}(\lambda)=d h^2$. At an inert prime $r\nmid3$, if $\lambda$ vanishes modulo $r$ then its conjugate does too. Their difference is $-\sqrt{-3}y^2$, so $r\mid y$ and then $r\mid x$, impossible. Such a prime cannot occur to odd valuation in the norm. Thus $r\equiv1\pmod3$, with residues $1$ or $7$ modulo twelve.

Since $r$ ramifies in the actual $K$, projective inertia at $r$ contains an outsider. A potentially good curve in characteristic at least five has geometric automorphism group modulo sign of order one, two, or three. Only the order-two case can map onto the Cartan quotient. Consequently the reduction is $j=1728$, and inertia is generated projectively by the automorphism $i$. As $p\equiv1\pmod4$, this is a split outsider.

If $r\equiv3\pmod4$, Frobenius $g$ sends $i$ linearly to $-i$, by its action on the fourth-root tangent multiplier. Both $g$ and $ig$ have trace zero and the same determinant square class. Exactly one lies in the nonsplit Cartan, so its determinant is nonsquare. Hence $(r/p)=-1$. If $r\equiv1\pmod4$, Frobenius commutes linearly with $i$. The linear centralizer of this split outsider within the normalizer consists projectively of $1,i$, both of square determinant. Hence $(r/p)=1$.

Quadratic reciprocity and $p\equiv1\pmod4$ give $(p/r)=(-1/r)$. Since $(-3/r)=1$, this is (3). This argument is independent of the subsequent descent.

## 2. The Hesse cover keeps the individual quadratic characters

Over $M$, the full projective level-three curve has Hesse parameter $z$. The quotient by its normal Klein four group is the three-necklace parameter
$$
                       t=\frac{3z(z^3+8)}{z^3-1},\qquad j=t^3.
$$
For $\nu\in\{1,\omega,\bar\omega\}$, direct expansion gives
$$
                   t-12\nu=\frac{3(z^2-2\nu z-2\nu^2)^2}{z^3-1}.
$$
In particular
$$
 g_\nu(z)=\frac{z^2-2\nu z-2\nu^2}{z^2-2z-2},\qquad
 g_\nu(z)^2=f_\nu(t)=\frac{t-12\nu}{t-12}.                         \tag{4}
$$
For $\nu=\omega,\bar\omega$ these are the two distinct labeled quadratic characters of the Klein four cover. Their product gives the third character. The functions themselves are defined over $M$, fixing the constants in the square classes.

Arithmetic determinant reversal fixes $z,t$ and interchanges $\omega,\bar\omega$. It therefore interchanges the two characters in (4). A $p$-isogeny with $p\equiv-1\pmod3$ transports the genuine projective three-torsion marking and reverses its symplectic determinant. Restoring the fixed symplectic component conjugates the Klein four cocycle by this determinant-reversing element. Equivalently one may restore it by an element of the Cartan with determinant $-1$. Its conjugation on the Klein four characters is the same, since the two choices differ there by a Klein four element.

For the initial $t=12-3w^2$,
$$
                         f_{\bar\omega}(t)=\lambda/x^2,\qquad
                         f_\omega(t)=\bar\lambda/x^2.
$$
For every transported $p$-neighbor $H$, let $w_H$ be its B1 coordinate and put
$$
                              \lambda_H=(w_H/2)^2-\alpha.
$$
Over $M\mathbf Q(H)$ all three necklaces are fixed, so the preceding character comparison gives the exact square-class identity
$$
                                [\lambda_H]=[\bar\lambda].        \tag{5}
$$
The denominator $(w_H/2)^2$ from (4) is already a square. This comparison retains the individual labeled characters, in addition to the common quadratic orientation.

## 3. The full Kummer class of the actual trace

Write $F_p=\mathbf Q(\sqrt p)$, and let $B$ be the actual half orbit of odd cardinality $m=(p+1)/2$. On $A_d$, the second full Kummer coordinate of $R_H=\phi(P_H)$ is
$$
                      [X(R_H)+\bar\omega d]=[d\lambda_H].
$$
The corestriction compatibility of full two-descent and (5) give, over $MF_p$,
$$
 [X(R_B)+\bar\omega d]
       =[d]^m\prod_{H\in B}[\lambda_H]
       =[d\bar\lambda]=[\lambda],                                \tag{6}
$$
because $\lambda\bar\lambda=d h^2$. Under the twist $A_{dp}\to A_d$, this coordinate is multiplied by $p$, a square in $F_p$. Thus the second component of the rational point $Q_B$ restricts to $[\lambda]$ in $MF_p$.

The kernel of $M^\times/M^{\times2}\to MF_p^\times/MF_p^{\times2}$ is $\{1,p\}$. There is no remaining $p$ factor here. The previous theorem gives coprime $U,V$ with $p\nmid U$ and
$$
                    X(Q_B)+dp=dU^2/V^2.
$$
Its second Kummer coordinate is represented by
$$
                      d(U^2-\alpha pV^2)/V^2 .
$$
Its valuation at the prime above $p$ is even. The same is true of $\lambda$, which is a unit there by inertness of $p$ in $M$ and primitivity of $x,y$. Multiplication by $p$ would change the parity. Hence (6) descends to $M$ without that factor. The first coordinate is $[d]$, proving (1).

Equivalently
$$
                 U^2-\alpha pV^2=-k\lambda(A+B\sqrt{-3})^2         \tag{7}
$$
for some rational $A,B$. Indeed $d\lambda$ and $-k\lambda$ have the same square class in $M$, since $d/(-k)=-3$. Comparing the real part minus three times the $\sqrt{-3}$ coefficient, and minus twice that coefficient, gives exactly (2).

The norm of (7) gives
$$
 U^4-3pU^2V^2+3p^2V^4
        =d\{k h(A^2+3B^2)\}^2.
$$
For $V\ne0$ this gives the map to $A_{dp}$ by the formulas of the previous theorem. The two Kummer coordinates are $[d]$ and $[d(-k)\lambda]=[\lambda]$ in the indicated algebra. Their total norm is a square, since $dN_M(\lambda)=d^2h^2$.

## 4. Why the putative Rédei decomposition is trivial

This can also be checked using only square classes and local conditions. Suppose initially one writes
$$
               U^2-\alpha pV^2=s\lambda Z^2,\qquad s=-a,\quad a\mid k.
$$
Here $a$ is the product of the split primes at which the odd valuation in $M$ switches between $\lambda$ and the left side. The class number one of the Eisenstein integers gives such a representation. At three, both elements have valuation one and their quotient has unit residue $p=-1$, fixing the negative sign.

The two rational conics imply
$$
                             (s,k)_v=(sp,3k)_v=1.
$$
Their product gives, at every $r\mid k$,
$$
                         (3/r)^{1_{r\mid a}}=(p/r).               \tag{8}
$$
If one had kept only these conics, a possible decomposition
$$
                             -k=(-a)(k/a)
$$
would have appeared, with the familiar conditions $(k/a\,/r)=1$ for $r\mid a$ and $(-a/r)=1$ for $r\mid k/a$.

The full marked identity (5) removes that freedom. It forces $s=-k$ modulo rational squares. Thus $a=k$ and $k/a=1$. For the primes congruent to seven modulo twelve this also follows immediately by combining (3) and (8). The remaining signs are fixed by the labeled three-torsion information.

Accordingly the class-field interpretation supplies the trivial factorization $D_K=(-k)\cdot1$. No new unramified cyclic quartic extension of the actual $K$ is forced. For the precise general characterization of nontrivial factorizations, see P. Stevenhagen, *Rédei reciprocity, governing fields, and negative Pell*, 2022, Lemma 4.2, [author preprint](https://arxiv.org/pdf/1806.06250).

## 5. The same two-cover is already everywhere locally soluble

This part needs only the rational first quartic, the displayed restrictions on $w,k,p$, and (3). It does not assume that the original mod-$p$ image is exceptional. We prove that (2) has a point over every completion of $\mathbf Q$.

At $r\mid k$, both $x,y$ are units. Take $B=1$ and
$$
                           A=3(x^2-2y^2)/x^2.
$$
Then
$$
 \begin{aligned}
 F(A,1)&=-12d h^2/x^2,\\
 G(A,1)&=-4d h^2(1-dh^2/x^4)/y^2.
 \end{aligned}
$$
Multiplication by $-k$ makes the first value a square. The second, after division by $p$, has square class $3/p$ times the principal unit $1-dh^2/x^4$. It is a square because $(3p/r)=1$ by (3).

At three, use (7) with $U=0,V=y$. Both sides before the square factor have valuation one in $M_3$. The quotient
$$
                  (-\alpha p y^2)/(-k\lambda)
$$
has square residue. Indeed $3\mid x$, $3\nmid y$, and $k\equiv1\pmod3$ since all its prime factors split in $M$. Its residue is $p/(-k)=1$. Hensel's lemma gives a square root and hence $A,B\in\mathbf Q_3$.

At $p$, use $U=1,V=0$. The element $-k\lambda$ is a unit in the unramified quadratic field $M_p$. Its residue is a square because its norm has square residue, using $(d/p)=1$. It therefore has a square root, giving $A,B\in\mathbf Q_p$.

At two, $M_2$ is the unramified quadratic extension and $-k\equiv1\pmod4$. Every rational unit with that congruence is a square in $M_2$. If $v_2(w)=0$, then $x$ is odd and $y$ even. Take $U=x,V=y$. The quotient
$$
               (x^2-\alpha p y^2)/(x^2-\alpha y^2)
$$
belongs to $1+16\mathcal O_{M_2}$ since $p\equiv1\pmod4$, so it is a square. If $v_2(w)=1$, then $x,y$ are odd and
$$
                      \lambda\equiv1-\alpha=\bar\omega\pmod8.
$$
Here $\bar\omega=\omega^2$ is a square. Thus $\lambda$ is square in $M_2$, and $U=1,V=0$ works in (7).

At infinity, (7) can be solved because $M\otimes\mathbf R=\mathbf C$, where every nonzero element has a square root.

Finally let $q\nmid6pd$. At every prime of $M_q$, the valuation of $\lambda$ is even. Inert primes give this by the norm identity, and at split primes primitivity prevents both conjugate factors from vanishing, so their even norm valuation gives the assertion separately. After multiplying the coordinate $A+B\sqrt{-3}$ by a local square-root factor, one may take $-k\lambda$ to be a unit in the quadratic algebra $M_q$. Over the algebraic closure of the residue field, (7) and its conjugate give a degree-four cover of the $U/V$ line, branched at the four distinct roots
$$
                      \pm\sqrt{\alpha p},\quad
                      \pm\sqrt{\bar\alpha p}.
$$
It is smooth, geometrically connected and of genus one. This is a smooth proper model after the indicated unit normalization. The Hasse bound gives a point over the finite residue field, and Hensel lifting gives a $\mathbf Q_q$-point.

This exhausts the places. The intersection of quadrics is a full two-cover with class (1), so the class belongs to $\operatorname{Sel}_2(A_{dp}/\mathbf Q)$ on these elementary hypotheses. The actual half trace proves that it comes from a rational point, which is the additional global condition to retain.
