# R2175 — The unit-radius threshold for short physical jets and one fixed connected trace on algebraic branches

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-unit-radius-threshold-for-short-physical-jets-and-one-fixed-connected-trace-on-algebraic-branches.md)。以下保留全部证明正文。

# The unit-radius threshold for short physical jets and one fixed connected trace on algebraic branches

Use the coefficient-$225$ section $C$, the primitive integral $P_0$, $N=6d$, $X=w^6=x^{-3}$, $x=\wp(z)$ on $E_1:y^2=x^3+1$, $U=(\sigma/w)^{90}$ and the integral, first and second lattices $W_N,\mathcal M_N,\mathcal B_N$ of the [exponential gap](../notes/2026-12-11-an-exponential-gap-for-all-integral-jets-and-the-exact-real-distance-of-every-simultaneous-character.md). In particular $U$ is the entire theta section $(x\sigma^2)^{45}$, and $U P_0(X)$ is a nonzero fixed rational multiple of $C$. Write
$$
 F_N(z)=\sum_{n=1}^N \frac{h_n(f)}{n!}z^n,\quad
 h_n(f)=n![z^n]U f(X),\qquad
 \|f\|_{R,N}^2=\sum_{n=1}^N R^{2n}|h_n(f)/n!|^2.
$$

**Theorem.** For **every** $R>1$ and any prescribed finite exclusions there are a finite set of other split primes, $b>0$ and $N_0$ with the following property. For $N\ge N_0$, suppose $f\in W_N$ satisfies the first conditions just at this fixed set through $N$. Then
$$
                  \|f\|_{R,N}\le e^{bN}
                     \quad\Longrightarrow\quad f\in\mathbf Z P_0 .     \tag{1}
$$
This controls jets of finite order with a bound on just one disk. Its radius can be arbitrarily close to one. In particular it applies to any integral formal series satisfying the first conditions at all but finitely many split primes if its section converges in a complex disk of radius greater than one. It requires neither algebraicity nor a differential equation for the series. The number one cannot be replaced by a smaller uniform constant when the finite exclusions are allowed to vary, even with the second conditions imposed.

We first give the geometric input. It allows a fixed trace prime chosen **before** the degrees of the singular divisors of the auxiliary equations are known.

## One connected trace and all algebraic branches

Let $H(X,Y)\in\overline{\mathbf Q}[X,Y]$ be irreducible, of positive $Y$-degree at most $k$. Its roots over the elliptic function field give algebraic sections $U Y$ of the old line. Allow any of their connected components, on the normalization of the base in the field of that root. The components are permuted transitively by the sixth roots of unity: $\overline{\mathbf Q}(E_1)/\overline{\mathbf Q}(X)$ is Galois with this group and the base polynomial is irreducible. The frame $U$ is invariant in the rigidification. In particular the sets of singularities of the components, consisting of the branch values of their covers and the images of poles in regular frames, are rotations of one another.

At a good split $p>\max(k,6)$ put $p=\pi a$, $a=\bar\pi$, with $\pi$ connected. Consider an identity of algebraic sections over the generic point $Z$ of $E_1$
$$
        \sum_{D\in E_1[\pi]} S_D([a](Z+D))
                         =\pi\eta_C S_*([\pi]Z),                     \tag{2}
$$
using the line transports of the [old connected trace](../notes/2026-12-10-the-only-polynomial-in-the-common-ordinary-moment-lattice-is-the-original-section.md). The sections in the individual terms may correspond to **different** roots of $H$. The transports are isomorphisms of the relevant pulled-back lines with no zeros or poles in regular frames. The character $\eta_C$ here only needs to be a nonzero scalar. Then every component is unramified and every section is holomorphic.

Indeed let $B$ be the union of the singular sets, with $B_*$ that of the right side before pullback. Pulling any component back by either isogeny keeps its function field connected, by prime degree $p>k$ and the Galois property of the isogeny. The singularities upstairs are exactly the inverse images since the isogenies are étale. At any such point, some local expansion of the generating section has a pole or fractional power. Otherwise the generating function would have regular expansions in the base power series ring on every branch and the field it generates would have no ramification there. Every such embedding extends to the compositum in (2). Consequently a singularity on the right requires one on the left.

For each $b\in B_*$ take any $Z$ over $b$ by $[\pi]$. The preceding implication supplies $b'=[a](Z+D)\in B$ with $\pi b'=a b$. As $B$ is the union of the unit rotations of $B_*$, and is itself invariant, **every** $b\in B$ has a successor $b'\in B$ with $\pi b'=a b$. Iteration and finiteness show that every $b$ is torsion. In fact if the terms at $i<j$ coincide then
$$
                       [a^i(\pi^{j-i}-a^{j-i})]b=0 .
$$
This annihilator is nonzero and prime to $\pi$. Thus no two points of $B$ differ by a nonzero point in $E_1[\pi]$.

It follows that the singular sets of the distinct terms on the left are pairwise disjoint: an intersection would give such a difference $[a](D-D')$. If $b_0=|B_*|$, each term has $p b_0$ singular points after pullback and the right side has only $p b_0$. A singularity in just one term is impossible by the extension-of-embeddings argument. Thus $p^2 b_0\le p b_0$ and $B$ is empty.

For each connected component, of degree $l\le k$, the resulting cover is an isogeny after choosing an origin, by Riemann–Hurwitz. Pullback by $[l]$ trivializes it in the sense of splitting it into sections on $E_1$, by the dual isogeny. Thus each local branch in the additive chart belongs to a **fixed finite-dimensional space of entire functions** depending only on $k$. One can use the sum, for $1\le l\le k$, of the holomorphic sections of $[l]^*\mathcal O(90[O])$ in the reduced frame evaluated at $z/l$. Choices of lifts above the origin are included by the components of the pullback. This part never bounds a torsion order by the degree of a moving divisor.

## A small auxiliary equation for a finite jet

Fix $1<R_1<R$. We will use the following quantitative assertion. For a sufficiently large fixed $k$ depending only on $R_1$, and every sufficiently small **fixed** $\epsilon>0$, choose $b>0$ sufficiently small. Under the size and integrality hypotheses in (1), there is an absolutely irreducible $H$ as above with
$$
 \begin{gathered}
   1\le\deg_Y H\le k,\quad \deg_X H=O_k(\epsilon N),\\
   \log \max(1,\|H\|_{\rm coeff})=O_{k,R}(\epsilon N)
          \quad\text{at every complex embedding},\\
                    {\rm ord}_{X=0}H(X,f(X))\ge d/(2k),            \tag{3}
 \end{gathered}
$$
where $H$ has algebraic integer coefficients in a field of degree at most $k$. The constants in the height bound are independent of $\epsilon$ for all sufficiently large $N$ depending on $\epsilon$.

Here are details. On $|z|\le R_1$ the polynomial $F_N$ is bounded by $C_R e^{bN}$, by Cauchy–Schwarz (constants can depend on both radii). On a small fixed circle in $X$ one may invert by $z(w)=\int_0^w(1+t^6)^{-1/2}dt$ and divide by $U$. Thus the absolute values of the integer entries
$$
            [X^i] X^j f(X)^h,\qquad 0\le i<L,\quad 0\le h\le k
$$
are bounded by $\exp(C L+k b N+O_R(k))$ for $L=\lfloor\epsilon N\rfloor<d$, with $C$ independent of $k$ and $\epsilon$. This uses the inverse of $F_N$ in the sense of substitution and division just described, since its jet agrees through degree $d$.

Take $0\le j\le J=\lceil A L/k\rceil$ with $A$ a large fixed constant. There are at least $A L$ unknown coefficients. Pigeonholing integral vectors in a box gives a nonzero $P(X,Y)$ of this bidegree such that $P(X,f(X))$ vanishes through degree $L-1$ and
$$
           \log\|P\|_{\rm coeff}
                  \le \frac{C L+k b N+O_{A,k,R}(\log N)}{A-1}
                       +O(1).
$$
Indeed the number of outputs of the first $L$ linear equations on an integral box of side $B$ is at most $(1+2B(J+1)(k+1)\exp(C L+k b N+O_R(k)))^L$. The assertion follows on increasing the side by a fixed factor.

Let $A_0=x\sigma^2$. Clear the denominators in $A_0^{3J}U^k P(X,F_N/U)$, using $X=\sigma^6/A_0^3$. This is entire, with maximum on $|z|\le R_1$ at most
$$
         \|P\|_{\rm coeff}
         \exp\big(C_1 J+k b N+O_{A,k,R}(\log N)\big)
$$
where $C_1$ depends only on the disk. Choose $A$ large, then $k$ sufficiently large and then $b$ small relative to $\epsilon$ so the logarithm of this bound is strictly less than $6L\log R_1$. If the first nonzero $X$-coefficient of $P(X,f)$ occurs at $i$ with $L\le i\le d$, the coefficient of $z^{6i}$ of this entire function is that same nonzero integer. All the cleared factors are units at zero and $X=z^6+\cdots$. Cauchy's estimate contradicts this integer lower bound. Hence the entire polynomial relation holds through degree $d$ in $X$.

Factor $P$ absolutely. Factors of $Y$-degree zero contribute order at most $J$. Among the others, counting multiplicity, one has order at least $(d+1-J)/k$ (infinite order is allowed). For the rest of the proof we use this bound, in particular $\ge d/(2k)$ on taking $\epsilon$ small. To specify the height normalization, a factor of positive $Y$-degree, normalized by its leading coefficient in a fixed monomial order, has at most $k$ conjugates. Multiplying this normalized factor by the leading coefficient of $P$ gives integral coefficients: this follows from multiplicativity of the Gauss norm at every finite place, since all normalized factors have norm at least one. At each infinite place its coefficient bound follows from the multiplicative Mahler measure. Each coefficient of a polynomial of bidegree $(J,k)$ is bounded by $2^{J+k}$ times its Mahler measure by the one-variable root bound on coefficients and successive integration in each variable. In particular each monic-in-the-chosen-order factor has measure at least $2^{-J-k}$, and in fact at least one with lexicographic order by taking successive leading coefficients and Jensen's formula. Use that order, and the bound of the Mahler measure of $P$ by its coefficient sum. This proves (3) with order $d/(2k)$.

## Going from a truncated congruence to the algebraic identity

Now fix a single retained split prime $p> \max(k,6)$ in addition to the finite list in the exponential gap. In particular this choice does not involve $\epsilon$ or $N$. We show that for sufficiently small $\epsilon$ the equation of (3) admits (2).

At the chosen place use the ordinary multiplicative coordinate $T$ and the Gauss norm on the disk of radius $\rho=p^{-1/(p-1)}$. The usual power series of $w$ is an integral change of coordinates, so $X$ has norm at most $\rho^6$. The maps $Z\mapsto [a](Z+D)$ and $Z\mapsto [\pi]Z$ take this disk into itself: the connected $p$-torsion is on this disk. Write $i$ for the $p+1$ maps, with $X_i$ their pullbacks of $X$, and put $Y_i=f(X_i)$. Thus $\|Y_i\|_\rho\le1$ and
$$
                        \|H(X_i,Y_i)\|_\rho\le \rho^{3d/k}.         \tag{4}
$$
This uses only (3), integrality and the jet $f$.

Write the linear relation in (2) on the $Y_i$ coordinates as $\sum_i l_i Y_i=0$. The $l_i$ are nonzero fixed algebraic functions on $E_1$ over a fixed number field, by using the rational frame $U$ on each copy and a common meromorphic frame of the pullback line. Any common scalar factor is immaterial. We may work with the quotient Gauss norm on meromorphic functions. For these approximate inputs,
$$
                      \left\|\sum_i l_iY_i\right\|_\rho
                                  \le C_p \rho^{N+1}.                \tag{5}
$$
Indeed $U f$ on the formal disk is integral in the ordinary frame and has a bounded Amice measure $\mu$. By the truncated first condition its difference $\nu=\mu-(\eta_C/a)[\pi/a]_*\mu$ agrees through moment $N$ with an integral measure supported on units, after averaging the latter over the sixth roots. Subtract that representing measure. The Amice transform of the difference has integral coefficients and vanishes through degree $N$ at zero since the binomial polynomials have those same moment tests over the fraction field. Its restriction to $p\mathbf Z_p$ is obtained by averaging the $p$ substitutions $T\mapsto\xi(1+T)-1$, $\xi^p=1$, increasing the bound on this disk by at most $p$. The unit measure contributes zero to the restriction. The restriction of $\nu$ is $\mu|_{p\mathbf Z_p}-(\eta_C/a)[\pi/a]_*\mu$. Substitution by $[a]$ and the [connected Fourier trace](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md) give exactly (5) after multiplying by the fixed frame conversion and normalization. Such a fixed meromorphic factor has finite nonzero quotient Gauss norm. In particular we have used a measure with the given moments only to finite order.

Take the iterated univariate resultant of the linear form $\sum l_i Z_i$ with the separate equations $H(X_i,Z_i)$, eliminating the variables one at a time. Call it $V$. It belongs to the ideal of all the input equations over the coefficient ring by the Sylvester determinant identity, iterated at each step. The number of variables and degrees in the $Z_i$ are bounded in terms of $p,k$ only. At every step the coefficients of these identities are polynomial expressions of bounded degree in the inputs. Evaluating the ideal membership at the $Y_i$ and using (4), (5) gives
$$
                          \|V\|_\rho\le C_{p,k}\rho^{3d/k}.           \tag{6}
$$
Here $H(X_i,Z_i)$ has bounded coefficient norms on the disk independently of its $X$-degree, by integrality and $\|X_i\|_\rho<1$.

We give the opposite bound when $V\ne0$. Express each of the fixed functions $X_i,l_i$ as a quotient of polynomials in $x,y$ over a fixed number field. Using a common fixed denominator raised to $O_{p,k}(\deg_X H+1)$ and fixed scalar denominators to that same order, write $V$ with numerator
$$
                              G_0(x)+yG_1(x).
$$
Its coefficients are algebraic integers in fields of uniformly bounded degree, with every conjugate and all polynomial degrees bounded respectively by $\exp(C_{p,k,R}\epsilon N)$ and $C_{p,k,R}\epsilon N$ for large $N$. To verify the height bound, the coefficient sums of powers of each fixed polynomial grow at most exponentially in the exponent. Substitute in (3), apply the bounded-degree determinant expressions, and reduce $y^2=x^3+1$ by the binomial theorem. The common denominator has Gauss norm at most $\exp(C_{p,k,R}\epsilon N)$ as well. If this numerator is nonzero its leading pole term at $O$ comes from just one coefficient, since the pole orders $2j$ and $3+2j$ are distinct. In an integral Néron parameter its leading coefficient is that coefficient up to sign. The change to $T$ has unit linear coefficient. The product formula, using the bounded field degree and the archimedean bounds, gives absolute value at least $\exp(-C'_{p,k,R}\epsilon N)$ at the chosen place. The Gauss norm of the numerator dominates this, since the leading power has nonpositive exponent and the Laurent expansions at the origin converge on the stated punctured disk. Thus $\|V\|_\rho\ge\exp(-C''_{p,k,R}\epsilon N)$.

Choose $\epsilon$ small enough to contradict (6). Hence $V=0$. Over the function field none of the leading coefficients of the individual equations vanishes, since each $X_i$ is nonconstant. The successive product-over-roots formulas for the resultant now give a tuple of roots satisfying (2). Equivalently, at each intermediate step the resulting polynomial is, up to nonzero leading factors, the product of the previous expressions on the roots already substituted. No claim that the approximate inputs define a common analytic branch on the $p$-adic disk is required.

## Returning to the original jet

By the geometric argument every component is unramified with holomorphic section. Around the complex origin take all the analytic branches $Y_j$ of $H(X,Y)=0$ after pullback to $E_1$. They are holomorphic there because the frame $U$ is a unit. In the factorization
$$
 H(X,f(X))=H_{\rm lead}(X)\prod_j(f(X)-Y_j)
$$
the initial factor contributes at most $6\deg_X H$ to the order in $z$. Decrease $\epsilon$ further, using the degree bound in (3). The total order is at least $N/(2k)$, so some branch agrees with $f(X)$ through an order at least $N/(4k^2)-1$. This branch need only agree in the additive coordinate. Set $N'$ to a multiple of six less than that bound and at least $N/(8k^2)$ for large $N$.

The corresponding entire $S_j=U Y_j$ belongs to the fixed finite-dimensional space constructed after (2). Finitely many Taylor coefficients at zero control the norm in this space, since the complete Taylor map is injective. For large $N$ these initial coefficients agree with those of $F_N$, so every fixed norm there is $O_{k,R}(e^{bN})$. In particular for any fixed $1/2<\alpha<1$,
$$
               \left(\sum_{n\ge1}\frac{|S_j^{(n)}(0)|^2}{(n!)^{2\alpha}}
               \right)^{1/2}\le C_{k,R,\alpha}e^{bN}.
$$
The sum is finite on each basis function by the Gaussian bound for holomorphic sections on the finitely many lifted lattices. The truncated jet through $N'$ still satisfies the other fixed split conditions. Choose $b$ so small that the [exponential gap](../notes/2026-12-11-an-exponential-gap-for-all-integral-jets-and-the-exact-real-distance-of-every-simultaneous-character.md) through $N'$ now forces $f=m P_0$ through $X^{N'/6}$ for some integer $m$ of size $O(e^{bN})$, the last estimate using the sixth coefficient.

If there were a first disagreement later, at $X^i$ through $d$, the $z^{6i}$ coefficient of $F_N-mU P_0$ would be a nonzero integer. The maximum bound $O_R(e^{bN})$ on radius $R_1$ rules this out by Cauchy's estimate if $b<\log(R_1)/(8k^2)$, decreasing it once more if needed. This proves (1). In order, we chose the disk, the auxiliary bidegree ratio and $k$, the additional single split prime, then $\epsilon$, then $b$. All these choices are independent of $N$.

## Sharpness under finite exclusions and the second lattice

For any $0<r<1$ one can enlarge the finite exclusion set so that there exist uncountably many compatible integral series satisfying **both** conditions at every retained prime whose additive sections converge on $|z|\le r$. In fact by the [leading ideals and surjective truncations](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md) of the second lattice the choices of $h_n(f)/n!$ over any preceding jet, $6\mid n$, form a real arithmetic progression of step
$$
 J(n)\prod_{\substack{p\ {\rm retained}\\p-\chi_K(p)\mid n}}p^{1+v_p n},
 \qquad
 \log J(n)=n\sum_{\substack{p\ {\rm retained}\\p\ {\rm split}}}
                    \frac{\log p}{(p-1)^2}+o(n).
$$
The other product has logarithm $o(n)$, since each divisor of $n$ accounts for at most two primes and the factors from $v_p n$ together divide $n$. The displayed convergent sum can be made smaller than $-\log r$. At each step choose either of the two closest lifts to zero, whose absolute values are at most the step. All resulting series converge absolutely on that disk. In particular a fixed subunit radius does not force the conclusion uniformly after finite exclusions. No assertion about the endpoint is needed.

The metric conclusions of the exponential gap now also hold for $\|\cdot\|_{R,N}$ and its dual for every $R>1$, by exactly the same Euclidean projection and covering proof. In particular, for any fixed set of second conditions, its dual forms are dense in the Hilbert space with norm squared $\sum |c_n|^2(n!)^2 R^{-2n}$ exactly when at least one corresponding whole usual primary is finite. The primal section has bounded norm since $C$ is entire. As a consequence, if the main infinite-prime assertion fails for $A$, after deleting finitely many primes the only integral inputs to all the second conditions with additive radius greater than one are the integer multiples of $P_0$. If the assertion holds, for every finite deletion the only such input is zero, by the unbounded order at any one surviving prime. These alternatives still require a nonvanishing argument for unbounded primes.
