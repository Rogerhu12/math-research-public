# Coupling both supports by the same choices of cubic roots

Use all hypotheses and notation of [the direct linear system](R2119-one-linear-system-on-the-direct-support-with-sextic-residues-for-all-inert-opposite-primes.md) and [the opposite linear system](R2119-a-linear-system-on-the-opposite-primes-with-one-variable-per-split-prime.md) on the odd pure cubic unit line. Thus $3\parallel p+1$, $m=\pm1$ represents $(p+1)/3$ modulo three, $D=1-c^3$, $J=6912c^3D$, and $L$ is the opposite product. Put
$$
      A:y^2=x^3+1,\qquad P=(0,1),\qquad t=\sqrt[3]2,\qquad
      K=\mathbf Q(\omega,t),\qquad \sigma t=\omega t,\quad \sigma\omega=\omega.
$$
For $q\mid L$ use the baseline prime and exponent $\ell_q$ of the opposite system. For each direct defect $q\nmid6pL$ with $3\nmid v_qD$ and $2\in\mathbf Q_q^{\times3}$ choose likewise a prime of $K$ over a rational cube root of $2$ and define $\ell_q$ at that prime. Write $d_q=1,2$ for $q$ split, inert in $M=\mathbf Q(\omega)$ respectively. Read
$$
                 c=\omega^{s_q}\pmod{\mathfrak q_q}
$$
at these primes, with $s_q=0$ in the inert case. For a split direct defect with $2$ cubic define $k_q$ by
$$
                u_q(v)=-k_q v_qD\cdot\ell_q(v)
                     \qquad(v\in\mathbf F_q^\times),                \tag{1}
$$
using the additive Dirichlet component $u_q$ of the direct system. This determines $k_q$ uniquely. Use $k_q=0$ in the inert direct row.

**Theorem.** The two linear systems hold simultaneously with
$$
 \begin{split}
       d_q U(q)&=\ell_q(B_p)+(j_q-s_q)\ell_q(p)
                                          &&(q\mid L),\\
       \sum_{r\mid L} h_r\big(\ell_q(B_r^*)+
                  j_r\ell_q(\bar\pi_r/\pi_r)\big)
          &=(k_q-ms_q)\ell_q(p)
                       &&(q\text{ direct},\ 2\in\mathbf Q_q^{\times3}).
 \end{split}                                                       \tag{2}
$$
Terms involving $\pi_r$ are omitted at inert $r$. Here $U$ is the sum of the direct Dirichlet components, $j_q$ are the very same variables selecting the opposite primes, $h_q=v_qL\bmod3$ for $q\mid L$, and $B_p,B_r^*,\pi_r$ are as in the opposite system. Thus every split opposite prime with $p$ noncubic determines its root variable uniquely from the direct components. The direct rows include every inert direct defect and force the element $B_L$ of (4) of the opposite system to be locally cubic there.

## 1. An exact identity of lifts

Work over the algebraic closure on $A$, using the real cube roots in every twisting identification. Set $\theta=1+2\omega$, $\pi=1-\omega$, $R_3=(-t^2,\theta)$, so $\pi R_3=-P$, $\bar\pi R_3=P$. Let $\iota$ denote complex conjugation. Recall the ordered lifts of [the binary block calculation](R2119-both-individual-descent-classes-from-the-ordered-binary-cover-of-the-actual-b2-blocks.md), §1,
$$
    h(T)=\frac{y(T)+\theta}{y(T)-\theta},\qquad
    \pi T_H=R_H,\qquad L_j=\sum_{H\in B_j} T_H,\qquad \pi L_j=S_j .
$$
Choose the source order giving the real value of the cube root of $(Y-1)/(Y+1)$. Then
$$
                              \iota L_0=-[\omega]L_0 .
$$
Indeed conjugation inverts the coefficients of the Möbius lift through $\theta\mapsto-\theta$ and acts by an odd binary reordering. The ratio of the conjugated ordered value to the transported one is a constant cube root of unity, equal to one by the real source choice. Thus $h(\iota T_H)=h(T_{\iota H})^{-1}=h(-[\omega]T_{\iota H})$, and applying $\pi$ to the two lifts gives the same point. The block of index zero is stable. These identities extend through the special fibers by the ordered étale lifting argument there.

By [the forced orientation](R2119-the-forced-ternary-orientation-on-the-odd-pure-cubic-unit-line.md), $Q_m$ has zero projected class. Choose a $\pi$-preimage $U_m$ rational on its twist over $M$, normalized by $\iota U_m=-[\omega]U_m$, as in [the central character construction](R2119-opposite-central-characters-and-simultaneous-local-triples-in-deep-b2.md), §1. Use the point and norm of the opposite system
$$
       Q^*=-mQ_{-m}-P,\qquad H=X-tY_1,\qquad
       X^3=(y(Q^*)+1)n/2,\qquad Y_1^3=(y(Q^*)-1)n/4 .
$$
Here the ordinate is on $A$, so it is the original twist ordinate divided by $n$. Choose $V^*$ by
$$
                \pi V^*=Q^*,\qquad h(V^*)=tY_1/X .
$$
This cube root is real, hence $\iota V^*=-[\omega]V^*$. We have
$$
                    U_m-mV^*=L_0-m[\omega]R_3 .                    \tag{3}
$$
Applying $\pi$ gives $S_0+mP$ on both sides. Their difference lies in the line of $P$, on which $\iota$ acts trivially. Yet both sides transform by $-[\omega]$ under $\iota$, using $\iota R_3=-R_3$. The difference is therefore zero.

The three relevant $\bar\pi$-divisions have Kummer differences in the line of $P$ over the fields where their arguments are rational on their respective twists. On $U_m$ the character over $M$ is the restriction of $\psi$ in the direct system. Indeed a $\bar\pi$-preimage of $U_m$ is a third of $Q_m$ and is real. Its conjugate is another such preimage because $\pi=-[\omega]\bar\pi$ and $\iota U_m=-[\omega]U_m$. The difference belongs to the constant line of $P$ and vanishes by $\iota^2=1$, so the preimage is real, hence defines the normalized rational character. On $V^*$ the character over $K$ is explicitly
$$
                    -m\chi_{B_p}-\chi_{B_L}.                        \tag{4}
$$
Here $\chi_b$ denotes the Kummer exponent of $b$. To verify (4), if $\bar\pi G=V^*$ then $\pi G=-[\omega]V^*$. Thus
$$
             h(G)^3=\frac{y(V^*)+1}{y(V^*)-1}
                         =-\omega^2\frac{\sigma H}{\sigma^2 H}.
$$
The second equality follows by solving the formula for $h(V^*)$. The cube of the lift is unaffected by the twisting convention since only the normalized ordinate occurs. As $h(G+P)=\omega h(G)$, the calculation in §3 of the opposite system now gives (4), using $B_p=\omega^m B_p^*$ and $m^2=1$.

## 2. Tracking the ordered lifts at the positive CM center

Use the center source $B_0:y^2=x^3-1$ and the block and necklace fixed by conjugation as in §5 of [the sextic unit theorem](R2119-a-fixed-sextic-unit-and-cancellation-of-the-cm-contribution-on-the-odd-pure-cubic-unit-line.md). Put
$$
        W_j^0=L_j^0-m[\omega]R_3,\qquad
                     \pi W_0^0=S_0^0+mP .
$$
Fix the ordered marks at the center by specializing the family below at $c=1$ along the real branch. In particular $\iota L_0^0=-[\omega]L_0^0$ by the same identity before specialization. The Kummer character of $\bar\pi$-division of $W_0^0$ over $K$ on the center twist is $\chi_{B_p}$ by (4) of the direct system. Indeed $\iota W_0^0=-[\omega]W_0^0$, so a $\bar\pi$-preimage is real. It is precisely a real third of $S_0^0+mP$ as used there.

For detail on the specialization put $a^3=D$ and divide the abscissa of the source of the forced orientation by $a$ and its ordinate by $\sqrt D$. The family becomes
$$
        y^2=x^3+3ca x+1-2c^3,\qquad c^3+a^3=1,
$$
with constant discriminant $-432$. Its ordered roots are $c\omega^i-\omega^{2i}a$. Use the two marked source roots
$$
               \sqrt[3]d=t^2ca,\qquad h_{\rm src}=-a/c .
$$
The first specifies the necklace and the second specifies the ordered lift with sign $Y=2c^3-1$. They give exactly the real choices at the original real parameter. All the markings extend through $a=0$ near each $c^3=1$ away from $6p$: the level structures on the smooth family are finite étale there, and generic sections over a normal base extend. For the kernels use the finite étale family of all $p$-lines. The quotient and its transferred ordered lift then specialize, as in the ordered binary block calculation. Thus the following identities on the generic marked family also hold at the center.

First replace $a$ by $\omega a$ at fixed $c$. The source isomorphism is $x\mapsto\omega^2x$, with unchanged ordinate. Both chosen roots have changed by $\omega$. The target necklace rotation is inverted by the degree $p$, and the binary change adds $P$ on the ordered lift. Therefore under this correspondence $T_H$ changes to $[\omega^{-1}]T_H+P$. At $a=0,c=1$ the source isomorphism moves the blocks by $-m$, so
$$
              L_{j-m}^0=[\omega^{-1}]L_j^0+mP,\qquad
              W_{j-m}^0=[\omega^{-1}]W_j^0 .                       \tag{5}
$$
The second equality uses $[\omega]R_3=R_3+P$.

Next replace $c$ by $\omega c$ at fixed $a$. The isomorphism is again $x\mapsto\omega^2x$, but the two chosen roots have changed by $\omega$ and $\omega^{-1}$ respectively. Thus $L$ for the corresponding block changes to $[\omega^{-1}]L-mP$, and its corrected value $L-m[\omega]R_3$ changes to $[\omega^{-1}](L-m[\omega]R_3)+mP$. These formulas refer to the marked values on the source before transport, which specify the permutations relative to the isomorphism. The signed ordinate is unchanged. The distinction between the two changes of parameter accounts for the $s_q$ terms in (2).

For every defect considered here, reduce using the selected prime in the opposite case and the baseline prime in the direct case. The residue of $c$ is still $\omega^{s_q}$ since $\sigma$ fixes $M$. The original Cartan specializes to the CM Cartan on $p$-torsion: the nontrivial projective cubic inertia acts by a CM cube root of unity and its centralizer is this Cartan. Thus the given block specializes to one of the central cube orbits. Equations (3), (5) and the change of $c$ give, for some $i$ depending on the choices,
$$
              \bar U_m-m\bar V^*=[\omega^i]\bar W_0^0+m s_qP .     \tag{6}
$$
Bars on points now denote reduction. The translation term is unchanged by the possible rotations.

## 3. Reading the same residue on both supports

We explain the local comparison of $\bar\pi$-divisions. Over each completion of $K$ in use, the CM operators are defined and $2$ is cubic. Two rational twists with the same local cube class have the same descent action on the good curve $A$ under cube-root scaling. Thus if their points reduce to the same point on $A$, their $\bar\pi$-division differences agree. Indeed over a good extension the difference of the points is formal and has unique formal $\bar\pi$-division since $q\ne3$, which descends by stability under the twisting automorphisms. The kernel is the constant line of $P$. An abscissa rotation $[\omega^i]$ has no effect on this line. For a translation by $bP$ on the twist with parameter $n_0$ representing $p^m$, the additional difference is
$$
          -b\chi_{2n_0}=-bm\chi_p
$$
by the explicit division point $R_3$ in §1.

At an opposite prime the common root selection ensures $\bar V^*=O$. Indeed $Q_{-m}$ reduces to $-mP$, so $\bar V^*$ lies in the kernel of $\pi$. Its $h$-value reduces to one by $t\equiv X/Y_1$ at the selected prime, singling out $O$. Also $[\xi]_q=m[p]_q$ for the twist of $Q_m$ by the local computation of the direct system. Applying the comparison to (6) yields
$$
                    \psi=\chi_{B_p}-s_q\chi_p
$$
over the indicated completion of $K$. Evaluating at its Frobenius gives the first line of (2), since moving the evaluation back to the baseline prime adds $j_q\ell_q(p)$ by $[\sigma B_p]=[B_p]+[p]$.

At a direct defect the point $Q_m$ reduces to $O$, so $\bar U_m=bP$ for some $b\in\mathbf F_3$. If $q$ splits in $M$, the same formal division argument gives the equality of local characters $\psi=-b\chi_{2\xi}$. On units $v$, via arithmetic local reciprocity, one has $\chi_{2\xi}(v)=-v_qD\cdot\ell_q(v)$. This is the tame formula, or follows by alternation from the value on a uniformizer for a unit radical. As $\psi(v)=-u_q(v)$, this gives $b=k_q$ by (1).

At this direct prime the class of $L$ is locally trivial by (5) of the forced orientation, so the twists of $V^*$ and $W_0^0$ have the same local cube class $m[p]$. Equation (6) reads
$$
                   \bar V^*=-m[\omega^i]\bar W_0^0+(mb-s_q)P .
$$
Using (4) in the comparison gives
$$
           -m\chi_{B_p}-\chi_{B_L}
                         =-m\chi_{B_p}-(b-ms_q)\chi_p .
$$
For an inert prime $\chi_p$ is trivial locally, so we may use $k_q=0$ regardless of $b$. Taking Frobenius and expanding $B_L$ by (3) of the opposite system yields the second line of (2).

The two sets of equations involve just the root choices already present in the opposite system and the Dirichlet components already present in the direct one. In particular the two local comparisons do not introduce further independent choices of a cubic root at an opposite prime.
