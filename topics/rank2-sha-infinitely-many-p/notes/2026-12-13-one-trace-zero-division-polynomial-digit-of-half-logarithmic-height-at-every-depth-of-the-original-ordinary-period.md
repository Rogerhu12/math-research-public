# One trace-zero division-polynomial digit of half logarithmic height at every depth of the original ordinary period

Keep either original curve and its rational order-three point $U$ in the [global opposite-ray coordinate](2026-12-13-a-global-opposite-ray-coordinate-of-half-logarithmic-height-for-the-actual-ordinary-differential-period.md). Write $A:y^2=x^3+y_U^2$ and $U=(0,y_U)$, with $y_U=15$ or $1$. For each sufficiently large ordinary split $p$ choose a generator with $p=\pi\bar\pi$ such that $[\bar\pi]U=U$. This is possible by a sign since $U$ generates the kernel of $1-\omega$. Mark $\pi$ as connected and now take $[\bar\pi]T_{b+1}=T_b$ on the opposite line. Put $K_b=K(T_b)$ and normalize as before by $d_b=c_b(T_b)/\bar\pi^b$.

There is an ordinary differential period $\eta$ in an actual multiplicative formal marking for which
$$
 \eta\equiv d_b\bmod p^b,\quad
 h(d_b)=\tfrac12 b\log p+O_A(1),\quad
 d_{b+1}-d_b=\pi^b B_\pi(T_{b+1}),\quad
 \operatorname{Tr}_{K_{b+1}/K_b}B_\pi(T_{b+1})=0.                    \tag{1}
$$
In particular the half-height numbers *themselves* give a coherent approximation. One and the same algebraic function at every depth supplies its digits. Let $P_{\bar\pi}(x)$ be the monic division polynomial with one root $x(V)$ for each opposite nonzero $\{\pm V\}\subset A[\bar\pi]$. Then
$$
 B_\pi(Z)=\bar\pi^{-1}\partial\log P_{\bar\pi}(x(U+Z)),\qquad
 h(B_\pi(T_{b+1}))\le\tfrac12\log p+O_A(1).                          \tag{2}
$$
A fixed old integer clears every digit at *all* finite places. Write $e_b=\varphi(p^b)$, and normalize $v_{\bar\pi}(p)=1$ on the ramified side. The even and odd parts of $d_b$ under $T_b\mapsto-T_b$ have the exact sizes
$$
 d_b^+=\pi^b y_U/x(T_b),\qquad
 v_{\bar\pi}(d_b^+)=2/e_b,\qquad
 v_{\bar\pi}(d_b^-)=5/e_b.                                           \tag{3}
$$
In particular $v_{\bar\pi}(d_b)=2/e_b$, and the norm to $K$ has exact $\bar\pi$ valuation two at **all** depths.

## A rational function for the successive digits

Put $F(Z)=E_1^*(U)-E_1^*(U+Z)=-E_1^*(U+Z)$. Indeed the completed zeta transforms by $\omega^{-1}$ and $U$ is fixed by $\omega$. From the logarithmic derivative formula in the preceding note one has $d_b=\pi^b F(T_b)$. For $T'_b=[\pi^{-b}]T_b$, with the inverse taken on the opposite line, one has $[p]T'_{b+1}=T'_b$. Let $k$ be the rational residue of $\pi^{-b}$ modulo $\bar\pi^b$; at the marked place it is $\bar\pi^{-b}\bmod\pi^b$. The integral Miller congruence for integer multiples gives $c_b(T'_b)\equiv d_b\bmod p^b$. The formal marking attached to the $T'_b$ therefore proves the first assertion of (1). Full ray degree and the height of $d_b$ follow from the preceding note.

In characteristic zero
$$
             B_\pi(Z)=\pi F(Z)-F([\bar\pi]Z).
$$
The term involving $\bar z$ cancels identically. More precisely, the logarithmic derivative of $P_{\bar\pi}(x(V))$ in the variable $V$ is
$$
   \bar\pi E_1^*([\bar\pi]V)-pE_1^*(V).
$$
The two periodic meromorphic sides have the same residues at every kernel point and at zero by the divisor of the monic polynomial. Both are odd, which kills the remaining constant. Taking $V=U+Z$ gives (2); the expression is defined over $K$. Summing the completed zeta over a full $\bar\pi$ fiber gives $\sum_{V\in A[\bar\pi]}E_1^*(X+V)=\bar\pi E_1^*([\bar\pi]X)$. The antiholomorphic parts, residues and oddness prove this identity as well. Consequently $\sum_V B_\pi(Z+V)=0$. The $p$ lifts of a primitive $T_b$ are all the relative Galois conjugates of $T_{b+1}$. This proves the trace in (1), as well as $\operatorname{Tr}_{K_{b+1}/K_b}d_{b+1}=p\,d_b$.

Since consecutive approximants in (1) agree modulo $\pi^b$ at the marked place, the digit is integral there. The same holds at every place over $\pi$ by Galois conjugacy and (1) for all compatible starting generators. At the other study place $\pi$ is a unit, and both $d$'s are integral. Elsewhere their common old denominator suffices. For the archimedean part, the average of $\log^+|F(T_j)|$ over its primitive one-sided orbit is $O_A(1)$, by the pole disk estimate of the preceding note. The conjugates of $[\bar\pi]T_{b+1}$ uniformly cover the orbit at $b$. Applying the triangle inequality to the two terms of $B_\pi$ and $|\pi|=\sqrt p$ proves (2) with a constant independent of $p,b$.

## The other completion and its first two terms

At $\bar\pi$ the whole one-sided local field is totally ramified of degree $e_b$, by good ordinary reduction and the height-one formal group. The parameter $t=-x/y$ of the primitive $T_b$ is a uniformizer, with $v(t)=1/e_b$. On the fixed-axis order-three automorphism $[\omega]$ it transforms by $\omega$, and under inversion it transforms by $-1$. The addition formula for the completed zeta, whose antiholomorphic linear term respects addition, gives
$$
 F(Z)=-E_1^*(Z)+(y_U-y(Z))/x(Z).
$$
Taking the even part proves the formula for $d_b^+$ and its valuation since $v(x(T_b))=-2/e_b$.

The odd part of $d_b$ has nonnegative valuation and transforms by $\omega^{-1}$ under $[\omega]$, and by $-1$ under inversion. If an integral element has initial term of order $j$ in $t$, those two operators multiply its initial residue by $\omega^j,(-1)^j$ respectively: the local residue field is fixed. Thus a nonzero odd part must have $j\equiv5\bmod 6$. To prove the initial term occurs, use the *fixed* rational function $B_2(Z)=2F(Z)-F([2]Z)$. The cancellation of the antiholomorphic part makes it a meromorphic elliptic function; the zeta addition formula or the invariant differential identifies its coefficients over the old field. In the complex coordinate $z$ with $dz$ invariant, $\partial_z F(z)=x(U+z)$, since the holomorphic linear subtraction from zeta vanishes on the equianharmonic lattice. The $z^5$ coefficient of $F$ is $\partial^4 x(U)/5!=2y_U^2/5$ by $\partial x=2y$, $\partial y=3x^2$. Its holomorphic linear coefficient vanishes by $x(U)=0$, and the only lower nonzero holomorphic term has even degree two by the order-three symmetry. Therefore the odd part of $B_2$ starts with $(2-2^5)2y_U^2 z^5/5$. The integral parameter $t$ starts with $z$; the same nonzero initial coefficient holds in $t$. This is a fixed rational germ regular at $O$, hence integral, with unit initial coefficient, for every sufficiently large $p$. It has valuation $5/e_b$ at $T_b$.

Now $\pi^b B_2^-(T_b)=(2-\sigma_2)d_b^-$, where $\sigma_2 T_b=[2]T_b$. A larger valuation of $d_b^-$ would give a larger valuation of this difference because $\sigma_2$ preserves the unique place above $\bar\pi$. This proves (3), including nonvanishing. The even part dominates the odd part there. The norm formula follows by summing the common valuation over the $e_b$ conjugates.

The period in (1) can calibrate all positive invariant derivatives of the original section. The trace-zero property applies to its *calibration digits*. The valuation of the original central weighted sum still requires a separate arithmetic bound.