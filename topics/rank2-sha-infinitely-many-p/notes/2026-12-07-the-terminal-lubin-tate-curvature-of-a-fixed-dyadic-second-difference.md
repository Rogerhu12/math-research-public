# The three terminal coefficients of a dyadic second difference

Put $q=p^2$, $M=q-1$, $d=p-1$ for a good supersingular CM prime $p>7$ of residue degree two. Use the strict Lubin–Tate parameter with $[-p]Y=-pY+Y^q$ and the invariant differential $\eta=dY$ in the special fibre. All formulas below concern reduction of integral germs. For any such germ $U$ regular at $O$, put $u_n=[Y^n]U$. If $T_aU(P)=U([a]P)$ for a CM integer $a$ prime to $p$, the formal logarithm starts $\ell(Y)=Y+(p^q-p)^{-1}Y^q+\cdots$. Thus
$$
 [a]Y=aY+\alpha_aY^q+\cdots,\qquad
 \alpha_a/a=(1-a^M)/(p^q-p)\equiv(a^M-1)/p\bmod p .
$$
The Teichmüller symmetry gives only powers $1+jM$ in this endomorphism. The triple $(u_d,u_{d+M},u_{d+2M})$ is consequently stable under $T_a$ even when all the other coefficients of $U$ are present. Its three diagonal entries reduce to $a^d$, and the transition from entry $j$ to $j+1$ has coefficient $(d+jM)a^{d+jM}\alpha_a/a$ for $j=0,1$. For $a=2$ the diagonal of $T_2-I$ vanishes. Squaring its three-by-three matrix therefore uses precisely the two successive transitions. In particular, with $q_p(2)=(2^{p-1}-1)/p$,
$$
 [Y^{2q+p-3}]\big(U([4]P)-2U([2]P)+U(P)\big)
       =2q_p(2)^2 u_{p-1}\quad\bmod p .                           \tag{1}
$$
The second superdiagonal of the individual endomorphism, and both higher coefficients of the input, have dropped out of the square. The factor $(2^M-1)/p$ equals $q_p(2)$ after reduction because $M=(p+1)(p-1)$. [Bachmann's preprint](https://www.henrikbachmann.com/publications.html) proves infinitude of base-two non-Wieferich primes without an imposed inertness condition in a given quadratic field.

## Fixed tame sources with nonzero lower coefficient

On $E:y^2=x^3+1$ take $\eta=dx/(2y)$, and choose a finite nonempty set $\mathcal S$ of nonzero tame torsion points, stable under negation, with fixed weights $w_{-T}=w_T$ and $\sum_Tw_T\ne0$. Set $U=\sum_Tw_Tx(P-T)$. Exclude the finitely many denominators, bad reductions and zeros of that last algebraic sum. The same construction of $U$ works on any fixed CM short model having the indicated strict parameter. In the special fibre the Cartier transform $C(x\eta)$ is a nonzero holomorphic multiple of $\eta$. Here is a proof including its nonvanishing. The principal part $Y^{-p}$ occurs as the only pole of a rational function: the Frobenius on $H^1(E,\mathcal O_E)$ is zero, so the principal-part obstruction of the $p$th power of $Y^{-1}$ vanishes. The derivative of this function is regular and nonzero, as otherwise its $p$th root would have a single simple pole. Normalize it to $S_p$ with $dS_p=\eta$ and odd parity. Then $S_p=C_p Y^{-p}+Y+\text{positive powers of }Y^p$ with $C_p\ne0$. Since $S_px\eta$ has its only pole at $O$ and $x=Y^{-2}+O(1)$, its residue gives $C_p[Y^{p-1}]x=-1$. The only pole of $x\eta$ has order two with zero residue, hence $C(x\eta)$ is everywhere regular. Cartier commutes with translations and they fix $\eta$. It follows that $[Y^{p-1}]U=-\sum_Tw_T/C_p$. Thus (1) gives a nonzero terminal readout at every applicable non-Wieferich prime. For the specific 37-conductor setup the same matrix computation applies to $U\eta=C\mathcal L_5$, for which the lower coefficient is $c_5^p$ by $C^2\mathcal L_5=\mathcal L_5$. The latter is a different, third-kind choice of $U$.

There is also a split-dyadic quadratic projector on the maximal-order CM curve with $K=\mathbb Q(\sqrt{-7})$. Take $\lambda=(1+\sqrt{-7})/2$ and let $Q_1,Q_2$ be the nonzero points of $E[\lambda],E[\bar\lambda]$. Use all six nonzero $E[\sqrt{-7}]$ marks with weight one. Each norm-two map permutes them, and comparison of the double-pole principal parts gives $(1+\tau_{Q_1}^*)U=\lambda^2T_\lambda U+\mathrm{const}$ and its conjugate. Since $\lambda$ acts identically on $Q_2$, the complete two-translation difference equals $(2-\lambda^2T_\lambda)(2-\bar\lambda^2T_{\bar\lambda})U$ up to a constant. At an inert $p$ one has $\lambda^{p+1}=2\bmod p$. Both matrices have zero diagonal; their product in the last window reads
$$
 8\,N_{\mathbb F_q/\mathbb F_p}\!\left((\lambda^M-1)/p\bmod p\right)u_d .
$$
The trace of the displayed element of $\mathbb F_q$ equals $(2^M-1)/p\bmod p$ by multiplication of the two conjugate units. This makes the terminal readout nonzero whenever $q_p(2)\ne0$ at that inert prime.

## The complete differential and its primitive residues

Return to $E:y^2=x^3+1$. The second difference in (1) is the derivative of the following fixed elliptic function $J$:
$$
 \Xi(z)=\sum_{T\in\mathcal S}w_T\zeta(z-T),\qquad
 J(P)=-\tfrac14\Xi(4z)+\Xi(2z)-\Xi(z)+\mathrm{const}.
$$
The three quasi-periods sum to zero. Choose the unique constant making $J$ odd; the elliptic function is then algebraic over the field of the marks and weights by its algebraic principal parts and this normalization. For every finite mark $Q$, write $w_Q=0$ when $Q\notin\mathcal S$. The residue of $J\eta$ there is
$$
 r_Q=-w_{4Q}/16+w_{2Q}/2-w_Q.                                    \tag{2}
$$
As $J'(O)=0$, $\operatorname{ord}_O J\ge3$. At the original good inert primes, use the [single-pole primitive and its marked value](2026-12-07-rational-primitive-for-the-inert-plus-four-coefficients.md), $S_p(Q)=C_p a_Q^p$, where $a_Q=E_1^*(Q)$ in the fixed Néron frame. The indicated normalization can equally be fixed by matching the coefficient of $Y^{-p}$. The exact identity $d(S_p^2J)=S_p^2dJ+2S_pJ\eta$ gives
$$
 C(S_p^2dJ)=-2C(S_pJ\eta).
$$
The latter Cartier transform has only simple poles, with residues $(C_p a_Q^p r_Q)^{1/p}$. At $O$ the input has pole order at most $p-3$, so only a simple pole could survive, and its residue is zero by odd pullback parity of the differential. If $\mathcal S,w$ are invariant under $\mu_6$, the input has character $\nu$, the output has character $\nu^{-1}$, and holomorphic differentials have character $\nu$. Hence the normalized output is uniquely determined by its complete list of residues. For general even weights a holomorphic component is possible. All the local identities below only use residues.

If $w$ is constant on each primitive unit orbit, the same holds for $r_Q$, by (2). The Fourier coefficient of $a_Q r_Q^{1/p}$ on such an orbit at the inverse of an original CM residue character is consequently a multiple of the central sum $\sum_Qw_{\rm CM}(Q)a_Q$. The equality with the corresponding incomplete central Hecke value is the weight-one torsion-zeta formula; changing the primitive conductor to a multiple inserts the usual imprimitive Euler factors. In particular a zero native central value stays zero on its induced orbit. Replacing $w$ by a nontrivial even character can move this angular projection. At the same time its average on the input is zero and it contributes zero to the right hand side of (1).

There is a separate full-function obstruction for *every* choice of the weights. Pick $T$ with $w_T\ne0$ and maximum order $2^a$ of its dyadic component. Choose $Q$ with $4Q=T$ and dyadic component of order exactly $2^{a+2}$. Then $2Q,Q\notin\mathcal S$ and $r_Q=-w_T/16$. Choose a positive rational integer $n$ equal to one at the odd torsion exponents under consideration and modulo three, and $n\equiv1+2^{a+1}\bmod 2^{a+2}$. This can also be done coprime to all finitely many conductor primes. Then $nQ=Q+D$ for a nonzero two-torsion point $D$, and $r_{nQ}=r_Q$. Every Hecke character of a rational CM elliptic curve over this fixed $K$ has $\psi((n))/n=\chi_K(n)=1$. At a good split rational prime this follows from the determinant on its two degree-one factors; at a good inert prime its Euler factor gives $\psi((\ell))=-\ell$. Complete primitive residue masks, their inverses and imprimitive extensions all have equal coefficients at $Q$ and $nQ$; rational multiplication preserves every primitive support. Yet $a_D=0$ and the zeta addition formula gives
$$
 a_{nQ}-a_Q=\frac{y_Q}{x_Q-x_D}\ne0 .
$$
The point $Q$ has order divisible by four, hence neither the numerator nor the denominator vanishes. The difference stays nonzero after removing finitely many primes. Accordingly the complete residue array of $C(S_pJ\eta)$ cannot be a linear combination of these native rational-curve residue arrays, even with arbitrary algebraic coefficients. This test is on the full marked differential. It leaves open a possible identity after the single ordinary or signed coefficient functional. Also $S_p^2$ changes the coefficient extraction in (1); the Cartier identity alone does not identify the native Sha criterion with (1).

## The same single terminal coefficient after one Cartier transform

There is an exact lower-degree readout which does keep the correction from multiplication by $S_p^2$. Put $V=(S_p-Y)^{1/p}$ on the original strict disk, so $V$ has a simple pole there. Then
$$
 \left([Y^{2q+p-3}]\,dJ/\eta\right)^{1/p}
 =-2[Y^{2p}]\frac{C(S_pJ\eta)-V C(J\eta)}{\eta}.                 \tag{3}
$$
Indeed $C(YdJ)=-C(J\eta)$ by $d(YJ)$, while $C(dJ)=0$. Expanding $C((Y+V^p)^2dJ)$ and using $d(S_p^2J)$ gives $C(Y^2dJ)=-2(C(S_pJ\eta)-V C(J\eta))$. The Cartier exponent on the left is $p(2p)+p-1-2=2q+p-3$. Both transformed differentials in (3) have only their indicated fixed tame simple poles. If the original weights are $\mu_6$-invariant, $J\eta$ is invariant, so $C(J\eta)$ has this same character and has no holomorphic ambiguity. For rational weights, it equals $J\eta$ in this case by its residues. For a fixed residue-field Frobenius action on the weights, either differential is determined by the marked residues described above and its character. The extra Laurent series $V$ remains in the single-coefficient formula. In particular its product cannot be replaced by one scalar coefficient at a mark.

The displayed comparison uses an even residue array $r_Q$ in the lower differential, since the fixed primitive $J$ is odd. In the two conductor-$37$ arithmetic tests the original arrays of residues change sign under $Q\mapsto-Q$. This parity and the correction in (3) both have to be accounted for in any comparison with an original mixed coefficient.