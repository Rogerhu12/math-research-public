# Compatible characteristic-zero preimages with bounded heights

**已证明（中间结果）。** The original rectangular ideals are those of [R50](R50-one-original-rectangular-ideal-for-all-ordinary-primes.md); its [exact arithmetic slope](R50-supplement-exact-arithmetic-slope-of-the-global-original-jet-ideal.md) is retained. Infinite successful-prime support is not proved here.

Let $K=\mathbf Q(i)$. Use $J=J_d(z_E(t),z_E(w))$ of the rectangular construction, for either original row. Fix the finite set of excluded primes there. This result pays for choosing **one compatible system over $K$**, not just for solvability of a jet at individual completions. The resulting preimages use actual integer bases of the completed global dilation images; they are not claimed to be preimages under a single fixed dilation by one integer.

Write $n!_-$ for the part of $n!$ supported on primes inert in $K$. Choose a fixed positive integer $A_0$, supported at the excluded places, and set $e_n(t)=t^n/(A_0^n n!_-)$ for $n>0$. It can be chosen so the expansion $J=\sum j_{ij} e_i(t)e_j(w)$ has $j_{ij}\in\mathbf Z[i]$. At good ordinary primes this is the native bounded two-variable measure. At inert good primes the raw $S_{k,l}/\sqrt d$ are integral by [421b R69, integrality supplement](../../Astra-TwoSha-421b40c0-20261203/results/R69-supplement-integrality-of-the-original-raw-kronecker-array-at-all-good-primes.md). The logarithm $z_E(t)=\int\omega_E$ has integral Hurwitz coefficients there, as its $n$-th derivative at zero is $(n-1)![t^{n-1}](\omega_E/dt)$. Divided-power composition therefore has integral Hurwitz coefficients in both variables, by the integral Bell polynomial formula. At each excluded finite place the original marked kernel has positive radius on a bidisk by its sigma expression and the proof in that same supplement; the formal logarithm has positive local radius as well. Its ordinary coefficients have valuation $\ge-C_v(i+j)$, after increasing $C_v$ to cover small indices. This proves the claim about $A_0$. The same model can be taken for both rows. At every finite place the substitution $[b]_E^*$ acts integrally on this lattice: the original formal multiplication has integral coefficients, and the change from $e_n$ to $e_m$ for $m\ge n$ contributes the integer $A_0^{m-n} m!_-/n!_-$.

Let $L_N=\sum_{1\le n\le N}\mathbf Z e_n$. For $s=2,3$ use **one fixed set** ${\cal Q}$ of all rational primes $q\equiv3\bmod4$, together with 2 and all the fixed excluded split primes, and put
$$
 {\cal H}^{s}_N=\sum_{q\in{\cal Q}}([q]_E^*-1)^sL_N\ \subset L_N.       \tag{1}
$$
This is a full-rank, finitely generated integer lattice: even one $q>1$ has all diagonal eigenvalues $(q^n-1)^s\ne0$, and $L_N$ is a finitely generated free abelian group. Every positive-jet truncation maps (1) **onto** (1) for the smaller order, simply because the set of substitutions is fixed and the free jet lattices project onto one another. For a good ordinary $p$, Dirichlet's theorem on progressions and CRT give a $q\equiv3\bmod4$ primitive modulo $p^2$. Applying (C) of the rectangular result then identifies the local image with the full $D_g^sL_N$ for a topological generator $g\in\mathbf Z_p^\times$: each other $q$ is a $p$-unit and is approached by powers of $g$. At every odd inert $p$, take $q=p$; $D_p$ has unit diagonal on the whole positive lattice and is invertible over $\mathbf Z_p$. Thus (1) gives the original full image at every nonexcluded place without any additional prime-supply conjecture. Here $D_g=[g]_E^*-1$ on finite jets.

## One global triangular basis at every degree

Use column Hermite normal form in the integer $e_n$ coordinates, with low degree first. The matrix $H^s_N$ for (1) is lower triangular with positive diagonal entries; off the diagonal $0\le (H^s_N)_{ri}<(H^s_N)_{rr}$ for $i<r$. The leading square truncation of such a form is again the Hermite form of the projected lattice. This follows by projecting its column basis; the subsequent columns vanish and the remaining square basis satisfies the defining pivot and residue conditions. By strict surjectivity these are compatible for all $N$. Write $H^s$ for the resulting infinite triangular array.

Set
$$
 w_r=\gcd_{q\in{\cal Q}}(q^r-1)
   =\prod_{\substack{p\in{\cal P}\\p-1\mid r}}p^{1+v_p(r)},         \tag{2}
$$
For an odd split $p$ again choose an inert $q$ primitive modulo $p^2$. If $p-1\nmid r$ its value shows $p\nmid w_r$, and otherwise lifting the exponent gives the indicated exact valuation. An inert or excluded prime and the prime 2 are removed by $q=p$. If just the odd inert primes are kept in the pool, the gcd instead includes every split prime with the indicated exponent and has 2-part 2 for odd $r$, or $2^{2+v_2(r)}$ for even $r$ by lifting the exponent and using $q=3$. The leading $e_r$-coefficient of $D_q^s e_r$ is $(q^r-1)^s$, with all previous entries zero. The positive generator of possible such first coefficients in row $r$ divides their gcd. Hence
$$
     H^s_{rr}\mid w_r^s,\qquad
     |H^s_{ri}|\le w_r^s\ (i\le r),\qquad \log w_r=r^{o(1)}.            \tag{3}
$$
In fact the diagonal in (3) is exactly $w_r^s$. At an allowed ordinary prime the full local lattice equals the image of the single triangular $D_g^s$; since all its rational diagonals are nonzero, vanishing of the first $r-1$ output entries implies vanishing of the same input entries. Its possible first coefficient in degree $r$ is then exactly $(g^r-1)^s\mathbf Z_p$. At every remaining prime the image is full. This determines the positive integer pivot. The last notation is used as an upper bound: $\log w_r\le O(\log(r+1))+\tau(r)\log(r+1)$ because $p-1\mid r$ and $\sum_{p\mid r}v_p(r)\log p=\log r$. The elementary divisor-count bound $\tau(r)=O_\epsilon(r^\epsilon)$ suffices. This uses neither a bound on the first prime in an arithmetic progression nor the heights of integer coefficients of a Bézout representation.

The columns
$$
                 h_i^{s}(t)=\sum_{r\ge i} H^s_{ri} e_r(t)              \tag{4}
$$
are entire functions in the native scalar $t$. More precisely $\sum_i|h_i^s(t)|\le \sum_{r\ge1} r w_r^s |t|^r/(A_0^r r!_-)\le \exp(C(1+|t|^2))$. Indeed $\log r!_-=\tfrac12 r\log r+O(r)$ by the prime number theorem for the two reduced residue classes modulo four and partial summation (the standard fixed-modulus quantitative form suffices), and (3) absorbs the other factors. The same bound holds for $\sum_r w_r^s|e_r(t)|$. Formula (4) describes columns in the **completion** of the exact image lattices (1), and does not express them as finite global integer sums of dilation primitives.

## Integral lifting and the size of both components

Assume the original row has only finitely many successful ordinary primes, and let $S$ consist of them and the fixed excluded primes. Write $H=H^3$, $G=H^2$. There exist compatible Gaussian-rational coefficients $A_{ij},C_{ij}$ for all $i,j>0$ satisfying the actual identity of formal germs
$$
                        (j_{ij})=H A+C G^{t}.                         \tag{5}
$$
The four infinite arrays in (5) are multiplied only in a triangular direction, so each coefficient is a finite sum. There are integers $s_i$, supported only on the fixed $S$, with $s_i\mid s_{i+1}$ and $\log s_i=O_S(i)$, for which
$$
\begin{split}
 &A_{ij}\in s_i^{-1}\mathbf Z[i],\qquad
       |\Re A_{ij}|,\,|\Im A_{ij}|\le G_{jj}\le w_j^2,\\
 &C_{ij}\in\mathbf Z[i],\qquad
 |C_{ij}|\le 2^j\max_{l\le j}
       (|j_{il}|/G_{ll}+\sqrt2\,iH_{ii}).                            \tag{6}
\end{split}
$$
There is no exponential factor in the product $ij$ in (6).

Take $s_i$ to be the $S$-part of $\prod_{r\le i}w_r^3$. For each $p\in S$, the sum of the bounds on $v_p(w_r)$ from (2) is $O_p(i)$ by Legendre's formula, which proves the stated bound and monotonicity. At a finite rectangle seek (5) with $A_{ij}\in s_i^{-1}\mathbf Z[i]$ and $C$ integral for now without archimedean bounds. These are finite lattices and their image has full rank. At any $p\in S$ take $C=0$, $A=H_N^{-1}(j_{ij})$. For the individual row $i$ the inverses of only the leading $i$-square submatrix enter. Its determinant divides $\prod_{r\le i}w_r^3$, so this solution has the asserted row denominators at both places over $p$. Outside $S$ at ordinary primes, the hypothesis on the usual group, the actual (3,2) all-shell decomposition and the local comparison for (1) give integral solutions. At inert primes we have the full integral image. Therefore the **same** finite global source belongs to the displayed image of fractional lattices, by the elementary local membership criterion for a full lattice over the Dedekind domain $\mathbf Z[i]$. This supplies actual Gaussian-rational $A,C$ with the prescribed denominators at that rectangle. It uses no common global regulator primitive at this step.

The exact syzygy $(A,C)\mapsto(A+V G^t,C-HV)$, $V$ Gaussian integral, preserves (5), the row denominators of $A$, and the integrality of $C$. In each row reduce the entries of $A$ in increasing column degree by subtracting integer multiples of the corresponding row of $G^t$, for the real and imaginary parts separately. Earlier entries in that row remain fixed. This achieves the first archimedean bound in (6). This reduction uses only a submodule of the syzygies and does not assume an integral tensor intersection equality. Then
$$
 C_{ij}=(j_{ij}-(HA)_{ij})/G_{jj}
                    -\sum_{l<j} (G_{jl}/G_{jj})C_{il}.
$$
Here $|(HA)_{ij}|\le \sqrt2\,iH_{ii}G_{jj}$ and each preceding scalar in the sum has absolute value at most 1. Ordinary induction in $j$ proves the second bound of (6).

For each fixed $i,j$ the allowed $A_{ij}$ now range over a *finite* set independent of the outer rectangle. Take square rectangles tending to infinity and successively pass to a subsequence constant at each such place, or use the compact product of those finite sets. The equations for any fixed subrectangle and the integral conditions on its $C$'s depend on only finitely many of those coefficients. The recursion then gives one compatible pair satisfying (5)–(6) at every depth. This compactness is applied to bounded, globally defined coefficients with fixed row denominators, after solving the finite-height problem.

The first summand in (5) defines a fixed entire function
$$
             J_1(t,w)=\sum_{i,j\ge1} A_{ij} h_i^3(t)e_j(w),
   \qquad |J_1(t,w)|\le \exp(C(1+|t|^2+|w|^2)).                     \tag{7}
$$
The absolute and locally uniform convergence and growth follow from (4) and the uniform bound on $A_{ij}$ in terms of $j$. The constant in (7) can be taken independent of $S$. Its ordinary native coefficients may have primes of $S$ in their denominators, with exponential cost only in the first degree apart from the prescribed inert factorials and fixed $A_0$. The second summand in (5) recovers $J-J_1$ on its true native bidisk. In more detail, analytic convergence of $J$ there bounds $|j_{il}|\le C_0^{i+l}i!_-l!_-$. Equations (4),(6) then imply absolute convergence of $\sum_{i,l} C_{il}e_i(t)h_l^2(w)$ on a possibly smaller fixed bidisk: use $|G_{jl}|\le w_j^2$, $l!_-\le j!_-$ for $l\le j$, and sum the geometric bounds including the factor $2^l$. The series equals $J-J_1$ by its coefficients. It is not asserted to extend to an entire function.

## What a double subtraction would imply

The same argument, with the axes exchanged and retaining powers $3,2$ on their **original** axes, produces a fixed entire $J_2$ in the image of the second-axis basis and makes $J-J_2$ integrally representable in the first-axis image outside $S$. Consequently
$$
                       K=J-J_1-J_2
$$
is separately representable in both single-axis image lattices outside $S$ (at all finite positive jets). At each good ordinary $p\notin S$, there are full bounded single-axis preimages over the local integers: on the native jets choose a local topological generator $g$ with (1), solve each finite rectangle, and pass to one compatible solution using compactness of the unit ball of $\widehat{\mathcal O}_{K,\mathfrak p}$, a finite extension of $\mathbf Z_p$, before extending coefficients to $W$. Take the product of those compact coefficient balls and use the finite intersection property. No compactness of the infinite unramified coefficient ring $W$ is assumed. After the integral Igusa substitutions and projection to the principal unit square, the two image ideals are $(X^3)$ and $(Y^2)$. Their intersection in $W[[X,Y]]$ is $(X^3Y^2)$. This last fact follows by inspecting the two exponents of each monomial. The product applies to the **corrected** $K$; it is not a product-divisibility claim for the original $J$.

Under any characteristic-zero analytic continuation of the original marked kernel to a point where its two native scalar coordinates are finite, the corrections in (7) and its transpose are holomorphic. In particular they preserve the principal parts at the original tame poles away from the poles of $t=-x/y$; those genuine marked points have nontrivial odd-order components and so are not 2-torsion poles of $t$. A continuation near such a point uses the original elliptic logarithm branch. These facts do not identify the $p$-adic and archimedean values of the entire corrections at algebraic points on a residue-disk boundary, nor do they imply the corrections are algebraic. The estimates therefore pay for compatible characteristic-zero preimages and allow a simultaneous single-axis subtraction without settling infinite prime support.

## Saturated integral bases at a finite exceptional support

In fact the compatible preimages may be taken **without any row denominators** if the first-axis basis is allowed the finite exceptional saturation. For the hypothetical finite success set $S$ enlarged by any fixed excluded primes, let $H'_N$ be the Hermite matrix in the same $L_N$ of
$$
 {\cal H}'_N
     =\{x\in L_N:\ sx\in{\cal H}^{3}_N
                \text{ for some positive integer supported on }S\}.
$$
It is a full integral lattice with full completion at every $p\in S$, and the original completion at every other $p$, by elementary divisors. Its truncation onto any smaller order is surjective, by localizing that assertion at all primes: at $S$ this is the full jet lattice and elsewhere it is the strict surjection already proved in (1). Localizing these integer lattices commutes with projection. Thus $H'_N$ is obtained by truncating a single Hermite matrix $H'$. Its $i$-th diagonal is the prime-to-$S$ part of $H_{ii}$: at each prime compare first possible coefficients after the smaller coordinates vanish, which is a kernel of a map of finite free modules and commutes with localization. In particular $H'_{ii}\mid H_{ii}=w_i^3$, and
$$
 \log[{\cal H}'_N:{\cal H}^{3}_N]
     =\log\prod_{i\le N}(w_i^3)_S=O_S(N).                            \tag{8}
$$
The equality uses both triangular determinants. Here and below taking the index is over $\mathbf Z$; extending to $\mathbf Z[i]$ squares that index norm.

With this one change the same finite-class argument gives $J=H'A+C G^t$ with **both** $A,C$ Gaussian integral everywhere: at $p\in S$ the first image is the whole lattice, elsewhere it is the previous one. The same triangular gauge and the finite-choice argument prove (6) with integral $A$ and $H'$ in place of $H$. Taking the reverse-axis construction, saturating $G$ there to $G'$, gives both entire corrections used above with globally integral coefficients in the fixed compensated basis $e_i(t)e_j(w)$. For their sum $E=J_1+J_2=\sum_{ij}\eta_{ij}e_i(t)e_j(w)$ one has the concrete bounds
$$
 \eta_{ij}\in\mathbf Z[i],\qquad
     |\eta_{ij}|\le\sqrt2\,(i+j) w_i^3w_j^2.                          \tag{9}
$$
In fact $(H'A)_{ij}$ is a sum of at most $i$ terms bounded by $\sqrt2 H'_{ii}G_{jj}$ each; the reverse construction has at most $j$ terms bounded by $\sqrt2 H_{ii}G'_{jj}$. This form pays only the global relative lattice indices (8) and its second-axis counterpart. At the ordinary primes off $S$, $E$ itself belongs to the old sum of image lattices, in addition to the principal product property for the corrected $K=J-E$.

## An unconditional entire representative of the same original class

There is a distinct purely triangular construction which requires no condition on $\Sha$. Write $h_i=H_{ii}$, $g_j=G_{jj}$ and $d_{ij}=\gcd(h_i,g_j)$. Choose integer Bézout coefficients $u_{ij},v_{ij}$ with $u_{ij}h_i+v_{ij}g_j=d_{ij}$, for instance with $|u_{ij}|\le g_j/d_{ij}$ and $|v_{ij}|\le h_i/d_{ij}+1$ by Euclidean division. Make the following triangular integral elements in the sum lattice
$$
 K_{ij}(t,w)=u_{ij}h_i^3(t)e_j(w)+v_{ij}e_i(t)h_j^2(w).              \tag{10}
$$
Here the notation $h_i^3(t),h_j^2(w)$ is that of (4) for the columns, not a power of $h_i$ or of a scalar function. Formula (10) is an element of the sum image; the elements (10) need not be a full basis of that image. Its first coefficient in the product order is $d_{ij}$ at $(i,j)$, and the other coefficients lie strictly higher in the same row or in the same column.

Process cells by increasing $i+j$ and in each cell subtract a Gaussian integer multiple of $K_{ij}$, making both parts of the remainder coefficient lie in $[0,d_{ij})$, by exact Euclidean division of ordinary integers. Earlier cells are unaltered. A cell depends only on the cells weakly coordinatewise below it, so this gives one deterministic $R=\sum r_{ij}e_i(t)e_j(w)$ compatible on **every** rectangular truncation. On that rectangle $J-R$ is a finite integer combination of (10) truncated there. In particular $R$ has *exactly the same* rectangular ideals as the original $J$ at every ordinary prime, with no finite-success hypothesis. Its coefficients satisfy
$$
  r_{ij}\in\mathbf Z[i],\qquad |r_{ij}|<\sqrt2\,\gcd(w_i^3,w_j^2),
 \qquad r_{ij}=0\quad\text{if no }p\in{\cal P}\text{ has }p-1\mid\gcd(i,j).
                                                                     \tag{11}
$$
As above $R$ is entire of order at most two in each native scalar coordinate. This is a source-specific representative: Euclidean digits depend on the compensated native coefficients of the full original $\sqrt d$-normalized Kronecker array. The positive ideals in this assertion are exactly those for (1), which coincide with the full-pool ordinary-support ideals of R50 by the local equalities. All quantities in its construction are fixed before choosing a study prime.

For comparison, replacing $K_{ij}$ in this reduction by $h_i^3(t)h_j^2(w)$ permits subtraction at the larger pivot $h_i g_j$. For *any* integral compensated germ this produces a small entire remainder whose difference from the germ belongs to the product-image lattice at every finite rectangle. Thus simply retaining the original meromorphic principal parts after subtracting a small entire kernel, and even obtaining principal product divisibility of the new kernel, would not alone prove prime supply. For a finite-success counterhypothesis the additional conclusion above is that the globally integral entire correction in (9) can be chosen *inside* the sum image at every ordinary place off that finite set, with the precise relative-index cost (8). In the unconditional construction (11) it is the remainder itself which carries the original class and its still undetermined infinite support.