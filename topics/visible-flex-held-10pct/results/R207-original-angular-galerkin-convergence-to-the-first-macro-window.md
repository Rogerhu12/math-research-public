# R207. Convergence of the original angular Galerkin equations across the outer regular annulus

**已证明。**

Use precisely [R206's](R206-an-exact-periodic-analytic-annulus-at-the-returned-physical-rim.md) fixed metric, its material radius $R$ (the binary64 word for $0.295$), all 48 actual prescribed height and nonconstant radial slope modes, and its unique exact mean correction $\delta$. The embedded isometric annulus of R206 extends to the **whole interval $57/200\le r\le R$**. Its material width is $R-57/200>0.00999999999999998$. Its vertical-normal component exceeds .995 and both absolute principal curvatures are less than .54 everywhere.

For each $M\ge48$, solve the radial Cauchy problem with modes $2j,\ |j|\le M$, by imposing the genuine continuous-angle projections of the original **undivided determinant**. All these initial-value problems have a unique regular solution throughout this interval. Their normalized angular state derivatives and mean converge to the solution of the unprojected equation, with the explicit bound below. This constructs an angularly refined sequence with fixed physical metric and fixed rim data. The radial variable is continuous. The chosen Cauchy data come from the signed finite M48 shoulder with the R206 mean correction. The construction reaches the outer endpoint of the first supported macro modification; it does not impose the inner native boundary conditions.

## Actual finite projected equations

Use R206's $x=\log(r/R),\ a=Z_\theta/(rw),\ p=Z_r/w-1,\ E=1+w^2,\ A=w_x/w$. The inward variable is $t=-x$, and primes below are angular derivatives. Write
$$
 \alpha=a',\quad \beta=p',\quad B=\beta-a,\quad
 S=1+p+E\alpha,\quad C=2p+p^2+(1+p)\alpha+w^2a^2,\quad N=EB^2-AC.
$$
Thus the physical equation is $S p_x=N$. Let $P_M$ be exact Fourier projection in $\theta$ to $|k|\le 2M$ on $\pi$-periodic functions (only even $k$ occur). In the real parity class $a$ is odd, $p$ even. From $\alpha,\beta,\overline p$, recover $a,p$ by the zero-mean angular primitive and by the specified mean of $p$.

At each state solve
$$
 P_M(Sv)=P_M N,\qquad P_Mv=v.                                            \tag{1}
$$
The finite evolution is $\alpha_t=-\beta'+(1+A)\alpha,\ \beta_t=-v',\
 \overline p_t=-\overline v$. These are the original kinematic and projected determinant equations in the inward coordinate, including its mean. The initial data of every section are exactly those of R206 by zero extension. Both products in (1) have degree at most $2M$ in the half-period variable $2\theta$. Their moments through order $M$ can equivalently be computed by more than $3M$ equally spaced exact angles in that variable.

Use the complex Fourier algebra
$$
 \|f\|_\rho=\sum_{k\in2\mathbb Z}|\widehat f_k|e^{|k|\rho}.
$$
Products multiply the norm bounds, $P_M$ has norm one, and the angular primitive on zero-mean even-frequency functions has norm at most $1/2$. For a real cosine or sine series the norm is the weighted sum of its ordinary amplitudes, including the constant when present. Put $\sigma(t)=.075-1.7t$, $w_\alpha=.6$. Subscript 0 denotes the complete fixed initial functions. Let $\mu=\overline p-\overline p_0$ and define
$$
 X=w_\alpha\|\alpha-\alpha_0\|_\sigma+\|\beta-\beta_0\|_\sigma+|\mu|.
$$
The estimates initially assume $X\le.08$. Every arithmetic bound below is certified for the entire R206 bracket for $\delta$.

The terminating radius $r_*=57/200$ is the largest right endpoint of all thirteen physical macro windows. On $[r_*,R]$ the original metric uses the regular polynomial of R206, with no modification. The exact inequality $r_*(1+.035+.035^2/2)>R$ gives $t\le\log(R/r_*)<T=.035$. Here $v_r=(r/R)^2\le1$, $1-v_r\le2T$, $f(v_r)\ge8/15$, hence
$$
 0\le A\le (15/8)(2T)^2=.0091875,\quad 0<w\le W,\quad
 |E(t)-E(0)|\le2TW^2\sup A .
$$
The last estimate follows by differentiation. Only these *real radial* bounds enter the Fourier-energy proof.

## Uniform inverse and original derivative-loss estimate

Write $c=s_0/W$ for the initial mean before correction. Splitting off $1+c$ in $S$, the reverse triangle inequality gives
$$
 (1+c)-\|S-(1+c)\|_\sigma \ge \ell >.5275693.
$$
Here the nonconstant initial coefficients are first combined as $s_j/W-E(0)(2j)^2H_j/(RW)$; the program adds $|\delta|/W$, the indicated $E$-variation times $\|\alpha_0\|_{.075}$, and at most $.08\max(1,1/2,E(0)/w_\alpha)$ for state changes. This bounds $S$ away from zero on the complex strip, and $S\ge\ell$ on the real circle. Both full multiplication by $S$ and its section $v\mapsto P_M(Sv)$ have inverses of norm at most $1/\ell$ by the geometric series about $(1+c)I$. This proves uniform invertibility of the actual projected system, even though $P_M(N/S)$ need not solve (1).

In the displayed bounds, letters standing for a function inside an inequality of norms may be replaced by its uniform upper bound in the certificate. Throughout the bootstrap region,
$$
 \|a\|<.367333,\quad\|p\|<.352767,\quad
 \|\alpha\|<.742160,\quad\|\beta\|<.575101,\quad
 \|B\|<.274461,\quad \|v\|<.175316 .
$$
For $B$ first combine $\beta_0-a_0$ before bounding the increments. Equation (1) gives $\|v\|\le (E\|B\|^2+A\|C\|)/\ell$. All bounds hold for every section and for the unprojected expression $F=N/S$.

Differentiate (1) before estimating. Projection commutes with differentiation, so
$$
 P_M(Sv')=P_M\{2EB(\beta'-\alpha)
 -A[(2+2p+\alpha)\beta+(1+p)\alpha'+2w^2a\alpha]
 -v(\beta+E\alpha')\}.                                                  \tag{2}
$$
Let
$$
 k_\beta=2E\|B\|/\ell,\qquad k_\alpha=[A(1+\|p\|)+E\|v\|]/\ell .
$$
The absolute coefficients of the unknown differentiated increments $(\beta-\beta_0)'$, $(\alpha-\alpha_0)'$ in the norm estimate for $v'$ are bounded by $k_\beta,k_\alpha$, respectively. This use of (2) retains the genuine finite inverse on every original angular velocity row. In particular
$$
 \max(k_\alpha/w_\alpha,\ w_\alpha+k_\beta)<1.644726<1.7 .
$$

For clarity, put $h=.08$, $b_*=\|\beta_0'-\alpha_0\|_{.075}$, $d_*=\|\alpha_0'\|_{.075}$. The undifferentiated terms in the bounds for the two state components are at most
$$
 R_\alpha=b_*+h/w_\alpha+A\|\alpha\|,\qquad
 R_\beta=k_\beta(b_*+h/w_\alpha)+
 \frac{A[(2+2\|p\|+\|\alpha\|)\|\beta\|+2w^2\|a\|\|\alpha\|]
        +\|v\|\|\beta\|}{\ell}+k_\alpha d_* .
$$
In particular the same actual coefficient difference $\beta_0'-\alpha_0$ is retained in both estimates. The mean has rate at most $\|v\|$. The directed rational upper bounds give $w_\alpha R_\alpha+R_\beta+\|v\|<1.721830$. For a finite series, the upper right derivative of its norm at $\sigma(t)$ contains exactly the decreasing-weight contribution $-1.7\|f'\|_\sigma$ in addition to the norm estimate for coefficient derivatives. Applying this to each increment absorbs both differentiated terms in (2). It follows that
$$
 D^+X\le1.721830,\qquad X(t)<.060265<.08 .
$$
No such solution can first exit the bootstrap tube. Finite-dimensional local existence, uniqueness of the inverse, and the uniform state bounds extend every section to $r_*$.

## The true unprojected residual and convergence of the full sequence

All statements here concern the original finite solutions just obtained. Let $R_M=Sv_M-N$, with $S,N$ evaluated at that same solution. Then $P_MR_M=0$, and $\|R_M\|_\sigma<.460296$. With $\gamma=.005$, the first omitted material frequency is $2(M+1)$. If $e_M=v_M-F$, then
$$
 \|e_M\|_{\sigma-\gamma}<.872484\,e^{-2(M+1)\gamma},\qquad
 \|e_M'\|_{\sigma-2\gamma}<174.497\,e^{-2(M+1)\gamma}.                 \tag{3}
$$
Indeed first reduce the strip for $R_M$, then multiply by $S^{-1}$, then use $\|f'\|_{\rho-\gamma}\le\|f\|_\rho/\gamma$. This bounds the projected system's defect in the actual unprojected evolution, including its differentiated row.

For two sections let $Y=w_\alpha\|\Delta\alpha\|_\rho+\|\Delta\beta\|_\rho+|\Delta\overline p|$, now using $\rho(t)=\sigma(t)-2\gamma\ge.0055$. For the pointwise velocity $F=N/S$,
$$
 F'=K_\alpha\alpha'+K_\beta\beta'+L,\quad
 K_\alpha=\frac{-A(1+p)-E F}{S},\quad K_\beta=\frac{2EB}{S},\quad
 L=-K_\beta\alpha-
 \frac{[A(2+2p+\alpha)+F]\beta+2Aw^2a\alpha}{S}.
$$
Its leading coefficients have the same bounds $k_\alpha,k_\beta$. For a difference, take these coefficients at the first state multiplying $\Delta\alpha',\Delta\beta'$. Their contributions are again absorbed by the shrinking radius. The differences of coefficients multiply the derivatives of the second state, bounded by $\|\alpha\|_\sigma/(2\gamma),\|\beta\|_\sigma/(2\gamma)$. The coefficient bounds for Lipschitz differences follow from the product rule for differences in this Banach algebra. In particular the constants for $a,p,\alpha,\beta,B,S,S^{-1}$, expressed per unit $Y$, are bounded by
$$
 \frac1{2w_\alpha},\ 1,\ \frac1{w_\alpha},\ 1,\ 
 \max(1,1/(2w_\alpha)),\ \max(1,1/2,E(0)/w_\alpha),\
 \max(1,1/2,E(0)/w_\alpha)/\ell^2 .
$$
Using these constants in the displayed expressions for $C,F,K_\alpha,K_\beta,L$ gives the total lower-order Lipschitz constant
$$
 L_*=(1+\sup A)+\operatorname{Lip}(F)+\operatorname{Lip}(L)+
 \frac{\operatorname{Lip}(K_\alpha)\sup\|\alpha\|
       +\operatorname{Lip}(K_\beta)\sup\|\beta\|}{2\gamma}<747.771 .
$$
Every product estimate used in this number is explicitly expanded in the verifier. Thus $D^+Y\le L_*Y + (.872484+174.497)(e^{-2(M+1)\gamma}+e^{-2(N+1)\gamma})$ for two sections $M,N$, using the sharper rational constants in the actual computation. All initial differences vanish. The exact inequality $\exp(TL_*)\le(1-TL_*/4096)^{-4096}<2^{39}$ yields the uniform Cauchy estimate
$$
 Y(t)\le 3.375\,10^{12}\,[e^{-.01(M+1)}+e^{-.01(N+1)}].               \tag{4}
$$
The constant makes this estimate informative about large orders. The original signed M48 annular BVP was constructed from different radial data. Equation (4) applies to the sequence with the fixed outer Cauchy data used here.

Completeness yields a unique limit for the whole sequence, uniformly on the fixed strip of width .0055. In each smaller strip, differentiation in $\theta$ is continuous after a fixed strip loss. Products and $S^{-1}$ are continuous there, and (3) tends to zero. Passing to the time-integrated equations shows that the limit satisfies the unprojected evolution, is continuously differentiable radially, and has the given initial data. In particular $v=N/S=p_x$ everywhere. On the regular radial interval the coefficients are smooth through both endpoints from the inside. Successive differentiation of the evolution, with arbitrarily small angular strip losses for any fixed finite number of derivatives, gives the classical regularity needed for the Gauss equation and planar development. Fatou's lemma for the coefficient sums preserves the broader bounds at each $\sigma(t)$, including the terminal uniform strip of width .0155. Taking $N\to\infty$ gives the single-section error in (4). The same difference argument without (3) gives uniqueness among solutions obeying these analytic bounds. It also gives local uniqueness on smaller positive strips for analytic solutions in a neighborhood of the initial state by further decreasing the comparison radius. The exact R206 collar coincides on their common neighborhood by this local uniqueness. The radial analyticity there is supplied by R206; the continuation proof uses continuous radial coefficients and angle analyticity.

## Physical development on the extended annulus

The bounds give $D>.9919640$. R206's reconstruction integrates $Z_x=rw(1+p)$ and yields $Z_\theta=rw a$; the Cauchy equations give the undivided Darboux equality throughout the interval. Hence the horizontal metric $g-dZ^2$ is flat and positive. Its cover development has trivial deck motion from the same exact R206 outer circle. On every latitude the numerator of the horizontal turning formula is at least
$$
 \frac1{E(0)}-\frac{W^2(1+\sup\|p\|)\sup\|\alpha\|}{1-W^2\sup\|a\|^2}
 >.9918187 .
$$
The latitude has turning number one and is a strictly convex Jordan curve. Its support value in each fixed outward direction has strictly positive radial derivative, by the same radial frame as in R206. The full projected annulus and its isometric graph are embedded.

For the curvature assertion, the second form in Euclidean space is $\nabla_g^2 Z/\sqrt D$ in the upward orientation, with $\sqrt D>.995$. In the orthonormal polar frame, use the actual three Hessian entries from R206. Writing $S^*=1+\sup\|p\|+E(0)\sup\|\alpha\|$, the maximum absolute row sum of the shape matrix is bounded by
$$
 \frac{W}{r_*\, .995}
 \max\{\sup\|v\|+\sup A(1+\sup\|p\|)+\sup\|B\|,\ 
             \sup\|B\|+S^*\}<.54.
$$
Both principal curvatures obey the bound. The outer first and second vertical seam comparisons remain those stated in R206. This argument ends at the exactly identified macro endpoint. Extending through a support change would require new bounds for the changed real radial functions $w,A$; the Fourier-energy calculation itself did not require their complex radial extension.

[Arithmetic verifier](../scripts/resume_a1252693/geometry/radial_wiener_regular_annulus.py) · generated outward rational certificate `m48-wiener-regular-annulus.json`.

## Reproducible arithmetic

The verifier SHA-256 is `474adc945272e9735ef3ebd972b3d858266177e9fe7741fb2c1be0abe3a7f2d1`; its generated certificate has SHA-256 `e27bf8e8b0d9208aedab4b8dddbd2b180bcf55aa54d0a8efd93e77a6f14d6e28`. Reuse exactly R206's two original archives and generated collar certificate:

```bash
PYTHONPATH="$G" python "$G/radial_wiener_regular_annulus.py" \
  --shoulder "$SHOULDER/fresh-high-shoulder" \
  --ring "$ANNULUS/level1/radial-annulus" \
  --collar "$OUTPUT/m48-exact-periodic-collar.json" \
  --out "$OUTPUT/m48-wiener-regular-annulus.json"
```

Here `G` is the topic's `scripts/resume_a1252693/geometry` directory. No generated certificate or array is committed. The original radial BVP and the fixed-Cauchy-data Galerkin sequence remain distinct mathematical objects, as stated above.
