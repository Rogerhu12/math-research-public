# A Gaussian Euclidean reciprocity formula for the complete original torsion trace table

**Status.** Proved intermediate identity for each complete original source; no horizontal nonvanishing is asserted. The fixed divisor is the one in [the second integral coordinate](R102-the-second-integral-local-coordinate-and-the-complete-degree-two-test.md) and [the exact Frobenius identity](R102-the-exact-frobenius-correction-and-its-original-pth-power-remainder.md). All variable-modulus reciprocity and collision rules used here are proved below.

Let $E_d:y^2=x^3-d^2x$ for $d=137,219$, with its original Néron differential, its real positive period, its square period lattice $\Lambda$ and $K=\mathbf Q(i)$. Let $D=d/dz$ in the Néron variable. Keep the fixed actual smoothed odd Robert function $f_d$ of the second integral local row, including its conductor, ray-kernel trace and twelfth power. Write $\operatorname{div}(f_d)=\sum_Q e_Q[Q]$. All $Q$ are nonzero old torsion points outside $E_d[2]$, the signed multiplicities satisfy $e_{-Q}=-e_Q$, and the divisor is defined over $K$. Choose a fixed integer $N$ divisible by the orders of these points and by 2. This proof applies to each of the two original divisors separately.

For each sufficiently large inert rational prime $p$ coprime to the old data and each $a\in(\mathbf Z[i]/p)^\times$, take a Gaussian representative with $0<|a|\le p/\sqrt2$. Define
$$
 H=D^2\log f_d=-\sum_Q e_Q x(\,\cdot-Q),\qquad
 \tau=-x/y,\qquad C_a(p)=\sum_{T\in E_d[p]\setminus\{0\}}\tau(T)H([a]T).
 \tag{1}
$$
The formula for $H$ follows from the elliptic partial fractions of $D\log f_d$; differentiating removes its possible constant. In particular $H$ is odd and regular at the four points of $E_d[2]$. The origin can be added to the trace in (1) with value zero.

**The mother on the fixed elliptic curve.** Let $A=\operatorname{area}(\mathbf C/\Lambda)/\pi$, $U(z)=\zeta(z)-\bar z/A$, and $G(z)=(U(z)^2-x(z))/2$. Put $T_\pm=(\pm d,0)$, $\xi(T_-)=1$ and $\xi(T_+)=-1$. Then
$$
 \tau(z)=\frac1{2d}\sum_{X\in\{T_-,T_+\}}\xi(X)U(z-X).
 \tag{2}
$$
Indeed the residues on both sides are $\mp 1/(2d)$ at $T_\pm$, since $Dy(T_\pm)=2d^2$. Both sides are odd and have no further poles. Use the periodic Kronecker function
$$
 K(z,t)=\exp(-\bar zt/A)\frac{\sigma(z+t)}{\sigma(z)\sigma(t)}.
$$
The square lattice has sigma quasi-periods $\bar\lambda/A$. Consequently $K$ is periodic in $z$, satisfies $\partial_{\bar z}K=-tK/A$, and has residue one at $z=0$. Its expansion in the parameter is
$$
 K(z,t)=t^{-1}+U(z)+tG(z)+O(t^2).
 \tag{3}
$$
All holomorphic derivatives below hold the conjugate variable fixed; $DU=-x$, $D^2U=-Dx$ and $DG=-Ux-(Dx)/2$.

**Three legs and termination.** For Gaussian $a,b\ne0$ choose parameters $u,v,w$ with $u+\bar av+\bar bw=0$. The product
$$
 K(z-X,u)K(az-Y,v)K(bz-Z,w)
$$
is elliptic meromorphic in $z$. When the pole sets are disjoint its residue sum gives
$$
 \frac1b\sum_{bT=Z}K(T-X,u)K(aT-Y,v)
 +\frac1a\sum_{aR=Y}K(R-X,u)K(bR-Z,w)
 +K(aX-Y,v)K(bX-Z,w)=0.                                   \tag{4}
$$
There is no choice of lifts in these sums because each individual $K$ is periodic. In the reciprocal leg one can replace $b$ by $b-ka$, provided one simultaneously replaces $Z$ by $Z-kY$. This retains the original old argument at every preimage.

Initialize $a_{-1}=p$, $a_0=a$, $A_{-1}=0$, $A_0=1$. Take nearest Gaussian Euclidean quotients $k_i$ and put
$$
 a_{i+1}=a_{i-1}-k_i a_i,\qquad A_{i+1}=A_{i-1}-k_iA_i.
$$
Stop with $a_{L-1}$ a unit and $a_L=0$. Then $a_{i-1}A_i-a_iA_{i-1}=(-1)^ip$. In (4) use labels $A_i(Q+y)$ and $A_{i-1}(Q+y)$ and put
$$
 z_i(y)=a_iX-A_i(Q+y)\qquad(-1\le i\le L).
$$
Scale all spectral parameters by a common formal parameter $s$. At the $i$th step the parameters on $z_i,z_{i-1}$ are $s v_i,s w_i$. The next pair is $(v_{i+1},w_{i+1})=(w_i,v_i+\bar k_iw_i)$. The third parameter $su$ stays fixed. All nonzero spectral constants needed can be obtained by choosing generic parameters, or by adjoining one indeterminate. The old shift $y$ keeps the sets of poles disjoint generically. In particular the intersection of the last two pole sets would require $[p](Q+y)=0$ identically.

The normalized left sum of (4) at the first step is the alternating sum of the last terms in (4), with $i=0,\ldots,L$ and coefficients $(-1)^{i+1}$. To verify the final term, at $a_L=0$ the remaining denominator $b=a_{L-1}$ is a Gaussian unit. Its only preimage gives $b^{-1}K(-z_{L-1}/b,su)K(z_L,sv_L)=-K(z_{L-1},sw_L)K(z_L,sv_L)$, since $K(\varepsilon z,t)=\varepsilon^{-1}K(z,t/\varepsilon)$ for $\varepsilon\in\mu_4$ and $w_L=-bu$. This proves exact termination without passing to a moving torsion field.

**The finite old expression.** Multiply the result by $\xi(X)e_Q$, sum over $X,Q$, expand at $s=0$ and take the holomorphic coefficient of $y$ with $\bar y=0$. The left side of (4), after this weighted summation, has $[s^0y^1]$ equal to $-2d C_a(p)/p$. Indeed (3) gives the desired product of $U$'s, and its two additional single-leg terms cancel respectively by $\sum_X\xi(X)=0$ and $\sum_Q e_Q=0$. The cancellation also holds after differentiating in $y$. The complete formula is
$$
 \frac{C_a(p)}p=-\frac1{2d}\sum_{X,Q}\xi(X)e_Q[y^1]
 \left\{\sum_{i=0}^{L}(-1)^{i+1}U(z_i(y))U(z_{i-1}(y))
       +\sum_{i=0}^{L-1}(-1)^i\bar k_i\,G(z_i(y))\right\}.                 \tag{5}
$$
In fact $r_i=v_i/w_i$ gives $1/r_{i+1}=r_i+\bar k_i$, so the two occurrences of an interior $G(z_i)$ telescope exactly. Its coefficient is $(-1)^i\bar k_i$. The endpoint $z_{-1}=pX$ is independent of $Q$. The endpoint $z_L=-A_L(Q+y)$ is independent of $X$. Hence neither remaining endpoint $G$ term contributes. Formula (5) is independent of all spectral constants.

Here are explicit rules to evaluate (5) throughout the old grid, including collisions. Write $Z_i=z_i(0)$. The two endpoints $Z_{-1},Z_L$ are nonzero: the former is $X$ and the latter is a unit times $pQ$. No two adjacent $Z_i$ vanish since the determinant of their label matrix is $\pm p$ and $Q\notin E_d[p]$. If an interior $Z_i=0$, then $A_i\ne0$: otherwise $a_i\mid p$ and the only possible nonzero $a_i$ at this step is a Gaussian unit, which cannot kill $X$. For a regular edge, take its signed coefficient times
$$
 -A_i\,DU(Z_i)U(Z_{i-1})-A_{i-1}\,U(Z_i)DU(Z_{i-1}).
$$
For a regular vertex use $-A_i DG(Z_i)$ times its coefficient. A zero vertex contributes zero to the $G$ sum since $G(-A_i y)=O(y^2)$ on the holomorphic slice. Combine the two edges at this vertex before taking $[y^1]$. Their joint contribution, including their signs, is
$$
 (-1)^{i+1}\left(-k_iA_{i-1}+\frac{k_i^2A_i}{2}\right)
             D^2U(Z_{i-1}).                                                \tag{6}
$$
Indeed $Z_{i+1}=Z_{i-1}$, $A_{i+1}=A_{i-1}-k_i A_i$, and $U(-A_i y)=-1/(A_i y)+O(y^3)$ with the anti-variable fixed. Formula (6) follows by expanding the difference of the two regular neighboring factors to order two. Thus every denominator $A_i$ which might arise by expanding a single singular edge has cancelled. The rule involves each edge exactly once, as zero vertices cannot be consecutive.

**Arithmetic content and size.** Equations (5) and (6) use only the fixed weight-three values $U(R)x(S)$ and $Dx(R)$ at nonzero $R,S\in E_d[N]$, with coefficients in $(4d)^{-1}\mathbf Z[i]$. They are algebraic. Indeed for the division function $\psi_N$,
$$
 D\log\psi_N(z)=N U(Nz)-N^2U(z),\qquad
 U(R)=-\frac{D^2\psi_N(R)}{2N^2D\psi_N(R)}\qquad(R\in E_d[N]\setminus0).
$$
The second formula compares regular terms at the simple zero of $\psi_N$. This also proves Galois covariance over $K$, including when $N$ is even. Summation against the actual old divisor is Galois invariant, so (5) lies in $K$. One fixed nonzero integer $D_0$, depending only on the old mother, now gives $D_0 C_a(p)/p\in\mathbf Z[i]$ on the whole table. No separate clearing of the orders of the isogeny preimages, of Gaussian Euclidean denominators, or of the Fourier weights is being used here.

There are $O(\log p)$ Euclidean steps. Their coefficients depend on the actual $a$. For example, $|A_i|\le 2p/|a_{i-1}|$ before the final zero: subtract successive $A_i/a_i$, use the determinant $\pm p$ and $|a_{j+1}|\le|a_j|/\sqrt2$, and sum the geometric majorant. At the last vertex $|A_L|=p$. Thus no individual angle is treated as a fixed multiplier as $p$ varies. One also has the uniform bound $|C_a(p)|\ll_d p^3$: on the complex $p$-division grid, the decreasing rearrangements of $|\tau(T)|$ and $|H(T)|$ are bounded by $O_d(p k^{-1/2})$ and $O_d(p^2 k^{-1})$. This follows by counting lattice points in disks about their fixed simple or double poles; the nonzero distances are bounded below by a constant times $p^{-1}$ since the poles have fixed order prime to $p$. Multiplication by $a$ permutes the grid. The rearrangement bound and $\sum k^{-3/2}<\infty$ prove the estimate.

The actual tame Fourier projection of the second unit row must still use its Teichmüller character on $a$. The relation $a_i\equiv A_i a\bmod p$ keeps this label available throughout (5). These identities give the complete trace table and preserve the original old characters. They supply no upper bound for the valuation of the individual Fourier projection.

## Literature placement

The residue method is related to A. Bayad, *Sommes elliptiques multiples d’Apostol–Dedekind–Zagier*, C. R. Acad. Sci. Paris, Ser. I 339 (2004), 457–462, [published text](https://www.numdam.org/item/10.1016/j.crma.2004.07.018.pdf), especially Proposition 0.1 and Theorem 0.3. That paper's additive torsion phase does not supply the varying multiplicative Teichmüller projection required here. Equations (2)–(6) above are a direct proof for the two fixed original divisors, including the precise old shifts, Gaussian-unit terminal term and all collision terms.
