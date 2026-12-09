# The full normalized parent trace on low polynomials and its first-derivative formula on the supersingular roots

For sufficiently large $p\equiv-1\bmod 6$, put $h=(p+1)/3$, $n=h-2$, $m=\lfloor p/12\rfloor$. On $E_t:y^2=x^3+tx+1$ use $v=x_0t^3$, $x_0=-4/27$. Write $J$ for the normalized degree-$m$ supersingular Jacobi polynomial, $W=(1-v)^{-1}$, and $H=W/B^2$ for the fixed period expression. Let $b$ be the coarse coordinate of a cyclic $p^2$-quotient of the CM center and $b_1$ the coordinate of its degree-$p$ parent. Set $L_2=\mathbf Q_p(b)$ and $L_1=\mathbf Q_p(b_1)$ of degrees $ph,h$, respectively. The parents are exactly the first zeros of $A$, and
$$
        \mathcal O_{L_1}/p=\mathbf F_p[v]/v^h,\qquad b_1\longmapsto v.
$$
All roots and correspondences in this note are on this same coarse disk. These identifications, the original marking, and the trace at the closed point are established in [the parent correction and the fixed moments](2026-12-09-the-first-correction-to-the-parent-isogeny-and-the-fixed-moments-of-the-complete-marked-primitive.md). Here we compute the trace on the entire length-$h$ ring.

For $Q\in\mathbf Z_p[v]$ of degree $<p$ let
$$
      \mathcal L_p(Q)=\frac1p\operatorname{Tr}_{L_2/L_1}Q(b)\bmod p .
$$
The integral trace formula is
$$
 \boxed{\displaystyle
 \mathcal L_p(Q)=
 \frac{1-v}{H_h}\sum_{l\ge0}
      [x^{h+pl}]\frac{Q(x)}{(1-x)J(x)^2}\,v^l
      \pmod{v^h}.}                                                   \tag{1}
$$
Here and below functions on the right of residual identities use the reductions of their coefficients. The entire image of (1), as $Q$ varies over the stated low polynomials, is the reduction of the rational space
$$
                  J(v)^{-1}\mathbf F_p[v]_{\le m+1} .
 \tag{2}
$$
For the original complete weight the only evaluations in (1) are its value at the cusp and its first derivatives at the $m$ simple roots of $J$. Their exact multipliers are given below.

## From the full modular trace to the relative trace

Let $\Psi(X,Y)$ be the integral coarse modular polynomial of the preceding source. Its reduction is $(Y-X^p)(Y^p-X)$ and its coefficient at $X^{p+1}$ is a unit at $Y=0$. The full Hecke sum
$$
       \mathcal H_p Q(Y)=\sum_{X:\,\Psi(X,Y)=0}Q(X)
$$
uses all $p+1$ neighbors, counted with multiplicity. Newton's identities show that the coefficients of this rational function are integral at the $p$-adic disk of $Y=0$ because the leading coefficient of $\Psi$ is a unit there. Its reduction is $Q(Y^p)$ over $\mathbf F_p(Y)$: there is one root $Y^p$ and one inseparable root of multiplicity $p$. Thus $\mathcal D_p Q=(\mathcal H_p Q(Y)-Q(Y^p))/p$ is integral as a rational function regular on that disk. One sees this coefficientwise by clearing a power of the leading coefficient. For $Y=b_1$ the one back edge has coordinate zero and the remaining $p$ roots give exactly the relative conjugates of $b$. This also follows from the exact factor $X$ in $\Psi(X,b_1)$ and the orbit calculation in [the actual parent field](2026-12-09-the-degree-p-trace-at-each-parent-of-the-original-period-zeros-and-its-integral-native-moment-pairing.md). We obtain
$$
 \frac1p\operatorname{Tr}_{2/1}Q(b)
    =\mathcal D_p Q(b_1)+\frac{Q(b_1^p)-Q(0)}p
    \equiv \mathcal D_p Q(b_1)\pmod {p\mathcal O_{L_1}}.
 \tag{3}
$$
Indeed $v_{L_1}(b_1^p/p)=p-h\ge h$.

Over the ordinary function field the branch with $X=Y^p\bmod p$ is
$X=Y^p+pL_{\rm can}(Y)\bmod p^2$, with
$$
    L_{\rm can}(Y)=\frac{\Psi(Y,Y^p)/p}{Y-Y^{p^2}}\quad\bmod p .
$$
This follows by Taylor expansion at the simple mod-$p$ root over $\mathbf F_p(Y)$. The numerator is integral. Its residual order at $0$ is $2h$, by the exact factorization $\Psi(Y,0)=c_0 D_1(Y)^3$, $D_1(Y)=Y^h+p e(Y)$ with $e(0)$ a unit, and symmetry, as proved in [the correction formula, (2)–(4)](2026-12-09-the-first-correction-to-the-parent-isogeny-and-the-fixed-moments-of-the-complete-marked-primitive.md). In particular $L_{\rm can}$ is regular there and vanishes to order $2h-1$. The difference between the full divided operator and the normalized trace from the other $p$ ordinary branches is the rational function $Q'(Y^p)L_{\rm can}(Y)\bmod p$, which vanishes on $Y^h=0$. This calculation uses the ordinary branch in the function field, followed by this explicitly regular difference on the coarse disk.

## The Cartier expression in the coarse coordinate

Write $q_T$ for the Tate parameter. At the cusp the canonical quotient uses $q_T^p$. The $p$ remaining quotients use $\zeta_p^j q_T^{1/p}$, $0\le j<p$. Their sum divided by $p$ sends any integral series $\sum a_k q_T^k$ to $\sum a_{pk}q_T^k$. Its reduction on $Q(v)$ therefore coincides with
$$
                  \frac{\mathrm{Cartier}(Q(v)\,dq_T/q_T)}{dq_T/q_T}.
$$
All the coefficients of $Q$ reduce to $\mathbf F_p$. Set $D=q_T\,dv/dq_T$. Since $1/D=D^{p-1}/D^p$, the last expression equals the coefficient of $dv$ in $\mathrm{Cartier}(QD^{p-1}\,dv)$. The standard Tate identity $q_T dj/dq_T=-j E_6/E_4$ and $v=j/(j-1728)$ give $D=v(v-1)E_6/E_4$. In the frame $\omega_t=g\,du/u$, the short Weierstrass invariants $c_4=-48t,c_6=-864$ give $E_6/E_4$ a nonzero constant times $g^2/t$. The Hasse invariant in this frame is $H_p(t)=g^{1-p}$ under the same normalization up to a nonzero constant. Its polynomial on $E_t$ is a nonzero constant times $tJ(v)$. These identities hold on the ordinary marked component by their Tate expansions. Thus $D^{p-1}$ descends to the following rational function in the coarse ordinary coordinate, up to a nonzero scalar:
$$
                  v^{p-1-h}(1-v)^{p-1}/J(v)^2 .
$$
Indeed the extra power from $t^{-(p-1)}H_p(t)^{-2}$ is $t^{-(p+1)}=x_0^h v^{-h}$. Cartier on the rational function field extracts indices congruent to $p-1$, takes inverse Frobenius on constants and divides the resulting exponents as usual. Using $(1-v)^{p-1}=(1-v^p)/(1-v)$ proves the right side of (1) up to one common unit. This represents the ordinary normalized trace on the complete function field by the cusp expansion principle. The preceding regularity argument and (3) identify its expansion at the parent with the actual relative trace after reduction. For $Q=1$ its value is identically one. Its constant term before rescaling is $[v^h]W/J^2=H_h\ne0$, since $B=J\bmod(p,v^p)$. This fixes the common unit in (1).

## Values and derivatives at the supersingular coordinates

Let $K_Q$ be the polynomial part of $Q(x)/((1-x)J(x)^2)$ at infinity. It has degree strictly below $p$. The roots $\alpha$ of $J$ are simple, and $J(0)J(1)\ne0$. Take partial fractions over their splitting field. A pair of terms with denominators $1-x/\alpha$ and $(1-x/\alpha)^2$ and numerators $a_\alpha,b_\alpha$ contributes
$$
   \frac{\alpha^{-h}\big(a_\alpha+(h+1)b_\alpha\big)}{1-v/\alpha^p}
$$
to the series in (1). When $Q=1$ this contribution vanishes at every root because the full answer is constant, and the poles $\alpha^p$ are distinct from each other and from the cusp. For general $Q$ its multiple by $Q(\alpha)$ therefore cancels. Differentiating the numerator at the root gives the remaining term, since
$$
 b_\alpha(1)=\frac{1}{\alpha^2(1-\alpha)J'(\alpha)^2}.
$$
The cusp for $Q=1$ also gives $H_h=1/J(1)^2$. We obtain the explicit rational function whose first $h$ coefficients give the normalized trace:
$$
 \mathcal L_p(Q)=
 \frac1{H_h}\left[
 \frac{Q(1)}{J(1)^2}+(1-v)
 \left([x^h]K_Q
       -\sum_{J(\alpha)=0}
       \frac{\alpha^{-h-1}Q'(\alpha)}
       {(1-\alpha)J'(\alpha)^2(1-v/\alpha^p)}
 \right)\right]\pmod{v^h}.                                      \tag{4}
$$
The polynomial $K_Q$ contributes only its coefficient at $h$ because $\deg K_Q<p$. The rational functions in (4) are defined over $\mathbf F_p$ by descent.

To prove equality in (2), first use Hermite interpolation of degree $\le2m$ over a splitting field to prescribe the $m$ derivatives $Q'(\alpha)$ and the value $Q(1)$ independently, taking the values at the $m$ roots to be zero. These polynomials have $K_Q=0$. Their images span the constant and the $m$ distinct pole contributions. The one additional polynomial $Q=x^h(1-x)J(x)^2$ has degree $h+2m+1<p$ and gives just $(1-v)/H_h$. This extra linear polynomial is independent of the preceding rational functions. The $m+2$ images remain independent after reduction modulo $v^h$: their common denominator is $J(v)$, and their numerators have degree at most $m+1<h$. Scalar extension and descent complete the dimension calculation.

## The complete marked moment

Use the fixed weight $Q_\infty(v)=v^2\mathfrak P(v)/H(v)=v^2T(v)/U(v)$, with the complete $f_2$ in $T$. Let $Q_p$ denote its truncation through degree $h$. The earlier coefficient calculation proves that this polynomial is integral, including its top coefficient. It has $[x^h]K_{Q_p}=0$. Formula (4) at $v=0$ and the original normalization yield
$$
 \boxed{\displaystyle
 \tau_p N_p(0)^2\equiv
     \frac{Q_p(1)}{J(1)^2}
       -\sum_{J(\alpha)=0}
       \frac{\alpha^{-h-1}Q_p'(\alpha)}
            {(1-\alpha)J'(\alpha)^2}\pmod p .}                  \tag{5}
$$
Moreover the full normalized trace of this $Q_p$ vanishes modulo $p\mathcal O_{L_1}$ if and only if $Q_p(1)=0$ and $J\mid Q_p'$ modulo $p$. This uses injectivity in (2). Vanishing of (5) imposes one specified sum of the cusp and root contributions.

For comparison with the original isogeny identity, the fixed untruncated function has the exact period expression
$$
       Q_\infty=x_0^2\, Z\int_0^Z Y\,dZ/Z^2,\qquad Y=A F_2,\quad Z=tB/A .
$$
This follows by the change of variable in the defining Euler integral for $T$. At a child $Z=0$, in any local primitive of $Y_C(Z)dZ/Z^2$, the coefficient of $Z^{-1}$ is $-Y_C(0)$. Multiplication by $Z$ therefore has constant term $-Y_C(0)$, independent of the integration constant and of a possible $Z\log Z$ term. The degree-$p$ sum of these constants with the common $x_0^2$ is $x_0^2Y(0)=0$, by the exact identity $\sum_CY_C=-Y$ on each parent and the order-six zero of the original $F_2$. This is a local Laurent and logarithm calculation on the separate child disks. Formula (5) retains the full Taylor cutoff from the center; replacing it by the regularized constant on each child would lose the original endpoint.
