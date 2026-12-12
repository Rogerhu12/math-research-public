# R2595. A temporal right inverse for every original signed metric word, and the full-time obstruction

Use the actual Möbius action $S_b(P)=(P-b|P|^2)/(1-2b\cdot P+|b|^2|P|^2)$ from R2591. On each original time slab put $z=2u-1,\ 0\le u\le1,\ K=2048$, and
$$
 b=\delta(T_{3K}-T_K,T_{5K}-T_K,T_{7K}-T_K)(z).
$$
All components vanish at both endpoints and $|b|\le2\sqrt3\,\delta$. Take $2\sqrt3\,\delta R<1$ for $R=\sup|P|$. For every physical label and initial unit vector $v$, write $k'(u)=B'_t(v,v)/g'_t(v,v)$. Let $\Pi_n$ denote ordinary $L^2(du)$ projection onto the time polynomials of degree at most $n$. The map $w\mapsto\Pi_n(k'w)$ is onto for all $n\le340$. It admits a right inverse of norm at most
$$
 C_n=\sqrt2(4/3)^{1/4}\sqrt{n+1}\,
 \rho^5\left(\frac{1+\eta}{1-\eta}\right)^2
 \big[(\sqrt2\,\delta)^{-1}+(1+6\sqrt2)R\big].
$$
Here $\eta<7.400849\,10^{-9}$ can be replaced by that closed upper bound, and $\rho=\max D/\min D$ uses the original positive time denominator. For projection onto $\{p/D^2:\deg p\le n\}$ instead, multiply the cost by $\rho^2$. The latter space includes every original signed coordinate Gram discrepancy on its native time slab ($n=272$). This is a scalar frozen-ray assertion uniformly over all material rays. It gives no control of energy outside the projection by itself.

**Separation of the true temporal coefficients.** In a $g_0$-orthonormal pair let $Q>0$ be $D^5$ times the area of its two current tangents times $g_t(v,v)$. Uniform immersion gives $Q_{\min}/Q_{\max}\ge\rho^{-5}((1-\eta)/(1+\eta))^2$. Write $A=Qk,\ V=Q(Pk+n),\ G=Q(|P|^2k+2P\cdot n)$, with $n$ the native unit normal and $k$ the native normal curvature. By the conformal second-form identity,
$$
 E=Q k'=A-2b\cdot V+|b|^2G .
$$
These three coefficients are time polynomials of degrees at most 678, 679 and 680. Indeed for $P=U/D,\ N=U_1\times U_2,\ H=N\cdot U_{vv},\ J=|U_v|^2$, they are $D^2H,\ D(UH+NJ),\ |U|^2H+2(U\cdot N)J$. All cancellation takes place in the actual physical shape operator.

For any polynomial test $L$ of degree at most 340, use the Chebyshev measure $d\mu=dz/(\pi\sqrt{1-z^2})$ and weighted norm with weight $s=1-z^2$. The frequency bands of $EL$, centered at integer multiples of $K$, are orthogonal in that weighted norm: the coefficient products times $s$ have degree at most $2(680+340)+2=2042<K$. A nonzero band $T_j$ has squared norm one half that of its coefficient because $2j>2042$. The three separate linear bands with centers $3K,5K,7K$ imply $\|VL\|\le\|EL\|/(\sqrt2\delta)$. A fourth band at $K$ may be left unused. The quadratic carrier has only even bands, constant coefficient 3 and coefficient $1/2$ at $14K$. Thus $\|\delta^2 GL\|\le2\sqrt2\|EL\|$ and $\|AL\|\le(1+6\sqrt2)\|EL\|$. Since $Qn=V-PA$, the bracket in $C_n$ bounds $\|QL\|/\|EL\|$.

Conversion to ordinary movie time uses $s\,d\mu=(2/\pi)\sqrt{s}\,du$. Shifted Legendre orthogonality and $|P_j(z)|\le1$ give $\|L\|_\infty\le(n+1)\|L\|_{L^2(du)}$. Remove the two endpoint intervals of length $1/[4(n+1)^2]$. At least half the squared mass remains, with $s\ge3/[4(n+1)^2]$. It follows that $\|k'L\|_2\ge C_n^{-1}\|L\|_2$. For rational tests sandwich the denominator by its positive extrema. The adjoint of the projected multiplier is $L\mapsto k'L$. Inverting its positive finite-dimensional Gram matrix gives the claimed right inverse.

**What can survive outside that projection.** For the actual linearized normal equation use the scalar $a(t)=B'_t(v,v)/g_0(v,v)$, so a common target change $h$ is independent of time. For any fixed source $f(t)$, exact continuous compensation $a(t)w(t)=f(t)+h$ requires equal values of $f$ at all true zeros of $a$. Consequently $\inf_{w,h}\|aw-f-h\|_\infty\ge(\max_j f(t_j)-\min_j f(t_j))/2$. Smooth sources meeting that condition can be divided locally at simple zeros, giving a genuine solution of this scalar equation there. Multiple roots add the corresponding derivative conditions. Tangential world motion introduces additional terms and is not subject to this scalar obstruction by itself.

In $L^2$ and for $\lambda>0$, the exact regularized full-time cost is
$$
 \inf_{w,h}\big\{\|aw-f-h\|_2^2+\lambda^2\|w\|_2^2\big\}
 =\min_h\int_0^1\frac{\lambda^2|f+h|^2}{a^2+\lambda^2}\,dt .
$$
The minimizing control is $a(f+h)/(a^2+\lambda^2)$. If the only zeros are interior and simple and $f$ is continuous, dividing the minimum by $\pi\lambda$ gives the limit $\min_h\sum_j|f(t_j)+h|^2/|a'(t_j)|$. This follows by the change of variable $a(t)$ near each root and ordinary uniform decay off these neighborhoods, applied to the three moments of the weighted variance. For a positive limit, a budget $\|w\|_2\le M$ forces an RMS residual at least $c/M$ for sufficiently large $M$, by taking $\lambda$ proportional to $M^{-2}$. Rootwise targets, the outgoing connected spatial solution and its interface traces are therefore material to the passage from a temporal projection to a full physical correction. The R2599 computation addresses the original three true zeros on the fixed R2511 ray and their metric prices after preparation.

The polynomial inequalities use the classical Legendre normalization and orthogonality, G. Szegő, *Orthogonal Polynomials*, 4th edition (1975), Section 4.3 and Laplace formula (4.8.9). Equivalently NIST DLMF (14.12.7) for integer degree and order zero, continued as a polynomial identity. On the unit interval its integrand has modulus at most one. [Laplace integral](https://dlmf.nist.gov/14.12.E7). [Original true root certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/48946951703) · [R2591 physical denominator and tube verification](https://github.com/Rogerhu12/math-research-public/actions/runs/48954606751).
