# R1304. The normalized first Heegner reference residue is the logarithm of the fixed point

**Proved.** The complete marked second shell has normalized uniformizer trace $-1/\lambda_p$. The first residue of every normalized reference coefficient is an explicit multiple of the elliptic logarithm of the fixed point $(6,12)$ divided by $p$. The original first derivative remains in the numerator.

Use the fixed master fine-level marking, the inert prime $p>7$, $d=p+1$, the equianharmonic Picard--Fuchs family, and the complete true first-layer trace of the two Heegner systems. We determine the changes of parameter, the lower ramification coefficient and the normalized reference trace, with their signs. In the common residue field,
$$
 a_{i,d}=h_{i,d}\quad\text{in characteristic zero},\qquad
 \frac{\operatorname{Tr}(X_C)}p\equiv-\lambda_p^{-1},\qquad
 h_{E,d}\equiv \lambda_p\alpha\frac{\log_A P_0}{p}\pmod p.                \tag{1}
$$
The point $P_0=(6,12)$ on $A=E_{-72}$ and the fixed scalar $\alpha$ are those of $\operatorname{Tr}(y_{E,1})=-d\alpha P_0$. In the last expression the logarithm is extended by the unique prime-to-$p$ torsion lift of the reduction. At these primes $P_0$ lies over the unramified base, so the quotient by $p$ is integral. The unit $\lambda_p=p[t^d]A(t)\bmod p$ is given by the first Picard--Fuchs product of the uniform integral Taylor calculation. All conclusions apply to the originally transported physical map; an additional change of horizontal scale would change the coefficient, so we specify that scale.

## From the algebraic chart to the weakly ramified quotient

At the chosen central marking write $\tau=B(t)/A(t)$ with $\tau'(0)=1$ and $t$ from $y^2=x^3+tx+1$. The strict initial parameter for linearizing the integral tame torus is $t$ itself. The true averaging construction of the local shell now gives
$$
 u(\tau)=d^{-1}\sum_{\zeta\in\mu_d}\zeta^{-1}t(\zeta\tau)
        =\tau+e\tau^{d+1}+\cdots .
$$
The group action on the horizontal ratio used here is exact, and on the integral algebraic parameter the averaging gives an integral parameter $u=t+O(t^2)$. Write $R=A/(B/t)$ as above. Inverting $t=\tau R(t)$ gives
$$
 e=\frac{[t^d]R(t)^{d+1}}{d+1},\qquad p e\equiv\lambda_p\pmod p .
$$
In fact $R$ has integral lower coefficients and $p[t^d]R=\lambda_p\bmod p$. Comparing the coefficients of $u(\tau)^n$ gives $h_{i,d}=a_{i,d}$ and $h_{i,2d}=a_{i,2d}+de\,a_{i,d}$. The only two indices that can contribute to the latter coefficient are $n=2d,d$.

The actual reciprocity generator acts on $\tau$ by $b=t_0/\bar t_0$ up to simultaneous inversion, with $v_p(b-1)=1$. The integral source action therefore sends
$$
 u\longmapsto b u+e b(b^d-1)u^{d+1}+\cdots,\qquad
 X=u^d\longmapsto b^dX+d e b^d(b^d-1)X^2+\cdots .
$$
The omitted coefficients in the second expression are integral because this is the actual integral Honda framing automorphism. At a level-two argument $X_C$, a uniformizer of the weakly ramified degree-$p$ extension $L/\Phi$, all terms of degree at least three disappear after subtraction, division by $X_C^2$ and reduction. The linear difference contributes $(b^d-1)/X_C$, of positive valuation. Thus the ramification coefficient of the first-layer calculation equals
$$
 \nu=\overline{(\gamma X_C-X_C)/X_C^2}
   =d\,\lambda_p\overline{(b^d-1)/p}.
 \tag{2}
$$
It is a nonzero trace-zero element of $\mathbf F_{p^2}$: $b^\sigma=b^{-1}$ implies $\sigma((b^d-1)/p)\equiv-(b^d-1)/p\bmod p$, and $d,\lambda_p$ are rational at this place. In particular $\nu^{p-1}=-1$.

## The first zero of the opposite period solution

Let $C_{1,j}=[t^{3j}](B/t)$, $C_{0,j}=[t^{3j}]A$, so
$$
 C_{1,j}=\left(-\frac1{324}\right)^j
    \prod_{r=0}^{j-1}\frac{(12r+5)(12r+11)}{(3r+4)(r+1)},\qquad
 C_{0,j}=\left(-\frac1{324}\right)^j
    \prod_{r=0}^{j-1}\frac{(12r+1)(12r+7)}{(3r+2)(r+1)} .
$$
Put $N=(p+1)/3$. The first nonintegral coefficient of $B/t$ is at $3j=3pN=pd$, and its valuation is $-1$. Indeed, at the level of divisibility by $p$ the $C_1$ product has nonnegative count in every initial segment, since one numerator is divisible before $3r+4$ first hits $p$. The first denominator divisible by $p^2$ occurs when $3r+4=p^2$, at $j=(p^2-1)/3$. From this $j$ up to $j<pN$ the remainder $j\bmod p$ lies between $(2p-1)/3$ and $p-1$. In each such partial block both numerator hits have occurred: their positions are of the shape $(p-a)/12$ and $(7p-a')/12$, with $\{a,a'\}=\{5,11\}$. There is only one extra denominator hit at that first level. This positive first-level surplus pays the single $p^2$ loss. At $j=pN$ all first-level blocks are complete, whereas that single $p^2$ factor still occurs in the denominator and no such numerator factor has appeared. The first possible multiples of $p^2$ in the two numerator progressions are $5p^2$ and $11p^2$, since $p^2=1\bmod12$, and both exceed all numerator terms through $j=pN$. No higher power matters here.

In fact
$$
 p C_{1,pN}\equiv p C_{0,N}=\lambda_p\pmod p.                              \tag{3}
$$
In any complete block $r=pu+h$, $0\le h<p$, remove the unique term divisible by $p$ from each of the two numerator and denominator progressions. Each of their four remaining products reduces to $-1$, hence their ratio to $1$. Dividing each removed factor by $p$ leaves the exact numerator pair $12u+1,12u+7$ and the denominator pair $3u+2,u+1$. The product of these removed ratios as $u$ runs from $0$ to $N-1$ is the product for $C_{0,N}$ without its power of $-1/324$. The extra scalar $(-1/324)^{(p-1)N}$ is one modulo $p$. Since multiplication by $p$ makes each side a unit, reduction gives (3) despite the one genuine denominator $p$ in either product.

We identify the source period at the level-two point $t_C$. It satisfies $v_p(t_C)=1/(pd)$, since $u=t+O(t^2)$ is strict integral. At that valuation the initial nonconstant term of $B(t)/t$ of valuation zero upon evaluation is the one of degree $pd$. Before degree $pd$ the coefficients are integral; all positive lower terms have positive valuation. At degrees $pd<n<p^3-1$ the first-level count is nonnegative and the second-level deficit at most one, hence the evaluated terms have strictly positive valuation. For $n\ge p^3-1$ use $v_p([t^n]B/t)\ge-\lfloor\log_p(n+1)\rfloor$ and $n/(pd)>\lfloor\log_p(n+1)\rfloor$ for $p>7$ in this range. The same estimates give convergence on the open unit disk.

The period $A(t_C)$ is nonzero. Its unique term of least valuation is its degree-$d$ term, with valuation $-1+1/p$. All earlier nonconstant coefficients are integral; later ones with $n<2p^2-1$ have valuation at least $-1$, since the first $3r+2$ divisible by $p^2$ equals $2p^2$ and the factorial has no $p^2$ factor over this range. For the remaining $n<p^3-1$ the lower bound $-2+n/(pd)$ is strictly above $-1+1/p$, and beyond this range the logarithmic estimate suffices. The complete Gross--Hopkins period ratio and the Picard--Fuchs ratio agree on the open disk as meromorphic functions: they agree up to the fixed diagonal horizontal scaling near the canonical center, have the same horizontal initial lines, and the two convergent horizontal solutions above extend that ratio to this disk. Every nontrivial element of $1+p^2\mathcal O_\Phi$ modulo rational scalars fixes the level-two CM point and multiplies the horizontal ratio by its norm-one scalar. A fixed value of the ratio must be $0$ or $\infty$. The denominator is nonzero, so $B(t_C)/t_C=0$. Its evaluated series and (3) now give
$$
 \overline{X_C^p/p}=\overline{t_C^{pd}/p}=-\lambda_p^{-1}.
 \tag{4}
$$
Here the first equality uses $u_C/t_C\equiv1$ in the residue field of the extension.

## The trace and the actual fixed point

Write $\varphi(X)$ for the reduced action of $\gamma$. It starts $X+\nu X^2$. On the reduced power series ring, the trace operator for the degree-$p$ extension acts as
$$
 \sum_{j=0}^{p-1}(\varphi^*)^j=(\varphi^*-1)^{p-1}.
$$
This is the polynomial identity in characteristic $p$, regardless of the action on the rest of the formal deformation disk. Since $(\varphi^*-1)(X^r)=r\nu X^{r+1}+\cdots$, applying the right-hand side to $X$ gives $(p-1)!\nu^{p-1}X^p$ plus terms of degree greater than $p$. For the equality on the actual uniformizer modulo $\mathfrak m_L^{p+1}$, discarded coefficient multiples of $p$ multiply positive powers of $X_C$ and therefore lie in that ideal. Hence
$$
 \operatorname{Tr}X_C\equiv-\nu^{p-1}X_C^p\pmod{\mathfrak m_L^{p+1}}.
$$
By (2) and (4), this is exactly $\operatorname{Tr}(X_C)/p=-\lambda_p^{-1}\bmod p$ in the unramified residue field. Substitution in the genuine first-layer reference trace gives (1).

Combining this with the uniform integral Taylor calculation determines the complete first residue of the canonical reference series for all $k\ge1$,
$$
 p^{k-1}h_{E,kd}\equiv
 \frac{\binom{kd}{k}}{kp+1}\lambda_p^k\alpha\frac{\log_A P_0}{p}\pmod p .
$$
At the same level the original numerator satisfies
$$
 a_{B,2d}\equiv
 d\,\lambda_p^2\,\overline{(b^d-1)/p}\ 
     \overline{F'(0)}\,\bar\alpha\,\overline{\log_A P_0/p}.
$$
This formula removes the unknown geometric scale and gives the entire *reference* residue in terms of the fixed nontorsion point. It leaves both the depth of its local logarithm and the original numerator derivative at the study prime; full-depth nonvanishing of the fixed point's logarithm does not by itself determine the latter.
