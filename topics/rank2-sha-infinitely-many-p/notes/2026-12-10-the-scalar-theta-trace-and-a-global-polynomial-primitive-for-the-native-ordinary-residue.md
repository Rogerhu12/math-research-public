# The scalar theta trace and a global polynomial primitive for the native ordinary residue

Let $d=90$, $E=E_1:y^2=x^3+1$, $\omega=dx/(2y)$ and $f=P_{225}(x^3)$, with the complete polynomial and arithmetic target $E_{225}$ of [the degree-fourteen section](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). We use the full split ray on which the actual generator $\pi$ inducing Frobenius on $E$ satisfies $\pi\equiv \bar\pi\equiv1\bmod 2d\mathcal O_K$. We take $p=6k+1>110$, $\pi\bar\pi=p$, $H=\bar\pi\bmod\pi=d_k\bmod p$, and $d_k=\binom{-1/2}{k}$. The coordinate on the double cover is $w=x^{-1/2}$ with $Y^2=1+w^6$, $y=-Y/w^3$, $t=w^6$ and $\tau=-x/y=w/Y$. The chart at the marked origin uses $Y=+1$. We work in the residue field $\mathbf F_p$ after specifying the characteristic-zero scalar.

## The full action on the fixed old theta space

For $L=\mathcal O_E(d[O])$ consider the actual operator
$$
             A_\pi=\operatorname{Tr}_{[\pi]}[\bar\pi]^*
                              \quad\text{on }H^0(E,L),
$$
using the common rigidified line of the two pullbacks. It satisfies
$$
               A_\pi=\varepsilon_\pi\,\pi\,\mathrm{Id},
                     \qquad\varepsilon_\pi\in\mu_6.                  \tag{1}
$$
In particular its action on $f$ is known up to a sixth root of unity. We retain this unit in the primitive below.

Here is the effect of the full ray on central lifts, not just the permutation of $d$-torsion. In the complex sigma frame let $\Lambda$ be the period lattice and $A_\Lambda=\mathrm{area}(\Lambda)/\pi_{\mathbf R}$. On degree-$D$ sections use the translation
$$
 T_v^{(D)}s(z)=
 \exp\!\left(-D(\bar v z+|v|^2/2)/A_\Lambda\right)s(z+v)
 \qquad(v\in D^{-1}\Lambda).
$$
For even $D$ adding an element of $2\Lambda$ to $v$ leaves this operator unchanged, by sigma automorphy and integrality of the alternating form $D\,\mathrm{Im}(\bar v\ell)/(\pi_{\mathbf R}A_\Lambda)$ for $\ell\in\Lambda$. Pullback $S_\beta s(z)=s(\beta z)$ satisfies $T_v^{(Dp)}S_\beta=S_\beta T_{\beta v}^{(D)}$ for $N\beta=p$ whenever the translations are defined. The pullback of the trace defining $A_\pi$ is the sum of the descent lifts $T_a^{(dp)}S_{\bar\pi}$ on $a\in\pi^{-1}\Lambda/\Lambda$. At these $a$, $T_{\pi a}^{(d)}$ is the identity. The descent lifts therefore fix the pullback by $[\pi]$ and do not depend on the choices of $a$; indeed $pa\in\Lambda$ and $d$ is even, so changing $a$ by a period adds the trivial sign. For $v\in d^{-1}\Lambda$, $T_v^{(dp)}$ commutes with all those descent lifts: the exponent of their commutator pairing is $dp E(v,a)=d E(\pi v,\pi a)\in\mathbf Z$ for the normalized symplectic form $E$. By the full ray $\pi v-v,\bar\pi v-v\in2\Lambda$. These facts show that $A_\pi$ commutes with every $T_v^{(d)}$. The degree-$d$ theta representation is irreducible; for example in a symplectic theta basis one generator has $d$ distinct characters and the other cyclically permutes their lines. Hence $A_\pi$ is scalar, in $K$ since the curve, rigidified comparison and both isogenies descend to $K$.

Conjugation exchanges $A_\pi$ and $A_{\bar\pi}$. Their product is $p\,\mathrm{Id}$ by the perfect commutator pairing between the complementary two kernels on $L^p$, as in [the étale-cover calculation, (9)](2026-12-10-the-etale-cover-for-the-native-sigma-germ-and-one-marked-residue-for-the-ordinary-test.md). The scalar of $A_\pi/\pi$ consequently has complex absolute value one. It is also an algebraic integer. At each finite place pass if needed to a finite extension providing good reduction of this CM curve. Both isogenies extend. For degree $d$ even, on the resulting elliptic model each $\beta^*L$ is isomorphic to $L^{N\beta}$ after rigidification. Indeed the symmetric line gives the same polarization; the possible symmetric two-torsion discrepancy is killed by the even degree, or one may use $L=(\mathcal O(2[O]))^{d/2}$ and the kernel-sum divisor formula. The line comparison between the two equal-norm pullbacks is integral: on a good model the difference is fiberwise trivial, comes from the base, and its pullback by the origin identifies the two identical origin fibers. This also shows that a change of Néron scale in passing to good reduction has no effect on that comparison. The finite-flat trace on functions divided by $\pi$ is the integral trace on relative dualizing differentials in the common invariant frame, since $[\pi]^*\omega=\pi\omega$. The projection formula gives this assertion with the stated line twist. Thus the scalar of $A_\pi/\pi$ is integral also at the place dividing $\pi$, and its integrality descends from each good-reduction extension. The units of the imaginary quadratic field $K$ of absolute value one that are algebraic integers are $\mu_6$. This proves (1).

Identify the special fiber of $[\pi]$ with relative Frobenius and let $V=[\bar\pi]:E'\to E$ be the étale Verschiebung, with $E'=E$ in this $\mathbf F_p$ model. Use $\omega'$ in the identical Néron scale on $E'$, so $V^*\omega=H\omega'$. Let $\psi$ be the reduction of the CM division function $\sigma(\bar\pi z)/\sigma(z)^p$; its leading coefficient is $H$ on $E'$. In the rational function frame the two pullbacks are multiplication by their respective division functions to the $d$th power followed by composition. The connected division function to the $d$th power reduces to one, as in [the common numerator and denominator calculation, (2)](2026-12-10-both-coordinates-of-the-canonical-cm-frobenius-and-the-native-ordinary-residue.md). In this convention (1) says for the complete Cartier operator $\mathcal C$
$$
                  \mathcal C\big(\psi^d(f\circ V)\omega'\big)
                         =\bar\varepsilon_\pi f\,\omega.              \tag{2}
$$
Here and below $\bar\varepsilon_\pi$ means the residue of that sixth root, not complex conjugation. All coefficients are in $\mathbf F_p$, so the identifications between the coefficients of the relative and absolute Cartier operators are the identity.

## A global primitive in the affine coordinate ring

On $E'$ consider the differential
$$
 \left(\psi^d(f\circ V)-\frac{\bar\varepsilon_\pi}{H}f^p\right)\omega'
                              =dF.                                   \tag{3}
$$
Such an $F$ exists as a polynomial in the affine coordinates. Indeed $\mathcal C(f^p\omega')=H f\omega$, so (2) kills the complete left side of (3). The expression is regular off $O'$: at every other point of the kernel of $V$ the zero of $\psi^d$ absorbs the pole of order 84 of $f\circ V$. On the smooth affine $E'\setminus\{O'\}$ the kernel of Cartier on global differentials is the image of the global derivation, by the Cartier exact sequence pushed through Frobenius and vanishing of higher coherent cohomology on an affine curve. Project an initial primitive to rotation weight one; $6$ is invertible. Then $F=x y F_0(x^3)$. The only possible pole of the left side of (3) has order at most $d(p-1)+84=90p-6$. A pole of $F$ of larger order than $90p-7$ must have order divisible by $p$. Its $p$th root pole order is then at least 90. One may remove the top term using a $p$th power of a polynomial with that pole order and the same rotation weight. More explicitly the basis terms are $x^{3j+1}y$ with pole orders $6j+5$; if $p\mid(6j+5)$ then $(6j+5)/p$ is again $5\bmod6$ and is realized by the same family. Descending on $j$ one may require zero coefficient at all of these divisible pole orders. This gives a unique primitive in this convention, with
$$
                       \operatorname{pole}_{O'}F\le90p-7.
$$
For an explicit coefficient recurrence, if the scalar on the left of (3) is $\sum a_jx^{3j}$ and $F=\sum b_jx^{3j+1}y$, then $a_j=(6j+2)b_j+(6j-1)b_{j-1}$ with $b_{-1}=0$. This follows from $D_E x=2y$ and $D_E y=3x^2$.

For $V^*w$ near $O'$ the principal coefficient in the upper additive parameter is $H$. Thus the normalization of $s_*=c\,\tau^p\psi$ with $s_*/w=1$ at the marked origin gives $c=H^{-1}$. In expressions on the fiber product with the double cover, $w,\tau,Y$ are pulled back from the base. Put
$$
 G=c^d H (\tau^d/w)^p F .
$$
The differential $\Lambda=C_*dw/w^p$ of the native residue calculation now has the decomposition
$$
                \Lambda=dG+c^d\bar\varepsilon_\pi
                                (\tau^d f/w)^p\omega'.               \tag{4}
$$
This is (3) multiplied by the $p$th-power coefficient from [the étale-cover calculation, (10)](2026-12-10-the-etale-cover-for-the-native-sigma-germ-and-one-marked-residue-for-the-ordinary-test.md). At its distinguished origin the second term has a zero of order $5p$, since $d-1-84=5$. The pole order of $G$ there is at most $p-7$.

## Removing the Witt polynomial from the complete local reading

Use the polynomials $Q,\kappa$ of the common-coordinate calculation and put $Q_c=Q+\kappa t^k$, $B_c=Y^{-p}Q_c$, $J(B)=\sum_{i=1}^k(-1)^{i-1}(B-1)^i/i$. At the positive marked origin the original $y_p$ is the residue of
$$
             \Lambda\left(B_cw^{-(p-1)}-HJ(B_c)\right).
$$
This is the same native test, because replacing $Q$ by $Q_c$ leaves it unchanged by $C_k=C_0=0\bmod p$. The correction term of (4) contributes zero. Integration by parts on $dG$ permits replacing $dJ(B_c)$ by $dB_c/B_c$: the difference has order at least $6k+5$ since $B_c=1+O(w^6)$, while $G$ has pole order at most $p-7$. We obtain
$$
       y_p=-\operatorname{res}_{O',+} G
             \left(Y^{-p}d(t^{-k}Q_c)-H\,d\log Q_c\right).            \tag{5}
$$
In particular the logarithm in this formula is a rational logarithmic differential. The other differential is explicit as $d(t^{-k}Q_c)=(\xi^p-H\xi)\omega$ for $\xi=-y/x=Y/w$.

One can take the entire field trace of (5), keeping the finite angular factors. Write
$$
             \operatorname{Tr}_V F=x y B_0(x^3),\qquad \deg B_0\le15p-2 .
$$
The trace has only a pole at $O$ and has the same rotation weight. In fact the displayed degree bound is attained. In the local upper coordinate $u$ at $O'$, the left side of (3) starts with $35H^6u^{6-90p}du$, whereas the subtracted term has pole order only $84p$. The primitive starts with $5H^6u^{7-90p}$. In the base coordinate $w=Hu+\cdots$ this coefficient becomes $5H^{90p-1}=5H^{89}$; the other kernel lifts are regular. Since $xy$ starts with $-w^{-5}$, the leading coefficient of $B_0$ is exactly $-5H^{89}$. In particular neither the primitive nor its complete trace disappears. Multiply the differential in (5) by $e_+=(1+Y^p)/2$. Its residue at the distinguished positive origin is unchanged, since $e_+-1$ vanishes there to order at least $6p$. At the negative origin the same zero of $e_+$ kills the whole pole; above every non-origin kernel lift $F$ is regular and $(\tau^d/w)^p$ vanishes to order $89p$. Thus the sum above $t=0$ still gives exactly (5). Now $xy=-Yw^{-5}$ and $(\tau^d/w)^p=w^{89p}/Y^{90p}$. In the first term of (5) the two $Y$-signs retain $Y^{1-91p}$, while in the second they retain $Y^{1-89p}$. The other terms are odd and their sign sums vanish. All six $w$-rotations agree. Taking residues after the full trace gives
$$
 y_p=6 c^d H\operatorname{res}_{t=0}
 t^{(89p-5)/6}B_0(1/t)
 \left\{(1+t)^{(1-91p)/2}\,d(t^{-k}Q_c)
       -H(1+t)^{(1-89p)/2}\,d\log Q_c\right\}.                      \tag{6}
$$
This has no truncated exponential or truncated logarithm. The polynomial primitive and its trace in (3) and (6) still depend on $p$.

For example the genuine extra logarithmic locations in (6) have a direct description. $Q_c$ has degree $3k$, constant one and a root at $-1$ by the canonical division-function normalization. It satisfies
$$
        6t Q_c'+Q_c=(1+t)^{3k}-Ht^k .                              \tag{7}
$$
The root at $-1$ is simple. At every other nonzero root of multiplicity $m$, $m<p$ and the right side of (7) has multiplicity $m-1$ when $m\ge2$. Away from $0,-1$ that right side is $t^k(((1+t)^3/t)^k-H)$. Its only possible multiple root is $t=1/2$, of multiplicity at most two by differentiation. Thus among the remaining $3k-1$ roots counted with multiplicity each has multiplicity at most two, apart from the possible triple root at $1/2$. In particular the support of $d\log Q_c$ outside $-1$ grows with $p$. At such a root $\alpha$, (6) has the potential simple-pole contribution from the second term proportional to
$$
 \operatorname{mult}_{\alpha}(Q_c)\,
   \alpha^{(89p-5)/6}(1+\alpha)^{(1-89p)/2}B_0(1/\alpha).
$$
These are the zeros of the divided canonical Frobenius of $x$ away from its divisor. Evaluation of (6) by the global residue theorem must keep these weights as well as the residues at the other poles. Neither the number of locations nor the fixed old torsion values of the leading Frobenius scalars determine whether their total vanishes. A nonzero (6) implies finiteness of the whole usual primary group of $E_{225}$ at this prime. A result giving infinitely many such primes is still open.
