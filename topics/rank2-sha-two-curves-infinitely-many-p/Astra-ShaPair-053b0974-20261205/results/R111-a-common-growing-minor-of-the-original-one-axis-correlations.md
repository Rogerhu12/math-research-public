# A common growing minor of the two original one-axis correlation matrices

Use the original functions in R109 and its trace-one supplement. Write $v=y/x$ on $E_1:y^2=x^3-x$, $\delta=-1+i$, and $\lambda_0=(1+i)^3$. In the original marking set

$$

 f_d(z)=\sum_{b\in\mathbf Z[i]/d}\gamma_b v(z+Y_b),\qquad
 Y_b=\frac{\Omega(1+\bar\lambda_0 b)}{d\bar\lambda_0},\qquad
 \gamma_b=\left(\frac{N(1+\bar\lambda_0 b)}{d}\right).

$$

Then $F_d=(2\delta/\sqrt d)\,f_d$, including the fixed frame in R109. This is the original two-curve Jacobi formula, R8, and R15 (5) for $219$. Let $h$ be the trace-one function in R109 (1), $A_d,D_d$ its same old denominator constants, and put $s_d=-2\delta A_dD_d/\sqrt d$. For prime $Q=N\lambda=17\bmod24$, its Gaussian integral correlation $C_d(u)$ is exactly

$$

 C_d(u)=\frac{s_d}{\lambda}
    \sum_{0\ne T\in E_1[\lambda]}h(T)f_d(uT).

$$

In this formula we sum over all points of the single axis. Since $f_d(O)=0$, we can include $T=O$. Set $c_d=\int_{E_1(\mathbf C)} h(z)f_d(z)\,dz$, with Haar probability measure. Below, a differential in residues always means the fixed Néron differential $dx/(2y)$.

**The actual fixed scalar.** Both $c_d$ are algebraic and nonzero. For an elliptic function $g$ with at most simple poles, residues $r_P$, and regular at $O$, one has

$$

 \int g=g(O)-\sum_P r_P U(-P),
 \qquad U(z)=\zeta(z)-\pi\bar z/\operatorname{area}(\Omega O_K).
 \tag{1}

$$

Indeed $U$ is periodic of mean zero by oddness, the residues sum to zero, and $g-\sum_P r_P U(z-P)$ is constant. All these integrals exist absolutely. The poles of $h$ have order three as torsion points; every pole of $f_d$ has a nonzero $137$- or $73$-component. Thus there is no common pole. Write $T_0=(0,0)$, $w(T)=3y(T)(1-x(T)^2)/16$. R109 gives $h(z)=\sum_{T\in E[3]\setminus0}w(T)U(z+T)$. At $O,T_0$ the residues of $v$ are respectively $-1,+1$ in the Néron coordinate. Substituting in (1) gives

$$

 c_d=\sum_b\gamma_b\left(h(Y_b)U(Y_b)-h(Y_b-T_0)U(Y_b-T_0)
      -\sum_{T\in E[3]\setminus0}w(T)U(T)v(Y_b-T)\right).                  \tag{2}

$$

There is no free constant: $h(O)f_d(O)=0$. Every entry of (2) is an algebraic torsion value. For a point $P$ of order $n>2$ one may obtain $U(P)$ without periods. Starting with $U(P)$ as an indeterminate, apply $U(P+Q)=U(P)+U(Q)+(y(P)-y(Q))/(x(P)-x(Q))$ and its tangent version by the binary addition chain to $(n-1)P$. The result $(n-1)U(P)+s=-U(P)$ gives $U(P)=-s/n$. No partial sum in the chain is a multiple of $n$.

Here are exact nonzero reductions of (2). For the indicated prime $l=1+M^2$, use $i=M\bmod l$. The recorded point $X$ is given in the affine model. With $\Xi=[M/(4d)]X$ take the base generator $G=[-1+i]\Xi$, so $Y_b=(1+\bar\lambda_0 b)G$ in the residue calculation.

| $d$ | $l$ | $M$ | $X$ | inner $E[3]$ contribution including its minus sign | two $hU$ terms | $c_d$ |
|---:|---:|---:|---|---:|---:|---:|
| 137 | 2702737 | 1644 | $(39,1078275)$ | 1293254 | 2502565 | 1093082 |
| 219 | 12278017 | 3504 | $(13,5319475)$ | 8356352 | 311095 | 8667447 |

All entries after $X$ are modulo $l$. The companion integer computation checks $[M]X=0$, $[2d]G\ne0$ and that the multiples of $Z=\bar\lambda_0G$ and $iZ$ give $d^2$ distinct points. Hence $G$ generates the intended module: $d\bar\lambda_0 G=0$, its odd components are primitive, and the dyadic component has rational order four. The points with $\gamma_b\ne0$ and their $T_0$-translates have rational order $4d$; the count is respectively $18496,41472$. The certificate enumerates all eight nonzero $3$-torsion points, verifies $\sum w(T)U(T)=1$ and checks $f_d(O)=0$. The chosen finite generators may differ from the reductions of the specified complex generators. Any change of generator is by $\alpha\in(O_K/d\bar\lambda_0)^\times$. Write $\alpha\equiv e\bmod\bar\lambda_0$ for the unique $e\in\mu_4$. After factoring out $e$, multiplication by $\alpha/e$ permutes the old labels, altering each nonzero Jacobi coefficient by the same sign. Thus the new $f_d(z)$ is the old $f_d(e^{-1}z)$ times a common nonzero scalar, using $v(eP)=e^{-1}v(P)$. The Haar coefficient is multiplied by this scalar since $h(eP)=h(P)$. This reasoning also applies to the algebraic formula (2) in the reduction. The nonzero results prove the claimed nonvanishing for the original fixed complex marks. The displayed finite-field values are for the recorded generator; a universal choice of reduction embedding is unnecessary.

**Gcd limit and uniform error.** For coprime positive integers $a,b\equiv1\bmod 12d$ let $g(z)=h(bz)f_d(az)$. In the Haar integral, change variables by $[ab]$. For each $P$, the map $S\mapsto(bS,aS)$ identifies the $[ab]$-fiber over $P$ with the product of the $[a]$- and $[b]$-fibers. This follows from Bézout and the respective degrees. On the two factors the multiplication formula for $U$ gives

$$

 \sum_{aX=P}h(X)=a h(P),\qquad
 \sum_{bY=P}f_d(Y)=b f_d(P)+(b^2-b)\int f_d .

$$

All old poles are fixed by $a,b$ and $\int h=0$. Consequently $\int g=c_d/(ab)$. Removing a common divisor first gives $\gcd(a,b)^2c_d/(ab)$ whenever the reduced pair is $1\bmod12d$. In particular this applies to a list of distinct primes $1\bmod12d$ and their diagonal ratios.

Suppose moreover $Q\nmid ab$. At a pole in the fiber $[b]Z=X$ of a pole $X$ of $h$, the residue of $g$ is $r_X f_d(aZ)/b$. At $[a]Z=Y$ for a pole of $f_d$ it is $r_Y h(bZ)/a$. These two lists are disjoint because a collision would give $aX=bY$, impossible on the nonzero $137$- or $73$-component of $Y$. Taking the complete $\lambda$-division trace of the constant-plus-$U$ expansion of $g$ gives the *exact* formula

$$

 \frac{C_d(a/b)}{s_d}
   =\bar\lambda\frac{c_d}{ab}+
       \sum_{X}\frac{r_X}{b}\sum_{bZ=X}f_d(aZ)U(-\lambda Z)
       +\sum_{Y}\frac{r_Y}{a}\sum_{aZ=Y}h(bZ)U(-\lambda Z).
 \tag{3}

$$

The ratio label denotes reduction modulo $\lambda$; the initial reindexing $T\mapsto bT$ permutes the complete original axis. The sign in each residual term follows from expansion in $U(z-Z)$. No $\lambda$-torsion point is an old pole.

Uniformly in this formula the two residual terms total $O_d(a\log(2a)+b\log(2b))$. Indeed $Z\mapsto aZ$ and $Z\mapsto\lambda Z$ take the first translated $b$-grid bijectively onto a translated $b$-grid. The lower bound on the distance of the points in the first image from any pole of $f_d$ is $\gg_d 1/b$: after multiplication by $b$, their difference is a nonzero point in the fixed old torsion. For the second image the same lower bound from $O$ holds since $\lambda X\ne0$. The second family gives the identical estimates with $a$, using $bY\ne aX$ and $\lambda Y\ne0$. For any such grid the sum of squared values of a fixed function with simple poles is $O_d(b^2\log(2b))$ or $O_d(a^2\log(2a))$, by counting dyadic annuli, also for the real-analytic $U$. Apply Cauchy–Schwarz to each complete translated grid in (3).

**The common minor.** Let $N=12\cdot137\cdot219$. Choose all rational primes $t_i\equiv1\bmod N$ in $[X,2X]$, with $X=c Q^{1/4}$ and one small fixed $c>0$. These are distinct units modulo $\lambda$ for all sufficiently large $Q$. Use the same rows and columns $t_i$ in the two original Gaussian integer circulants $(C_d(u/v))$. Divide the $d$th matrix by $s_d\bar\lambda$. On the diagonal (3) with $(a,b)=(1,1)$ gives $c_d+O_d(Q^{-1/2})$. Off the diagonal it gives $c_d/(t_i t_j)+O_d(X\log(2X)/\sqrt Q)$. The prime number theorem on the fixed progression gives $r\asymp_N X/\log X$ entries per row. Hence the sum of the absolute off-diagonal entries in each row is at most $O_d(1/(X\log X))+O_d(c^2)$. Choosing $c$ once for the two nonzero $c_d$ makes this less than $|c_d|/3$ for large $Q$. Both actual integer minors are invertible, with least absolute eigenvalue at least $|s_dc_d|\sqrt Q/2$ by the row-disc bound. In particular there are $\gg Q^{1/4}/\log Q$ common indices and the modulus of each determinant is at least $(|s_dc_d|\sqrt Q/2)^r$. This result needs neither an unspecified shifted minor nor an adjustment of the angle weights.

The second- and third-moment constraints from R109 use the whole $U$ table and give wide vectors modulo each study prime. Specifically their entries are the powers of the discrete logarithm of the group index or their translates. Restriction to the principal submatrix just exhibited loses the terms of the row sums outside its columns. Thus the integral containment in $I^4$ for a bad prime does not prove extra divisibility of these same large principal minors. A simultaneous integral projection preserving those original moment constraints, or another source of their nonvanishing, remains necessary for the infinitude problem. R104's preceding Euclidean formula concerned a simple pole paired with the double-pole second derivative on a full rational division grid; (2) and (3) use the marked pair of simple-pole functions on the primitive single Gaussian axis.


**Certificate.** The complete exact calculation is [haar-coefficients-certificate.mjs](../scripts/haar-coefficients-certificate.mjs). It uses only integer arithmetic below $2^{53}$ and verifies primality, old torsion generation, both zero-mass identities and the two nonzero reductions. The root agent also ran this complete script on 2026-12-06 13:53 UTC and reproduced every displayed value.
