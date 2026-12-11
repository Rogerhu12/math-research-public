# R1955 — Three unramified torus periods on one ordinary form of weight $p+1$ detecting the ramified quadratic moment

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-three-unramified-torus-periods-on-one-ordinary-form-of-weight-p-plus-one-detecting-the-ramified-quadratic-moment.md)。以下保留全部证明正文。

# Three unramified torus periods on one ordinary form of weight $p+1$ detecting the ramified quadratic moment

Let $E=389\mathrm a1$, let $f$ be its weight-two newform and $\phi$ its primitive integral maximal-order Brandt eigenfunction for the definite quaternion algebra $B$ of discriminant $389$. Use the sufficiently large ordinary primes $p\equiv3\bmod4$ with $(389/p)=-1$, $a_p^2\not\equiv1\bmod p$ and surjective residual representation. Put $F=\mathbf Q(\delta)$, $\delta^2=-p$, $h=|\operatorname{Pic}O_F|$, $d=p-1$ and $m=d/2$. The ordinary root is denoted by $\alpha$. Use the square-root theta element $\Theta$ and the generator $1+\delta$ of the anticyclotomic group in [the ramified quadratic moment](../notes/2026-12-11-the-ramified-anticyclotomic-quadratic-moment-of-the-fixed-curve-of-conductor-389.md). Its degree-two coefficient is taken in $Y=\sigma-1$ for this generator and its stated edge normalization.

For each such $p$ there is a single ordinary newform $g_p$ of weight $p+1$, trivial character and level $389$ in the residual ordinary packet of $f$. We specify its integral quaternionic eigenvector $Q$ modulo $p$ and its torus periods $T_j$ for $-m\le j\le m$. Their Hecke characters are unramified at every finite prime, including $p$. They satisfy the congruences in $\mathbf Z_p$
$$
 \frac{T_j+T_{-j}-2T_0}{-p}
       \equiv 8j^2\alpha [Y^2]\Theta\pmod p,\qquad 1\le j\le m.       \tag{1}
$$
All comparisons use the same linear normalization of $Q$. In particular there is no choice of a square root of an algebraic central value. The single choice $j=h$ is available for large $p$ and uses only explicitly specified elements of $F$ as character values. If any numerator in (1) has valuation one, the entire usual $\Sha(E/\mathbf Q)[p^\infty]$ is finite. This last implication uses the ramified divisibility of Lei and Neamti's November 2026 preprint through the preceding note.

## The residual section at all the Hecke operators

Write $U$ for the maximal compact away from infinity, and use the local lattice framing at $p$ in the preceding note. For each framed vertex $x$ and line $L$ write $z_L$ for the neighbour, and take a nonzero $l_L$ on $L$. The original polynomial is
$$
 P_x(w)=\sum_{L\in\mathbf P^1(\mathbf F_p)}\phi(z_L)\det(w,l_L)^d,
 \qquad P_x(l_L)=a_p\phi(x)-\phi(z_L).                              \tag{2}
$$
The second expression follows by summing all the other lines. In particular $P$ is nonzero, since vanishing and edge reversal would give $(a_p^2-1)\phi(x)=0$ for every vertex. The section has covariance $P(gu)(w)=P(g)(u_pw)$, where $g$ is a finite adelic representative and $u\in U$. Coprime Hecke correspondences commute with the neighbour sum, and at $\ell\ne389,p$ this gives the weight-two eigenvalue $a_\ell(f)$ when acting by the unscaled double coset.

For the characteristic-zero space use the coefficient representation of binary forms of degree $d$ with right covariance
$$
 Q(gu)(w)=\det(u_p)^{-m}Q(g)(u_pw).
$$
It is trivial on scalar basis changes. The adelic quadratic character $\epsilon_F$ of $F/\mathbf Q$ converts (2) to this covariance modulo $p$ on putting $P^\circ(g)=\epsilon_F(\operatorname{nrd}g)P(g)$, since its restriction to $\mathbf Z_p^\times$ is $u\mapsto u^m\bmod p$. All its other finite unit restrictions are trivial. It is trivial on positive rational norms, so this is still left $B^\times$ invariant. On the toric representatives $g_a=\jmath(\widetilde a)g_0$ the multiplier is constant, because $\epsilon_F$ kills idele norms from $F$. Multiply it once by the sign $\epsilon_F(\operatorname{nrd}g_0)$, so that $P^\circ(g_a)=P(g_a)$ on the entire packet.

The Hecke operators in this determinant-normalized space have the classical scaling $\ell^m$ times the sum of the unitarily normalized double coset. More explicitly for representatives $t_i$ of determinant $\ell$ at $\ell$ and identity away from $\ell$, this acts by
$$
 (\mathcal T_\ell Q)(g)(w)
   =\ell^m\sum_i\det(t_{i,p})^m Q(g t_i)(t_{i,p}^{-1}w).
$$
The displayed summand is unchanged upon changing the right $U$ representative. This normalization multiplies the two unscaled Satake roots (of product $\ell$) by $\ell^m$, giving the classical determinant $\ell^{d+1}$. For $\ell\ne389,p$ the factor $\ell^m\epsilon_F(\ell)$ equals one modulo $p$. Hence $P^\circ$ has the eigenvalues $a_\ell(f)$ for the classical Hecke operators. For $\ell=p$, all input matrices can be taken of determinant exactly $p$ and the formula is integral, with argument $\operatorname{adj}(t_{i,p})w$ and no scalar. Also $\epsilon_{F,p}(p)=1$, since $p=N_{F/\mathbf Q}\delta$. Modulo $p$ the adjugate is rank one, with kernel $L$ (the image of $t_{i,p}$ modulo $p$) and image $L^*$, the reverse edge in the target coordinates. Indeed the lattice representing the parent inside the target is given up to homothety by $pt_{i,p}^{-1}$. By homogeneity of degree $p-1$, each term of the resulting untwisted neighbour sum equals
$$
       \det(w,l_L)^d\big(a_p\phi(z_L)-\phi(x)\big).
$$
The remaining polynomial $\sum_L\det(w,l_L)^d$ is zero. Its value at each rational projective line is $p=0$ and its degree is smaller than $p+1$. We obtain $\mathcal T_pP^\circ=a_p(f)P^\circ\bmod p$ for this same classical normalization.

## Uniqueness of the characteristic-zero lift

Here are details of the fixed-level ordinary comparison. Use the full ordinary cuspidal Hecke algebra at tame level $389$, on the component of the diamond operators giving trivial nebentype at both weights $2$ and $p+1$ (the weights differ by $p-1$). We may omit primes dividing $\varphi(389)$; the character projection at the fixed tame level is then integral. Localize at the complete residual ordinary system of $f$, or first take the union with its systems agreeing away from $389p$ and with the given $U_p\bmod p$. Hida's control theorem gives finite freeness over the weight algebra and identifies the weight specializations with the usual ordinary Hecke algebras. See [Emerton, Pollack and Weston, Theorem 2.1.2 and its cited Hida theorems](https://arxiv.org/pdf/math/0404484#page=8). A direct factor of this finite free module is finite free over the local weight algebra.

The weight-two specialization of this factor has dimension one over $\mathbf Q_p$. Indeed with trivial nebentype, an ordinary level at $p$ comes from a prime-to-$p$ form or a $p$-new Steinberg form of level exponent one. A newform of higher $p$-power level with trivial nebentype has zero $U_p$. The $p$-new Steinberg $U_p=\pm1$ in weight two is excluded by $a_p(f)^2\ne1\bmod p$. Prime-to-$p$ level divides $389$, and weight two at level one has no cuspforms. There are finitely many conjugates of newforms at the fixed level, and finitely many congruence primes between $f$ and any of the others by strong multiplicity one (choose one separating eigenvalue for each). The ordinary old part has exactly the single unit root. In particular the characteristic-zero endomorphism algebra on this specialized summand is reduced of dimension one. Therefore its local weight-algebra rank is one. The weight-$p+1$ specialization is one-dimensional as well. For $p+1>2$ there is no ordinary $p$-new Steinberg of trivial character since its $U_p$-slope is $(p-1)/2$, and the forms of higher conductor were already excluded. Tame level one is impossible since the residual representation is ramified at $389$ (multiplicative reduction with minimal discriminant valuation one). This proves uniqueness of the ordinary classical eigensystem, its level $389$ and its definition over $\mathbf Q_p$ at the chosen embedding.

For its use on the *integral* definite space, evaluate forms on the finite set of Brandt classes. The lattice of binary forms on each class is the invariant lattice under its stabilizer modulo the center, of order prime to all sufficiently large $p$. Averaging thus commutes with reduction and the full lattice is finite free. Localize the finite integral Hecke action on this lattice at the eigenvalues away from $389p$ and at $\mathcal T_p\equiv a_p(f)$. This direct summand of a finite free $\mathbf Z_p$-module is free, and (2) with the computed eigenvalues gives a nonzero element of its reduction. Its characteristic-zero dimension is at most one: classical definite Jacquet–Langlands and multiplicity one identify the constituents at this maximal order with newforms at $389$, and their ordinary stabilizations belong to the just computed Hida specialization. The degree $d>0$ coefficient type excludes quaternionic characters. Thus this integral lattice has rank exactly one. Choose its generator $Q$ with $Q\bmod p=P^\circ$. All its other choices with this reduction have ratio in $1+p\mathbf Z_p$. This only uses characteristic-zero Jacquet–Langlands and the elementary lattice base change, without imposing an integral multiplicity-one hypothesis on the higher-weight coefficient system.

## The class character, the two eigenlines, and the angular comparison

For each integral ideal $\mathfrak a$ prime to $p$ choose $\mathfrak a^h=(\beta_a)$, with $\beta_a=u_a+v_a\delta$ and $u_a\in\mathbf Z_p^\times$. In $F_\mathfrak p$ the ratio $\beta_a/\bar\beta_a$ is in $1+\delta O_{F,\mathfrak p}$. Define $\eta(\mathfrak a)$ to be its unique $h$th root in that group; $p\nmid h$. This defines a multiplicative algebraic ideal character on prime-to-$p$ ideals. For every prime-to-$p$ principal ideal $(b)$ it gives $b/\bar b$, as the latter has residue one. Extend to the unique prime $\mathfrak p=(\delta)$ by $\eta(\mathfrak p)=-1$. Then $\eta((b))=b/\bar b$ for all $b\in F^\times$ and the corresponding algebraic Hecke character has conductor one. This description concerns its finite conductor as a classical Hecke character. For a rigorous choice of its algebraic values fix an embedding into $\overline{\mathbf Q}_p$ and use the local root just defined; its defining equation has algebraic coefficients. The class coefficient
$$
        k_a= v_a/(hu_a)\bmod p
$$
is exactly the torsion correction of the ramified moment. In changes of representative one uses the actual ideal character, so none of the $k_a$ have been dropped.

Use the ordered local frame $(\delta,1)$ transported to each class. Multiplication by $u+v\delta$ has matrix $\left(\begin{smallmatrix}u&v\\-pv&u\end{smallmatrix}\right)$. Its two eigenvectors $e_+=(1,\delta)$ and $e_-=(1,-\delta)$ have eigenvalues $u+v\delta$ and $u-v\delta$. Let $\mathcal Q_a$ be the symmetric multilinear form with diagonal $Q(g_a)$; the normalized polarization is integral because $d!$ is a $p$-unit. With the exponents denoting numbers of tensor entries define
$$
 S_{a,j}=\mathcal Q_a(e_+^{m+j},e_-^{m-j}),\qquad
 T_j=\sum_{[\mathfrak a]\in\operatorname{Pic}O_F}
                 \eta(\mathfrak a)^j S_{a,j}.                         \tag{2a}
$$
These are actual ideal-class torus periods for the indicated weight and unramified finite character. To see the independence from representatives, replacing $\mathfrak a$ by $(b)\mathfrak a$, both prime to $p$, changes the remaining right frame after removing the global $b$ by the matrix for $b^{-1}$ at $p$, up to units at the other primes. The factor from the eigenvectors and $\det^{-m}$ is $(b/\bar b)^{-j}$, cancelled by $\eta((b))^j$. Equivalently (2a) is the finite ideal-class expression for the matching torus weight after extracting the two archimedean eigenlines in the algebraic coefficient representation. At the ramified uniformizer this same weight has value $(-1)^j$, precisely the prescribed value of $\eta(\mathfrak p)^j$. The choice of scale at each eigenline in (2a) is explicit. Weil pairings, Petersson periods or Waldspurger squares contribute no unspecified factors to the congruence.

Write $Q_{a,i}=[X^{d-i}Y^i]Q(g_a)$. Modulo $\delta^3$ polarization gives
$$
 S_{a,j}\equiv Q_{a,0}+\frac{2j}{d}\delta Q_{a,1}
        +\frac{4j^2-d}{d(d-1)}\delta^2 Q_{a,2}.
$$
Indeed the first two elementary symmetric functions of the $d$ signs in the input have sums $2j$ and $(4j^2-d)/2$; normalization divides by $\binom di$. Meanwhile, taking any integral lift of $k_a$,
$$
 \eta(\mathfrak a)^j\equiv
       1+2j k_a\delta+2j^2k_a^2\delta^2\pmod{\delta^3}.
$$
All $Q_{a,i}$ lie in $\mathbf Z_p$ and the two summands for $j,-j$ are conjugate over $\mathbf Q_p$. In particular the error in their symmetric sum after extracting the degree-two term is $O(\delta^4)$: it is invariant under $\delta\mapsto-\delta$ and belongs to $\delta^3O_{F,\mathfrak p}\cap\mathbf Q_p=p^2\mathbf Z_p$. Subtract twice the $j=0$ term, divide by $\delta^2=-p$, and reduce. Since $d\equiv-1\bmod p$ the result is
$$
  \frac{T_j+T_{-j}-2T_0}{-p}
   \equiv 4j^2\sum_a (P_{a,2}-2k_aP_{a,1}+k_a^2P_{a,0})\pmod p.    \tag{3}
$$
Here $P_{a,i}$ are the genuine coefficients of (2), because the determinant sign used for the lift is constant on the torus norms and was normalized to one on $g_0$.

To pass from the square to $\binom{k}{2}$, the subtracted linear moment is zero. In fact $\Theta$ has order at least two since $E(\mathbf Q)$ has rank two and the Bockstein bound in the preceding note applies. In the conductor-$p$ finite ring the coefficient of $Y$ is well defined modulo $p$ and equals $\alpha^{-1}\sum_a(P_{a,1}-k_aP_{a,0})$; the constant edge correction contributes zero since $\sum_{k\in\mathbf F_p} k=0$. This proves (1) from the precise quadratic moment in that note. Finally $h\ll\sqrt p\log p\le m$ for large $p$. Taking $j=h$ in (2a) replaces $\eta(\mathfrak a)^h$ by $\beta_a/\bar\beta_a$. No roots of unity or principalization phases remain unspecified at this angle. The factor $h^2$ in (1) is a $p$-unit.

## All finite differences and the complete first wild layer

The same periods give the entire conductor-$p$ group-ring element modulo $p$. Let $C_k$ be the integral coefficient at $\sigma^k$ of the first wild layer, precisely as in (2) of the preceding note, and set $\Delta T_j=T_{j+1}-T_j$. Then, for $0\le r\le p-1$,
$$
 \Delta^r T_{-m}\in\delta^rO_{F,\mathfrak p},\qquad
 \delta^{-r}\Delta^r T_{-m}\equiv(-2)^r\alpha
       \sum_{k\in\mathbf F_p}k^r C_k\pmod\delta .                    \tag{4}
$$
For $r=0$ we use $k^0=1$ for every $k$. In particular each of the $p$ coefficients $C_k\bmod p$ is determined by these $p$ ordinary, finite-unramified toric periods with their single common normalization of $Q$.

For a fixed ideal class, write $\eta(\mathfrak a)=1+\delta b_a$, with $b_a\equiv2k_a\bmod\delta$. The exact expression of $S_{a,j}$ in monomial coordinates is
$$
 S_{a,j}=\sum_{i=0}^d Q_{a,i}\delta^i
 \frac{[s^i](1-s^2)^m((1+s)/(1-s))^j}{\binom di}.
$$
The numerator is a polynomial in $j$ of degree at most $i$, with leading coefficient $2^i/i!$. To see this in $\mathbf Z_p$ up to degree $d$, substitute $(1+s)/(1-s)=1+2s/(1-s)$ and use the binomial expansion in the integer $j$. All denominators $i!$ and $\binom di$ in the indicated range are $p$-units. For $\eta(\mathfrak a)^j$ use the integral binomial expansion of $(1+\delta b_a)^j$, also for negative integer $j$; the terms of order greater than $r$ can be discarded modulo $\delta^{r+1}$. Thus the coefficient multiplying $\delta^\nu$ has degree at most $\nu$ in $j$. A difference of order $r$ kills all the lower-degree terms and on degree $r$ gives $r!$ times the leading coefficient. Dividing by $\delta^r$ and reducing therefore gives
$$
 \sum_{a}\sum_{i=0}^{r}\binom ri (2k_a)^{r-i}
                       \frac{2^i}{\binom di}P_{a,i}
 =2^r\sum_{a}\sum_{i=0}^{r}(-1)^i\binom ri k_a^{r-i}P_{a,i}.
$$
For $i<d$ one has $P_{a,i}=\sum_t t^i\phi(x_{a,t})$. For $i=d$ the stable line contributes the additional term $\phi(x_a)$. Its sum is zero exactly: the degree-zero first-layer sum is
$$
 \Theta(0)=\alpha^{-1}(a_p-1-p/\alpha)\sum_a\phi(x_a)
          =\alpha^{-1}(\alpha-1)\sum_a\phi(x_a)=0,
$$
and $\alpha\ne1$. The same identity cancels the ordinary edge subtraction in each $\sum_k k^rC_k$. The binomial theorem now proves (4), including the endpoint $r=p-1$. The Vandermonde matrix $(k^r)_{0\le r\le p-1,\;k\in\mathbf F_p}$ is invertible over $\mathbf F_p$. The inverse reconstruction retains the stable-line correction at the only degree where it can appear. It does not require nonvanishing of any individual toric period or choice of an $h$th root common to different study primes.

This converts the first wild coefficient into a characteristic-zero integral second difference on a single tame-level eigensystem. If the whole usual primary group is infinite, every one of these second differences belongs to $p^2\mathbf Z_p$. Proving valuation one for infinitely many study primes, or proving the corresponding characteristic-zero nonvanishing of the original coefficient without a mod-$p$ unit, remains open.