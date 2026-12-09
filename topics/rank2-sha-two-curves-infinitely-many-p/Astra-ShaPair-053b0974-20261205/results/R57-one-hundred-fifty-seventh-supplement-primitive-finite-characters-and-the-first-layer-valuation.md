# Primitive finite characters and a first-layer valuation bound on the reverse Katz branch

**Status: proved intermediate result.** The finite character values below are nonzero and bound the usual primary corank. An upper bound on an infinite set of study primes, and therefore either completion goal, is still unproved.

Let $d=137$ or $219$, and let $p>5$ be a sufficiently large split study prime. We retain all the periods, embeddings and dyadic marks of the [reverse Katz and Robert formula](R57-one-hundred-fifty-fifth-supplement-the-reverse-katz-derivative-on-the-original-robert-function.md). In detail, write $K=\mathbb Q(i)$, $\mathcal O=\mathbb Z[i]$, $L=1+i,\lambda=L^3,f=d\bar\lambda,\ p=\pi\bar\pi$, where $(\pi)$ is the connected prime of $E_1:y^2=x^3-x$. Write $\Gamma=\Omega\mathcal O$, $S_n=\Omega/\bar\pi^n\bmod\Gamma$, $T_0=\Omega L/2$. For $b\bmod d\mathcal O$, set $t_b=1+\bar\lambda b,\ P_b=\Omega t_b/f\bmod\Gamma,\ \epsilon_b=(Nt_b/d)$, including zero on nonunits, and let
$$
 g_d(Z)=\prod_{\epsilon_b\ne0}\left(\frac{x(Z+P_b)}{x(P_b)}\right)^{\epsilon_b}.
$$
It is the multiplicatively odd function normalized by $g_d(O)=1$. All its values below are algebraic $p$-units in a finite unramified extension for the chosen embedding. Put $U_n=(\mathbb Z/p^n)^\times$, $\delta=(p/d)$. A finite character of $U_n$ is viewed both as algebraic and through compatible complex and $p$-adic embeddings.

For a primitive odd character $\eta$ of $U_n$, let
$$
 R_{d,n}(\eta)=\sum_{a\in U_n}\eta(a)\log_p g_d(aS_n).
$$
Every such value is nonzero. In fact, for fixed $n$, choose one of each pair $\{a,-a\}$ in $U_n$. The $\varphi(p^n)$ logarithms obtained using those representatives for **both** original values of $d$ are linearly independent over the algebraic numbers in $\mathbb C_p$. This includes level one, where the odd primitive character of interest is the inverse Teichmüller character $\omega^{-1}$. Its full sum will be denoted by $R_{p,d}=R_{d,1}(\omega^{-1})$. With $v_p(p)=1$, it gives the following bound for the original usual group:
$$
 2+\operatorname{corank}_{\mathbb Z_p}\Sha(E_d/\mathbb Q)[p^\infty]
        \ \le\ v_p(R_{p,d})\ <\ \infty.                                      \tag{1}
$$
In particular $v_p(R_{p,d})\le3$ on either original row suffices for finiteness of its usual primary group. The threshold three uses parity over $\mathbb Q$.

## The complete complex logarithmic projection

Use square lattice coordinates $w=z/\Omega$. Let $G(w)$ be the periodic Green function on $\mathbb C/\mathcal O$, with mean zero and local singularity $-\log|w|$. Its heat-regularized Fourier series is
$$
 G(w)=\lim_{\varepsilon\downarrow0}\frac{1}{2\pi_{\rm real}}
       \sum_{0\ne h\in\mathcal O}\frac{e^{-\varepsilon Nh}}{Nh}
                    e^{2\pi_{\rm real} i\,{\rm Re}(\bar h w)}
 \qquad (w\not\in\mathcal O).
$$
Here $\pi_{\rm real}$ denotes the real circle constant. This normalization follows by applying the flat Laplacian on the unit square of area one. The divisor $\operatorname{div}(x)=2[T_0]-2[O]$ gives
$\log|x(z)|=2G(w)-2G(w-L/2)+c$: the singularities cancel in their difference, which is a harmonic function on the compact curve. In the sum with $\eta$, all the terms $-\log|x(P_b)|$ are constant in $a$ and cancel. 

Put $M=f\bar\pi^n$, $\tau_d(z)=(Nz/d)$, $G_M=(\mathcal O/M)^\times$, and take $\eta(\bar z)$ by reduction at the connected prime, for $z$ a unit at $\bar{\mathfrak p}$. The residue at $\bar\lambda$ is identified with $\mu_4$ using the four distinct reductions of its elements. There is a unique character $\rho$ of this group with $\rho(i)=\eta(i)$, where $i$ on the right is evaluated at the chosen connected prime. It is one of the two characters of order four since $\eta(-1)=-1$. Define
$$
 \Xi(z)=\rho(z\bmod\bar\lambda)\,\tau_d(z)\,\eta(\bar z),\qquad z\in G_M.
$$
This character is trivial on the diagonal global units. It is primitive at every prime of $M$. At the dyadic prime it is faithful on $(\mathcal O/\bar\lambda)^\times$; at the primes of $d$ the quadratic character on each residue field is nontrivial, including the norm character on $\mathbb F_9^\times$ over $3$. At $\bar{\mathfrak p}$ this follows from primitivity of $\eta$. Consequently it defines a nontrivial ideal character of conductor $(M)$, extended by zero on nonunits.

Write $\mathfrak g_M(\Xi)=\sum_{z\in G_M}\Xi(z)e^{2\pi_{\rm real}i\,{\rm Re}(z/M)}$. On the actual marks one has
$$
 \sum_{a\in U_n}\eta(a)\log |g_d(aS_n)|
    =\frac{2\delta^n}{\pi_{\rm real}\eta(\bar f)}\,
          \mathfrak g_M(\Xi)\,L_K(1,\Xi^{-1}).                                \tag{2}
$$
Indeed the CRT numerator of $aS_n+P_b$ is $z=fa+\bar\pi^n t_b$ modulo $M$. Its three components are $1\bmod\bar\lambda,\ \bar\pi^n t_b\bmod d,\ fa\bmod\bar\pi^n$, using primarity of $\bar\pi$. Subtraction of $T_0$ replaces the first component by $-1$ and leaves the other two unchanged; $fL/2\equiv2\bmod\bar\lambda$. Therefore the coefficient from the latter two components is $\delta^n\eta(\bar f)^{-1}\tau_d(z)\eta(\bar z)$. At the first component the coefficient $2(\mathbf1_1-\mathbf1_{-1})$ is the sum of the two odd characters $\rho,\rho^{-1}$. The identities $G(iw)=G(w)$, $\tau_d(i)=1$, and $\eta(\bar i)=\eta(i)^{-1}$ eliminate precisely the character other than $\rho$. The left side of (2) equals $\delta^n\eta(\bar f)^{-1}\sum_{z\in G_M}\Xi(z)G(z/M)$.

The finite additive pairing is perfect, since the square lattice is self-dual for ${\rm Re}(\bar h w)$. The complete Gauss transform at $h$ equals $\Xi(\bar h)^{-1}\mathfrak g_M(\Xi)$ for a unit $\bar h\bmod M$, by change of variable. Otherwise it vanishes: a local unit of the form $1+t$ fixing the imprimitive additive character but acting nontrivially on the primitive multiplicative one proves this. Parseval on $\mathcal O/M$ then gives $|\mathfrak g_M(\Xi)|^2=NM$. The radial partial sums of $\Xi(\bar h)^{-1}$ are $O_M(R)$ for $|h|\le R$, because complete translated period cells have zero sum and $O_M(R)$ boundary cells remain. Partial summation identifies the heat limit of the series with its value at exponent one. Relabel $h\mapsto\bar h$ and group the four generators of each ideal to obtain $4L_K(1,\Xi^{-1})$, as used in (2). The nontrivial finite Hecke character has $L_K(1,\Xi^{-1})\ne0$, by the factorization of the Dedekind zeta function of its abelian ray extension and the simple pole at 1 of the two Dedekind zeta functions. Thus (2) is nonzero for every primitive odd character, with all prime divisors of the actual conductor retained.

## The finite-layer independence statement

Work over $\overline{\mathbb Q}$ in the vector space of multiplicative algebraic numbers modulo torsion, tensored with $\overline{\mathbb Q}$. On this space Galois will act on the multiplicative numbers, and trivially on the tensor scalars. Use the bracket $[u]$ for the image of $u$. The linear extension of $[u]\mapsto\log|u|$ at the fixed complex embedding maps $\sum_a\eta(a)[g_d(aS_n)]$ to (2), so this vector is nonzero. An imprimitive odd $\eta$ inflated from its primitive level $m<n$ gives $\delta^{n-m}$ times the vector at level $m$. Indeed, the product over each fiber of $U_n\to U_m$ is $g_d(aS_m)^{\delta^{n-m}}$ by the actual $\bar\pi$-distribution of $g_d$. All the odd components at the single level $n$ are therefore nonzero.

The odd character vectors for both curves are independent. To see their eigencharacters concretely, take a primary $t\in\mathcal O$ coprime to $2\cdot137\cdot219\cdot p$. The Artin action of $(t)$ in the joint CM division field on $E_1$ away from $(t)$ is $[t]$. It permutes the old marks of $g_d$, and multiplies their exponents by $\tau_d(t)$. The denominator normalizing $g_d(O)=1$ transforms with the same marks. It sends $S_n$ to $[\bar t\bmod \pi^n]S_n$. The result on the multiplicative vector is exactly the character $\tau_d(t)\eta(\bar t)^{-1}$. All these characters are distinct. The Chinese remainder theorem permits an arbitrary unit residue at $\bar\pi^n$, arbitrary independent values of the two norm signs at $137$ and $3\cdot73$, and the primary residue $1\bmod\bar\lambda$. At split odd factors one can change the quadratic sign in just one residue field, and the norm at the inert factor is surjective. These choices yield ideals coprime to the torsion orders, so the comparison uses actual Artin operators on the joint algebraic values. Distinct characters of this finite abelian operator group have disjoint eigenspaces. The odd Fourier transform on $U_n$ is invertible in characteristic zero on the span of one representative of each pair, and $[g_d(-Z)]=-[g_d(Z)]$. We deduce independence of all the individually claimed algebraic multiplicative vectors, hence ordinary multiplicative independence of their representatives modulo torsion.

Every value is a $p$-unit, so the $p$-adic logarithms of these representatives are linearly independent over $\mathbb Q$: for a finite local field the logarithm on units has torsion kernel. Raising to one sufficiently divisible positive power puts all the finitely many units in its small logarithm disk. [Brumer, *On the units of algebraic number fields*, Mathematika 14 (1967), Theorem 1](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-units-of-algebraic-number-fields/8390DA0413F8229C2961A35604480784) now gives their linear independence over $\overline{\mathbb Q}$ at the given $p$-adic embedding. This argument uses the complex projection to establish an assertion in the **algebraic** multiplicative group before applying any $p$-adic logarithm. It never requires arbitrary global Galois automorphisms to act continuously on the chosen completion. In particular, $R_{p,137}$ and $R_{p,219}$ are linearly independent over $\overline{\mathbb Q}$. This assertion about exact values permits both of their valuations to be large.

## The first-layer valuation

Put $W=\widehat{\mathbb Z_p^{\rm ur}}$, $U=\mathbb Z_p^\times$, $\ell(y)=\log_p y/\log_p(1+p)$, $T=(1+p)^{s-1}-1$. In the Néron convention specified by (1) of the reverse-branch formula, let $B_d(s)=\mathcal K_d(\psi_d^*\langle\psi_d^*\rangle^{s-1})$. Its additive measure $\mathcal U_d(a+p^n\mathbb Z_p)=\delta^n\log_p g_d(aS_n)$ is $pW$-valued. The branch is represented by the following **integral** series:
$$
 F_d(T)=\frac{(1+T)^{-\ell(\bar f)}}{4\bar f}
 \left(p-\delta\bar\pi(1+T)^{\ell(\bar\pi)}\right)
 \int_U y^{-1}(1+T)^{-\ell(y)}\,\frac{d\mathcal U_d(y)}{p}
 \ \in W[[T]].
$$
This follows from the full reverse formula since $p/\pi=\bar\pi$; binomial coefficients of every element of $\mathbb Z_p$ are integral and the measure is bounded. At $s=0$, $T_0'=(1+p)^{-1}-1$ has valuation one. The test becomes $y^{-1}\langle y\rangle=\omega(y)^{-1}$, which already factors through $U_1$. Thus
$$
 F_d(T_0')=B_d(0)=
 \frac{\delta\langle\bar f\rangle}{4\bar f}
      \left(1-\frac{\delta}{\pi\langle\bar\pi\rangle}\right)R_{p,d},
 \qquad v_p(R_{p,d})=1+v_p(B_d(0)).                                      \tag{3}
$$
All factors in the prefactor outside parentheses are units; the valuation of the parentheses is exactly $-1$. In particular the single finite character proves the branch is not identically zero. At $s=1$ the variable $T$ vanishes with nonzero linear coefficient, so the order there is the order in $T$. Write $F_d(T)=T^rG_d(T)$ with $G_d\in W[[T]]$. Formula (4) of the reverse-branch result gives $r\ge1+\operatorname{corank}\Sha(E_d/\mathbb Q)[p^\infty]$ without finiteness assumptions. Evaluation at $T_0'$ gives $v_p(B_d(0))\ge r$, and (1) follows. The $p$-parity theorem for elliptic curves over $\mathbb Q$ ([Dokchitser–Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Theorem 1.4](https://annals.math.princeton.edu/2010/172-1/p11)) and the positive global root numbers of the two original curves imply that their usual $p$-Selmer coranks are even. Their rational ranks are both two. A positive corank of $\Sha[p^\infty]$ is therefore at least two, proving the threshold stated after (1). An infinite sequence of split primes on which at least one of these first-layer valuations is at most three would suffice; (2) and Brumer's theorem give finiteness of each valuation but supply no such upper bound.
