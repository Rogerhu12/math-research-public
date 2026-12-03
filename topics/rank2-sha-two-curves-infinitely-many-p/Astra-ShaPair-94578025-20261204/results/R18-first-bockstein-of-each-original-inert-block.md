# R18 — The first Bockstein on each individual original inert block

**已证明，中间结果。主目标尚未解决。** Unit scalings and the original augmented matrix are those of [R5](R5-inert-kronecker-block-and-its-exact-rank.md), [R7](R7-original-pair-of-inert-blocks-with-four-dimensional-cokernel.md) and [R10](R10-the-exact-first-bockstein-of-the-original-joint-inert-block.md). The functional equation used below is [original R70 (4)](../../Astra-TwoSha-421b40c0-20261203/results/R70-actual-kronecker-kernel-and-nonzero-original-finite-moment-matrices.md).

For each $d=137,219$ let $C$ be the cokernel of the first $p^2$-by-$p^2$ augmented integral Kronecker block, with R5 and R10's unit normalizations, at a sufficiently large inert prime. The augmented zero row is $h_{0,l,d}=f_d^{(l)}(O)$. Pass to an unramified residue extension splitting the node. Then
$$
      \dim C/pC=2p-1,\qquad \dim pC/p^2C=O(\sqrt p).                    \tag{1}
$$
In particular at least $2p-O(\sqrt p)$ positive Smith exponents are exactly one. The second layer counts summands with exponent at least two and free summands, without bounding their individual lengths. For the true positive-row block its dimension still satisfies (1)'s upper bound, while the first-layer dimension is $2p-2$.

## Both actual carries

Take R10's digits $k=a+pi$, $l=b+pj$, $t=p-1-i$, $v=p-1-b$. The row and column divisors are $a!\eta^i,b!\eta^j$, the target label $X^aY^t$, the source $X^jY^v$. Reduction of the genuine normalized matrix $M$ is multiplication by $G$ in $T=\kappa[X,Y]/(X^p,Y^p)$ with digit-square coefficients $g_{u,w}=h_{u,w}/(u!w!)$, extended by zero. For $a+t\le p-2$ each indicated entry is divisible by $p$, with exact quotients
$$
 \frac{M[(a,t),(j,v)]}{p}\equiv
 \begin{cases}
 \eta_p^{-1}(t+1)g_{p+a-j,t+1-v},&j>a+1,\\
 -\eta_p^{-1}j\,g_{a+1-j,p+t-v},&v>t+1 .
 \end{cases}                                                          \tag{2}
$$
In the overlap both expressions vanish. In the first case $i\ge1$, $k\ge j$. In the exact expansion $(\eta L+p\Theta)^j\mathcal D^b H_k$, R5's $LH_k=kH_{k-1}$ makes the one-$\Theta$ term a multiple of $p(k)_{j-1}$, divisible by $p^2$ since $j>a+1$. Terms with at least two $\Theta$ are integral multiples of $p^2$ because $\Theta$ preserves the full integral open algebra. The remaining term is $\eta^j(k)_j h_{k-j,b}$. Use $k-j=p+a-j+p(i-1)$ and R5's residual recurrence. As in R10, $(k)_j/p\equiv i a!(-1)^{j-1-a}(j-1-a)!$ and Wilson gives $(-1)^{j-1-a}(j-1-a)!(p+a-j)!=-1$. Dividing by the units gives the stated coefficient, including zero if $b<i-1$.

For the second case transpose the true array by #14 R70 (4). The normalization product is symmetric. The transposed target is $(p-1-v,p-1-j)$, the source $(p-1-t,p-1-a)$. The first calculation, which only used $i'\ge1$ and $j'>a'+1$, applies when $j\ge1$. When $j=0$ the transposed row index $k'=b$ satisfies $k'<j'-1$ with $j'=i$, so both zero- and one-$\Theta$ terms vanish identically. In the nonzero case put $u=a+1-j,w=p+t-v$. The transposition factor for $(k,l)$ agrees modulo $p$ with that for $(u,w)$: the difference of total indices is $(p+1)(i+j-1)$, and $\alpha^{l-w}\bar\alpha^{u-k}=\alpha^{pj+i-p}\bar\alpha^{1-j-pi}\equiv1$ by $\bar\alpha=\alpha^p\bmod p$. Transpose the small indices back. Odd total parities vanish on both sides without dividing by their $C$ in R70. The Wilson factor becomes $-j$, proving (2) without a commutation assumption on different divided lifts.

## The two branch inputs

The quadratic initial form from R5 and R7 is $Q=c(X+rY)(X+sY)$, $crs(r-s)\ne0$, with rational coefficients after normalization by $c$. Factor $G=c f_r f_s$ in the usual formal ring with $f_z=X+zY+O(\mathfrak m^2)$. Successive homogeneous corrections exist since the two independent linear forms generate $\mathfrak m$. The factors are new coordinates and their $p$th powers generate $(X^p,Y^p)$ by Frobenius and the inverse change. Consequently $T/(G)$ is the filtered ring $\kappa[[f_r,f_s]]/(f_rf_s,f_r^p,f_s^p)$. Its graded dimensions are $1,2,\ldots,2$ in degrees $0,\ldots,p-1$ and zero above. At degree $1\le n\le p-2$ its two coordinates can be read by substituting $X=-rY,-sY$ in the homogeneous part and dividing by $Y^n$.

For $z=r,s$ use the actual kernel element $E_{z,n}=f_z^{p-1}Y^n$ in $T$. Its product with $G$ is zero since $f_z^p=0$. Lift its coefficients with zero below degree $p-1+n$. The whole image under $M$ is divisible by $p$; the divided class in $T/(G)$ gives the Bockstein. For any target $a+t\le n$ and any contributing source, $j+v-a-t\ge p-1$. At least one case of (2) therefore applies. The total degree of its $g$ is $p+1+a+t-j-v\le2$. Thus every output below degree $n$ vanishes, and the degree-$n$ part uses only the quadratic $Q$ and the truncated initial $(X+zY)^{p-1}Y^n$.

Suppress the common nonzero scalar $c/\eta_p$ and take $z=r$. Put $R=X+rY$, $S=X+sY$. Before truncating, the input $E^*=R^{p-1}Y^n$ has $X$-degree at most $p-1$. Its truncation is $E=E^*-Y^pB_0$. Hence
$$
              RS E=X^p S Y^n+Y^p B,\qquad B=r^p S Y^n-RS B_0 .
$$
The two carries have disjoint supports since the total degree is $p+1+n<2p$. Coefficientwise (2) gives the symbol
$$
 \partial_Y(SY^n)-\partial_X B+[(\partial_X(RS))E]_{Y\text{-degree}\ge p}/Y^p.
$$
The first derivative accounts for the target index $t+1$. The two last terms differentiate only the source power of $X$, with sign $-j$. Replacing $B$ by $r^pSY^n$ and $E$ by $E^*$ in this expression changes it by a multiple of $RS$, zero in the graded quotient. The high-$Y$ correction from $E^*$ has constant-in-$X$ term $(r+s)r^{p-1}Y^n$. At $X^jY^{n-j}$, $1\le j\le n$, it has coefficient $(-1)^jr^{p-1-j}(s-r)$ by the expansion of $R^{p-1}$. Evaluate on the two tangents and interchange $r,s$ for the other input. The resulting genuine symbol is
$$
 B_n=\begin{pmatrix}
 (1+r^{p-1})(s+n(s-r)) & r(1+s^{p-1-n}r^n)\\
 s(1+r^{p-1-n}s^n) & (1+s^{p-1})(r+n(r-s))
 \end{pmatrix}.                                                       \tag{3}
$$

## Counting the exceptional degrees

For these original nodes $r+s$ is nonzero in characteristic zero by the finite certificate below. Discard the finitely many primes of its vanishing, nonunits of the fixed leading coefficients, and the discriminant. Frobenius over $\mathbf F_p$ permutes $r,s$ since the normalized coefficients are rational. Thus $1+z^{p-1}\ne0$ for either root $z$: a fixed root gives $2$ and a conjugate equal to $-z$ would force $r+s=0$. Write $h=s/r\ne1$. Then (3) gives $\det B_n=P_2(n)+Ah^n+Bh^{-n}$ where $A,B\ne0$ and the quadratic coefficient of $P_2$ is $-(1+r^{p-1})(1+s^{p-1})(s-r)^2\ne0$. Indeed the off-diagonal product is $rs(1+r^{p-1}h^n)(1+s^{p-1}h^{-n})$.

For each difference $1\le d'<p$ there are at most four integers $1\le n<n+d'\le p-2$ for which both determinants vanish. When $h^{d'}=1$, subtracting gives a nonconstant linear difference of $P_2$; when $h^{d'}=-1$, adding gives a quadratic with nonzero leading term. Otherwise the two equations solve for $h^n,h^{-n}$ in terms of $P_2(n),P_2(n+d')$. Both resulting polynomials in $n$ have degree exactly two, since their leading factors are nonzero multiples of $1-h^{\pm d'}$. Their product must be one, a nonzero polynomial condition of degree four. The integers in the indicated interval remain distinct in characteristic $p$. For $Z$ exceptional degrees this gives $Z(Z-1)/2\le4(p-1)$, hence $Z\le1+\sqrt{8p}$. Every other degree contributes two independent divided classes, and these classes remain independent across degrees by their ordered leading parts. Thus the Bockstein rank is at least $2(p-2-Z)$. R10's Smith interpretation and R5's corank $2p-1$ give (1). Deleting the zero row gives a quotient of $C$, so cannot increase its second layer. R5 already computed the positive-row first layer.

## Certificate for the fixed weight-four middle coefficients

R7 identifies the cross coefficient of each actual node, up to a nonzero fixed factor, with $\Lambda_d(2)/\Lambda_d(3)$ for the primitive weight-four CM theta series of level $N=32d^2$. Its denominator is nonzero. Put $x=2\pi/\sqrt N$. Write $f_d$ in this paragraph for the normalized modular form with Fourier coefficients $a_m$ of $L(\bar\psi_d^3,s)$. Its value at $i/\sqrt N$ is $\sum a_m e^{-mx}$. Nonvanishing at that fixed point forces functional-equation sign $+1$ by the weight-four Fricke identity with real coefficients. In that case Mellin splitting at the fixed point gives $L(\bar\psi_d^3,2)=2\sum a_m(1+mx)e^{-mx}/m^2$. The precise intervals are
$$
 \begin{array}{c|cc}
 d&f_d(i/\sqrt N)&L(\bar\psi_d^3,2)\\\hline
 137&(-8028,-8015)&(0.915,0.917)\\
 219&(30470,30504)&(7.251,7.253).
 \end{array}
$$
Here are complete rational operations for their verification. For $m\le M=20d$ enumerate $u,v\in[-\lfloor\sqrt M\rfloor,\lfloor\sqrt M\rfloor]$ with $u$ odd, $v$ even, $u+v\equiv1\bmod4$, $u^2+v^2=m$. Sum $u^3-3uv^2$ and multiply by the Jacobi symbol $(d/m)$ for odd $m$; even coefficients vanish. These are the original primary generators of #16 R3. The ideal count gives $|a_m|\le\tau(m)m^{3/2}\le2m^2$. Let $x_-=11107/(10000d)<x<x_+=11108/(10000d)$ using $3.14159<\pi<3.14160$ and $1.41421<\sqrt2<1.41422$. The latter follows by squaring the two rational endpoints; the former follows from $\pi/4=4\arctan(1/5)-\arctan(1/239)$ using the alternating series through degree 13 and its next-term error. Rational comparison then gives the displayed endpoints for $x=\pi/(2\sqrt2d)$. With $D_0=10^{17}$ set
$$
 a=\left\lfloor D_0\sum_{j=0}^9(-x_+)^j/j!\right\rfloor,\qquad
 b=1+\left\lfloor D_0\sum_{j=0}^8(-x_-)^j/j!\right\rfloor .
$$
Start both integer exponential bounds at $D_0$; at each $m$ update the lower integer to $\lfloor a q_-/D_0\rfloor$ and the upper to $\lceil b q_+/D_0\rceil$. The alternating Taylor bounds put $e^{-mx}$ in the resulting interval divided by $D_0$. Multiply by $a_m$ with signed endpoint ordering and sum; for the $L$ sum also multiply by $2(1+mx)/m^2$ using both $x$ endpoints. After $m=M$ set $Y=q_+/D_0,\ Q_0=b/D_0$. Add and subtract the respective tail allowances
$$
 2Y\left(M^2\frac{Q_0}{1-Q_0}+2M\frac{Q_0}{(1-Q_0)^2}+
             \frac{Q_0(1+Q_0)}{(1-Q_0)^3}\right),\qquad
 4Y\left((1+Mx_+)\frac{Q_0}{1-Q_0}+x_+\frac{Q_0}{(1-Q_0)^2}\right).
$$
These sum the two geometric majorants at $m=M+1,M+2,\ldots$. The resulting bounds give the displayed strict intervals without evaluating transcendental functions numerically. Both original middle coefficients are therefore nonzero in characteristic zero.

## The R11 slots within this block

The mixed-family readings inside the first block have $1\le j<p$, $k=j$, $l=pj$. The target label $X^jY^{p-1}$ has degree at least $p$ and thus vanishes in $T/(G)$. Changing such entries by multiples of $p$ has zero direct effect on the first Bockstein; the deeper $j\ge p$ leave this block. More generally a matched R8 slot $k=a+pi$, $l=i+pa$ has identical source and target label $X^aY^{p-1-i}$. The single kernel $\operatorname{Ann}_T(G)$ lies in $\mathfrak m^{p-1}$: in the branch coordinates it is spanned by monomials containing $f_r^{p-1}$ or $f_s^{p-1}$. Therefore an $a<i$ matched slot has source coefficient zero in every kernel input; when $a>i$ its target dies in the quotient. When $a=i$ the signed diagonal is divisible by $p^2$ already at rank two, by R5 supplement, including $h_{0,0}=0$. The extra matched-slot divisibility under a bad usual group cannot directly change any of these first-Bockstein readings. The remaining higher Smith lengths and a fixed-prime quadratic excess for the growing determinant of R4 are not determined.

## The nonexceptional edge bands and the two endpoints

The actual algebraic number $x=s/r+r/s=32d^2r_d^2-2=4(\Lambda_d(2)/\Lambda_d(3))^2-2$ lies in $\mathbf Q\cap(-2,-1)$, where $r_d=h_{1,1,d}/h_{0,2,d}$ is R7's cross-coefficient ratio. In fact $\Lambda_d(2)/\Lambda_d(3)=(\pi/\sqrt{N})L_d(2)/L_d(3)$. Absolute convergence of the weight-four Euler product at $3$ gives $L_d(3)\ge1/\zeta_{\mathbf Q(i)}(3/2)>1/9$ by the complex absolute values of its ideal factors and $\zeta(3/2)<3$. The proven central value intervals, $N=32d^2$ and $d\ge137$ give the strict upper bound $1/2$ on the positive ratio.

Form the monic integral Dickson polynomials $D_j(x)=h^j+h^{-j}$ for $j\ge1$ with $h=s/r$. For a fixed $n\ge1$ the two possibilities for $\det B_n/(rs)$ are reductions of the rational numbers
$$
  2-D_n(x)-4n(n+1)(x-2),\qquad
  x-D_{n+1}(x)-n(n+1)(x^2-4),
$$
for Frobenius respectively fixing and swapping the roots. Both are nonzero for every $n\ge2$, since up to sign these are monic integer polynomials of degree $n$ and $n+1$ evaluated at a nonintegral rational number. At $n=1$ the first is $9(2-x)$ and the second $(2-x)(3x+5)$; $x=-5/3$ would require $(4dr_d)^2=1/6$ with $r_d\in\mathbf Q$. The numerators after clearing a fixed denominator to power $n+1$ have size at most $\exp(C_d n)$: the Dickson recurrence has exponentially bounded coefficient size, and the other terms are polynomials of degree two in $n$. Thus for all large inert $p$ and all $1\le n\le c_d\log p$ the two-dimensional graded blocks are invertible. The finite-field formulas are unchanged by $n\mapsto p-1-n$ since $h^{p-1}=1$ in the fixed case and $h^{p+1}=1$ in the swapped case, and $n(n+1)$ is unchanged modulo $p$. Hence the band at $p-1-c_d\log p\le n\le p-2$ is also invertible.

At degree zero the $r$-source gives $s(1+r^{p-1})$ up to the same common scalar, a surjection onto the one-dimensional target. At the top degree $p-1$ use the single socle source $X^{p-1}Y^{p-1}$. All lower output degrees vanish as above. On $a+t=p-1$ with $1\le a\le p-1$ the applicable calculations of (2) use $i\ge1$ in the horizontal case and $j=p-1$ in the vertical case. At $a=0,t=p-1$, the horizontal $i=0$ leaves $k=0<j-1$ so both leading terms vanish identically. The resulting polynomial up to the common scalar is
$$
           -XY^{p-2}+rs X^{p-2}Y+(r+s)X^{p-1}.
$$
Its two tangent readings are $r+r^p,s+s^p$, both nonzero, so the unique top input has rank one. The combined lower bound on Bockstein rank becomes $2(p-2-Z)+2$, and $\dim pC/p^2C\le 1+2Z$. The surplus kernel line at degree zero can only be paired to a higher missing output by terms beyond its leading symbol. Formula (3) alone does not determine such a pairing.


## Exact certificate execution

The [rational-arithmetic verifier](../scripts/certify-weight-four-middle-values.py) implements exactly the finite sums and error allowances above. Run `python scripts/certify-weight-four-middle-values.py` from this session directory. It uses only Python integers and `fractions.Fraction`; no floating point, numerical special-function evaluation, or unproved L-value nonvanishing enters. Root execution on 2026-12-04 (Asia/Taipei) returned both strict interval assertions verified. Script SHA-256: `b43cdae6477e273770fc150b7990bc9cdfd68543d1bccaba3f97190547befcb0`. The printed rational intervals are exactly those in the theorem; no generated data file is needed.
