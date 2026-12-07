# Finite interpolation at the 17-torsion points and the full isogeny return

On $E_1:y^2=x^3+1$ take $H=\sigma^2x$, $\gamma=(7+\sqrt{-3})/2$, and $\Delta H(z)=H(\gamma z)-H(\bar\gamma z)$. The degree-34 native source has the exact identity $-336\sqrt{-3}\,S=H(2z)\Delta H(z)$. The additive inverse of the factor $H(2z)$ exists in the integral Amice algebra because its constant coefficient is one. On the original principal unit disk the Mellin transform of $\Delta H$ is $(\langle\gamma\rangle^s-\langle\bar\gamma\rangle^s)M_H(s)$. Its first derivative is nonzero on the strong split ray, since $H$ has unit mass $1-1/\bar\pi$ and $\gamma/\bar\gamma$ has infinite order. The inverse section has degree 26.

For odd $m$ prime to $17p$ put
$$
 d_m=(17m^2-13)/4,\qquad F_m(z)=H(2z)^{d_m}\Delta H(z).
$$
Its degree is $34m^2$. Choose strong-ray split $p>17$ such that $13/17$ is a square in $\mathbb Q_p$ and put $v^2=13/17$. The following calculation treats the finite magnetic averages and the degree return separately.

## The finite torsion calculation

Write $U_T^N G(z)=e^{-N\eta_T(z+T/2)}G(z+T)$ for symmetric magnetic translation in the indicated lift. For a fixed set of lifts of $T\in E[17]$,
$$
U_T^{34m^2} F_m(z)=H_{2T}(2z)^{d_m}
 \bigl(H_{\gamma T}(\gamma z)-H_{\bar\gamma T}(\bar\gamma z)\bigr),
\qquad H_X=U_X^2H .
\tag{1}
$$
The exponents add since $8d_m+26=34m^2$. Fix the nonzero constants $A_T=H_{2T}(0)$, with $A_O=1$. The zeros of $H$ have order-three support. All constants here are algebraic: $H_X(0)$ is the value at $O$ of $U_{X/17}^{578}[17]^*H$, using the compatible lifts in the period lattice. On the 17-primary theta group the symmetric odd-order lift is algebraic. Indeed, among lifts the condition $\iota g\iota^{-1}=g^{-1}$ for inversion selects two differing by sign; the odd-order condition selects one. Changing a period representative can introduce a root of unity and the chosen representatives stay fixed throughout. The normalized $H_X(z)/H_X(0)$ is algebraic in the elliptic frame and defines bounded ordinary measures away from a finite set, by raising to the seventeenth power as in the [degree-seventeen rotation](2026-12-07-the-degree-seventeen-rotation-of-two-rank-zero-theta-sections.md).

Every $A_T$ with $T\ne O$ has infinite multiplicative order. At the inert good prime 17 the curve is supersingular. The distinguished polynomial of $[17](t)/t$ has degree $17^2-1$, all its lower coefficients in the maximal ideal, and constant coefficient of valuation one. The entire nonzero 17-torsion is consequently one Galois orbit over the unramified local CM field. Its symmetric theta values are conjugate up to roots of unity, since different 17-division lifts differ by a deck translation on $[17]^*H$, which fixes that pulled section, and by a finite Weil phase. Thus one real nonzero point suffices. Choose $2T=\omega_R/17$ with $\omega_R$ a real primitive period. Set $x=\omega_R/17$, $t=\pi/17$, $s=\sin t$ and $Q=-e^{-\pi\sqrt3}$. The classical convergent product for sigma and the Fourier expansion of $\wp$ give
$$
e^{-\eta_x x}\sigma(x)^2\wp(x)
=\prod_{n\ge1}\left(1+\frac{4Q^n s^2}{(1-Q^n)^2}\right)^2
\left(1-\frac{s^2}{3}
+8s^2\sum_{n\ge1}\frac{nQ^n}{1-Q^n}(1-\cos(2nt))\right).
$$
The product has positive factors. The logarithm of the product is at most $0.041s^2$ and the absolute value of the sum with its prefactor is at most $0.082s^2$, using $|Q|<1/200$ and $\sum_{n\ge1}nr^n=r/(1-r)^2$. The resulting value is strictly between zero and one. In particular it is not a root of unity.

There is a **fixed finite list** of odd positive $m_j$ which separates the column $T=O$ in $(A_T^{d_{m_j}})_T$, with the same assertion for the actual Teichmüller lifts at almost all $p$. To see this, group the $A_T$ by root-of-unity ratios and take representatives $a_i$. The class of $1$ is a singleton. Choose a fixed positive integer $L$ divisible by 17 and all the orders of these roots of unity. Enlarge it at one auxiliary odd place of good reduction of the constants so that each $a_i^L$ lies in the domain of injectivity of the local logarithm and exponential. The logarithms $\lambda_i=\log(a_i^L)$ are distinct. For $m=1+4Lk$ one has $d_m=1+L(34k+68Lk^2)$. If a linear relation among the columns held for all $k\ge0$, the local analytic function
$$
 \sum_i h_i a_i\exp\big((34k+68Lk^2)\lambda_i\big)
$$
would vanish near $k=0$. The polynomial inside has nonzero linear coefficient. Comparing the first consecutive coefficients in its value gives a Vandermonde matrix on the distinct $\lambda_i$, so every $h_i=0$. Some finite square submatrix on representatives is therefore invertible. Away from the finite support of its determinant and denominators the Teichmüller submatrix $(\operatorname{Teich}_p(a_i)^{d_{m_j}})$ has the same invertible reduction. Within a class the constants differ by exactly the original roots of unity, since $d_{m_j}\equiv1\bmod L$. This proves the asserted finite extraction over the local coefficient field, without assuming the nontrivial Teichmüller factors are one.

More explicitly, for each $j$ take integers $m_{j,n}$ tending to $v$ at $p$ and congruent to $m_j$ modulo $4\cdot17\cdot(\#k_p-1)$, where $k_p$ is a common residue field of the constants at the chosen good place. Then $d_{m_{j,n}}\to0$ and
$$
H_{2T}(2z)^{d_{m_{j,n}}}
  \longrightarrow \operatorname{Teich}_p(A_T)^{d_{m_j}}
$$
weakly as bounded Amice measures (the right side is a constant transform). Factor out $A_T^{d_m}$; the constant-one integral power series raised to $d_m$ converges coefficientwise to one by the binomial formula. The invertible finite matrix gives a linear combination of these actual limits in (1) with all nonzero $T$ contributions cancelled. Its $T=O$ reading is precisely $\Delta H$. This result concerns translates at the fixed 289 points only.

## Returning to degree 34

For $F_m=\sigma^{34m^2}P_m$ the normalized return is
$$
 R_m F_m(z)=m^{-2}\sigma(z)^{34}\operatorname{Tr}_{[m]}(P_m/r_m^{34})
   =m^{-2}\sum_{\lambda\in\Lambda/m\Lambda}
          (U_{\lambda/m}^{34m^2}F_m)(z/m),
 \qquad r_m(z)=\sigma(mz)/\sigma(z)^{m^2}.
\tag{2}
$$
It is the identity on pullbacks $G(mz)$ after return. For a target translation $T$ the exact counterpart is
$$
 U_T^{34}R_m F_m(z)=m^{-2}\sum_{\lambda\in\Lambda/m\Lambda}
 e^{17(\eta_T\lambda-\eta_\lambda T)}
 (U_{(T+\lambda)/m}^{34m^2} F_m)(z/m).
\tag{3}
$$
This follows by expanding the symmetric translations. The phase is one for $T\in E[17]$. For $T\in E[34]$ it must be retained. Formula (1) applies at each of the points $(T+\lambda)/m$ on the right, with the scaled arguments $2z/m,\gamma z/m,\bar\gamma z/m$ and the actual theta constants there. A full degree-34 Heisenberg projector expands in these translations. One may also apply [R300 (19)](../results/R300-jzero-full-theta-prime-core-and-single-euler-measure.md) to the returned $\mu_6$-invariant section.

Even for the 17-part alone, (3) has $289m^2$ distinct points, rather than 289, with separable reduction at $p\nmid17m$. Their orders and residue field degrees are unbounded as $m$ grows; the extraction above imposes no cancellation on the additional sheets. At a common $m$, a nonzero integral holomorphic prefactor of degree $34m^2-26$ cannot have reduction supported at only one of these $289m^2$ evaluation points: the required number of zeros exceeds its degree. This rules out that particular term-by-term elimination and does not preclude a weighted trace cancellation.

Finally, every true native projection $\Pi_S R_mF_m$ lies in the fixed line spanned by $S$. If these returns have a weak limit as bounded Amice measures, their scalar multiples are fixed by their sixth moments, so the limit also lies on that line. It cannot equal $\Delta H$, since $H(2z)$ is nonconstant. An identity restricted to the central first derivative could still hold, but would require a separate calculation of the additional sheets in (3). The finite extraction gives no cross-prime nonvanishing statement.
