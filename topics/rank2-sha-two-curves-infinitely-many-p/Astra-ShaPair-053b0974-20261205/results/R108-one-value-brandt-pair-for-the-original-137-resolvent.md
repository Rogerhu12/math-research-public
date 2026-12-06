# R108. A one-value Brandt angular pair for the original 137 resolvent

**Proved intermediate result. The original infinitude and whole-Sha goals remain unproved.** The full auxiliary group and all sufficiently large study primes are retained. We use the original usual Kummer local conditions. This result constructs and calibrates a simpler actual auxiliary pair; it does not prove its order grows.

## 1. The rank-zero reference on the original square lattice

Work over $K=\mathbf Q(i)$ with the Néron lattice $\Omega\mathcal O_K$ of $E_1:y^2=x^3-x$. Put $F=(1+i)^3$ and $S=\Omega/F$ on $E_1$. Write $E(z)$ for the periodic Eisenstein–Kronecker function with principal part $1/z$; in the square lattice this is $\zeta(z)-(\pi/\operatorname{area}\Lambda)\bar z$. In particular $E$ is odd. With $T_0=(0,0)$ one has $2S=T_0$ and
$$
v(z)=y(z)/x(z)=E(z-T_0)-E(z).
$$
Indeed $2v\,dz=d\log x$ and the two sides have the same principal parts and constant term at zero; $E(T_0)=0$. $S$ is $K$-rational, since the primitive points of $E[(1+i)^3]$ have $x=\pm i$ and $y=\pm(1\mp i)$. Set $F_1(P)=\bar F v(P+S)$. Its two poles are the nonzero old marks $\pm S$.

For $Q=1\bmod8$ good and $G=\mathbf F_Q^\times/\mu_4$ write $\operatorname{ang}(u)=u_\lambda/u_{\bar\lambda}$ with the same split identifications as R18. Put $W_1=D_1\sum_{u\in(\mathcal O_K/Q)^\times} F_1(\Omega u/Q)[\operatorname{ang}(u)]^{-1}$. At every nontrivial $\gamma\in\widehat G$,
$$
 W_1(\gamma)=-16 D_1 Q\, L_K(1/2,\rho\gamma)/\Omega .
$$
With the regularization parameter in the absolutely convergent half-plane, the two $E$ terms are negatives under $u\mapsto-u$ and oddness; take the end value afterward. Substitution $\beta=Q+Fu+FQn$ in the positive-shift term contributes $FQ/\Omega$ and the character of $\beta$; $Q=1\bmod F$ and the units act freely and transitively on the four possible old unit residues. Thus $\beta$ is the unique primary generator of its ideal. The factor $\operatorname{ang}(F)=-i$ or $i$, depending on the pair convention, is killed on $G$. At $s=1$ the reciprocal $1/\beta$ has Hecke character $\bar\psi_1(\beta)/N\beta$. Conjugating ideals changes $\bar\psi_1\gamma^{-1}$ into $\psi_1\gamma$, giving the stated orientation. The trivial character uses the same formula with the two $Q$-Euler factors deleted. The reference denominator $D_1$ is fixed: at good primes not over $2Q$ the reduction of a primitive $Q$-mark cannot equal $\pm S$ by coprimality. At the two places of $Q$ its étale $Q$-coordinate or the nonzero old reduction separates it from both poles. At dyadic places use potential good reduction: prime-to-2 marks are étale and nonzero, while $\pm S$ specialize to zero on the supersingular reduction. Fixed model changes contribute only fixed vertical factors.

## 2. The complete original 137 interpolation

For the rank-two factor use the literal [R8](R8-original-single-first-division-unit.md) marking, which is established for both original $d$. The published source of the argument in [the $219$ comparison](../../Astra-ShaPair-c9c9d1e4-20261205/results/R26-the-original-tame-second-residue-on-both-auxiliary-torsion-directions-of-the-fixed-robert-unit.md) is its Eisenstein–Kronecker grouping; that result states its conclusion for $219$. Here is the grouping for $d=137$. Put $\delta=4/\bar F$, $c_b=1+\bar F b$, $P_b=\Omega c_b/(d\bar F)$, $\gamma_b=(Nc_b/d)$ for $b\bmod d$, and $L(z)=\sum_b\gamma_b E(z+P_b)$. The old involution $P_b\mapsto T_0-P_b$ preserves the weights, because the common dyadic component $D$ has $2D=T_0$ and the odd component is negated. Thus $L(z+T_0)=-L(-z)$, whence the literal R8 identity $f_d(z)=2\sum_b\gamma_b v(z+P_b)$ gives $f_d=-2(L(z)+L(-z))$. Both summands give the same full angular sum under $u\mapsto-u$. The fixed original section in $W_{137}$ is $D_{137}\delta f_d/\sqrt d$, with $D_{137}$ the fixed integral clearing. In the sum with $L$, put $\beta=Q c_b+d\bar F u+d\bar F Qn$. These are precisely the primary generators prime to $2dQ$, once each after zero weights are omitted. Indeed the $\bar F,d,Q$ residue conditions are independent, $Q\equiv1\bmod\bar F$, the $b$'s give all odd residues before omitting nonunits and $d\bar F$ is invertible modulo $Q$. Further $(N\beta/d)=\gamma_b$ and $\operatorname{ang}(d\bar F)\in\mu_4$. The same Eisenstein continuation and conjugation give
$$
W_{137}(\gamma)=-16D_{137}\sqrt{137}\,Q\, L_K(1/2,\rho\tau\gamma)/\Omega,\qquad\tau=\chi_{137}\circ N,
$$
the constant being $-4D_{137}\delta d\bar F Q/(\sqrt d\Omega)$. At the trivial character the two $Q$ Euler factors are deleted and the original central value is zero. The $d=1$ version of this very marking would be $2\delta v(P+\Omega/\bar F)$, with the same sums as $\bar Fv(P+\Omega/F)$ by the $\mu_4$ reindexing and the homogeneity of $v$.

## 3. The fixed definite vector and its local factors

Use the primitive $\tau=\chi_{137}\circ N$, $\eta((\alpha))=(\alpha\bmod\lambda_{137}/137)$ and $\xi=\tau\eta=\eta^c$; $\eta\eta^c=\tau$, $\eta^2=1$. The unitary representation $\Pi=\operatorname{AI}_K^\mathbf Q(\rho\xi)$ has central character $\chi_{137}$. The restriction of the toric character $\eta\gamma$ is its inverse central character. The two complete Rankin factors are $L_K(1/2,\rho\tau\gamma)$ and $L_K(1/2,\rho\gamma^{-1})$. Use the Hamilton quaternion algebra and take the actual $\eta_2^{-1}$ line, the $K_0(137)$ new line labeled with the ramified $\eta$ component on the second diagonal, and all other finite spherical lines. To verify the dyadic Hom, $\tau_2=1$ and $\eta_2$ is unramified on $K_2$. Twisting the $E_1$ local representation by the unramified rational determinant character of value $\eta_2(1+i)$ at $2$ gives $\Pi_2$, changing the requested toric character into the trivial one for $E_1$. For the untwisted $E_1$ the weight-two archimedean test has the division side, all odd spherical tests have the split side, and the global sign of the trivial-torus base change is $+1$ from $L(E_1,s)^2$. The Tunnell–Saito dichotomy therefore puts the dyadic trivial-torus Hom on the division algebra. The remaining local normalized factors are those of R18 §3 without the place $3$ and with the split place $137$ replacing $73$. For primitive angle at $Q$ its local $Q/(Q-1)^2$ exactly cancels the variable square of the global class count $(Q-1)^2/4$. The split newvector factor at $137$ cancels the full unramified base-change factors for every angular value there. Rationality over $K$ and one fixed Gaussian-integral scaling of $\Phi$ follow from the same finite Brandt model, one-dimensional compact types and Gaussian eigenvalues as R18 §2.

## 4. The two equal lifts and the phase

For the off-apartment neighbor $g_Q$ the ring class sum is over $C=\operatorname{Pic}(\mathbf Z+Q\mathcal O_K)$, with $|C|=(Q-1)/2$. If $x$ is a class in $G$, the two lifts in $C$ have exactly the same signed value, so
$$
H_Q(x)=2\eta(t)\Phi(tg_Q)
$$
for either lift $t$. Indeed multiply the $Q$ component by the unit $1+i$, whose angle is $i$. Remove the global $1+i$ on the left. At $2$ the remaining inverse lies in the entire dyadic torus eigenspace, including its uniformizer. At $137$ it is a torus unit acting by $\eta_{137}^{-1}$, at every other odd place it is an integral torus unit, and the weight-two definite archimedean component is trivial. The character cancels each local scalar by the global product formula. There is no off-axis marked neighbor at $3$. The augmentation is zero by Waldspurger and $L(E_{137},1)=0$. For clarity, $\bar\Pi=\Pi\otimes\chi_{137}$, and $w_{137}=\left(\begin{smallmatrix}0&1\\-137&0\end{smallmatrix}\right)$ exchanges the residual diagonals. The fixed central twist has trivial entire dyadic component since $(2/137)=1$. Thus $\bar\Phi(x)=b\,\chi_{137}(\mathrm{nrd}\,x)\Phi(xw_{137})$, with $b\in K^\times$ from the Gaussian value field, $|b|=1$ by invariant norms. Choose a rational norm-one $j$ with $jij^{-1}=-i$, $j^2=-1$, and the off-apartment neighbor at $Q$ fixed by $j$, possible since $Q=1\bmod4$. At $2$ the full toric line is $j$-stable, with scalar $\pm1$. At $137$ the product $j w_{137}$ is diagonal toric. Changing a torus label by conjugation, applying this rational $j$, and shifting by that fixed torus idele give $(\bar H_Q)^\#=\varepsilon_Q[e(t_0)]^{-1}H_Q$ exactly as in R18 §4: there is simply no $3$-component in $t_0$. The scalar lies in two fixed associate classes $\{\varepsilon,-\varepsilon\}$. 

## 5. The full group-ring identity and nonzero calibration

R18 §3 with this packet gives $|H_Q(\gamma)|^2=cQ L_K(1/2,\rho\tau\gamma)L_K(1/2,\rho\gamma^{-1})$ for every nontrivial character, with fixed $c>0$. Combine with the original $137$ Robert interpolation and the reference just established, including the zero augmentation, to obtain $Q^{-1}W_{137}W_1^\#=c_2 H_Q(\bar H_Q)^\#$ in the full group. The scalar $c_2$ is rational: the left side has Gaussian-rational coefficients by simultaneous Galois equivariance and the right side is Gaussian integral, and the analytic comparison makes $c_2$ real. A nonzero calibration is $Q=89$ and its quadratic angle. The two integral counts $\#\{2x^2+y^2+32z^2=n\}$ and $\#\{2x^2+y^2+8z^2=n\}$ are $(20,48)$ for $n=89$ and $(88,224)$ for $n=12193=137\cdot89$. To reproduce, sum over $|x|\le\sqrt{n/2}, |y|\le\sqrt{n-2x^2}$ and count the signed square roots $z$ for each of the two coefficients. The differences of twice the first and the second are $-8,-48$ and Tunnell's Theorem 3 and its proof ([1983, pp.328–329](https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf)) give simultaneous nonzero central values. For the $p$-part result $p\ne Q$ suffices, so division by $Q$ costs no integrality there.

## 6. All study primes and the remaining order problem

Thus [R107](R107-inert-study-primes-and-the-full-auxiliary-progression-for-the-original-resolvent.md) on the original $W_{137,a}$ gives $H_{Q,a}^2\in I^s\prod(I,p^{t_i})$ at all sufficiently large study primes dividing $Q-1$, and both coordinates of the one-value angular product satisfy the same order conclusion as the $219$ pair. [R16](R16-fixed-definite-integer-square-and-full-angular-energy.md) used $\Pi=\operatorname{AI}(\rho)$ and the $219$ toric twist for the original $219$ autocorrelation. [R18](R18-fixed-gaussian-definite-form-and-original-first-toric-residue.md) used the distinct $219$ and $3$ factors, the $73$-new type and a translated $3$-neighbor. The new one-value pair concerns $137$ itself. Proving unbounded order on a sufficiently large set of auxiliaries, or identifying this pair with the reduction of a fixed point, remains open.

More explicitly, define $\mathcal B_{137}(Q)=(\prod_{x\in G}x^{\operatorname{Re}H_Q(x)},\prod_{x\in G}x^{\operatorname{Im}H_Q(x)})\in G^2$. If only finitely many study primes have finite usual $137$ primary group, then for a fixed finite $S$ and every sufficiently large prime $Q\equiv1\pmod8$,
$$
\operatorname{ord}\mathcal B_{137}(Q)\mid N_S\prod_{\ell\notin S}\ell^{\lfloor v_\ell(N)/2\rfloor},\qquad N=(Q-1)/4.
$$
The proof is precisely R107's degree-two coefficient of the full square, with the integral $W_1^\#$ reference retained; invertibility of that reference is unnecessary. R107's divisor summation then bounds the mean of $\operatorname{ord}(\mathcal B_{137}(Q))^\beta$ on the full prime progression for every fixed $0<\beta<1$. No lower bound for this same pair's mean is proved here.

### Exact finite calibration check

The four finite counts above can be obtained without floating point comparisons by the following integer enumeration. For each fixed $z$, the algorithm loops over every possible $x$ and uses a table of integer squares for $y^2$; it therefore counts every signed triple exactly once. The displayed output was independently evaluated in V8 during this session.

```javascript
function count(n, c) {
  const squares = new Map();
  for (let y = 0; y * y <= n; ++y)
    squares.set(y * y, y === 0 ? 1 : 2);
  let total = 0;
  for (let z = 0; c * z * z <= n; ++z)
    for (let x = 0; 2 * x * x + c * z * z <= n; ++x)
      total += (z === 0 ? 1 : 2) * (x === 0 ? 1 : 2)
        * (squares.get(n - 2 * x * x - c * z * z) || 0);
  return total;
}
// n = 89: count(n,32) = 20, count(n,8) = 48.
// n = 12193: count(n,32) = 88, count(n,8) = 224.
```

These counts only establish that the fixed comparison scalar is nonzero and rational. They are not a computation of infinitely many successful study primes.
