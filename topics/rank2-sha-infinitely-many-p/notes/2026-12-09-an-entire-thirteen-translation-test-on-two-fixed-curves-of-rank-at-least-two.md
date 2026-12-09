# A complete thirteen-translation test supported on two fixed rational curves of rank at least two

Let $F=F_1$ be the monic degree-$74$ theta section for $E_{37}:y^2=x^3+37$ in [the degree-74 calculation](2026-12-07-two-rank-two-lines-at-thirty-seven-and-their-common-theta-factor.md). Its quadratic twist by $13$ is
$$
                E_{81289}:y^2=x^3+81289,\qquad81289=37\cdot13^3.
$$
Both curves have rational Mordell–Weil rank at least two. In the fixed degree $962=13\cdot74$, the entire test obtained by translating the pullback of $F$ along the opposite order-$13$ kernel has only the two original toric characters after projection to rotation weight zero. This includes the individual translates and arbitrary finite Weil operators on the thirteen-dimensional space. In particular there is no remaining rank-zero coordinate in its angular endpoint. We compute the restricted interpolation at every argument, including zero.

## The two rational points on the companion

The independent pair on $E_{37}$ is $(-1,6),(3,8)$ as proved in the cited calculation. On $E_{81289}$ use
$$
                   P=(-30,233),\qquad Q=(-4,285).
$$
Both satisfy the displayed equation. At the inert good primes $29$ and $59$ its reduced group has order $30$ and $60$ respectively, since cubing permutes each residue field and the trace is zero. The homomorphisms obtained by multiplication by $6$ and $12$ take their values in cyclic groups of order $5$. With the first nonzero tested point as generator in each image, the two rows on $(P,Q)$ are
$$
                         \begin{pmatrix}1&3\\0&1\end{pmatrix}
                              \pmod5.                                \tag{1}
$$
Equivalently, the ratio $3$ in the first row and the zero in the second row suffice, independently of the choices of nonzero generators. At the good prime $11$ the group order is $12$, so $E_{81289}(\mathbf Q)$ has no $5$-torsion. Since (1) kills every multiple of $5$ and is invertible, the two rational points are independent. The [Actions computation](https://github.com/Rogerhu12/math-research-public/actions/runs/48435107995/job/148771708356) checks the points and rows by affine addition; its [source](../scripts/find_simultaneous_rank_two_thirteen_twists.py) also exhibits thirteen further certified pairs. No analytic-rank or finiteness assumption for the companion is used.

## Descent and the full rotation projector

Put $\gamma=(7+\sqrt{-3})/2$, $N\gamma=13$, and write $I_\beta V(z)=V(\beta z)$. Work throughout on $E_1$ in the original rigidified reduced sigma frame for $dx/(2y)=dz$. The degree-$962$ section $u_0=I_{\bar\gamma}F$ is invariant, in the descent linearization, under $E[\bar\gamma]$. Choose $P_0$ generating $E[\gamma]$ and form
$$
              u_t=T_{tP_0}u_0,\quad t\in\mathbf F_{13},\qquad
              Q_{13}=\sum_{t\ne0}\epsilon(t)u_t,                   \tag{2}
$$
where $\epsilon$ is the quadratic character modulo $13$. The lifts of the odd isotropic subgroup in (2) are those compatible with the symmetric linearization. Uniqueness follows since twisting such a splitting by a character and imposing inversion compatibility forces its square to be trivial. The order is odd. The two isotropics have nondegenerate commutator in degree $962$ since $13\nmid74$. Consequently $u_t$ are independent and give the entire split Weil module on the chosen old vector. Translation in the cyclic subgroup shifts $t$, modulation acts by the thirteen additive characters, and the fixed six global rotations permute $t$ by multiplication by the six units. This last assertion has no phase: rotations commute with inversion and hence transport the unique symmetric splitting to itself. The old vector is rotation invariant. The squares in $\mathbf F_{13}^{\times}$ are precisely this subgroup of order six.

The split-unit character of $Q_{13}$ relative to $u_0$ is $\epsilon$. This is exactly the character for the twist $E_{81289}$: the quotient of its CM character by that of $E_{37}$ is the quadratic norm character of discriminant $13$. At $13$ it is the ramified quadratic character on the split unit orbit. At $2$ the square root of $13$ lies in the unramified quadratic extension; at $3$ it lies in $\mathbf Q_3$. The compact characters outside $13$, including the ramified data at $37$, therefore agree. At good places use the appropriate spherical vector. There is no additional everywhere unramified finite character on $K=\mathbf Q(\sqrt{-3})$ with the same infinity type, by class number one. This proves the asserted first label. The common spherical degree at $13$ for the two old sections represents the original $E_{37}$ character.

Let
$$
              c=\frac{1+\sqrt{-3}}2(1+2\sqrt{-3}).
$$
By the complete norm-$13$ trace on the original degree-$74$ section,
$$
                        \sum_{t\in\mathbf F_{13}}u_t=c I_\gamma F.    \tag{3}
$$
Indeed the left side is $I_\gamma\operatorname{Tr}_{[\gamma]}I_{\bar\gamma}F$, with the unnormalized sum over the kernel. In the sigma frame the raw trace is precisely the fiber trace with multiplier $(\bar\gamma\bar V/\gamma V)^{74}$ in the cited certificate. Its eigenvalue on $F_1$ is $c$. The images of $u_0,\sum_tu_t,Q_{13}$ in the finite module are the delta function, the constant function, and the quadratic character extended by zero, respectively. They constitute a basis of its full rotation-invariant subspace. Thus the entire subspace belongs to the two asserted arithmetic labels.

There is an independent divisor check. With $X=x^3$, the common factor of the two nonzero-$13$-kernel abscissa polynomials, in the sense of their full product up to scale, is
$$
 J_{13}(X)=13X^4+52X^3+1536X^2+1024X+256.
$$
Indeed the two kernel polynomials are $X^2+(2\pm6\sqrt{-3})X+(40\pm24\sqrt{-3})/13$. The actual degree-$74$ polynomial in $F_1$ satisfies
$$
 13Q_1(X)=J_{13}(X)(X^4-212X^3+1248X^2+3136X-512).
$$
Multiplying recovers every coefficient of the original $13Q_1$. Thus $F$ vanishes at the nonzero points of each $13$-kernel. Together with $F(0)=0$ this gives $u_t(0)=0$ for every $t$, including the two separate square classes. It verifies the mass assertion directly on the original algebraic section. No choice of a mass-zero linear combination in a larger space is involved.

## The whole restricted function on each translate

For a sufficiently large good inert prime $p$, set $r=p+1$, $b_d=p[z^r]d\log(\sigma(z)/z)$ with $d$ multiplying the logarithm, and use $N_{p,d}^V(X)$ from [the curvature recurrence](2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md). All sections in this paragraph have zero mass; for a non-invariant section its $kr$-jets automatically select its rotation projection. Define
$$
 Z_\beta=\beta^r/13\in1+p\mathcal O_{K_p}
 \quad(\beta=\gamma,\bar\gamma),\qquad
 A(X)=N_{p,74}^{F}(X),\qquad B(X)=N_{p,962}^{Q_{13}}(X).
$$
For all $X\in\mathbf Z_p$ one has
$$
\begin{aligned}
 N_{p,962}^{u_0}(X)&=13 Z_{\bar\gamma}^{\,X} A(X),\\
 N_{p,962}^{u_t}(X)&=\frac{13}{12}
       \left(c Z_{\gamma}^{\,X}- Z_{\bar\gamma}^{\,X}\right)A(X)
                 +\frac{\epsilon(t)}{12}B(X),\qquad t\ne0.           \tag{4}
\end{aligned}
$$
For the pullbacks the formula follows first on positive integers $X=k$ by multiplying the $kr$-th physical coefficient by $\beta^{kr}$ and using $b_{962}=13b_{74}$. Restricted continuity extends it to all $X$. For the other lines note that a coefficient of degree $kr$ takes the same value on the entire six-member orbit of $t$. Its two orbit sums are fixed by (2) and (3). Adding and subtracting those two sums proves the second line. This proof includes $X=0$ with no missing differentiated mass, by the direct origin check above.

In particular, simultaneous vanishing of the two native endpoints $A(0),B(0)$ is equivalent to vanishing of the endpoint on every one of the thirteen translates. One may equally test $u_0$ and any nonzero $u_t$. Every operator of the finite Weil representation on this thirteen-dimensional module has endpoint on its output given by (4); the statement includes raw operators before inserting a rotation projector. For example, the unnormalized Fourier transform and all quadratic shears have this property because their full outputs are linear combinations of the $u_t$. There is no other rotation-invariant character from which an unknown contribution could enter.

This gives a complete first-slot return in one frame for two fixed rational curves of rank at least two. The restricted functions inherit all the usual distinction between their values at $k\ne0$ and their values at $0$. Proving $A(0)$ or $B(0)$ nonzero for infinitely many inert primes still requires an arithmetic input about one of the translates. Applying an absolute Selmer comparison to a newly chosen physical normalization likewise requires its local interpolation factors.
