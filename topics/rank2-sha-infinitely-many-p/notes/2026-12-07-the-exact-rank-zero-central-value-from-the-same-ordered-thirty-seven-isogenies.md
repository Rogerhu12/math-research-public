# The exact rank-zero central value from the same ordered 37-isogenies

Let $d=37^{1/6}>0$ and $f=2\sqrt{-3}\,37$. Use the marked normalization of the [original conductor functions](2026-12-07-a-nonzero-tagged-first-tame-coefficient-of-the-rank-two-source-at-thirty-seven.md) on $E_0:y^2=x^3+1$ with period lattice $\Omega_0\mathcal O_K$. Write $a_T=\mathcal E_1^*(T)$ for the second-kind coordinate of the canonical vector-extension torsion lift. The exact native constants and real-period ratio satisfy
$$
 c_1=c_3=0,\qquad c_5=648\varepsilon_5 d,\quad \varepsilon_5\in\mu_6,
 \qquad \frac{L(E_{37^5},1)}{\Omega^+_{37^5}}=18.                  \tag{1}
$$
The factor $\varepsilon_5$ records the phase of the chosen primitive conductor generator relative to the real cyclic base line and old marks. Neither the phase nor a numerical approximation to an $L$-value enters the real-period formula.

Indeed $c_j=\sum_{b\in(\mathcal O_K/f)^\times}w_j(b)a_{T_b}$ uses the entire primitive sum, with $w_j(\nu b)=\nu w_j(b)$ for a CM unit $\nu$. This is the constant of the full conductor differential before writing its nonconstant rational part as a sum over $\mu_6$ representatives. On each generic cyclic 37-line $J$ the new finite weight is constant on the 36 nonzero points. For each $S=D_i+sR$ with $D_i=(-\omega^i,0), R=(0,1),s=\pm1$, the [lift of the normalized Vélu quotient](2026-12-07-the-continuous-cyclic-trace-and-serre-transport-on-the-thirty-seven-quotients.md) gives
$$
 \sum_{A\in J\setminus\{O\}}a_{S+A}=a_{\pi_J(S)}-a_S.
$$
The subtracted term disappears on summation over $J$ because the 37-character is nontrivial for $j=1,3,5$. The native $w_j$ has old weights proportional to $s\omega^i$: the opposite weights $s\omega^{-i}$ are those of $e_T=-w_j(b)^{-1}$ in the original divided reader. This follows also because $[\omega]D_i=D_{i+1}$ and $[\omega]R=R$, whereas inversion fixes every $D_i$ and negates $R$.

In the [ordered marking](2026-12-07-the-ordered-six-mark-laurent-recurrence-and-the-native-kummer-coordinates.md) the canonical coordinate at $P_i=\pi_J(D_i+R)$ is $a_{P_i}=m(2/3+s_i)$, where $\lambda=\sum_i\omega^i(s_i+1/3)$. Inversion gives $a_{\pi_J(D_i-R)}=-a_{P_i}$. Thus the complete old sum for $J$ is $2m\lambda=2M_J$ up to the fixed root of unity. On the central fibre $M_J$ is constant over the six lines in the order-six subgroup and its translates are the six Kummer conjugates of the marked real value
$$
                         M(d)=7+9d+4d^2+d^4
$$
from the [exact division calculation](2026-12-07-exact-radical-coordinates-for-the-original-ordered-real-thirty-seven-isogeny.md). Replacing $e_T$ by the original $w_j$ inverts the 37-character. Hence for $k=-j\bmod6$ in $\{0,\dots,5\}$, orthogonality gives $c_j=72\varepsilon_j [d^k]M(d)\,d^k$. The factor $72$ is $2$ for the old pair, $6$ for the invariant lines above each conjugate, and $6$ for the unnormalized Kummer character sum. The first three assertions of (1) follow. In particular the nonzero rank-zero mass is a unit at every prime away from $2,3,37$.

To check the period normalization, in the completed weight-one lattice series sort nonzero integers by their primitive residues modulo $f$ and then by their principal ideals. The six generators of an ideal coprime to $f$ have identical summands since $w_j(\nu b)=\nu w_j(b)$. More explicitly at complex parameter $s$ in the convergent range the summands are $w_j(n)\bar n/|n|^{2s}$, and the lattice scale for $b\Omega_0/f$ is $\Omega_0/f$. At $s=1$, analytic continuation gives
$$
                c_j=\frac{6f}{\Omega_0}L(\overline{\psi}_{37^j},1).
$$
Conjugating ideals identifies the $L$-value with that of the rational elliptic curve. The lattice $\mathcal O_K$ has positive $g_3$: in the sum of inverse sixth powers the six units contribute $6$, while the rest has absolute sum at most $6(\zeta(3)^2-1)<6$. Here every ideal is principal and $\zeta_K(3)\le\zeta(3)^2$; conjugation makes the sum real. Since $g_3(\Omega_0\mathcal O_K)=-4$, the argument of $\Omega_0$ is $\pi/6\bmod\pi/3$. The shortest positive real period of $\Omega_0\mathcal O_K$ has length $\sqrt3|\Omega_0|$. In fact the primitive vectors in $\mathcal O_K$ on these axes are unit multiples of $\sqrt{-3}$. The real short twist is connected, the differential scales by $d^{-5}$, and its integral discriminant $-432\cdot37^{10}$ has valuation less than $12$ at every finite prime. Its real Néron period is therefore $\sqrt3|\Omega_0|/d^5$. As $|f|=74\sqrt3$, the absolute ratio is $648\cdot37/(6\cdot74\cdot3)=18$. The sign can also be fixed by a small rational estimate, as follows. The curve has conductor $222^2$, sign $+1$ and $a_2=a_3=a_{37}=0$ as in the fixed-conductor calculation. Thus $L(1)=2\sum_{n\ge1}(a_n/n) t^n$ with $t=\exp(-\pi/111)$, by the weight-two Fricke formula. One has $|t-9721/10000|<10^{-5}$ and $t<973/1000$, directly from $3.14159<\pi<3.14160$ and the alternating exponential series through degree four with its next-term bound. For $n\le200$ compute $a_1=1$, $a_\ell=-\sum_{z\bmod\ell}(\frac{z^3+37^5}{\ell})$ at good primes, and for $\ell$ the least prime divisor of $n=\ell k$ take $a_n=a_\ell a_k-\ell a_{k/\ell}$ with the last term omitted at bad primes or when $\ell\nmid k$. Starting with $b_{201}=0$, the rounded integer Horner recurrence
$
 b_n=\left\lfloor \frac{9721(n b_{n+1}+2\cdot10^9 a_n)}
                              {10000n}\right\rfloor
 \quad(n=200,199,\ldots,1)
$
gives $b_1=3733768360$, a lower bound in units of $10^{-9}$ for the finite sum at the rational argument. By $|a_n|\le2n$ the argument error is at most $4\cdot10^{-5}/(1-0.973)^2<0.06$ and the omitted tail is less than $4(0.973)^{201}/(1-0.973)<0.61$. This certifies the positive sign in (1).

For any $p\equiv5\bmod222$, the complete residue algebra has arithmetic Frobenius $\Phi(d)=-r/d$, where $r^3=37$ in $\mathbf F_p$. The odd part of $M$ equals $9d$. Thus $\Phi(M)_{\rm odd}$ spans the $d^5$ line. The simultaneous vanishing of both original third-coefficient projections of the integral sextic reader $W_p$ is precisely
$$
              (W_p)_{\rm odd}\in\mathbf F_p\,\Phi(M)_{\rm odd}.
$$
The permitted odd line is consequently the Frobenius of the actual rank-zero central mass. The recurrence alone has not shown avoidance of that line for infinitely many $p$.
