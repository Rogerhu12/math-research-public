# R1277. The two original Honda corank rows as full systems of Coleman logarithmic moments

Keep $d=p+1$, $\pi=-p$, $X=u^d/\pi$, $\alpha=u_C^d$, $\beta=\alpha/\pi$, $A=(1-X/\beta)L$, $B=u\mathcal B$, $K=AB'-A'B$ and $\tau=B/A$ from [R1273](R1273-the-exact-honda-first-shell-and-true-selmer-corank-in-both-native-rows.md). The prime is good, sufficiently large and inert on the two original twists. Fix a branch of the Coleman logarithm; all nonconstant logarithms below are of analytic units on the indicated punctured disks, pulled back using these identities. For the true physical mass $m$ let $m^0$, $m^-$ be its study-$p$ tame projections onto exponents $0,-1\bmod d$, respectively. In particular these symbols do not discard the nonzero low contacts from the unprojected mass.

For $C$ any first-shell line define the following two systems of moments, in each case on the marked Honda disk from $u=0$ to $u=u_C$. The expressions with $\tau$ mean the pullback along this disk; it is not necessary for $\tau$ to be a global coordinate along the path. Put $M_0=A m^0,\ M_-=A m^-$. Define
$$
 J_{+,k}=\int_0^{u_C}M_0 \log^k(\tau^d/\alpha)\frac{d\tau}{\tau},
 \qquad J_{-,k}=\int_0^{u_C}M_- \log^k(\tau^d/\alpha)d\tau,\qquad k\ge0.       \tag{1}
$$
More precisely we define the integrals using their overconvergent descent to $t=X/\beta$ below. The $t$-endpoint is $1$ for all $C$, so (1) is independent of the chosen root. In the first expression $M_0 d\tau/\tau=m^0K\,du/B$. The positive mass vanishes at zero. In the second expression $M_-d\tau=m^-K\,du/A$, whose apparent pole at $u_C$ is removable by the proved first-shell factor. Log powers are treated by Coleman primitives with the usual constant values at regular endpoints (or logarithmic constant terms in tangential coordinates if required).

Let $a=p^h$ in the genuine normalized rows of R1273. The following are identities of their entire systems of finite Taylor jets at $a=0$, where the jets on this sequence are defined in R1273. Introduce the formal series
$$
 I_j(a)=\int_0^1 t^{j-1}\exp\big(a(d\log(1-t)-\log t)\big)\,dt,\qquad j\ge1,
 \quad C(a)=((1+pa)I_1(a))^{-1}.
$$
The exponential and integration are interpreted separately at each finite degree in $a$. The constant term $I_1(0)=1$, so $C$ is a unit in the formal series field of coefficients. One has
$$
 T_+(a)=-d a\, C(a)\sum_{k\ge0}\frac{(-a)^k}{k!}J_{+,k},\qquad
 T_-(a)=\frac{d^2a}{\alpha}\, C(a)\sum_{k\ge0}\frac{(-a)^k}{k!}J_{-,k}.          \tag{2}
$$
In particular the genuine Selmer-corank bound of R1273 implies $J_{\pm,k}=0$ for $0\le k\le r-2$ on the corresponding curve. An infinite usual primary group obliges the positive curve to have its moments $k=0,1,2$ zero and the negative curve to have $k=0,1,2,3$ zero.

## An elementary recurrence for the finite integrals

Integration on the projective line punctured at $0,1,\infty$ of rational forms and finite log monomials may be defined by iterated Coleman integration, with the tangential parameters $t$ at zero and $1-t$ at one and tangent value one for both parameters. Fix the Coleman primitive by setting its logarithmic-polynomial constant term at the initial tangent to zero; the endpoint integral is its constant term at the terminal tangent. The proof uses the same continuation and normalization in every $I_j$. Any common undetermined beta factor occurs only in the invertible $C(a)$, whose constant term is one. The integrals of $t^{j-1}$ times log monomials with respect to $dt$ are finite at the endpoints for $j\ge1$; locally integrating a polynomial in a logarithm against an analytic differential produces a vanishing parameter times a polynomial in that logarithm. Integrating the derivative of $t^j(1-t)\exp(a(d\log(1-t)-\log t))$ gives no boundary term at either end, separately at each formal degree. Thus
$$
 (j-a) I_j=(j+1+pa) I_{j+1}.
$$
Consequently, using rising factorials,
$$
 I_j=I_1\frac{(1-a)_{j-1}}{(2+pa)_{j-1}},\quad
 \frac{(-a)_j}{(1+pa)_j}=-a C(a)I_j,\quad
 \frac{(1-a)_j}{(1+pa)_j}-1=-d a C(a)\sum_{k=1}^j I_k.                 \tag{3}
$$
The last identity is the telescoping difference of consecutive ratios. This argument avoids imposing any analytic continuation convention on the classical beta function. For fixed formal order $k$, the absolute values of the coefficients of $I_j$ are bounded by a constant times a polynomial in $j$: in the indicated product divide each nonconstant term by one of $1,\ldots,j$, hence $v_p$ losses are at most $O_k(1+\log_p j)$, including the prefactor $1/j$. The finite sum in (3) obeys the same bound.

## The actual Honda numerator and the two endpoints

Put $S=\log(L/\mathcal B)$. In the positive case set $F(X)=m^0 K/\mathcal B$, and in the negative case set $F(X)=(m^-/u^{d-1})K/L$. These are functions of $X$, with $F(0)=0$ on the positive curve, $F(\beta)=0$ on the negative curve. The denominators and normalized periods have the overconvergence and integrality estimates on a common disk of radius $>1$ from R1273; the endpoint $\beta$ is a unit. The corrected residue of R1273 expresses the jets as the sum of $[t^j]F(\beta t)\exp(d a S(\beta t))$ against the middle and last ratios in (3) (on the negative side the ratio before subtracting $1$). The sign from the falling to the rising factorial is cancelled by the actual normalized $(-\beta)^j$.

In the positive series the constant term of the analytic factor vanishes at $t=0$. Hence the functional is $-a C(a)$ times its integral against the exponential in $I_j$ and $dt/t$. In the negative series its value vanishes at $t=1$ to all finite orders in $a$. We may expand by $t^j-1$ and use $(t^j-1)/(1-t)=-(1+\cdots+t^{j-1})$. The last equality of (3) then gives $d a C(a)$ times the integral against the same exponential and $dt/(1-t)$. These manipulations converge coefficientwise in $a$: the analytic prefactors have geometric coefficient decay on the closed unit disk, and (3) gives at most the polynomial loss just proved. They therefore compute the jets already established on $a=p^h$; no uniform full-weight disk of analyticity is presumed.

Finally
$$
 dS(\beta t)+d\log(1-t)-\log t=-\log(\tau^d/\alpha),\quad
 F(\beta t)\,\frac{dt}{t}=d\,m^0K\frac{du}{B},\quad
 F(\beta t)\,\frac{dt}{1-t}=\frac d\alpha m^-K\frac{du}{A}
$$
in the respective sectors (the first $d$ on the left is the integer $p+1$). This proves (2). It also shows that different choices of a first-shell point give the same integral after the specified tame projection.

## The actual Jacobi input

In fixed algebraic frames the full [RVY–Fricke square formula](R1275-the-two-original-rational-square-rows-and-their-simultaneous-characteristic-zero-nonvanishing.md) gives, coefficient by coefficient, the operator identity for the unprojected universal mass at the CM origin
$$
 A m = c_\epsilon \left.
 \exp\!\left(c\,\tau\, \partial_X\partial_Y\right)
    F_\epsilon(X)\overline{F_\epsilon}(Y)\right|_{X=Y=0}.
$$
Here the Jacobi generating sections have derivatives $Z_{(n-\epsilon)/2,\epsilon}$ in the corresponding parity and zero in the other, the bar conjugates their coefficients, and $c_\epsilon,c$ are exactly the fixed scalars in the complete period normalization. For clarity, if the algebraic horizontal basis is $E_a=sE_h,\ F_a=tF_h$ in the Honda horizontal basis, then $A_h=sA_a$, $B_h=tB_a$ for the same Hodge section. With the physical mass expressed in that same Hodge section, this gives $M_h=sM_a$ and $\tau_a=(s/t)\tau_h$. The right side in the Honda period coordinate accordingly acquires the prefactor $s$ and the argument $c(s/t)\tau_h$. These scalars are units at the good primes in question. This equality compares the frames at the original marked CM point. The assertion follows simply by expanding the exponential and comparing the coefficient of $\tau^n/n!$ with the original formula. It is a Taylor identity at zero. In (1) one retains the indicated tame exponents and uses the original mass for continuation to the first shell. The [fixed nontorsion divisor](R1276-the-reciprocal-original-jacobi-sections-and-all-their-nontorsion-zeros.md) of $F_\epsilon$ is genuine, but (1) does not yet express any of its higher moments as an algebraic linear form of elliptic logarithms of those points.
