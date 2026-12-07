# The two nontrivial cubic translations of the fixed Coleman dilogarithm

Let $E:y^2=x^3+1$, $\eta=dx/(2y)$, $D=d/\eta$, $\delta=\sqrt{-3}$, $\omega=(-1+\delta)/2$, and $R=(0,1)$. Thus $E[\delta]=\{O,R,-R\}$. Work at a good prime $p>3$ with the canonical Coleman continuation of [Bannai–Furusho–Kobayashi, Definition 4.10, Lemma 4.12, Theorem 1.2 and Corollary 5.5](https://arxiv.org/abs/0807.4007). The sign convention is $D E^{\rm col}_{m,1}=-E^{\rm col}_{m-1,1}$ for $m>0$. Put $H=E^{\rm col}_{1,1}$, $J=E^{\rm col}_{2,1}$, and $A=E^{\rm col}_{0,1}$. Write $\tau_R^*F(P)=F(P+R)$.

The torsion value $A(R)=A(-R)=0$ follows from the order-three automorphism fixing $R$ and the nontrivial weight of $A$. The zeta addition formula, with its linear completion terms included, gives
$$
 A(P\pm R)=A(P)+\frac{y(P)\mp1}{x(P)},\qquad
 x(P\pm R)=\frac{2(1\mp y(P))}{x(P)^2}.                        \tag{1}
$$
In particular $D(H(P+R)+H(P-R)-2H(P))=-D\log_p x(P)$ and $D(H(P+R)-H(P-R))=2/x(P)$. For the second expression a primitive is $\frac13\log_p((y-1)/(y+1))$. Its constant is zero by evaluation at the tangential origin, where this ratio tends to one and $H(R)=H(-R)$. For the first expression the normalized theta function has linear term $z$ in the logarithmic coordinate, so $H(P)=-\log_p z-\frac1{12}\log_p\Delta+o(1)$, with $\Delta=-432$ for $\eta$. The $\delta$ distribution of $H$ gives $2H(R)=-\log_p\delta$ on passing to this same origin. Hence
$$
 H(P+R)+H(P-R)-2H(P)=-\log_p x(P)+\tfrac23\log_p2.              \tag{2}
$$
These identities are Coleman identities. Their differences with the indicated primitives have zero differential and one fixed constant, by analytic continuation. The local differentiations alone would leave that constant undetermined.

Set $t=(1-y)/2$, choose $2^{1/3}$, and put $U=-x/2^{2/3}$. Then $U^3=t(1-t)$ and $\eta=-2^{-1/3}dt/(3U^2)$. Keep the two translations separately. Equations (1) and (2) give the exact pair
$$
 H(P+R)-H(P)=-\tfrac13\log_p(1-t),\qquad
 H(P-R)-H(P)=-\tfrac13\log_p t.                                  \tag{3}
$$
In particular the scaling in $x=-2^{2/3}U$ has used the entire constant in (2). Choose $k=1,2$ and set $\Pi_k=(1+\omega^{-k}\tau_R^*+\omega^k\tau_{-R}^*)/3$. It follows that
$$
 \Pi_k H=-\frac{\omega^k\log_p t+\omega^{-k}\log_p(1-t)}9,\qquad
 d(\Pi_k J)=-\frac{\omega^k\log_p t+\omega^{-k}\log_p(1-t)}
 {27\,2^{1/3}U^2}\,dt .                                          \tag{4}
$$
Thus the two projected primitives are parameter derivatives of the incomplete beta differential $t^{-2/3}(1-t)^{-2/3}dt$ on the indicated cubic cover. Both terms in (4) are prescribed, including their phases. The integration constant in the differential description is fixed by choosing the tangential value zero at $O$: $J$ has a local $z\log_p z$ term there, its constant vanishes by the nontrivial cubic weight, and likewise $J(R)=J(-R)=0$. At a given torsion point (4) uses the fixed Coleman continuation from that tangential base.

The deck translations give $t(P+R)=1/(1-t)$ and $t(P-R)=1-1/t$. The duplication formula gives
$$
 t([2]P)=\frac{(1+t)^3(1-t)}{(1-2t)^3},\qquad
 1-t([2]P)=-\frac{t(2-t)^3}{(1-2t)^3}.
$$
These rational identities follow on substituting the chord formula in $(1-y)/2$ and continue across all removable singularities.

For a primitive conductor with $\delta$-part $\delta^4$, the order-three group $1+\delta^3\mathcal O_K\bmod\delta^4$ acts on each fixed prior residue class by the three translations in (3), up to exchanging $R$ and $-R$. CRT allows its dyadic component to be fixed. Indeed its displacement at any primitive mark generates $E[\delta]$. A character primitive at $\delta^4$ is nontrivial on that group. The possible inverse and direct phases are exactly the two choices of $k$ above. This includes the marking pattern of the sextic twist $y^2=x^3+24$, whose conductor is $2^6 3^5$, giving Hecke conductor $8\delta^4$ by the CM conductor formula. At primes above $2$, on the good model $Y=(y-1)/2,\ X=x/2^{2/3}$ one has $Y(Y+1)=X^3$. On a torsion mark with primitive $\delta^4$-component and arbitrary $2$-power component, the odd component has order nine and retains order nine under reduction. The reduction is finite and has odd part of order nine, whereas $X=0$ gives a point of order three. Thus $t=-Y$ and $1-t=1+Y$ are units at all the primes above $2$. Formula (4) keeps these unit logarithms and the ensuing elliptic integral. It supplies neither an isolated $\log_p2$ in the primitive cubic mode nor a nonvanishing theorem for the full marked sum or its reduction.

The [degree-two marked Coleman calculation](2026-12-07-the-surviving-linear-lame-term-as-one-fixed-elliptic-dilogarithm-sum.md) uses a different conductor. The present identities for the function $J$ hold before either choice of the remaining tame marks.