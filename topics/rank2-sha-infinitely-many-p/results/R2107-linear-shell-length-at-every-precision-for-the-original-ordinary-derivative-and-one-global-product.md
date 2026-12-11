# R2107 — Linear shell length at every precision for the original ordinary derivative and one global product

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-linear-shell-length-at-every-precision-for-the-original-ordinary-derivative-and-one-global-product.md)。以下保留全部证明正文。

# Linear shell length at every precision for the original ordinary derivative and one global product

We use the fixed curve $B:y^2=x^3+D,\ D=2025$, $\omega=dx/(2y)$, the direction completion of $K=\mathbf Q(\sqrt{-3})$ at $(\pi)$, $p=\pi\bar\pi,\ \pi\equiv1\bmod720$, and the level and notation of [the complete ordinary linear coefficient](../notes/2026-12-11-the-complete-ordinary-linear-coefficient-as-a-residue-on-one-fixed-elliptic-curve.md). Take the sufficiently large primes there, imposing one more fixed congruence below. Write $L_p=\log_p(1+p)$ and $l_p=\log_p/L_p$. Put
$$
                     S_p=\frac{6u^2 c(1-v/u)}{u^2-1}.
$$
This is a unit. For **every** $h\ge1$ we obtain
$$
 \boxed{\displaystyle
   S_p\Lambda_p^* \equiv
      \sum_{j\le Cph} \gamma_{j,p,h}\, l_p(B_{j,p})\pmod {p^h}.}      \tag{1}
$$
Here $C$ is fixed. Each $B_{j,p}$ is a norm-one product of elements of $\mathcal O_K$ of norm at most $j$, prime to $p$, using only the fixed old table and stripping the two factors above $p$. The $\gamma_{j,p,h}$ are rational $p$-integers. They are obtained by residues over $\mathbf Q$, with no $p$-adic logarithm in their construction. Before reduction modulo $p^h$ they have one common positive denominator $D_{p,h}$ prime to $p$ with
$$
       \log \max\left(2,D_{p,h},\max_j|D_{p,h}\gamma_{j,p,h}|\right)
                                             \le C' p^5 h.        \tag{2}
$$
In particular, the actual one-product test
$$
         \mathcal B_{p,h}=\prod_j B_{j,p}^{D_{p,h}\gamma_{j,p,h}},
 \qquad
       v_p(\Lambda_p^*)\ge h
             \ \Longleftrightarrow\
          \mathcal B_{p,h}^{p-1}\equiv1\bmod \pi^{h+1}             \tag{3}
$$
uses only **linear** shell length in both variables. The exponents in (3) can of course also be reduced modulo $p^h$ to size at most $p^h/2$. Bound (2) concerns the genuine lifts furnished by the formula.

## 1. The rational trace and its logarithmic coefficients

Use $X=X_0(N)$, $Y:X\to B$ and $\infty$ the usual rational cusp, with $Y(\infty)=O$. The earlier map is $Y\circ f$ with $f:X_1(N)\to X$. Use **unnormalized** trace by $f$ throughout. For $\eta_H=H_p(q)dq/q$ on the ordinary completion upstairs, set $\eta_0=f_*\eta_H$. By the trace formula for residues,
$$
                            L_Y(\eta_0)= S_p\Lambda_p^*.          \tag{4}
$$
Here $L_Y$ is defined precisely as in (4) there, summing over the supersingular disks, cusps and the disks above $O$. One may compute with the meromorphic approximants upstairs since the trace preserves the integral lattice at these good primes. In fact $f$ is the finite diamond quotient of fixed order prime to $p$. The trace of the pullback of a differential is its degree times that differential and the pulled-back trace is the sum over diamonds. Locally the tame ramification uses the termwise rule after (9) there, also modulo each precision with the corresponding tame parameters. Thus no division by the covering multiplicity is to be introduced in (4), and $c$ remains the earlier constant.

For the $q$-expansion at $\infty$, put
$$
     w_0(a,b)=\sum_{s\in(\mathbf Z/N)^\times/\{\pm1\}} w(sa,sb),
           \qquad H_0(q)\,dq/q=\eta_0 .
$$
Here $w$ is the old table of [the uniform weight-two projection](../notes/2026-12-11-a-uniform-weight-two-projection-of-the-entire-old-logarithmic-table-and-its-classical-first-tests.md), and we have made $N$ divisible by its modulus and the discriminant level. The diamond action in every harmonic numerator of weight $d+2,\ 12\mid d$, replaces the residue pair by a scalar multiple, with either inverse convention giving this same sum. Indeed the lattice is $720\mathcal O_K\oplus720\mathcal O_K$ with the sum of norms. Poisson summation with the harmonic monomial $b^d$ gives the same finite representation as in degree zero, with the change of weight. The phase on integral pairs is one and the two equal quadratic characters of the two binary factors have product one, by [Scheithauer, Proposition 4.5](https://www2.mathematik.tu-darmstadt.de/~scheithauer/papers/weil.pdf). The old table is invariant under simultaneous negation. Thus the traced classical numerator is
$$
                    \mathcal G_d=\sum_{a,b}w_0(a,b)b^d q^{Na+Nb}.
$$
The same expansion after passage to the limit gives $H_0$ with $\pi\nmid b$ and $l_p(b)$. The table $w_0$ is antisymmetric under simultaneous conjugation, and is unchanged on multiplying either coordinate by $\pi$ or $\bar\pi$. Consequently its sum at each norm with $\pi\nmid b$ is zero: subtract from the full sum its part with $b=\pi b'$ and conjugate after removing that factor. In particular
$$
   [q^j]H_0=l_p(B_{j,p}),\qquad
   B_{j,p}=\prod_{\substack{Na+Nb=j\\ \pi\nmid b}}
            \left(b/\bar\pi^{v_{\bar\pi}(b)}\right)^{w_0(a,b)} .
                                                                    \tag{5}
$$
To check this, write $b=\bar\pi^i b_0$ and group at fixed $i$. Simultaneous conjugation of $a,b_0$ gives zero total weight because $b_0$ is prime to both places. It kills the removed scalar contribution and shows the product has norm one.

## 2. Weight and pole order linear in the precision

Take any integral lift $A$ of Hasse of weight $p-1$ on $X$, with $A(q)\equiv1\bmod p$. We will choose a convenient such lift below. Set $r=2h+4,\ m=2r$, and use
$$
        P(X)=X^r\left[X^{-r}\log X\right]_{<r,\,X-1}.
$$
The brackets mean the Taylor polynomial of degree less than $r$ in $X-1$, and $\deg P<m$. Coefficients have valuation at least $-\lfloor\log_p r\rfloor$ by the Taylor expansion. On the integral $q$-series ring, if $X\in1+p\mathbf Z_p[[q]]$, one has $P(X)\equiv\log X\bmod p^{h+1}$. Indeed the omitted terms starting at order $i=r$ have valuation at least $i-\lfloor\log_p i\rfloor$. If $X\in p\mathbf Z_p[[q]]$, the initial factor $X^r$ instead gives $P(X)\equiv0\bmod p^{h+1}$.

Substitute $X=b^{p-1}/A(q)$. For $\pi\nmid b$ the term $-\log A(q)$ in $\log X$ disappears by the zero sums of Section 1, coefficientwise before multiplying by $\log A(q)$. The other coordinates use the second estimate. We obtain
$$
 \eta_0\equiv\eta_{(h)}=
    \frac{1}{(p-1)L_p}\sum_{i=1}^{m-1}[X^i]P(X)
                    \frac{\mathcal G_{i(p-1)}}{A^i}\frac{dq}q
                                     \pmod{p^h}.                  \tag{6}
$$
The congruence is on the ordinary open. Indeed the stated expansion agrees to this precision, and the right side is integral there by the expansion principle after multiplication by $A^m$. To compare with the original limit, clear all Hasse powers in the differences with the earlier meromorphic approximants. This uses the geometrically integral good fiber, also for the trace to $X_0(N)$. In particular the denominator in (6) has pole order at most $m$ at a simple zero of $A$. The dependence on $h$ in this estimate is linear even for fixed $p$.

## 3. A rational reconstruction at the one cusp

Choose a holomorphic form $D_*$ of fixed weight $12s>0$ on $X$ with divisor $R[\infty]$, rational with leading coefficient one at $\infty$. For instance use a product with integral exponents of the $\Delta(dz)$ for $d\mid N$. At a cusp of denominator $c\mid N$ the order of this factor is
$$
               \frac{N}{\gcd(c^2,N)}\,\frac{\gcd(c,d)^2}{d}.
$$
Indeed on transforming the cusp to infinity the first column of the scaled integral matrix has content $\gcd(c,d)$, giving the triangular slope $\gcd(c,d)^2/d$, to be multiplied by the cusp width. The matrix of $\gcd(c,d)^2$ is invertible, being the divisor incidence matrix times the diagonal of the positive Jordan totients of order two times its transpose. Thus one can prescribe the order vector supported just at $N$ and clear denominators. No factor has an interior zero or pole. The weight is positive by the degree formula. Impose $p\equiv1\bmod12s$ from now on.

Fix a rational function $z$ with only pole $\infty$ of order $b>0$ on $X$, and a free basis $e_1,\ldots,e_b$ of the coordinate ring of $X-\{\infty\}$ over $\mathbf Q[z]$. These choices exist by Riemann–Roch and finiteness over the polynomial ring, which is a principal ideal domain. Use elements of least nonnegative pole order in each attained residue class modulo $b$, normalized to leading coefficient one. All classes occur by Riemann–Roch and subtraction of leading terms proves the basis assertion. Let $\xi_i$ be the differential basis dual for the trace, so
$$
                          \operatorname{Tr}_z(e_i\xi_j)=
                                                       \delta_{ij}\,dz.
$$
It is a basis of the regular differentials on this affine curve: locally at a branch of index $l$ the trace-dual lattice of functions allows exactly the inverse different of order $l-1$, canceled by the zero in $dz$. The computation follows as well from $t\mapsto t^l$. We can and do exclude the finite primes of defective reduction for these fixed integral models and bases.

Put $a_*=(p-1)/(12s),\ d=Ra_*$. The rational function $\mathrm{Ha}/D_*^{a_*}$ on the special fiber has its only pole at $\infty$ of order $d$. The monomials $e_i z^j$ of pole order at most $d$ are still a basis there for all large $p$, by their distinct pole orders and the dimension $d+1-g(X)$. Lift its coefficients to integers of absolute value at most $p$, keeping the actual leading coefficient one. Denote the resulting function by $T$, and use $A=D_*^{a_*}T$ in (6). This is a genuine holomorphic lift integral on the good model and with all its zeros reducing to supersingular points.

The differential $T^m\eta_{(h)}$ is now regular outside $\infty$, with pole order at most $md$ there, by (6) and cuspidality of the harmonic numerators. Write it as $\sum a_{ij}z^j\xi_i$, $j\ge0$. Its coefficients are
$$
 a_{ij}=-\operatorname{Res}_{\infty}
                       z^{-j-1}e_iT^m\eta_{(h)} .
$$
This is the coefficient of $z^j dz$ under the trace pairing, with the sign of the residue at infinity. Only $b(j+1)\le md+\operatorname{pole}_\infty(e_i)$ need occur, using a harmless extra endpoint. On substituting (5)–(6) we obtain
$$
    a_{ij}\equiv\sum_{n\le md+C_0} A_{ij,n}\,l_p(B_{n,p}),\qquad
             A_{ij,n}=-[q^{-n}](z^{-j-1}e_iT^m)\pmod {p^h}.       \tag{7}
$$
Here $C_0$ is fixed. The coefficient formula for $A_{ij,n}$ is an equality over $\mathbf Q$. All these coefficients are $p$-integral. The differentials $z^j\xi_i/T^m$ are integral on the open with the cusp and supersingular disks removed, so boundedness of (4) from the complete coefficient applies to this substitution.

## 4. Moving the residues to fixed torsion fibers at the given prime

Set $n_0=\#B(\mathbf F_{p^2})$, a $p$-unit of size $O(p^2)$. Use $t=-x/y$, and let $Z_l(t)$ be the rational Laurent polynomial through degree $l$ of the primitive $Z(t)$ at $O$ in the complete coefficient. Let $\psi_{n_0}$ be the division function of divisor $\sum_{T'\in B[n_0]}[T']-n_0^2[O]$, using the usual division polynomial including the $2y$ factor at even order. Define
$$
 \begin{split}
       J_{n_0}&=\frac1{n_0}\,\frac{d\log\psi_{n_0}}{\omega},\\
       R_l(P)&=\frac1{n_0}\left(
                    J_{n_0}(P)+Z_l(t([n_0]P))\right),
                    \qquad l=m+h+C_1 .                          \tag{8}
 \end{split}
$$
Take $C_1$ fixed sufficiently large below. The identity with the full primitive is $n_0 Z(P)=J_{n_0}(P)+Z([n_0]P)$. The double-pole and cubic rotation proof of (3) of the complete coefficient applies unchanged with $\alpha=n_0$, degree $n_0^2$; the divisor includes the even kernel points once. The identity holds on the disks used in (4). Indeed the torsion centers are killed by $n_0$. For clarity, the rational addition law for $J_{n_0}$, or iteration of the chord identity (2) there, gives the identity also when a center maps to $O$.

More explicitly, the meromorphic function $J_{n_0}(P)-n_0Z(P)+Z([n_0]P)$ is constant on each good disk by differentiation, including disks over $O$. In the addition relation for these constants, add two generic varying points in the two disks, so all the slopes are ordinary meromorphic functions. The rational identity for the slopes and $J_{n_0}$ follows by substituting (2) in the identity on the origin disk and continuing rationally. Thus the disk constants are additive on the finite group of the centers. They vanish because the constants have characteristic zero. This verifies the identity also in the presence of the kernel pole.

At a nonzero point of $B[n_0]$ the two principal parts in (8) cancel exactly. The only possible poles of $R_l$ lie at $O$ and in
$$
            \mathcal D=[n_0]^{-1}\{P\in B-\{O\}:xy=0\}.
$$
These extra fibers are disjoint **in reduction** from $B(\mathbf F_{p^2})$. In fact multiplication by $n_0$ takes every point of that group to $O$, while the nonzero points with $xy=0$ are prime-to-$p$ torsion of order two or three. Thus their inverse images under $Y$ avoid the entire set of removed disks in (4). In particular $T$ is invertible there, with no overlap at a branch of $Y$.

Put $\eta_{ij}=z^j\xi_i/T^m$ for the indices of (7). The following are rational numbers:
$$
             C_{ij}=
       \sum_{P\in Y^{-1}\mathcal D}
                     \operatorname{Res}_{P}\big((R_l\circ Y)\eta_{ij}\big).
                                                                    \tag{9}
$$
All points in this formula are characteristic-zero geometric points, and the sum is stable over $\mathbf Q$. We have
$$
                            C_{ij}\equiv L_Y(\eta_{ij})\pmod {p^h}.
                                                                    \tag{10}
$$
Indeed on each removed disk choose a local lift and parameter $\tau$. The series $t([n_0]Y)$ belongs to $(p,\tau)$ since the center reduces to a point killed by $n_0$. At a supersingular disk $T$ has one simple zero in reduction, so $T^{-m}$ has Laurent depth at most $m+b'$ modulo $p^{b'+1}$. This follows by expanding around a translated simple zero as at the end of the complete coefficient. At other removed disks the same bound with a fixed additive allowance holds for $\eta_{ij}$, since the sole additional possible pole is $\infty$ and $bj-md$ is bounded above. Each omitted Taylor term of degree $i'>l$ has at $p$-order $a'$ parameter order at least $i'-a'$. More formally expand the argument as $\tau U+pV_0$ with $U,V_0$ integral and group by the power of $pV_0$. Together with the geometric expansion of the reciprocal of $T^m$ this gives positive parameter order after multiplication whenever $a'+b'<h$, on increasing the fixed $C_1$ if necessary. The coefficients of $Z$ are integral. Thus replacement by $R_l$ does not change the summed residues to this precision. The Laurent residue of a meromorphic differential on a disk equals the sum of its ordinary residues inside it, as follows by partial fractions in the parameter after unramified or finite extension, expanding the polar parts on the boundary. All poles of $\eta_{ij}$ reduce to the removed disks, as do the points over $O$. Moving the negative of their residue sum by the residue theorem leaves exactly the positive sum (9). In particular $C_{ij}$ is $p$-integral. This argument retains all ramification multiplicities by computing the residues on the source.

Equations (4), (7) and (10) prove (1) with
$$
                             \gamma_{n,p,h}=\sum_{i,j}A_{ij,n} C_{ij}.
                                                                    \tag{11}
$$
Thus the linear length does not rely on the choice of representatives for the final residue classes. It uses the rational trace, the polynomial interpolating two different local expansions, and an auxiliary divisor depending on $p$ but independent of $h$.

## 5. Uniform cost of these rational numbers

We give details of the common denominator in (2). All constants in this section depend only on fixed data. We measure a family of rational polynomials by the logarithm of an upper bound for one common positive denominator and the sums of the absolute coefficients after clearing it. For integral polynomials this norm is submultiplicative before taking logarithms. Degree and logarithmic cost $O(L)$ are preserved under a fixed finite number of additions and multiplications with this convention.

First, the coefficients $A_{ij,n}$ in (7) have common cost $O(ph)$. For the fixed functions at the cusp, the sums of the absolute coefficients and a common denominator through Laurent depth $k$ cost $O(k+1)$. To see this, take an algebraic parameter at the rational smooth cusp and its algebraic Laurent branches. They have convergent complex expansions after shrinking the disk and have coefficients with one exponentially bounded denominator by the algebraic power series denominator theorem. Alternatively use the implicit equations at the smooth point with a fixed cleared inverse Jacobian, rescaling parameter and unknowns by fixed integers to obtain integral Taylor coefficients. The change to $q$ can be made using $1/j_{\rm mod}$, with $j_{\rm mod}$ the classical modular invariant. It has simple zero there and an integral convergent expansion beginning with $q$. The same argument covers inverses of the unit parts of fixed Laurent series. Equivalently after scaling $q$ by a fixed integer all these unit parts have integral coefficients up to a fixed factor, on one common complex disk of bounded sup norm. Since $T$ uses $O(p)$ terms of degree $O(p)$ and coefficients of size at most $p$, taking the indicated products through depth $O(ph)$ proves the bound by the power series product rule or Cauchy's estimate on this disk.

To control (9), push down to $B$. Use $x\circ Y$ for the fixed finite map to the line with coordinate $x$. The polynomial
$$
                 C(x)=\operatorname{Norm}_{\mathbf Q(X)/\mathbf Q(x)} T
$$
has degree and cost $O(p)$. It is a polynomial since the only pole of $T$ lies over infinity. It is integral at $p$ and its affine zeros in reduction lie only among the $x$-coordinates of the images of supersingular points. Indeed the finite map and its norm commute with good reduction away from the fixed exclusions, and $T$ is the Hasse lift divided by the form supported at the cusp. Write
$$
       Y_*\eta_{ij}/\omega=E_{ij}(x)+yF_{ij}(x),\qquad
       E_{ij}(x)=N_{ij}(x)/C(x)^m .
$$
The $N_{ij}$ are polynomials of degree and common cost $O(ph)$. In detail $C/T$ is regular away from the inverse image of infinity by the norm polynomial, so multiplication by $C^m$ before trace gives a regular differential away from $O$. Taking its even function part after division by $\omega$ introduces no finite poles. For the bounds represent multiplication by $z,e_i,\xi_i/Y^*\omega$ in any fixed function field basis over $\mathbf Q(x)$. The matrices have fixed rational function entries. Multiplication by $T$ has entries with a common denominator polynomial, degrees and cost $O(p)$, by its construction. The determinant gives $C$ and the adjugate gives multiplication by $C/T$. Products for $N_{ij}$ have degree and common cost $O(ph)$ over powers of fixed denominator polynomials. Indeed $E_{ij}$ is half the full trace of $\eta_{ij}/Y^*\omega$ to the line. The known polynomial cancellations preserve the stated bound: clearing a fixed polynomial to $O(ph)$ powers contributes at most exponential cost by polynomial division, or by the elementary factor height bound. All initial fixed denominators can be kept prime to sufficiently large $p$.

Next $R_l=yS_l(x)$ is odd. We record explicit bounds for the remaining rational functions. Put
$$
        G=\psi_{n_0}^2,\qquad U=x([n_0]P)=J(x)/G(x),\qquad
        D_p(x)=J(x)\big(J(x)^3+D G(x)^3\big),
$$
where $J$ is the monic multiplication numerator; it differs from $J_{n_0}$ in (8). The polynomials $J,G$ are integral with respective degrees $n_0^2,n_0^2-1$ and cost $O(n_0^2)$. Here are elementary size details. In the division polynomial recursions reduce $y^2$ to $x^3+D$. Each $\psi_i$ is polynomial in $x$ times $1$ or $y$. The odd recursion uses
$\psi_{k+2}\psi_k^3-\psi_{k-1}\psi_{k+1}^3$ and the even recursion uses
$\psi_k(\psi_{k+2}\psi_{k-1}^2-\psi_{k-2}\psi_{k+1}^2)/(2y)$.
The fixed number of $y$ factors changes the logarithmic cost by a bounded constant, and the division by $2y$ cancels using the even polynomial factor. Therefore the maximal logarithmic norm through index $i$ is at most four times the maximum through $\lfloor i/2\rfloor+2$ plus a fixed constant. Iteration down to a fixed range gives $O(i^2)$. Use $J=x\psi_{n_0}^2-\psi_{n_0+1}\psi_{n_0-1}$. The degree, leading coefficients and multiplication identities are the usual division polynomial formulas, equivalently obtained by the chord law. Thus $D_p$ is monic of degree and cost $O(p^4)$. Its roots are the affine $x$-images of $\mathcal D$, also in reduction, since multiplication by $n_0$ has good étale reduction there and $J,G$ are relatively prime. In particular $C,D_p$ have no common root in reduction.

The series coefficients of $Z_l$ have common cost $O(l+1)$, since the integrand in the algebraic parameter is algebraic Laurent and integration adds at most $\log\operatorname{lcm}(1,\ldots,l+1)=O(l+1)$ by the elementary Chebyshev bound. Use (8) and
$$
       J_{n_0}/y=G'/(n_0 G),\qquad
       t([n_0]P)^i/y=
          -\frac{U^i U'}{n_0(U^3+D)^{(i+1)/2}}
                          \quad(i=-1,1,3,\ldots).
$$
The second identity follows from the multiplication of the invariant differential by $n_0$. They show that $S_l=W_l/D_p^s$ with $s=O(h)$ and $W_l$ a polynomial of degree and cost $O(p^4 h)$. In applying the formulas a possible factor $G$ in the denominator cancels: the only finite poles of $R_l$ are over $\mathcal D$, and at the points with $y=0$ its oddness gives vanishing when regular. The stated cancellation preserves the cost by Gauss's lemma and the factor height bound. Explicitly the logarithm of the coefficient norm of a primitive integral factor of a polynomial $P$ is bounded by $\log\|P\|_1+\deg(P)\log2$, by the product over roots outside the unit circle. Scalar contents in these divisions cost at most the corresponding logarithmic norms of the denominator factors. Denominators can still be kept prime to $p$, since the Taylor coefficients are $p$-integral, $n_0$ is a unit, and the leading coefficient of $G$ is $n_0^2$.

Taking the full trace of $R_l\eta_{ij}$ to the $x$-line leaves $E_{ij}(x)S_l(x)dx$, because the odd part $yF_{ij}(x)$ disappears in the last quadratic trace and the factor two cancels the two in $\omega$. Consequently (9) is exactly the sum of the finite residues at the roots of $D_p$ of
$$
                          \frac{N_{ij} W_l}{C^m D_p^s}\,dx .
$$
This reduction counts the full fiber of the map: $\mathcal D$ is stable by inversion, so the two signs over a given $x$ are both required.

Clear any common rational denominator in $C$, absorbing its powers into the numerators. Choose integral polynomials $I,J_1$ and an integer $R_1$ with
$$
                  IC+J_1D_p=R_1,\qquad p\nmid R_1,
                        \quad \deg I<\deg D_p,\quad \deg J_1<\deg C .
$$
Take the Sylvester resultant, with the constant $C$ case interpreted directly. The nonzero reduction of this resultant uses disjoint finite roots and the monicity of $D_p$, so even a drop in the degree of $C$ on reduction causes no problem. By the determinant bound on the Sylvester matrix and its minors the common cost is $O(p^5)$: there are $O(p^4)$ rows of cost $O(p)$ and $O(p)$ rows of cost $O(p^4)$. Raise the displayed identity to $m+s-1$ and divide by $R_1^{m+s-1}$. Every term cancels either $C^m$ or $D_p^s$. Only those canceling $C^m$ contribute at the roots of $D_p$. Keep $D_p^s$ as their common polynomial denominator. The new numerators have degree $O(p^4h)$ and common cost $O(p^5h)$.

The resulting residue sum is the coefficient of $x^{-1}$ of this part at infinity. The monic denominator introduces no integer denominators. To bound the size of the inverse expansion, each complex root of $D_p$ has absolute value $O(n_0^2)$. Indeed the point has order dividing $6n_0$, hence has distance $\gg1/n_0$ from the origin on the fixed complex torus, and $x$ has a double pole there. The coefficient bound for a product of $s\deg D_p$ factors $(1-\alpha/x)^{-1}$ through order $O(p^4h)$ is therefore of logarithmic size $O(p^4h\log p)$, by the binomial formula. This proves the claimed common bound for (9). Combining with (7) and (11), with only $O(ph)$ summands for any given coefficient, proves (2). Finally for a local unit at the direction place, valuation at least $h$ of $l_p$ is equivalent to its $(p-1)$-st power being one modulo $\pi^{h+1}$. This proves (3).

Thus the entire sequence of precision tests can use the same initial fixed logarithmic table with $O(ph)$ shells and rational residue weights whose logarithmic cost for fixed $p$ is $O_p(h)$. It remains to prove that the products in (3) violate the congruence at some precision for infinitely many study primes.
