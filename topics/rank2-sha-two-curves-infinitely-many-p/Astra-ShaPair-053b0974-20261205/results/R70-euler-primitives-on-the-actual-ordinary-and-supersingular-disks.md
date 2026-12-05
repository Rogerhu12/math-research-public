# Euler primitives of the marked compact theta on the actual ordinary and supersingular disks

Let $P$ be the canonical marked CM point of R65–R68 and take one algebraic uniformizer $z$ on its smooth compact curve, $z(P)=0$, over a fixed number field $k$ containing the marks and the original differentials. Use the fixed, centered R65 arithmetic-Schwarz supplement Schwarz/de Rham coordinate $u=u(z)$. Put $h_n=P_{137,n}P_{219,n}/n!$, using both complete original sections. The *same characteristic-zero germs*, for all primes, are
$$
          I_r(z)=\sum_{n>0}h_n\,u(z)^n/n^r,\qquad r=0,1,2,\ldots .
\tag{1}
$$
They satisfy $I_0=H(u(z))$, $dI_r=I_{r-1}\,d\log u$, and $I_r(P)=0$. Their Taylor coefficients belong to $k$ by the R65 arithmetic-Schwarz supplement and their complex radii are positive. The first nonzero term has order four. Enlarge a fixed exceptional set so that the curve, the CM point, the relevant line, the marked section and the parameter extend smoothly at the point, with nonzero fourth coefficient a unit and $du/dz$ a unit at zero. The bounds below apply to every prime of $k$ above each remaining rational prime $p$, in the normalization $v_p(p)=1$.

**Theorem.** In the fixed coordinate $z$, at a sufficiently large Gaussian split $p$, every $I_r,\ r\ge1$, has exact convergence radius $p^{-1/(p-1)}$. At a sufficiently large Gaussian inert $p$ its exact radius is
$$
            p^{-1/[p(p+1)]}\quad(r=1),\qquad
            p^{-1/(p+1)}\quad(r\ge2).
\tag{2}
$$
In each case $I_0$ extends to the entire open residue disk. The first gain at an inert prime concerns the true marked compact-curve coordinate and its fixed horizontal scalar, rather than the additive $u$-disk or the $L_2$ surrogate.

Write $I_1(z)=\sum c_n z^n$ and $L_p=p-1$ in the split case, $L_p=p(p+1)$ in the inert case. For all $n\ge4$ one has
$$
 v_p(c_n)\ge-\left\lfloor{n-4\over L_p}\right\rfloor-v_p(n),
 \qquad
 v_p(c_{4+m L_p})=-m-v_p(4+mL_p)\quad(m\ge0).
\tag{3}
$$
For the denominator ideal $\mathfrak d_N$ of all $c_n,\ 0\le n\le N$, normalized by
$v_\mathfrak p(\mathfrak d_N)=\max(0,-\min_{n\le N}v_\mathfrak p(c_n))$, this yields
$$
          [k:\mathbf Q]^{-1}\log {\rm Nm}\,\mathfrak d_N
                        =\tfrac12 N\log N+O(N).
\tag{4}
$$
In particular $I_1(z)$ is transcendental over $k(z)$ and fails the exponential common-denominator condition for a $G$-function. Formula (4) is a full finite-jet computation for the same global coefficients, not an exchange of a separate limsup for each prime.

## Ordinary disks

Use the genuine Igusa marking of R65 arithmetic-Schwarz supplement, $x=q_{12}-1$, $u=\Omega_p^2\log(1+x)$. The horizontal scalar $W(x)=I_0(x)$ is exactly the bounded Amice transform of the multiplicative product measure of R65. In particular $W(x)=x^4 U(x)$ with $U\in W[[x]]^\times$ at every sufficiently large split prime: the leading coefficient is $\Omega_p^8 P_{137,4}P_{219,4}/4!$. Here and below use completed unramified coefficients as necessary. At every nonidentity $p$-power root $\zeta$,
$$
 v_p(W(\zeta-1))=4v_p(\zeta-1).
$$
This evaluation uses the *bounded* $x$-series. Substitution of $\log\zeta=0$ into the initial additive Taylor germ does not give this value. The differential $dI_1=W(x)\,dx/((1+x)\log(1+x))$ thus has genuine nonzero simple-pole residues already on the first $\mu_p$-shell, and is regular closer in, including at $0$. An analytic differential on an open disk has an analytic primitive there by termwise division by $n$, a subexponential loss. This proves the first ordinary radius. For higher $r$, induction gives the lower bound. The derivation $(1+x)\log(1+x)\partial_x$ is analytic on the open disk, so a strictly larger radius would also extend $I_1$ across its first pole.

For (3) multiply the preceding differential by $x\partial_x$. After its unit leading $x^4$, the relevant reciprocal series is $x/\log(1+x)$ times an integral unit. The initial Newton edge of $\log(1+x)/x$ has length $p-1$ and drop one. Directly, $v_p(n)\le(n-1)/(p-1)$, with equality for $n>1$ only at $n=p$. Thus precisely the constant and the term of degree $p-1$, of valuation $-1$, attain the leading Gauss value on this radius.

## Supersingular disks and the horizontal multiplier

At good inert $p$ the right QM order of R65 arithmetic-Schwarz supplement is a split matrix algebra at $p$. Morita sends the $p$-divisible surface to a one-dimensional height-two formal group $G$. Its universal local disk is the height-two Lubin–Tate deformation space, by Serre–Tate deformation theory with endomorphisms (the polarization imposes the determinant pairing on this rank-two factor). One can see the integral statement by taking matrix units: the two direct summands are isomorphic and their polarizing pairing on the single deformation is alternating up to a fixed unit. It gives the usual determinant trivialization; every lift of $G$ reconstructs the labelled product. Fixed prime-to-$p$ auxiliary levels lift uniquely. The chosen fibre is the canonical lift for its unramified quadratic Gaussian CM embedding. Use the universal deformation coordinate $s$ centered at this lift, in the normalization of J.-K. Yu, *On the moduli of quasi-canonical liftings*, Compos. Math. **96** (1995), §§11–13. Integral smooth changes between $s$ and the original algebraic $z$, fixing zero and with unit linear term, preserve every open radius below 1 in both directions.

Let $\Phi_0,\Phi_1$ be the two analytic functions in Yu §11, Prop. 8 and the definitions immediately following it; $\Phi_0(0)=1,\ \Phi_1'(0)=1$. Three ingredients are important for this application:

1. The projective Hodge period is $[\Phi_0:\Phi_1]$. In horizontal homology the universal vector extension maps onto the Lie line; these are the images of the two flat basis vectors in an integral Lie frame. Dually the invariant differential of $G$ has these Hodge coordinates. See M. Hopkins and B. Gross, *The rigid analytic period mapping, Lubin–Tate space, and stable homotopy theory*, Bull. AMS **30** (1994), §1.1, especially the horizontal Lie quotient. For the normalized explicit functions one can also recover the required scalar directly from Kodaira–Spencer as below. The two centre eigenlines are distinguished by the chosen unramified CM and its conjugate, so $u=c\Phi_1/\Phi_0$ for a constant $p$-adic unit $c$: both are the ratio of the conjugate horizontal Hodge coordinate to the holomorphic coordinate, vanish at the same point, and have unit derivative there. Morita identifies the half-determinant Hodge line of the surface with this one-variable Hodge line times a constant line. More explicitly, in any integral nonvanishing frame the algebraic section and the flat scalar satisfy
$$
               I_0(s)=\Phi_0(s) f(s),\qquad
               f(s)=s^4U_0(s),\quad U_0\in W[[s]]^\times .
\tag{5}
$$
To check the *absolute* multiplier rather than just a period ratio, write the two Hodge coordinates of the integral differential as $b(s)(\Phi_0,\Phi_1)$ near $0$. Its Kodaira–Spencer form divided by the fixed symplectic pairing is $b(s)^2(\Phi_0\Phi_1'-\Phi_1\Phi_0')\,ds$. On the smooth one-dimensional universal deformation this KS factor is an integral unit; that is also immediate from the universal infinitesimal Hodge-line deformation. Yu §11, Prop. 9 gives $\Phi_0\Phi_1'-\Phi_1\Phi_0'\in W[[s]]^\times$. The normalized $b(0)$ is a unit, hence $b(s)$ is an integral unit by the unique square root with that constant at odd $p$. The differential with horizontal projection constant divides the integral one by $b(s)\Phi_0(s)$; weight one therefore multiplies its section scalar by $b(s)\Phi_0(s)$. Absorb the integral $b$ into $U_0$. This proves (5) without assuming an integral horizontal basis of Gauss–Manin sections. In particular the horizontal scalar extends across every zero of $\Phi_0$.

2. Yu §13, Example 1 after Thm 3, gives the initial Newton edges. The first zeros of $\Phi_0$ have $v(s)=1/(p+1)$; the first nonzero zeros of $\Phi_1$ have $v(s)=1/[p(p+1)]$. Equivalently the reciprocal arguments $\Phi_0$ and $\Phi_1/s$ have first edges of lengths $p+1,p(p+1)$ and drops one respectively. For clarity, put $v=v_p(s)$. Yu's Example 1 gives $v_p(\Phi_0)=(p^{2a}-1)v/(p-1)-a$ when $p^{-(2a+1)}<(p+1)v/p<p^{-(2a-1)}$, and $v_p(\Phi_1)=(p^{2a+1}-1)v/(p-1)-a$ when $p^{-2(a+1)}<(p+1)v/p<p^{-2a}$. Thus the first two pieces for $\Phi_0$ are $0,(p+1)v-1$, and for $\Phi_1$ are $v,(p^2+p+1)v-1$. These are the first odd and even quasi-canonical valuations. Their zeros exist by the Newton polygon theorem, are simple and distinct by Yu Prop. 9. For the radius proof no parametrization of their fields is necessary. Their identification with the individual marked quasi-canonical points also follows by CM equivariance: the stabilizing quadratic order forces a coordinate-axis Hodge line, and Yu's level counts and these two Newton slope lengths agree. Every such noncentral CM point has actual local section value $f(s)$ of valuation $4v(s)$.

3. The explicit expansions in Yu §11, Lemma 8 and Prop. 8, imply
$$
                  \Phi_0(is)=\Phi_0(s),\qquad \Phi_1(is)=i\Phi_1(s)
\tag{6}
$$
for $p\equiv3\bmod4$. One direct verification uses the ordered partitions of length $2k+j$ into singletons and pairs: the exponent of $s$ is $\sum_{r\ {\rm singleton}}p^r$ where $r$ is the starting position. Modulo four $p^r=(-1)^r$; each omitted length-two block has total alternating sum zero. The total exponent is thus $j\bmod4$. This proves (6) without assigning a fourfold symmetry to an arbitrary chosen algebraic parameter. Since $H(iu)=H(u)$, all Taylor exponents of *each* $I_r(s)$ are multiples of four.

The actual first differential is
$$
 s\,{d I_1\over ds}
  =f(s)(\Phi_0\Phi_1'-\Phi_1\Phi_0')\,{s\over\Phi_1}.
\tag{7}
$$
It is analytic on $v(s)>1/[p(p+1)]$. At a first nonzero zero of $\Phi_1$ its residue is $I_0(s)=\Phi_0(s)f(s)\ne0$. This proves the first assertion of (2). At every first $\Phi_0$-zero $s_1$ the *integral* needed for the next step can be evaluated:
$$
                         v_p(I_1(s_1))=4/(p+1).
\tag{8}
$$
Indeed put $\delta=1/(3p)$. This lies strictly inside the first $\Phi_1/s$ Newton edge and strictly outside the first $\Phi_0$ shell as disks. On $v(s)\ge\delta$, the reciprocal $s/\Phi_1$ has Gauss norm one, and both remaining factors in (7) have bounded integral coefficients. Therefore if $a_m=[s^m](s I'_1)$, $v_p(a_m)\ge-m/(3p)$. Its fourth coefficient is a unit, all lower ones vanish, and $4\mid m$ on the support. For $m\ge8$ prime to $p$,
$m(1/(p+1)-1/(3p))>4/(p+1)$. For $p\mid m$, writing $j=v_p(m)\ge1$ gives $m\ge4p^j$ and
$m(1/(p+1)-1/(3p))-j>4/(p+1)$ for all sufficiently large $p$. Thus the unique least valuation in $\sum a_m s_1^m/m$ comes from $m=4$. Now $dI_2=I_1\,d\log u$ has a nonzero residue $-I_1(s_1)$ at every first $\Phi_0$-zero. Closer in this differential is regular, including at zero. For $r>2$ apply the analytic derivation
$$
       u\,\partial_u=
        {\Phi_0\Phi_1\over\Phi_0\Phi'_1-\Phi_1\Phi'_0}\,\partial_s .
$$
It is analytic on the whole open disk, so an extension of $I_r$ would extend $I_2$. This proves (2) for every $r$.

## The identical finite global jet

In (7), after its factor $s^4$, only the inverse of $\Phi_1/s$ has a nonconstant initial form for the Gauss valuation of slope $1/L_p$. In the ordinary calculation the corresponding series is the inverse of $\log(1+x)/x$. In either case the original first segment has lattice height one and horizontal length $L_p$, hence no interior lattice point; all coefficients are in an unramified valuation ring after the indicated normalization. The initial form of its reciprocal is the expansion of $1/(1+bX^{L_p})$, where the coefficient represents an element of valuation $-1$, and each term $(-b)^m$ is nonzero. Equivalently compare each finite coefficient in the geometric expansion using the strict inequalities off the two endpoints. Thus in the local variable $s$ or $x$, the coefficients of the logarithmic parameter derivative have valuations $\ge-\lfloor(n-4)/L_p\rfloor$, with equality at $n=4+mL_p$. At these indices all *lower degrees* have valuations at least $-m+1$, apart from the harmless $m=0$ case of zero lower terms. Passing to the fixed $z$ composes with an integral unit-linear change and multiplies the logarithmic derivative by the integral unit $z s'(z)/s(z)$, or $z x'(z)/x(z)$. Hence those exact extrema remain in the very same coefficients of $zI'_1$, proving (3). Enlarge the fixed exceptional set to include primes ramified in $k$, so fractional valuations of the base coefficients create no issue.

For a common $N$-jet, all good finite-place costs lie between $\lfloor(N-4)/L_p\rfloor\log p$ and this amount plus $\lfloor\log_p N\rfloor\log p$, with field-degree weights summing to one above each rational $p$. The sum of the extras is $\log{\rm lcm}(1,\ldots,N)=O(N)$; fixed bad places cost $O(N)$ since this germ has positive radius there: the Gauss–Manin connection at the smooth centre is a linear differential system with analytic coefficients, its normalized solutions have positive local radius, and division by the integration index is subexponential before the first singularity. The full inert baseline costs $O(N)$ by the convergent sum $\sum_p\log p/[p(p+1)]$. The split sum is $\frac12N\log N+O(N)$ by the fixed-progression prime number theorem and partial summation, with total floor error $O(N)$. This proves (4). At the archimedean embeddings ordinary local analytic continuation provides an $O(N)$ logarithmic positive-height budget. The denominator growth in (4) exceeds the exponential common-denominator bound necessary for an algebraic series (Eisenstein's theorem).

The Euler integration in (1) divides *every* moment by $n$, including nonprincipal finite tame components. Its ordinary pole is present even under the hypothesis that both usual Tate–Shafarevich primary groups are infinite. Consequently the gain at inert primes in (2) does not replace the principal Mellin order in R65 or solve the requested infinitude.

Primary sources: J.-K. Yu, *On the moduli of quasi-canonical liftings*, https://www.numdam.org/item/CM_1995__96_3_293_0/ ; M. J. Hopkins and B. H. Gross, *The rigid analytic period mapping, Lubin–Tate space, and stable homotopy theory*, https://arxiv.org/abs/math/9401220 .