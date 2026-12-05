# R44 supplement: the actual beta quadrature spectrum and original weights

**已证明的中间结论。** These are the actual Gaussian/zero-Radau nodes and weights of [the original integral beta model](R44-supplement-one-integral-positive-beta-model-for-the-entire-prime-window.md), with every old mark retained. They give no extra bad-prime rank defect by themselves.

Use the fixed marked formula and the local Gaussian or zero-Radau rules in the beta template. Write $p=4s+\epsilon,\ k=\lfloor s/2\rfloor$, and denote the actual normalized local rational transform by $A_s(w)/D_s(w)$. Thus $D_s$ has degree $k$; for odd $s$ the additional quadrature node is zero. This concerns all old marks in the displayed formula (1) of that template.

## One integral Jacobi polynomial, two reductions

The exact characteristic-zero reciprocal node polynomial is
$$
 D_s(w)=\sum_{j=0}^{k}{s\choose 2j}
           \frac{(1/2)_j}{(3/4-s)_j}w^j .                               \tag{1}
$$
To verify it, use the monic orthogonal polynomial for the beta measure $t^{a-1}(1-t)^{c-a-1}dt$, proportional to ${}_2F_1(-k,k+c-1;a;t)$. Its orthogonality follows by Rodrigues: differentiate $t^{a+k-1}(1-t)^{c-a+k-1}$ exactly $k$ times and divide by the weight; integrating against $t^h$, $h<k$, gives zero with vanishing boundary terms. Reversing its coefficients and normalizing the constant term to one gives ${}_2F_1(-k,1-k-a;2-2k-c;w)$. For even $s=2k$ take $a=1/2,c=5/4$; for odd $s=2k+1$ take the shifted $a=3/2,c=9/4$. In both cases the upper parameters are $-s/2,(1-s)/2$ in some order, proving (1).

Let $b_j=4^{-j}{2j\choose j}$. At the inert primes (1) has coefficient ${s\choose2j}\prod_{0\le h<j}(1-p/(4h+2))^{-1}$; at the split primes it has coefficient ${s\choose2j}b_j\prod_{0\le h<j}(1-p/(4h+4))^{-1}$. All the displayed denominators $4h+2,4h+4$ are strictly less than $p$. Expanding each product to total degree three in $p$ gives the actual polynomial modulo $p^4$.

At an inert prime,
$$
 \bar D_s(w)=\tfrac12\big((1+\sqrt w)^s+(1-\sqrt w)^s\big).
$$
Its roots are $w=((\zeta-1)/(\zeta+1))^2$ for $\zeta^s=-1,\ \zeta\ne-1$, taken modulo inversion. The coset is contained in $\mu_{p+1}$; Frobenius inverts $\zeta$ and negates its Cayley transform. The finite roots are distinct nonzero nonsquares in $\mathbb F_p$. If $s$ is odd, $\zeta=-1$ corresponds to the zero Radau node in the inverse variable.

At a split prime,
$$
 \bar D_s(w)=(1-w)^{s/2}\,P_s((1-w)^{-1/2}).
$$
This is a polynomial identity: the elementary Laplace formula for the Legendre polynomial, or expansion of its generating series, gives $\sum_j{s\choose 2j}b_j w^j$ on the right. Write $m=(p-1)/2$. For $T=(1-x)/2$,
$$
 P_s(x)={}_2F_1(-s,s+1;1;T)
 \equiv2^{-m}[X^m](X^2+2X+T)^m\pmod p .
$$
The coefficient on the right has hypergeometric parameters $-m/2,(1-m)/2;1$; here $m=2s$ and $(1-m)/2\equiv s+1\pmod p$. At the roots $T\ne0,1$ by $P_s(\pm1)=(\pm1)^s$. The coefficient is the Hasse invariant (up to the displayed unit) of $y^2=X(X^2+2X+T)$. At a root this curve is supersingular. Its purely inseparable map $[p]$ of degree $p^2$ factors as an isomorphism after relative Frobenius squared, since over the perfect algebraic closure the purely inseparable subfield of that index in this one-variable function field is its subfield of $p^2$-th powers. The isomorphism preserves the specified marked point $(0,0)$, on which $[p]$ acts as identity. For a Weierstrass model $y^2=X(X^2+aX+b)$ with this marked point, $4b/a^2$ is invariant under marked isomorphism when $a\ne0$. It is $T$ here, which proves $T^{p^2}=T$. The Legendre roots are simple: at $x\ne\pm1$ the differential equation $(1-x^2)P_s''-2xP_s'+s(s+1)P_s=0$ and $\deg P_s<p$ rule out a multiple zero by its leading local term. Pairing $x$ with $-x$ therefore gives all finite simple roots $w=1-x^{-2}$ in $\mathbb F_{p^2}$, with the odd root $x=0$ again corresponding to the Radau node zero.

The leading coefficients of these reductions are nonzero. For each positive real quadrature node its $p$-adic incarnation therefore lifts by Hensel in the unramified extension of degree at most $1$ (inert) or $2$ (split), after a choice of embedding; this also applies to the weights below. Frobenius can permute the nodes in the split case.

## Original weights to full precision

The fixed beta transform satisfies $w(1-w)M'+(1/4-w/2)M=1/4$ coefficientwise. Its matching local template therefore satisfies the exact characteristic-zero identity
$$
 w(1-w)(A_s'D_s-A_sD_s')+(1/4-w/2)A_sD_s-D_s^2/4=C_s w^s,\qquad
 C_s=-(s+1/4)\delta_s .
$$
Indeed the left side has degree at most $s$ and vanishes through $s-1$; $\delta_s=[w^s](M-A_s/D_s)$. For even $s=2k$ the quadrature error on $t^{2k}$ is the squared norm of the monic orthogonal polynomial of degree $k$, the ratio of the successive beta Hankel determinants of orders $k+1,k$. For odd $s=2k+1$ apply this to $t\,d\nu$ with the same $k$. In both cases the largest denominator Pochhammer index of the new determinant corresponds to the moment $\mu_s$; its final odd numerator is $4s+1$, occurring only once. All earlier denominator products and all numerator factors are prime to $p$, by (2) of the beta template. Thus $\delta_s$ has valuation $-1$ if $p=4s+1$, and valuation $0$ if $p=4s-1$. Accordingly $C_s$ is always a unit.

For a simple root $\rho$ of $D_s$ the quadrature mass at $\xi=1/\rho$ is exactly
$$
             w_\xi=\frac{C_s\rho^{s-2}}{(1-\rho)D_s'(\rho)^2}.
$$
This follows by evaluating the displayed differential identity at $\rho$ and taking the residue of $A_s/D_s$. The roots are also different from $1$: for inert primes the binomial formula evaluates to $2^{s-1}$ there; for split primes evaluation of the finite sum gives the nonzero leading coefficient of $P_s$, namely $2^{-s}{2s\choose s}$. Thus all these masses are units. For odd $s$, the mass at zero is the constant part at infinity, $-2C_s/{\rm lc}(D_s)^2$, by comparing top coefficients. Formula (1), simple-root lifting, and this identity give every original quadrature mass modulo $p^4$. In the native window $G_s=A_s/D_s$ has $G_s(0)=1$, hence $G_s^p-1\in p$ modulo $w^s$. In particular the complete marked scalar can be evaluated with
$$
             G_s^{-p}\equiv4-6G_s^p+4G_s^{2p}-G_s^{3p}
                                  \pmod{(p^4,w^s)} .
$$
Only these controlled denominator nodes appear in the positive powers. Their possible pole orders grow to $3p$; the whole marked matrix has no rank-$q_p$ bound from this identity alone.

## A finite harmonic measure for the inert primes

For every $0\le n<s$ the following identity holds in characteristic zero, with the coset in complex roots of unity:
$$
 L_\zeta=(\zeta-1)^2/(4\zeta),\qquad U_\zeta=(\zeta+1)^2/(\zeta-1)^2,\qquad
 \mu_n=
 \frac{\sum_{\zeta^s=-1}L_\zeta^{s-1}U_\zeta^n}
      {\sum_{\zeta^s=-1}L_\zeta^{s-1}}\,
 \frac{(3/2-s)_n}{(5/4)_n}.                                               \tag{2}
$$
The Laurent polynomials in the sums have support in $[1-s,s-1]$, so coset averaging takes the constant coefficient. With $\zeta=e^{i\theta}$ we have $L=-\sin^2(\theta/2),\ U=-\cot^2(\theta/2)$. Computing the two constant terms by the beta integral gives ratio $(1/2)_n/(3/2-s)_n$. The denominator sum is $s(-1)^{s-1}4^{1-s}{2s-2\choose s-1}$, a unit at $p$. For $p=4s-1$ the last factor in (2) is exactly $\prod_{0\le j<n}(1-p/(4j+5))$ and all $4j+5<p$, so its full precision-four correction uses only the elementary symmetric sums of degrees $0,1,2,3$ in these fixed reciprocals. This can be substituted in all coefficients of (1) in the beta template before taking any power; no single unmarked moment replaces an original scalar.

More explicitly let $\chi$ be the quadratic character of $\mathbb F_p$, extended by $\chi(0)=0$, for $p\equiv3\bmod4$. Then the reduction of (2) gives the fixed-kernel finite harmonic formula
$$
 \mu_n\equiv
 \frac{\displaystyle\sum_{r\in\mathbb F_p^\times}
    \frac{\chi(r)}r\,\bigl(1-\chi(1-r)\bigr)\bigl(1-\chi(1+r)\bigr)
    (1-r^{-2})^n}
 {\displaystyle\sum_{r\in\mathbb F_p^\times}
    \frac{\chi(r)}r\,\bigl(1-\chi(1-r)\bigr)\bigl(1-\chi(1+r)\bigr)} .
$$
To verify the multiplicities, lift each $\zeta$ to $\eta\in\mu_{p+1}$ with $\eta^2=\zeta$. These are precisely the nonsquares in this norm-one torus. Write $\eta=c+ir$ with $c,r\in\mathbb F_p,\ c^2+r^2=1$; then $L=-r^2,\ U=1-r^{-2}$ and $r^{2s-2}=\chi(r)/r$. For $r\ne0,\pm1$, lifts exist with $\eta$ nonsquare exactly when $1-r,1+r$ are both nonsquares. In fact if $\eta=(a+ib)^2$, then $1\pm r=(a\pm b)^2$. Conversely square roots of $1+r,1-r$ reconstruct $a,b$ of norm one, with signs giving both possible real parts $c$. Each admitted $r$ has two choices of $c$; at $r=\pm1$ it has one iff $p\equiv3\bmod8$, exactly half weight, because $\chi(2)=-1$ in that class and $+1$ at $p\equiv7\bmod8$. These are precisely the multiplicities produced by the two character factors. Dividing by the denominator cancels all common constants. Nonvanishing of that denominator follows from the explicit Laurent constant term above.

Thus there is a genuine $O(p/8)$ local finite node set with controlled weights, and on inert primes its residue is a fixed rational harmonic kernel on two quadratic character conditions. This leaves open the required additional bad-prime rank defect for a single archimedean nonzero fixed determinant.
