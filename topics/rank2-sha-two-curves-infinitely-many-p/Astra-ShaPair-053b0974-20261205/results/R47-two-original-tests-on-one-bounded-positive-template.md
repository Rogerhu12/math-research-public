# R47. Two complete original tests on one bounded positive template

**已证明的中间结论。** The original scalars admit simultaneous positive rational models of bounded degree at every finite precision. An explicit conditional row on a tagged model has an exactly paid CRT cost; it yields no new nonvanishing prime. Use the full marked inputs of [R44](R44-one-reciprocal-mark-and-one-delannoy-reflection-table-at-all-primes.md) and its [positive beta model](R44-supplement-one-integral-positive-beta-model-for-the-entire-prime-window.md).

Fix a sufficiently large good prime $p=4s+\epsilon$, $\epsilon=\pm1$. Use the entire original signed lists $(u,\gamma)$ for $d=137,219$ from R44. With $\lambda=16u^4$, write
$$
 F_{d,+}=\sum\frac{\gamma u}{1-\lambda X},\qquad
 F_{d,-}=4X\sum\frac{\gamma u^3}{1-\lambda X},\qquad
 J_d(w)=\frac{F_{d,\epsilon}(-w/(1-w))}{\sqrt d}(1-w)^{s-1-p/2}.
$$
These are rational-coefficient germs after the displayed normalization, integral through degree $s$ away from the fixed bad primes. Both $F$'s have zero constant term (the positive sector uses the rank-two center). R44's Pfaff formula gives the scalar
$$
 C_{d,p}=(-1)^s H_{d,p}/\sqrt d=[w^s]J_d M(w)^{-p},
 \qquad M={}_2F_1(1,1/2;5/4;w).
 \tag{1}
$$
In particular $C_{d,p}\equiv [w^s]J_d\bmod p$. Indeed the coefficients of $M$ through $s-1$ are $p$-integral, $J_d(0)=0$, and the truncated $p$-th power of a unit with constant 1 is 1 modulo $p$ in this range. The identity $H_{d,p}=-2(-2)^{p-1}d^{p/2}c_p(d)$ gives $C_{d,p}\in\mathbf Q$ and the original usual bad hypothesis implies $C_{d,p}\in p^4\mathbf Z_p$. We use precisely these normalized scalars.

## Two trace equations

Write $j_{d,i}=[w^i]J_d\bmod p$ and
$$
 V_d(t)=\sum_{j=1}^s j_{d,s-j}t^j/j\in\mathbf F_p[t].
 \tag{2}
$$
The degree is at most $s-1$. Every nonzero $\mathbf F_p$-linear combination of these two polynomials is nonconstant for all sufficiently large primes, uniformly in both classes. Indeed a constant combination must vanish at $t=0$. Its vanishing implies that the corresponding combination of the two $J_d$'s vanishes to order $s$. Multiplication by the common unit $(1-w)^{1+p/2-s}$ and the invertible change $X=-w/(1-w)$ preserve that order. The two fixed rational functions $F_{d,\epsilon}/\sqrt d$ have disjoint nonempty sets of actual poles. Here the original dyadic fiber pairs $P,T_0-P$ give the same $u$ with the same sign, and the other $\mu_4$ translates have a different dyadic mark. Equality of fourth powers between the two lists would identify the odd-order component up to a unit and sign, impossible for the two distinct primitive odd conductors. Multiplication by $4Xu^2$ changes each residue by a nonzero factor in the negative sector. This uses the same marked-fiber calculation as R19, before reduction; discard the finite primes of collisions or zero residues. The normalized rational functions are defined over $\mathbf Q$ by [the full Robert descent (#16 R3)](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md). Clearing their fixed common denominator now leaves polynomial numerators of bounded degree; $s$ exceeds that degree and the distinct poles force both coefficients to vanish. The same argument applies over every old marked-field Frobenius branch. Since $s<p$, every nonzero combination of the $V_d'$ is a nonzero polynomial.

Let $W/\mathbf Z_p$ be unramified of degree six, $k=\mathbf F_{p^6}$, and
$$
 P_\xi(w)=\operatorname{Norm}_{W/\mathbf Z_p}(1-\xi w),\quad
 S_d(\xi)=[w^s]J_d P_\xi^{-p}.
$$
For any targets $c_d\in\mathbf Z_p$ with $c_d\equiv[w^s]J_d\bmod p$ there exists a single $\xi\in W^\times$, of residue degree six, for which $S_d(\xi)=c_d$ for both $d$. First, modulo $p^2$,
$$
 (S_d(\xi)-[w^s]J_d)/p=\operatorname{Tr}_{k/\mathbf F_p}(V_d(\bar\xi))\pmod p.
 \tag{3}
$$
Through degree $s-1$, the first-order coefficient of $(1-\xi w)^{-p}$ divided by $p$ is $\xi^j/j\bmod p$ in degree $j>0$. The product over conjugates gives (3).

For any $b\in\mathbf F_p^2$, additive orthogonality bounds the number of $x\in k$ satisfying $(\operatorname{Tr}V_d(x))_d=b$ from below by
$$
 p^4-(s-2)p^3.
 \tag{4}
$$
For each nontrivial dual character the phase has degree between 1 and $s-1<p$, so Weil's additive polynomial sum bound gives at most $(s-2)\sqrt{|k|}$ in absolute value. The character is $z\mapsto e^{2\pi i\operatorname{Tr}(z)/p}$, nontrivial on $k$. See A. Weil, *On some exponential sums*, Proc. Nat. Acad. Sci. USA 34 (1948), 204–207, [doi:10.1073/pnas.34.5.204](https://doi.org/10.1073/pnas.34.5.204), [original publication record and full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/). We use its classical additive-character estimate over the finite field of $p^6$ elements. A phase of degree strictly between zero and $p$ cannot be an Artin–Schreier coboundary plus a constant, so the estimate applies to every indicated projection. The number of exceptional $x$ where $h\mapsto(\operatorname{Tr}(V_d'(x)h))_d$ has rank below two is at most $(p+1)(s-2)$: the trace pairing is perfect and each projective linear combination of derivatives has at most $s-2$ roots. There are at most $p^3+p^2$ elements in the proper subfields. These exclusions together are smaller than (4). Thus choose a full-rank $x$ of degree six in the desired fiber.

Fix an integral basis of $W$. Each coordinate function $(S_d-[w^s]J_d)/p$ is an integral polynomial in the six coordinates of $\xi$: in every nonconstant coefficient below degree $p$ of the product over conjugates at least one binomial coefficient $\binom{p+j-1}{j}$, $0<j<p$, is divisible by $p$. Its reduction as a polynomial is (3) with conjugation expressed by the integral linear Frobenius maps. Hence its differential at $x$ is precisely the rank-two trace map above. Lifting $\xi$ by $p^k h$, $k\ge1$, adjusts $S_d$ modulo $p^{k+2}$ by $p^{k+1}\operatorname{Tr}(V'_d(x)\bar h)$. Successive simultaneous lifts give the assertion to every precision. If a prescribed factor $(1-T_pw)$, $T_p\in\mathbf Z_p$, is appended to $P_\xi$, replace $J_d$ by $J_d(1-T_pw)^{-p}$. Below degree $s$ its reduction is unchanged, so the same proof works.

## A single positive rational function in each finite window

Let $\mathcal W$ be any finite window of sufficiently large primes and $\Pi=\prod_{p\in\mathcal W}p$. Fix precision $b\ge4$. Take $q=7$, local $A_p=P_{\xi_p}$, $D_p=1$. For the version with a prescribed factor take $q=8$, $A_p=P_{\xi_p}(1-T_pw)$, $D_p=1$. In either case the two tests $[w^s]J_d(A_p/D_p)^{-p}$ equal the original (1) when $c_d=C_{d,p}$. The construction also works for any other compatible targets.

There are rational $A(0)=D(0)=1$ of degrees $q-1,q$ matching every local coefficient modulo $p^b$ whose quotient is a positive Stieltjes rational function on nodes in $(0,2)$. To see the height explicitly, the reversed monic polynomials $t^{q-1}A(1/t),t^qD(1/t)$ are to approximate $2^{1-q}U_{q-1}(t-1),2^{1-q}T_q(t-1)$, respectively. The latter polynomials have strictly interlacing real roots in $(0,2)$. Choose a fixed coefficient radius $\eta_q>0$ preserving simple roots, their order and the endpoints. Choose a common dyadic denominator $L$ between $c_q\Pi^b$ and $2c_q\Pi^b$, for fixed $c_q>1/\eta_q$. For each nonleading coefficient use CRT to select an integer in the desired residue class (for $L$ times the coefficient) nearest its real target times $L$. The error after division by $L$ is at most $\Pi^b/(2L)<\eta_q$. The interlacing of monic polynomials makes every residue of the reversed quotient positive; consequently $A/D=\sum_\nu w_\nu/(1-x_\nu w)$ with distinct $x_\nu\in(0,2)$, $w_\nu>0,\ \sum w_\nu=1$. Each coefficient has logarithmic height at most $b\log\Pi+O_q(1)$. As $D_p(0)=1$, these congruences preserve the two full coefficient tests through the chosen precision.

## Where the conditional row lands

The untagged case has full rank at every research prime for its ordinary $7$-square Hankel moment matrix mod $p$. The normalized series there is the polynomial $P_{\xi_p}$ of degree six with unit top coefficient. The moment matrix has zero entries strictly beyond the antidiagonal and unit entries on it, regardless of the two target values.

For a conditional row choose $b=8$, $T_p=C_{137,p}^2+C_{219,p}^2$, and use the tagged model. Use the same global positive $8$-square Bezout matrix at all primes, with entries
$$
 B_{ij}=[x^iy^j]\frac{xA(x)D(y)-yA(y)D(x)}{x-y},\qquad 0\le i,j<8.
 \tag{5}
$$
It is strictly positive definite over $\mathbf R$: the kernel is the sum of $w_\nu (D(x)/(1-x_\nu x))(D(y)/(1-x_\nu y))$, and its eight polynomials are independent by evaluation at the eight reciprocal nodes. At $p$ we have $D=1\bmod p^8$; the last row reduces to $(a_7,0,\ldots,0)$ with
$$
 a_7=[w^7]A\equiv -\operatorname{Norm}(\xi_p)T_p\pmod{p^8}.
$$
Both original tests in $p^4$ thus put this entire row in $p^8$. In characteristic zero $a_7\ne0$ and $|a_7|<2^7$ by the seven roots of the reversed numerator. If the two tests lie in $p^4$ throughout the window, then
$$
 1\le |L a_7|/\Pi^8 <2^8 c_8,\qquad \log L=8\log\Pi+O(1).
 \tag{6}
$$
This places the four-digit bad condition on the same bounded matrix with all original marks retained. Its local top coefficient was prescribed using the target scalar. The interpolation theorem also permits setting any compatible pair to zero. Equation (6) accounts for the full divisor $\Pi^8$ in the CRT denominator and yields no excess over that cost. It gives no cross-prime nonvanishing assertion.
