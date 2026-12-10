# The first positive Smith layer as a finite Weil trace of the original degree-ninety sections

Let $C=-27P(w^6)(\sigma/w)^{90}/64$ and $B=(\sigma/w)^{90}$ on $E_1:y^2=x^3+1$, with $dz=dx/(2y)$ and $w=x^{-1/2}$. Keep the [degree-fourteen polynomial with its original local tests](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). For an admitted inert prime $p$ put $r=p+1$, $q=p^2$, $g=(1+p\delta)/(1-p\delta)$, $\delta^2=-3$, and $u=a\log g$ for a positive multiple $a$ of $r$. Use the unramified coefficient ring $\mathcal O$ and residue field $k$. Put $Y=\gamma-1$ for the marked norm-one generator $g$. The bounded coordinate $F=D_C/D_B\in\mathcal O[[Y]]$ gives $F(g^{as}-1)=R_{as}=C^{(as)}(0)/B^{(as)}(0)$. Its constant term is zero. The hypothesis that the usual primary group for $E_{225}/\mathbf Q$ is infinite gives $F'(0)=0$ by the [signed comparison](2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md).

We give two exact descriptions of the entire first residual matrix in [the linear-window determinant](2026-12-10-a-linear-window-and-an-exact-anti-diagonal-valuation-for-the-original-divided-angular-moments.md). One uses the finite angular masses. The other computes the same entries directly from a stride-$r$ quotient of the **two specified rational Taylor series**. In the range of the result it needs terms of the original curves only through degree $2mr$.

## The residual determinant

Let $p>2m+1$. Put $\phi(s)=F(e^{us}-1)$ and $K(s)=\phi(s)/s^2$, analytic at zero under the hypothesis above. Its integral Taylor numerators are
$$
 F(e^X-1)=\sum_{d\ge0}\eta_d X^d/d!,\qquad
 \eta_d=\int_{\mathbf Z_p}x^d\,d\mu(x),
$$
with $\mu$ the integral measure of $F$. In particular $\eta_0=\eta_1=0$. For all integral $n$ and $0\le i,j<m$ define
$$
             S_{ij}=u^{-i-j-2}\Delta^{i+j}K(n),
                  \qquad \Delta K(s)=K(s+1)-K(s).                    \tag{1}
$$
These entries are integral, with
$$
       \overline S_{ij}=
       \frac{\bar\eta_{i+j+2}}{(i+j+1)(i+j+2)}.                       \tag{2}
$$
Indeed $\Delta^e$ kills degrees below $e$ and sends $s^e$ to $e!$. With $e=i+j$, a term of higher degree $d$ after scaling by $u^{-e-2}$ has valuation at least $(d-e)v_p(u)-v_p((d+2)!)$. This is positive for $e<d$ and $e+2\le2m\le p-2$: below $p$ there is no factorial denominator, and for $d+2\ge p$ one has $d+2-v_p((d+2)!)\ge p-1$. This proves (2). The determinant valuation of the original matrix $(K(n+i+j))$ is $m(m+1)v_p(u)+v_p(\det S)$ because both forward-difference changes have determinant one. The number of positive or infinite Smith exponents of $S$ is precisely $m-\operatorname{rank}_k\bar S$. For $90\mid a$ one can choose the same linear window giving nonzero rational determinant at the anchored prime $89$.

Write $m_x\in k$ for the reductions of $\mu(x+p\mathbf Z_p)$, for $x\in\mathbf F_p$. Let $M(X)\in k[X]$, $\deg M<p$, interpolate $m_x$. The two zero moments imply $\deg M\le p-3$, by summing powers over the whole $\mathbf F_p$. Define $Q(X)$ by integrating $M$ twice with zero constants. Its degree is at most $p-1$, so all the denominators in these two integrations are units. For $0\le e\le2m-2$, the sum $\sum_x Q(x)x^e$ equals $-[X^{p-1-e}]Q$. The relevant coefficient in $Q$ is $[X^{p-3-e}]M/((p-2-e)(p-1-e))$. Therefore
$$
                      \overline S_{ij}=\sum_{x\in\mathbf F_p}
                                      Q(x)x^{i+j}.                    \tag{3}
$$
The masses here are those of the entire ratio $F$. For example they may be obtained by the finite Fourier transform $p^{-1}\sum_{j=0}^{p-1}\zeta^{-jx}F(\zeta^j-1)$ before reduction. In the primitive terms the ratio at level one is evaluation of the two tame section sums at the same norm orbit, with the half-Weil phase as in [the complete finite-flat spectrum, (4)–(5)](2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md).

## The group coordinate on the first connected torsion scheme

Work on the special fiber $E_1[p]$, of coordinate ring $k[t]/t^q$ for any Néron parameter $t$ at the origin. The series $z=\log_{E_1}(t)$ and its inverse are integral through degrees strictly below $q$. For the inverse this follows from the height-two estimate $v_p([z^j]t(z))\ge -(j-1)/(q-1)$ over the unramified coefficient ring; inversion of a series with unit linear term then gives the assertion for $z(t)$. Thus $z$ is a legitimate **truncated** coordinate in this ring. For a Teichmüller unit $\zeta\in\mu_{q-1}$ the action is $[\zeta]^*z=\bar\zeta z$ there, by the formal logarithm identity in characteristic zero.

On the full finite flat group $E_1[p]$ the endomorphism $[g]$ is the identity. The rigidified norm-one action $\rho(g)$ therefore multiplies the restricted theta line by a regular unit $K_g$, independent of its trivialization. It satisfies $K_g^p=1$ and $K_g(0)=1$. The first-level phase calculation in the linked finite-flat spectrum gives
$$
                 K_g([\zeta]P)=K_g(P)^{N(\bar\zeta)} .
$$
Indeed over the generic fiber the phase of a nonzero point is a fixed primitive $p$-th root to a fixed unit times the norm of its CM Tate coordinate modulo $p$. Both sides equal one at the origin. Equality on that generic fiber gives equality in the finite flat algebra, then in its reduction. The exponent on a $p$-th root is read modulo $p$.

Put $Z=\log_{<p}K_g=\sum_{i=1}^{p-1}(-1)^{i-1}(K_g-1)^i/i$ in the special fiber. The one-variable truncated logarithm commutes with raising $K_g$ to an integer power, as $(K_g-1)^p=0$. Thus $Z$ transforms by $\bar\zeta^{p+1}$ under all $\mu_{q-1}$. Among $0\le j<q$ there is just one degree with this character. Consequently
$$
                     Z=c z^r,\qquad
      c=\overline{\left(\frac{r\log g}{p}\right)
                       \left(p[z^r]\log B(z)\right)}\in k^\times .   \tag{4}
$$
To check the scale, for $\alpha=1+p\delta$, $\bar\alpha=1-p\delta$ the value of $K_g$ at $[\bar\alpha]P$ is the restriction of the function $B(\alpha z)/B(\bar\alpha z)$ on $E_1$. The two pullbacks have equal degree and the same flat multiplier, and $B(0)=1$. In the resulting coordinate at $P$ the Lie-variable ratio is $B(gz)/B(z)$. Up to degree $r$ the logarithm of this ratio and its truncation at power $p-1$ coincide, since its positive terms start in degree at least six. Its degree-$r$ coefficient is $(g^r-1)[z^r]\log B$. The quotient $(g^r-1)/p$ reduces to $r\log(g)/p$. Finally $p[z^r]\log B$ has the unit residue of the degree-$90$ curvature: $B=(\sigma/z)^{90}(xz^2)^{45}$, and $\log(xz^2)$ is integral in degree $r$ by the inverse-coordinate estimate and the start in degree six. The curvature and its nonzero supersingular Cartier residue are computed in [the exact Newton weights](2026-12-08-the-exact-newton-weights-of-the-supersingular-derivative-and-its-original-coefficient-subsequences.md). This gives (4) with the action $\rho(g)$ evaluating additive pullback by $g$.

## Reading the same matrix from two fixed Taylor series

Write $C_{\mathscr T}=\sum_{\epsilon\in\mu_r}\rho(\epsilon)C$ and $B_{\mathscr T}=\sum_{\epsilon\in\mu_r}\rho(\epsilon)B$. Their quotient is regular at zero, with denominator a unit in a rigidified algebraic frame. In the characteristic-zero Gaussian trivialization a norm-one ratio acts on the additive parameter by its scalar with the rigidification at zero preserved. For a global ratio $\alpha/\bar\alpha$ this follows by pulling back the common equal-degree sections by $\alpha,\bar\alpha$; the equal Hermitian forms and even degree give identical multipliers. For the tame $\epsilon$ the same Taylor identity follows by approximating with such CM ratios in $\mathcal O_{K,p}^{\times}$, using the integral formal action. Equivalently it is the angular average in [the exact Newton weights, (1)–(4)](2026-12-08-the-exact-newton-weights-of-the-supersingular-derivative-and-its-original-coefficient-subsequences.md). Thus set
$$
 H_p(V)=\frac{\displaystyle\sum_{j\ge0}[z^{rj}]C(z)\,V^j}
              {\displaystyle\sum_{j\ge0}[z^{rj}]B(z)\,V^j}
                  \quad\text{over }\mathbf Q .
$$
One has $(C_{\mathscr T}/B_{\mathscr T})(z)=H_p(z^r)$. Both tame sums are integral in the common formal algebraic frame, and $B_{\mathscr T}(0)=r$ is a unit. The coordinate change to $z$ is integral through $q-1$, so the coefficients of the **quotient** $H_p$ through degree $p-1$ are $p$-integral. Its two input series are divided in characteristic zero before reducing.

On the first torsion scheme the series operator $F(\rho(g)-1)$ multiplying $B_{\mathscr T}$ to give $C_{\mathscr T}$ is just multiplication by $F(K_g-1)$. Using (4) and the truncated exponential therefore gives
$$
            \bar\eta_j=j!\,c^{-j}\overline{[V^j]H_p(V)}
                  \qquad(0\le j<p),\qquad
 \overline S_{ij}=(i+j)!\,c^{-i-j-2}
                         \overline{[V^{i+j+2}]H_p(V)} .               \tag{5}
$$
In particular the scale $c$ separates into row and column units, and can be omitted when computing rank.

There is also a purely algebraic description of each summand on this finite scheme. Given $\epsilon$, choose a global norm-one ratio $u_0=\alpha/\bar\alpha$ prime to $p$ with $u_0\equiv\epsilon\bmod p$. Such a ratio exists by the residue norm sequence for $\mathbf F_{p^2}/\mathbf F_p$. Let $j_\epsilon=\log(u_0^r)/(r\log g)\bmod p$. The action of a principal unit equal to $g^{j_\epsilon}$ modulo its $p$-th powers on this level is multiplication by $K_g^{j_\epsilon}$. Hence the contribution of $\epsilon$ is obtained from $\rho(u_0)$ by multiplying by $\exp_{<p}(-j_\epsilon Z)$. In the $B$-frame the ratio $(\rho(u_0)C)/B$ restricted to $E_1[p]$ is obtained from $C(\alpha z)/B(\bar\alpha z)$ by pullback under $[\bar\alpha]^{-1}$ on the finite group; for the denominator use $B$ in both slots. These globally defined rational functions have regular values near the origin since the reference has value one. In the sigma formula their common multipliers cancel. This construction keeps the residual principal-unit phase for a lift specified only modulo $p$.

Finally let $\lambda=\operatorname{ord}_Y(\bar F)$. When $\lambda<p$, the first nonzero $\bar\eta_j$ is at $j=\lambda$. If $m\le\lambda-1$, (2) has zero entries for $i+j<\lambda-2$ and unit entries on that anti-diagonal whenever it meets the square. Its rank is exactly $\max(0,2m+1-\lambda)$: discard the forced zero rows and columns, then use the first nonzero anti-diagonal on the remaining square. If $\lambda\ge p$, all entries in (2) vanish in the stated range. For smaller $\lambda$ relative to $m$, (3) or (5) retains the actual higher coefficients. This is where the original marked data affect the excess over the determinant valuation $m(m+1)v_p(u)$. A support bound by a Jacobi node count or nonvanishing at infinitely many primes does not follow from the general rank formula.