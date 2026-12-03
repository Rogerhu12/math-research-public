# The original first signed digit as Cartier evaluated at the Gaussian center

Use either actual reference chart of R23, R25 and R27, with $F=F_\theta$, $b=1$ or $3$, $z=ct^2,\ c=27/(4b^6),\ d(t)=1-ct^2$, original periods $B,T=tU$ and $X=T/B$. The symbol $d(t)$ in this file means the indicated polynomial. The superscript $p$ on a scalar below is the residue-field Frobenius, not an omitted normalization. We work at a sufficiently large inert $p\equiv3\bmod4$ and the same marked square center $O$ and algebraic Hodge frame as R23. Enlarge its finite residue field $k$ if necessary. Set $M=p+1$. The algebraic test below is on the actual fixed fine curve over $k$.

Let $h=H_p/H'_p(0)$ be R63's polynomial period column: $H_p=[x^{p-1}](x^3-b^2x+t)^{(p-1)/2}$. Thus $h=t+O(t^3)$, is odd of degree $<p/6$, has simple roots, and $(d h')'=(5c/36)h$. Put $b_<(t)=[B(t)]_{\deg\le p-3}\bmod p$, a polynomial with $b_<(0)=1$. All the terms in this truncation are $p$-integral by the Picard–Fuchs recursion of R63. Write $\mathcal C$ for absolute Cartier on differentials, with
$$
 \mathcal C\left(\sum_j a_jt^jdt\right)
           =\sum_n a_{pn+p-1}^{1/p}t^n dt
$$
at this marked nonsingular parameter. The rational one-form and its central reading are
$$
 \omega_{p,F}=\frac{\bar F(t)b_<(t)}{d(t)h(t)^2}\,dt,\qquad
 \boxed{\quad \bar\kappa_{F,p+1}
       =\left(\frac{\mathcal C\omega_{p,F}}{dt}(O)\right)^p. \quad}       \tag{1}
$$
Here the bar on $F$ denotes reduction of the original algebraic section in the original frame on the fine cover; $\bar F$ has order four at $O$ by R25. In particular $\omega_{p,F}$ is regular there. If $c_b^{\rm node}\in k^\times$ is the constant denoted $c_b=-D_b^2$ in R27's first scaled isogeny fiber, its original arithmetic normalization gives
$$
   \overline{I_{*,F}/p}
       =-\frac1{M c_b^{\rm node}}\left(
                   \frac{\mathcal C\omega_{p,F}}{dt}(O)\right)^p .        \tag{2}
$$
In particular an infinite usual primary group for that curve forces the central value in (1) to vanish. A nonzero value is the original *unit first-digit* condition, stronger than nonvanishing of the unrestricted characteristic-zero slope.

**Proof of the evaluation.** The Wronskian gives $dX=dt/(d B^2)$, so that the unscaled original moment is
$$
 \kappa_{F,M}=\operatorname{Res}_{t=0}\frac{F B^M\,dt}{d T^{M+1}}
             =[t^M]\frac{F B^M}{d U^{M+1}}.
$$
Since $F=O(t^4)$ only the terms of $B,U$ through degree $p-3$ can enter. On those terms their coefficients are integral and $U\equiv h/t$: the odd solution and $h$ have the same normalized first coefficient and the recursion denominators are units throughout this range. This avoids imposing any choice on the free coefficient at degree $p$ in a characteristic-$p$ odd solution. Both $B$ and $U$ start $1+O(t^2)$. In the requisite truncated $k$-algebra their $p$-th powers therefore equal one. With $M=p+1$, the reduced coefficient becomes
$$
 [t^M]\frac{\bar F b_<}{d(h/t)^2}
     =[t^{p-1}]\frac{\bar F b_<}{d h^2},
$$
which is (1). The divided central primitive formula in R27 gives (2), including its sign. All these are statements about the actual first node average and the fixed original section.

## The companion period uses one two-cusp logarithm

Choose $s$ with $s^2=1/c$. Write $D_r=1/(d(r)h'(r)^2)$ at a root $r$ of $h$, and $C_p=-1/(2cs h(s)^2)$. Define
$$
 R_p(t)=\sum_{h(r)=0}\frac{D_r}{t-r},\quad P_p(t)=h(t)R_p(t),\qquad
 L_{p,s}(t)=-2\sum_{\substack{1\le j<p\\ j\ {\rm odd}}}\frac{(t/s)^j}{j}.
$$
Both $R_p,P_p$ descend to the coefficient field of $h$. The differential $dt/(d h^2)$ has double-pole coefficients $D_r$ and zero simple residues at the roots: the ratio of the simple coefficient to the double one is $-d'(r)/d(r)-h''(r)/h'(r)=0$. Its remaining finite poles are $\pm s$ with opposite simple residues $C_p,-C_p$. It is regular at infinity. Partial fractions on the rational $t$-line give the global identity
$$
 \frac{dt}{d h^2}=-d R_p+
   C_p\,d\log\frac{1-t/s}{1+t/s}.
$$
Thus $P_p$ is the even polynomial of degree less than $\deg h$ with
$$
                  P_p h'-P_p' h=\frac{1-h^2/h(s)^2}{d(t)},\qquad
                  P_p(0)=1.                                             \tag{3}
$$
It is unique in that degree: a difference gives a rational function $P/h$ with zero derivative. Such a rational function is a $p$-th power over the algebraic closure; with only simple possible poles and vanishing at infinity it is zero. These formulas use the entire algebraic Hasse column and the single fixed rational function $(1-t/s)/(1+t/s)$.

More explicitly, as Laurent series at $O$ one has
$$
               b_</h=R_p-C_p L_{p,s}+O(t^{p-2}).                       \tag{4}
$$
Indeed the original determinant $BT'-B'T=1/d$ holds in the degrees $\le p-2$ when the factors are reduced and replaced by $b_<,h$. The possible error has degree $\ge p-1$, using the even/odd parities. After division by $h^2$, the derivatives of both sides of (4) agree modulo $t^{p-3}$; the truncated logarithm has the required derivative in these degrees. The principal parts agree, and the constants vanish by oddness. The remaining low exponents are prime to $p$, which gives (4). Consequently one can equivalently replace $b_<$ in (1) by
$$
                    P_p-C_p h L_{p,s}.                                  \tag{5}
$$
Their difference is $O(t^{p-1})$; multiplication by $\bar F/(d h^2)=O(t^2)$ cannot affect (1). Interchanging the two choices of $s$ negates $C_p$ and $L_{p,s}$ together.

The Hasse function is a coefficient of the Frobenius/Cartier action for the fixed elliptic family. Formula (5) describes precisely the second, center-normalized period jet that also enters: the polynomial $P_p$ has increasing allowed degree, and the logarithm is truncated for the selected prime. Evaluation is at the original marked $O$ throughout. R63 proves that the global relative curvature of the *raw* primitive on the Hasse column is nonzero for each large inert $p$; its other supersingular residues do not give (1). Conversely (1) is the exact original central *first* digit. It supplies neither nonvanishing for infinitely many $p$ nor a bound on the higher digits when its value is zero.
