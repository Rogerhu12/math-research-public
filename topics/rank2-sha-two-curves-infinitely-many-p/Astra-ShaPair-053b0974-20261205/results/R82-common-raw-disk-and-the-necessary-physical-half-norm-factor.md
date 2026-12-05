# A common analytic disk for the raw sources, and the necessary norm factor for every physical source

Let $f$ be the true compact Hodge section of R65 and retain the fixed good smooth frame, parameter $z$, Gaussian directions $\gamma_i=\alpha_i/\bar\alpha_i$, distinct prime norms $\ell_i$, and activation bounds $k_i$ of [R77](R77-compatible-global-analytic-preimages-of-the-original-compact-jet.md). Put $r=3$. The covariant physical difference in the normalized horizontal frame is $T_{\gamma_i}-1$, with $T_bF(u)=F(bu)$.

Under the cofinite joint usual-Sha-infinity hypothesis of R77, there are fixed integral triangular operators $U_i$ and one compatible family of actual raw and physical sources $w_i$, $Y_i=U_i w_i$, of orders $\ge k_i$, satisfying
$$
 f=\sum_i (T_{\gamma_i}-1)^rY_i.
$$
All raw and physical smooth coefficients through $H$ have **one** rational integer denominator $\le e^{C_SH}$. In the same solution, at all archimedean embeddings and every degree $n>0$, with changing constants depending just on the fixed data,
$$
  |[z^n]w_i|\le C^n,\qquad
  |[z^n]Y_i|,\ |[u^n]Y_{i,\rm hor}|\le C^n\,\ell_i^{rn/2}.                 \tag{1}
$$
Thus the series of raw sources converges normally on one common complex disk at every embedding. The same holds for the rescaled complex functions $Y_i(z/\bar\alpha_i^r)$ in the fixed smooth trivialization. Coefficientwise finite summation of the unscaled physical differences still gives the original $f$.

For **any** locally finite compatible physical solution with the same distinct Gaussian directions, good frames and a global denominator $d_H\le e^{C_SH}$ of all its physical coefficients through $H$, each direction's first nonzero smooth coefficient $y_{i,n_i}$ necessarily satisfies
$$
  \max_\sigma|\sigma(y_{i,n_i})|\ge e^{-C_Sn_i}\ell_i^{rn_i/2}.             \tag{2}
$$
This lower bound requires no choice of a triangular operator or raw source. The simultaneous quadratic tame-unit theorem therefore forces infinitely many nonzero directions in every such solution, so the norm factor in (1) cannot be absorbed into a common exponential height bound for the physical inputs. The new normalization changes the two local lattices at $\ell_i$; the earlier assertion using a contracting map at *both* split embeddings is specific to the earlier choice.

## A local integral source with one-sided scaling

Over every $v\mid\ell_i$ set
$$
 R_i=T_{\bar\alpha_i^r}(T_{1+\ell_i}-1)^r,\quad
 D_{i,n}=\bar\alpha_i^{rn}\ell_i^{r(1+v_{\ell_i}n)} .
$$
Here and below $D_{i,n}$ is an element of $\mathbf Z[i]$. At both split embeddings $\bar\alpha_i^r$ is an $\ell_i$-adic integer, and $T_{\bar\alpha_i^r}$ is bounded integral in the actual ordinary Serre–Tate parameter and frame. On the horizontal frame the diagonal entry of $R_i$ at $n$ is $\bar\alpha_i^{rn}((1+\ell_i)^n-1)^r$. The same diagonal holds in the smooth positive jet basis by triangular conjugation. Its ideal at each $v\mid\ell_i$ is precisely $D_{i,n}\mathcal O_{E_v}$ by the odd-prime lifting-the-exponent identity.

Choose by columns a global lower triangular matrix $U_i$ over $\mathcal O_E$ with diagonal $D_{i,n}$ and with
$$ U_i=R_i V_{i,v},\qquad V_{i,v}\text{ integral triangular and invertible}
             \quad(v\mid\ell_i). $$
At the starting row the quotient of the diagonal entries is a local unit. At each later row $n$, the lower previously chosen coefficients prescribe a residue for the new entry of $U_i$ modulo the local $D_{i,n}$, since the free entry of $V_{i,v}$ is multiplied by the local diagonal of $R_i$. CRT over $v\mid\ell_i$ prescribes an integral coset modulo $D_{i,n}\mathcal O_E$. Choose its representative in $D_{i,n}$ times a fundamental parallelotope of $\mathcal O_E$ in Minkowski space. All archimedean absolute values of $D_{i,n}$ are equal, hence all entries of $W_i=\operatorname{diag}(D_{i,n})^{-1}U_i$ are bounded by a constant depending only on $E$, and its diagonal is one. Its triangular inverse entries through degree $n$ are bounded by $(1+C_E)^n$. Away from $\ell_i$ the two matrices $U_i^{\pm1}$ are integral because all diagonal entries are local units.

At either embedding over $\ell_i$ the *output* factors on the full positive smooth disk, including all annuli, as
$$
 (T_{\gamma_i}-1)^r U_i=
 (T_{1+\ell_i}-1)^r
  \left(\sum_{k=0}^r(-1)^{r-k}\binom rk T_{\alpha_i^k\bar\alpha_i^{\,r-k}}\right)V_{i,v}.       \tag{3}
$$
Each scalar in parentheses is an $\ell_i$-adic integer, including the possible units at an endpoint. The finite sum thus sends the entire integral ST section lattice into itself. The scalar substitutions before $V_{i,v}$ commute in the horizontal frame. In particular (3) lies in the full principal difference image required in R77 without any division by the wild logarithm.

## One rational affine solution at each successive degree

Use R77's local sector pivots and degree-by-degree additive strong approximation. Every permitted nonpivot condition at $v\nmid\ell_i$ permits arbitrary integral kernel modifications since $U_i$ is integral invertible there. At an input with $v\mid\ell_i$ the raw coefficient is free integral, and (3) gives its bounded contribution, including the principal sector after factoring the chosen wild difference. The coefficient of the current global raw variable in the smooth affine equation is now
$$
  \lambda_{i,n}=(\gamma_i^n-1)^rD_{i,n}
     =(\alpha_i^n-\bar\alpha_i^n)^r\,\ell_i^{r(1+v_{\ell_i}n)}
       \in i^r\mathbf Z\setminus\{0\}.                                        \tag{4}
$$
Thus all integral degree-$n$ kernel modifications below preserve the simultaneous local conditions and all previously constructed coefficients. This is the same affine existence argument as R77: on each true sector at each place one pivot is already available, the free diagonal coefficients there are units, and only finitely many places have nonintegral constraints at the one finite step. CRT on the resulting rational hyperplane realizes them simultaneously. At the fixed bad places the first good direction remains the fixed pivot. The section is supported on positive degrees divisible by four.

For completeness, the denominator estimates of R77 apply to these same corrected rows. At each nonprincipal unit pivot the good direction is an integral automorphism in its tame sector. On the principal sector factor all good free differences by the chosen wild difference to order $r$ using the integral binomial quotients. At a prime dividing the norm of an active direction use (3) with its integral raw input; the factor in parentheses stays bounded on every sector. Subtract the free contributions and apply exactly the R77 inverse bound to the true target component. On the ordinary nonexceptional primes outside $S$ this gives integrality, and on the inert primes the through-$H$ bound is $-H/[p(p+1)]-O(1+\log_p(2H))$. The sparse exceptional tame places retain the rough R77 bound with $H/(p-\chi_{-4}(p))$ in place of $H/[p(p+1)]$. The finite bad places use the fixed horizontal pivot, complete free integral raw components, integral $U_i$ and $\ell_i$ prime to those places, as before. The previously proved sum of these costs is $O_S(H)$, simultaneously across all active jets and places. An integral adjustment in the homogeneous kernel does not change the prescribed free components' integrality; the same pivot proof determines their valuation bounds after every such adjustment.

## Covering the actual translated hyperplane

At degree $n$ write $y_{i,n}$ for the physical horizontal scalar. With the common algebraic parameter and frame change, changing the degree-$n$ raw coefficient by $a$ changes $y_{i,n}$ by $\beta_nD_{i,n}a$, for one common $\beta_n\ne0$ satisfying $|\beta_n|^{\pm1}\le C^n$ at every embedding. This follows from the constant change of frame times the $n$th power of the nonzero tangent of the change of parameters. Set
$$ x_i=y_{i,n}/(\beta_nD_{i,n}),\qquad R_{m+1}=h_n/\beta_n, $$
where $h_n=[u^n]f_{\rm hor}$ and the active list has $m$ members in order of increasing norm. The exact affine equation is $\sum_{i=1}^m\lambda_{i,n}x_i=R_{m+1}$. These $x_i$ incorporate all previously fixed lower-degree contributions, so their initial magnitudes can be arbitrary.

Two uniform bounds are used here. The positive-density fixed ray prime theorem gives $\ell_{i+1}/\ell_i\le C$. Applying Mignotte–Waldschmidt, *Linear forms in two logarithms and Schneider's method (III)*, Corollary 13.1, to $\gamma_i^n$ and the root of unity $1$ gives
$$ -\log|\gamma_i^n-1|\ll (1+\log\ell_i)(1+\log n)^2. $$
The degrees are two, the principal complex logarithm is bounded by $\pi$, the absolute logarithmic height is $(\log\ell_i)/2$, and $\gamma_i$ is nontorsion by its two valuations. With $\ell_i\le (C\log(2n+10))^{200}$ the right side is $o(n)$ uniformly as $n\to\infty$. Also $\ell_i^{r(1+v_{\ell_i}n)}\le(\ell_i n)^r\le e^{O(n)}$. Consequently at every embedding
$$
  |\lambda_{1,n}|^{\pm1}\le e^{Cn},\qquad
  |\lambda_{m,n}|^{-1}\le e^{Cn},\qquad
  |\lambda_{i+1,n}/\lambda_{i,n}|\le e^{Cn}.                                 \tag{5}
$$
The archimedean bound $|R_{m+1}|\le e^{Cn}$ follows from the positive complex radius of $f_{\rm hor}$.

Start with any actual simultaneous local affine lift. Process $i=m,m-1,\dots,2$, reserving the first coordinate. Add
$$             a(\lambda_{1,n}e_i-\lambda_{i,n}e_1),\qquad a\in\mathcal O_E,  $$
to its **raw** coefficients. It adds exactly the same vector to $x$ and keeps all earlier (higher-index) choices intact. Minkowski fundamental-parallelotope rounding at all embeddings makes
$$
  \left|x_i-\frac{R_{i+1}}{\lambda_{i,n}}\right|
       \le C_E |\lambda_{1,n}|.
$$
Define $R_i=R_{i+1}-\lambda_{i,n}x_i$. Crucially the new error is **reset**, so $|R_i|\le C_E|\lambda_{i,n}\lambda_{1,n}|$ independently of earlier errors and the number of columns. Equation (5) bounds $|x_m|\le e^{Cn}$ initially and every $|x_i|\le e^{Cn}$ thereafter. At the end the affine equation itself gives $x_1=R_2/\lambda_{1,n}$ and (5) again bounds it. If the list consists only of the anchor, its single coefficient is $R_2/\lambda_{1,n}$. This treats each required translated coset; a homogeneous short vector alone would not give the construction.

It follows that $|y_{i,n}|\le |D_{i,n}|e^{Cn}$. In the fixed analytic change back to the smooth frame the contribution from each horizontal degree $k\le n$ has coefficient at most $C^n$, uniformly in $k$, by Cauchy on a fixed small circle. Since
$$ |D_{i,k}/D_{i,n}|\le k^r\qquad(1\le k\le n), $$
the normalized smooth coefficients $[z^n]Y_i/D_{i,n}$ also have a common exponential bound. Applying the above uniformly bounded triangular inverse $W_i^{-1}$ proves the bound for all raw coefficients in (1). The number of directions activated by degree $n$ is at most $(C\log(2n+10))^{200}$, proving normal convergence of both stated rescaled series on a sufficiently small common disk. This changes no term of the original unscaled formal identity.

## Why one half of the bad-prime norm is necessary

Consider any compatible physical solution as in (2), independently of this construction. Fix a nonzero $Y_i$ and its first degree $n_i$. Discard the finitely many bad marking norms. At every place $v$ above the ideal $(\bar\alpha_i)$ the scalar $\gamma_i$ has rationally normalized valuation $-1$. Every other $\gamma_j$ is a unit since the norms are distinct. Those other normalized angular substitutions are integral in the smooth disk, by the ordinary unit changes to the ST frame; this applies to every coefficient through $n_i$. Since only finitely many directions occur through that degree, $d_{n_i}$ clears their entire contribution at this place. The target $f$ is good integral. The degree-$n_i$ term from $Y_i$ itself is $(\gamma_i^{n_i}-1)^r y_{i,n_i}$, because its lower coefficients vanish. Thus the algebraic integer $d_{n_i} y_{i,n_i}$ belongs to $(\bar\alpha_i)^{rn_i}\mathcal O_{E_v}$ at every such $v$. It is globally divisible by the same integral ideal, so its absolute norm is at least $\ell_i^{rn_i[E:\mathbf Q]/2}$. This proves (2), including all archimedean embeddings. Under the R77 activation bound the uniform logarithmic estimate in (5)'s proof also transfers this lower bound to the first output coefficient with only another $e^{O(n_i)}$ loss. The finite-direction theorem applies to the smooth physical inputs and excludes eventual finite support whenever $d_H\le e^{C_SH}$. It is the normal, unscaled physical sum that this argument excludes; the analytic raw sums just constructed retain the original angular actions only after applying their individual $U_i$.

Archimedean logarithm estimate: Mignotte–Waldschmidt, [Corollary 13.1](https://www.numdam.org/item/AFST_1989_5_S10__43_0.pdf).

## A quantitative consequence for the same actual support

Let $A_H=\{i:\operatorname{ord}(w_i)\le H\}$ and $B_H=\prod_{i\in A_H}\ell_i$. The [R81 support supplement](R81-supplement-the-product-of-actually-contributing-hecke-norms.md) uses only the actual ordinary integrality outside its sparse exceptional set and the unchanged quadratic tame-unit functional. Both hypotheses hold for the present family by (3) and the local construction above. Hence $B_H>H^{1/3000}$ for all sufficiently large $H$, so $\max_{i\in A_H}\ell_i\gg\log H$ and $|A_H|\gg\log H/\log\log H$.

Define the archimedean coefficient growth of the actual active physical jets by
$$
 K_H=\max\left(1,\max_{i\in A_H,\,1\le n\le H,\,\sigma}|\sigma([z^n]Y_i)|^{1/n}\right).
$$
The lower bound (2), applied at each active source's first nonzero coefficient, gives $K_H\ge c_S(\log H)^{3/2}$. Conversely (1) and the activation bound give $K_H\le C_S(\log(2H+10))^{300}$. In particular $\log K_H\asymp_S\log\log H$. The lower exponent $3/2$ refers to this new one-sided construction and, as a necessary lower bound, to any compatible physical solution with these directions and exponential common denominators. The exponent $4$ previously computed for the particular R77 triangular normalization is not assigned to the present normalization.
