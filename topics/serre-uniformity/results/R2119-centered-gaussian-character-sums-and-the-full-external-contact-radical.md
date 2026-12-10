# Centered Gaussian character sums and the full external contact radical

**Proved.** Let $P$ be a product of attained Gaussian prime-power levels above $37$ on a non-CM elliptic curve over $\mathbf Q$. Let $U$ be the product of the primes $q\ge5$ with $v_q(j)>0$ not divisible by three, and let $V$ be the product of the primes $q\ge5$ with $v_q(j-1728)>0$ odd. If $U>1$, then, effectively,
$$
        UV\gg_\epsilon P^{\exp(2/3)+\sqrt{\mathrm e}-\epsilon}.
                                                               \tag{1}
$$
The supports of $U$ and $V$ are disjoint. In particular their radical outside the coefficient primes is $\gg_\epsilon P^{\exp(2/3)+\sqrt{\mathrm e}-1-\epsilon}$. Together with the [inactive external radical estimate](R2119-balanced-norm-ideals-at-the-imaginary-dyadic-cubic.md), all Gaussian strata satisfy
$$
    \prod_{\substack{q\mid UVS\\q\nmid P}}q\gg P^2,
                                                               \tag{2}
$$
where $S$ is the product of the primes $q\ge5$ at which $j$ has a pole of odd order. Constants in (2) are absolute and effective.

The improvement concerns the length of a smooth ideal character sum. The distinction between a character sum centered at the origin and one in a general translated box is important for the collision count below.

## A centered Burgess estimate

Put $\mathcal O=\mathbf Z[i]$. Let $\chi$ be a nonprincipal finite-order ideal character of $\mathbf Q(i)$ of trivial infinity type with primitive conductor $\mathfrak f=\mathfrak c(T)$, where $(T,6)=1$, $T$ is a squarefree positive rational integer and $\mathfrak c$ ranges over a fixed finite set supported over six. Assume that at every prime above $T$ its local character has order three. In particular its norm conductor $Q=N\mathfrak f\asymp T^2$. Extend the character on $\mathcal O/\mathfrak f$ by zero to nonunits. It is trivial on Gaussian units, and class number one identifies the ideal sum with one quarter of the corresponding sum over Gaussian integers. For every $h\in C_c^\infty((0,\infty))$ and $\epsilon>0$, there is an effective $\eta>0$ such that
$$
       \sum_{\mathfrak a}\chi(\mathfrak a)h(N\mathfrak a/X)
               \ll_{\epsilon,h} X^{1-\eta}
                   \qquad (X\ge T^{1/2+\epsilon},\ X\ge2).       \tag{3}
$$
Enlarging constants treats bounded $T$. Fixed extra Euler factors over six may be deleted by finite inclusion-exclusion with a small adjustment in $\epsilon$.

First, for all $X$ the character sum is $O_h(\sqrt Q)$. Poisson summation on a rotated square lattice of spacing $\sqrt Q$ gives $X/Q$ times the sum of the transformed weights times complete additive twists. For primitive $\chi$, those twists vanish for nonprimitive additive frequencies, including zero, and have magnitude $\sqrt Q$ at primitive frequencies. Indeed nonprimitive frequencies factor through a proper divisor, whose unit kernel acts nontrivially on $\chi$. Multiplication by units permutes the primitive frequencies, and finite Fourier Parseval then gives their common magnitude. The dual frequencies form a rotated square lattice of spacing $1/\sqrt Q$ (using the standard real scalar product). The sum of rapidly decreasing weights over its nonzero scaled points is $O_h(Q/X)$, also if $X>Q$. This proves the completion bound.

It suffices to take $0<\epsilon<1/8$. Fix $0<\kappa<\epsilon/4$, and an integer $r$ so large that $2/r<\epsilon/2$. Completion covers $X\ge T^{1+\kappa/2}$. In the remaining interval put
$$
    A=T^{1+\kappa}/X,\qquad B=\lceil Q^{1/(2r)}\rceil .
$$
Thus $A\ge T^{\kappa/2}$, $XA=T^{1+\kappa}$ and $AB^2/X\ll T^{-c_\epsilon}$ for some $c_\epsilon>0$. Use the set $\mathcal A$ of Gaussian integers $a$ with $0<Na\le A$ and $(a,\mathfrak f)=1$. One has $|\mathcal A|\gg_{\epsilon'}A T^{-\epsilon'}$ for every fixed $\epsilon'>0$ and sufficiently large $T$. Indeed the disk count for the multiples of any ideal $\mathfrak d$ is $\pi A/N\mathfrak d+O(1+\sqrt{A/N\mathfrak d})$, excluding zero. Inclusion-exclusion costs at most $T^{o(1)}(1+\sqrt A)$ and the density product is $\gg T^{-o(1)}$. All $o(1)$ losses here and below follow from effective elementary divisor bounds.

Write $w(z)=h(Nz/X)$. Replacing the sum $\sum_z w(z)\chi(z)$ by $\sum_z w(z)\chi(z+ab)$ costs $O_h(X\sqrt{AB^2/X})$ for every $a\in\mathcal A$ and every rational integer $1\le b\le B$. Translate the summation variable, use the bounded gradient $O_h(1/\sqrt X)$ of the scaled smooth weight and count the $O_h(X)$ points in its enlarged disk. Average in $a,b$, use $\chi(z+ab)=\chi(a)\chi(z/a+b)$ in the residue ring, and group the pairs $(z,a)$ by $u=z/a\bmod\mathfrak f$. If $\nu(u)$ counts these pairs with $z$ restricted to the support disk and nonzero, then
$$
      \sum\nu\ll_h XA,\qquad \sum\nu^2\ll_{h,\tau} XA\,T^\tau
                                                               \tag{4}
$$
for every $\tau>0$. The support stays away from zero for the unshifted weight. In a collision the Gaussian integer $z_1a_2-z_2a_1$ is divisible by $\mathfrak f$ and has absolute value $O_h(\sqrt{XA})<\sqrt Q$ for large $T$. It vanishes. The common nonzero product $z_1a_2=z_2a_1$ has norm $O_h(XA)$, and the number of pairs of Gaussian factorizations of such an integer is $O_{h,\tau}(T^\tau)$ by unique factorization and the divisor bound. This proves (4).

The complete moment of the rational shifts satisfies
$$
 \sum_{u\bmod\mathfrak f}\left|\sum_{b\le B}\chi(u+b)\right|^{2r}
       \ll_{r,\tau}T^\tau\left(Q B^r+\sqrt Q B^{2r}\right).     \tag{5}
$$
Expand and split the $2r$-tuples by whether some integer shift occurs exactly once. There are $O_r(B^r)$ tuples with no singleton and their complete sums are at most $Q$. For the other tuples fix a singleton index $i$, summing over at most $2r$ choices. Call a prime $\ell\mid T$ bad for this tuple when $b_i=b_j\bmod\ell$ for some $j\ne i$. At every prime ideal above a good $\ell$ the order-three character is nontrivial and the product defining the local sum is a character of a polynomial with a root of multiplicity one or two at $-b_i$ (replace conjugate characters by squares). It is not a cube. The finite-field Weil character-sum bound gives $O_r(\sqrt{N\mathfrak l})$ there, and the trivial bound $N\mathfrak l$ at a bad prime ideal. The local factors over six are bounded absolutely. By the Chinese remainder theorem, the complete sum has magnitude $\ll_{r,\tau}\sqrt Q\,T^\tau\prod_{\ell\ {\rm bad}}\ell$, since the prime ideals above each rational $\ell$ have total degree two. The finite-field bound is the multiplicative Weil estimate, for example [Chang, *Character sums in finite fields*, Theorem 1.5](https://math.ucr.edu/~mcc/paper/DubProc.pdf).

To sum the loss, majorize its product by $\sum_{d\mid T,\ \ell\mid d\Rightarrow\ell\ {\rm bad}}d$. For each $\ell\mid d$ assign one $j\ne i$ with $\ell\mid b_i-b_j$, and let $d_j$ be the product assigned to $j$. There are at most $(2r)^{\omega(d)}$ assignments. Because $b_i$ is a singleton as an integer, all these differences are nonzero and every occurring $d_j$ is at most $B$. After fixing $b_i$, the congruences give at most $2B/d_j$ choices of each $b_j$. Hence the number of tuples for this $d$ is $\ll_r (2r)^{\omega(d)} B^{2r}/d$. The sum over $d\mid T$ costs at most $T^\tau$ after adjusting auxiliary exponents. This proves (5) for split and inert conductors together.

Hölder's inequality bounds the grouped numerator by
$$
 \|h\|_\infty(\sum\nu)^{1-1/r}(\sum\nu^2)^{1/(2r)}
       \left(\sum_u|\sum_{b\le B}\chi(u+b)|^{2r}\right)^{1/(2r)}.
$$
Divide by $|\mathcal A|B$. By the choice of $B$ the result is
$$
             \ll_{h,r,\tau} X T^\tau
                \left(\frac{\sqrt Q}{XA}\right)^{1/(2r)}
             \ll_{h,r,\tau}X T^{\tau-\kappa/(2r)} .
$$
Take $\tau$ small compared with $\kappa/r$ and restore the translation error. In this interval $X$ and $T$ are related by fixed powers, so this proves (3).

## The ideal version for any fixed imaginary quadratic field

Let $k$ be any fixed imaginary quadratic field. Let $\chi$ be a primitive nonprincipal finite-order ideal character of conductor $\mathfrak f$, of norm $Q$. Away from a fixed bounded ideal part assume only that $\mathfrak f$ is squarefree as an ideal; either prime over a split rational prime may be absent. All local orders greater than one are allowed. For every $\epsilon>0$,
$$
      \sum_{\mathfrak a}\chi(\mathfrak a)h(N\mathfrak a/X)
              \ll_{k,h,\epsilon} X^{1-\eta(\epsilon)}
              \qquad(X\ge Q^{1/4+\epsilon},\ X\ge2).             \tag{6}
$$
The constants are effective and independent of the local character orders. This applies to the Eisenstein field without any change of exponent.

Here is the classwise proof, including the changes to (4) and (5). Fix an integral inverse-class representative $\mathfrak b$ in each ordinary ideal class, and write $n=N\mathfrak b$. The ideals in this class are $(z)\mathfrak b^{-1}$ with $z\in\mathfrak b\setminus\{0\}$, with exactly $|\mathcal O_k^\times|$ repetitions. Choose $v\in\mathfrak b$ generating $\mathfrak b$ locally at all primes of $\mathfrak f$ by the Chinese remainder theorem. The terms in the class are a fixed unit scalar times the primitive residue character evaluated at $z/v\bmod\mathfrak f$, times $h(|z|^2/(nX))$. This is valid even if $\mathfrak b$ and the conductor share primes. The map $z\mapsto z/v$ is the local identification of $\mathfrak b/\mathfrak f\mathfrak b$ with $\mathcal O_k/\mathfrak f$.

Every ideal lattice in the complex plane is similar to one in a fixed finite set of ordinary class representatives. Thus its two basis lengths and its two successive minima are comparable to the square root of its norm, uniformly with effective field constants. The same holds reciprocally for the dual lattice. Poisson and the complete primitive Gauss sums as above bound each class by $O_{k,h}(\sqrt Q)$ for $\mathfrak f\ne1$. If $\mathfrak f=1$ but the ordinary character is nonprincipal, the zero mode cancels: the scaled disk area is proportional to $nX$, the covolume is proportional to $n$, and the resulting common main term is multiplied by class values whose sum is zero. Poisson bounds the remaining modes.

Choose $0<\kappa<\min(\epsilon/4,1/16)$ and $1/r<\epsilon/2$. In the range from $Q^{1/4+\epsilon}$ to $Q^{1/2+\kappa/2}$ put $A=Q^{1/2+\kappa}/X$ and $B=\lceil Q^{1/(2r)}\rceil$. Take $a\in\mathfrak b$ in a disk of squared radius $nA$ such that $a/v$ is a unit at the conductor. Inclusion-exclusion on the lattices $\mathfrak b\mathfrak d$ gives $\gg_{k,\tau} A Q^{-\tau}$ choices, since its error is $Q^{o(1)}O_k(1+\sqrt A)$ and $A\ge Q^{\kappa/2}$. Use rational shifts $1\le b\le B$. Their averaged translation again costs $O_{k,h}(X\sqrt{AB^2/X})$, a power saving. The collision difference $z_1a_2-z_2a_1$ belongs to $\mathfrak f\mathfrak b^2$. Its norm is $O_{k,h}(n^2XA)<n^2Q$, so it vanishes. There are $O_{k,h}(XA)$ possible products in the lattice $\mathfrak b^2$. Each has $O_{k,h,\tau}(Q^\tau)$ factorizations by the ideal-divisor bound and finiteness of units. This gives the two bounds of (4).

In the complete moment at every good residue field replace the conjugate of a local character of order $m$ by its $(m-1)$st power. The singleton yields a root with multiplicity $1$ or $m-1$, and the Weil bound depends only on the at most $2r$ distinct roots, independently of $m$. At any bad rational prime $\ell$ the extra factor for all its conductor primes is at most $\ell$, because their total residue degree is at most two. The rational singleton-divisor count from (5) still gives a compensating factor $1/d$; divisors of the rational radical of $N\mathfrak f$ cost only $Q^{o(1)}$. The bounded part costs a constant. Hölder thus gives $O_{k,h,r,\tau}(XQ^{\tau-\kappa/(2r)})$ before the translation error. Completion covers the larger lengths. This proves (6) for ideal class characters, partial conductor supports, and arbitrary tame character orders.

## Application to the cubic supports

The [whole-level comparison](R2119-the-whole-gaussian-level-at-nontriple-positive-contact.md), the [two-kernel sieve](R2119-separating-two-cubic-kernels-on-slowly-growing-gaussian-levels.md), and the [joint quadratic and cubic comparison](R2119-quadratic-and-cubic-differences-on-the-same-gaussian-levels.md) use cubic characters $\beta$ and $\beta_i\beta_j^{\pm1}$ with exactly the conductor shape of (3). Anticyclotomicity forces both primes at each split rational conductor prime to occur, and the true local cubic characters are tame of conductor exponent one outside six. The factors over six have uniformly bounded conductors. In each sifted smooth character sum, a divisibility condition $\mathfrak d\mid\mathfrak a$ gives a factor $\chi(\mathfrak d)$ times the same centered radial sum at $X/N\mathfrak d$. Thus (3) supplies the input on the full range $X\ge T^{1/2+\epsilon}$, with a fixed power saving after a small shortening by the sieve divisors. No bound for a translated box is used. The positive sequence and prime-lattice upper bounds in those proofs are independent of the conductor exponent.

In particular an interval $Y$ in a cubic comparison, together with its rough-ideal argument for every $1<s<\exp(2/3)$, now gives $T\gg_\epsilon Y^{2\exp(2/3)-\epsilon}$. This follows by setting $X=Y^s$, reserving a small fixed power of $X$ for the sieve divisors, and taking $s$ arbitrarily close to $\exp(2/3)$. The rational quadratic comparison already used the threshold $T^{1/2+\epsilon}$ and is unchanged.

For clarity write $a=\exp(2/3)$ and $b=\sqrt{\mathrm e}$. The four alternatives in the joint comparison now give these exponents for the lower bound on $UV$, with an arbitrary $\epsilon$ loss:
$$
                 2a,\qquad \frac{8a}{3},\qquad a+b,\qquad
                 \frac{4a}{3}+\frac{2b}{3}.
$$
Indeed the first two alternatives, with a common quartic part, use respectively the interval of size comparable to $P$ for one cubic kernel or two complementary conductor supports with interval of size comparable to $P^{2/3}$. In the other alternatives a common cubic kernel gives the interval of size comparable to $\sqrt P$ for its conductor and a quadratic lower bound of exponent $b$. Distinct large cubic kernels give two complementary cubic supports with interval of size comparable to $P^{1/3}$ and a quadratic lower bound of exponent $2b/3$. All bounded discarded products are absorbed into constants by fixing the original tolerance. As $a>b$, the smallest exponent is $a+b$. This proves (1). Deleting all selected rational primes from the squarefree disjoint contact products costs at most $P$, and $a+b-1>2$, proving (2) on the active stratum. The inactive stratum is covered by the linked balanced norm-ideal argument.
