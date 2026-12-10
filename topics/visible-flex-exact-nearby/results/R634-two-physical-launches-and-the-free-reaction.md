# The two full physical launch maps and the forced meridian with a free reaction

**R634, proved.** Keep the R607 linearization in the [actual point theorem](R634-the-actual-physical-point-matrix-at-both-turns.md). Write $J:X\to Y$ in material Riesz coordinates, $T:X\to\mathbb R^{357}$ for the southern read (including both parameters), $B^*:Y\to\mathbb R^{357}$ for the northern read (including both gauges), $C=TJ^{-1}B$. Then
$$
 X_S=J^{-1}BC^{-1},\qquad Y_N=J^{-*}T^*C^{-*},\qquad
 \max(\|X_S\|,\|Y_N\|)<5\,195\,000 .
$$
Moreover
$$
 G_0=J^{-1}-X_S T J^{-1},\qquad \|G_0\|<4.167\,10^9 .
$$
Thus for $Jx=f+Bp$, $Tx=h$ with free $p$, one has $x=G_0 f+X_S h$ and $p=C^{-1}h-Y_N^* f$. This is a statement about the full radial meridians, not an extension estimate from the trace space to arbitrary functions. One needs the actual equations for it.

## An internal shift with unchanged endpoint sources

Use the same lower comparison, now for
$$
 H=\begin{pmatrix}0&J^*\\ J&0\end{pmatrix},\qquad
 V=2^{-1/2}\operatorname{diag}(-T^*,B),\qquad
 D(t)=-V^*(H-tI)^{-1}V.
$$
We claim that on a fixed 357-plane, for $0\le t\le \sigma=2.4\,10^{-10}$,
$$
 D(t)>.00007722 I .
$$
In [the interior read](R634-the-interior-P6-read-of-the-complete-material-inverse.md) the joint retained coupling error was bounded by a field price $4.79154174\,10^{-10}$ and a passive price $10^{-9}$. Use instead $5\,10^{-12}$ and $10^{-7}$, with larger product, so the same Young bound holds. The new available shift, by [R606](R606-a-continuous-355-mode-inverse-at-the-cauchy-matched-material-lock.md) and [R608](R608-the-complete-355-mode-meridional-inverse-at-the-explicit-cauchy-matched-rotation-lock.md), exceeds $\sigma$ since
$$
 .49\,[\min(1.3\,10^{-9}-3\,10^{-10}-1.024\,10^{-12},
 1.003\,10^{-7}-9\,10^{-8}-6.066\,10^{-12})
 -3\,10^{-11}-5\,10^{-12}]-2.253431\,10^{-10}-4\,10^{-15}
 >2.47\,10^{-10}.
$$
This shift before the ordinary perturbation is smaller than the original R606 shift; in particular the zero-end derivative coercivity still exceeds .0998. The parameter reserves $2\,10^{-8}$ in the point theorem cover twice the pre-perturbation shift. The same complementary debit .00076 therefore applies. The active count agrees throughout, by the R606 signed comparison and the R608 gap. The lower positive space in the interior theorem now gives $.00083732419-.00076-10^{-7}>.00007722$, as claimed.

## Recovering the fields without multiplying inverse bounds

$D(0)=\tfrac12\left(\begin{smallmatrix}0&C\\C^*&0\end{smallmatrix}\right)$ has 357 negative eigenvalues. Since $D'(t)=-V^*(H-tI)^{-2}V\preceq0$, all of them remain negative. The positive plane proved above thus gives invertibility and $D(t)^{-1}\preceq(.00007722)^{-1} I$.

Put $L=\left(\begin{smallmatrix}H&V\\V^*&0\end{smallmatrix}\right)$, with coordinate injections $i$ for the active variables and $j$ for the passive ones. The operator $L-tii^*$ is invertible on this interval by Schur elimination. Flipping the sign of the second active and **first** passive factors conjugates $L$ to $-L$ and fixes $ii^*$. This gives the same invertibility for negative $t$. With $K=i^*L^{-1}i$, the factorization through $L$ implies $I-tK$ is invertible for $|t|\le\sigma$ (equivalently use $I-AB$ and $I-BA$). Hence $\|K\|<1/\sigma$ by self-adjointness. Direct block inversion gives
$$
 K=\begin{pmatrix}0&G_0\\G_0^*&0\end{pmatrix},\qquad
 Z=i^*L^{-1}j,\qquad
 Z(b,d)=\sqrt2(-X_S b,Y_N d).
$$
The passive inverse is
$$
 D(t)^{-1}=D(0)^{-1}+t Z^*(I-tK)^{-1}Z .
$$
On either single passive factor the first term has zero quadratic form, and $Z$ maps that factor into a single active factor. Odd powers of $K$ therefore have zero pairing there. The convergent even powers are nonnegative. Taking $t=\sigma$ on each factor bounds both squared launch norms by $1/(2\sigma\cdot .00007722)$ and proves the assertions. These are not bounds on a shot including the missing angular orders.
