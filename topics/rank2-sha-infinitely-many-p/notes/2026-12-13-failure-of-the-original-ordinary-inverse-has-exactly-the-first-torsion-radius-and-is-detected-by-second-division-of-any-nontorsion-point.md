# Failure of the original ordinary inverse has exactly the first torsion radius and is detected by second division of any nontorsion point

Use the original $A:y^2=x^3+225$, the fixed marked function $G$ vanishing at $O$, and the [mixed formal inverse](2026-12-13-differential-independence-of-all-mixed-prime-inverses-and-the-precise-local-pole-filtration-of-the-original-source.md). At a sufficiently large ordinary connected mark above $p$, take integral Laurent $P$, multipliers $\delta_i$ which each generate $(\mathbf Z/p^2)^\times$, and positive denominator depth $H=\sum_i h_i$. Write
$$
   \prod_i(\sigma_{\delta_i}-1)^{h_i}Y=P(\sigma_{\delta_i})G,\qquad
                        Y(O)=0,\qquad \sigma_\delta F(Z)=F([\delta]Z).
$$
The selected formal solution is the one given by coefficientwise division in the invariant additive coordinate. We take $P$ with nonzero specialization as in the mixed comparison, which also covers composite multipliers whenever the indicated specialization is nonzero. Let $d_p$ be the central order of the original series and $b_p$ that of the multiplier numerator at the trivial angle. Write $Y=\sum_{n\ge1} y_n t^n$ in the Néron parameter $t=-x/y$, and normalize $v(p)=1$. Then
$$
 \begin{array}{ll}
 H\le d_p+b_p:&Y\text{ is integral on the whole open unit disk};\\
 H>d_p+b_p:& \displaystyle\liminf_{n\to\infty}\frac{v(y_n)}n=-\frac1{p-1}.
 \end{array}                                                        \tag{1}
$$
In the second case the radius is exactly $r_1=p^{-1/(p-1)}$, the first connected torsion radius. In particular convergence on any disk even slightly larger already implies the full integral-germ conclusion. For $P=1$ and $H=4$ the strict second alternative suffices for finiteness of the entire usual primary group on the original curve.

For any fixed nontorsion $P_0\in A(\mathbf Q)$ take the actual rational point $Q=[\#A(\mathbf F_p)]P_0$ in the unramified formal group. In its actual connected $\pi^2$-division fiber there are at least $p^2-p$ nontorsion points $W$ with $v(t(W))\le1/(p(p-1))$. At any such point the alternatives are convergence to an integral value or
$$
             \liminf_n n^{-1}v(y_n t(W)^n)
                         =v(t(W))-1/(p-1)\le-1/p .                  \tag{2}
$$
A primitive connected $\pi^2$-torsion point gives equality in the last bound. If $v(t(Q))=1$, every one of its $p$ first division points already suffices, with right side $-1/(p(p-1))$. These are tests for convergence of the original Néron Taylor series. Formal substitution into the additive series and then taking a logarithm on remote torsion can give a different evaluation and is not used in (2).

## The positive additive radius

Use an integral ordinary formal isomorphism $u$ with the multiplicative formal group over completed unramified coefficients. Integral changes of parameter with unit linear term preserve convergence on every open disk of radius at most one: both inverse substitutions contract each such Gauss norm. In particular they preserve the radius whenever it is strictly less than one. In the additive variable $z=\eta^{-1}\log(1+u)$, $\eta$ a unit, the input $G$ has radius at least $r_1$, since the exponential converges there and the original germ is integral. Multiplication on the $n$th coefficient by the Laurent numerator is bounded, and away from zero the reciprocal denominator grows at most polynomially in $n$. In fact $v(\delta_i^n-1)$ is zero unless $p-1\mid n$, and otherwise equals $1+v_p(n)$. On $|u|<r_1$, $|\log(1+u)|=|u|$. Thus every selected inverse converges at least on this disk. The first line of (1) follows from the full ordinary integrality comparison. To prove the sharp converse we give the small family of locally analytic tests which detects the original order.

## Difference estimates for the logarithm on units

For $j\ge0$ define $f_j(x)=\mathbf1_{\mathbf Z_p^\times}(x)(\log_p\langle x\rangle)^j$ on $\mathbf Z_p$, with the ordinary $p$-adic logarithm. For $\Delta f(x)=f(x+1)-f(x)$,
$$
          v(\Delta^n f_j(0))\ge n/(p-1)-O_{p,j}(\log(n+2)).          \tag{3}
$$
On a unit residue class $a+p\mathbf Z_p$, $1\le a<p$, expand in powers of $x-a$ using $\log_p a+\log(1+(x-a)/a)$. The coefficients of the $j$th power have valuations bounded below by $-O_{p,j}(\log(k+2))$ at degree $k$, since each product uses at most $j$ positive indices with denominators at most $k$. For $k>n$ the contribution of the monomial to the $n$th difference is divisible by $p^k$ before this coefficient. For $0\le k\le n$ apply finite Fourier inversion on the residue class. Its contribution before the coefficient equals
$$
  p^{-1}\sum_{\zeta^p=1}\zeta^{-a}
     \left.(Z\,d/dZ-a)^k(Z-1)^n\right|_{Z=\zeta}.
$$
The differential expression is an integer linear combination of
$(n)_l Z^l(Z-1)^{n-l}$ with $0\le l\le k$, where $(n)_l=n(n-1)\cdots(n-l+1)$. The latter integer is divisible by $l!$ and has valuation at least $l/(p-1)-O_p(\log(n+2))$. For $\zeta\ne1$, add $(n-l)/(p-1)$ from the remaining power. For $\zeta=1$ only $l=n$ survives. These bounds prove (3) after summation over the finitely many residue classes and the convergent $k$-tail.

## Testing a series on a disk beyond the first torsion

If an Amice series $B(u)=\sum b_nu^n$ converges on a disk of radius larger than $r_1$, the functional
$$
                    [B,f_j]=\sum_{n\ge0}b_n\Delta^n f_j(0)
$$
converges by (3) and is continuous in every Gauss norm of radius $r$ strictly between $r_1$ and the convergence radius (and below one). For an integral measure this is its usual integral, by Mahler's expansion. For any study unit $\delta\in\mathbf Z_p^\times$,
$$
                   [\sigma_\delta B,f_j]=[B,f_j(\delta\,\cdot)] .      \tag{4}
$$
For a monomial $u^n$ the Amice transform is that of the finite signed sum of Dirac masses at the integers $0,\ldots,n$ with the binomial difference weights; (4) is the pushforward identity. Pass to Taylor truncations using the continuity just proved, $\|(1+u)^\delta-1\|_r\le r$, and the fact that $f_j(\delta\,\cdot)$ is a constant linear combination of $f_0,\ldots,f_j$.

Suppose $Y$ converged beyond $r_1$. On these logarithm tests each operator $f(x)\mapsto f(\delta_i x)-f(x)$ lowers the degree in $\log_p\langle x\rangle$. The product of $H$ such operators kills every $f_j$ with $j<H$. By (4) the bounded measure of $P(\sigma)G$ would have all its first $H$ logarithm moments zero on the units. Expanding the Mellin transform at central weight in characteristic zero says its order is at least $H$. Its order is exactly $d_p+b_p$ by the original multiplier identity. If $H>d_p+b_p$ this is a contradiction. Together with the lower radius and the nonarchimedean Cauchy–Hadamard formula this proves (1).

## The actual division points

Good ordinary connected $\pi$-power torsion corresponds under the integral isomorphism to multiplicative $p$-power torsion. The $\pi^2$-division points above a point reducing to $O$ are all formal: reduction of $[\pi]$ is purely inseparable. They form a torsor for $A[\pi^2]$. Two points of valuation strictly greater than $1/(p(p-1))$ have difference with that same strict inequality, so their difference cannot be primitive $\pi^2$-torsion. At most $p$ such points occur in the fiber. The remaining points give (2) directly from (1). For $v(t(Q))=1$, the equation for a first inverse in multiplicative coordinates is $(1+u)^p-1=u'$, up to an integral unit automorphism preserving the valuation on the target. Its Newton polygon gives valuation $1/p$ for each root, as its constant term has valuation one and the intermediate binomial coefficients are divisible by $p$. This proves the last assertion. The radius criterion alone does not establish how often the strict alternative occurs as the study prime varies.
