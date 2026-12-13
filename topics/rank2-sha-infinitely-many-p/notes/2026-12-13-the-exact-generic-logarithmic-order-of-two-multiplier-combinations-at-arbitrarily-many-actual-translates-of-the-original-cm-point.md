# The exact generic logarithmic order of two-multiplier combinations at arbitrarily many actual translates of the original CM point

On the original $A:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$, let $G$ be the primitive source of conductor $f=90$, $t_f$ its old character, $\mathcal O=\mathcal O_K$, and $\rho_aF=F\circ[a]$. For an algebraic nontorsion point $P$, write
$$
               T_P(Z)=G(Z+P)-G(P).
$$
Let $P_1,\ldots,P_r$ be independent over $\mathcal O$ modulo torsion. For each $i$ take arbitrarily many nonzero $a_{ij}\in\mathcal O$, pairwise nonassociate within that row. In particular one can use just one original rational point throughout. Fix two algebraic-integer CM multipliers $\delta,\epsilon\in\mathcal O$ multiplicatively independent modulo roots of unity. Given fixed polynomials $C_{ij}(U,V)$ over $\overline{\mathbf Q}$, at least one nonzero, form the actual source
$$
       H=\sum_{i,j} C_{ij}(\rho_\delta,\rho_\epsilon)T_{[a_{ij}]P_i},
       \qquad k=\min_{ij}\operatorname{ord}_{(1,1)}C_{ij}.           \tag{1}
$$
At a relative-density-one set of ordinary rational primes, the trivial tame Mellin order of this source is **exactly $k$** at both connected markings. Algebraic coefficients and points may be read in an arbitrarily chosen study embedding. All algebraic zero tests occurring below are embedding independent. The finite exceptional set for definition and reduction can depend on the fixed data.

At the unshifted center write $d_p=d_p(G)$. If a nonzero polynomial $C_0$ of order $k_0$ is also used, then outside a relative-density-zero set
$$
  \operatorname{ord}_0\mathcal M_p
       \big(C_0(\rho_\delta,\rho_\epsilon)G+H\big)>k
          \quad\Longrightarrow\quad d_p=k-k_0.                       \tag{2}
$$
In particular if $k_0+2\le k<k_0+4$, excess cancellation of that genuine mixed source on a set of positive upper density would force finiteness of the whole usual primary on a positive-upper-density set. The formula does not supply such excess cancellation.

## Algebraic masses at the moving centers

For each degree-one split ideal choose a generator $\pi$. In a connected ordinary coordinate the Fourier projection of the integral measure on the units is given by subtracting the average over the first connected kernel. The constant source has zero unit mass. Applying the [primitive distribution identity](2026-12-13-rigidity-of-the-primitive-source-and-the-exact-single-prime-cost-of-a-spurious-central-order.md) gives the exact algebraic number
$$
 m_P(\pi)=\mathcal M_p(T_P)(0)
       =G(P)-\frac{G([\pi]P)}{\bar\pi t_f(\pi)}.                      \tag{3}
$$
The formula is independent of the choice of generator by the unit symmetry. For all but finitely many primes, $P$ reduces away from the old poles, so the translate is an integral formal function. The same applies to all fixed points and coefficients in (1). Both sides of (3) are defined for every prime away from the old conductor, since $P$ is nontorsion and the poles are torsion.

For the points in (1), and every fixed nonzero vector of algebraic coefficients $c_{ij}$, we claim
$$
      \sum_{ij}c_{ij}m_{[a_{ij}]P_i}(\pi)\ne0                         \tag{4}
$$
for a relative-density-one set of degree-one prime ideals. For just $P_1,\dots,P_r$ independent, the stronger statement holds that the vector of their masses avoids the zero locus of any prescribed nonzero polynomial over $\overline{\mathbf Q}$ on relative density one.

Choose a single good split auxiliary prime $\ell>5$ completely split in the normal closure of the field of all fixed data (including the old torsion) and nonanomalous for $A$. Such choices have positive density. Indeed at split primes the Frobenius on the CM curve is an Eisenstein integer $\varpi$ of norm $\ell$; trace one describes only $O(\sqrt X)$ possible lattice elements up to norm $X$. After discarding small primes, $\ell\mid\#A(\mathbf F_\ell)$ would force trace one by Hasse. In the fixed $\ell$-adic embedding all chosen centers are $\mathbf Q_\ell$-points. Write each one as $P=P_*+\exp_A(v_P)$ where $P_*$ is the unique prime-to-$\ell$ torsion lift of its reduction and $v_P\in\ell\mathbf Z_\ell$. This follows from the good formal group and $\ell\nmid\#A(\mathbf F_\ell)$. For all these nontorsion points $v_P\ne0$.

Fix a modulus $M$ divisible by the old conductor, the orders of all $P_*$, and $3$, with $\ell\nmid M$. Choose the unique associate $\pi\equiv1\bmod3\mathcal O$, using $\mu_6\simeq(\mathcal O/3)^\times$. On any of its possible reduced classes $\pi\equiv b\bmod M$, the two split images $(s,t)=(\pi,\bar\pi)$ are Haar equidistributed in $(\mathbf Z_\ell^\times)^2$, by the prime ideal theorem in the ray classes modulo $M\ell^h$ for every fixed $h$. The same argument and normalization apply to each class. The local interpolation of (3) on that class is
$$
       G(P)-\frac{G([b]P_*+\exp_A(sv_P))}{t\,t_f(b)}.                \tag{5}
$$
Each numerator is a convergent analytic function of $s$ on the closed unit disk, up to a possible fixed pole at $s=0$. One way to verify this is to use the good integral formal chart at $[b]P_*$. The old pole sections have order prime to $\ell$, so those in the same residue disk must coincide with its torsion center. Factoring their finite negative power of the local parameter gives an integral convergent analytic expansion on the smaller disk of radius $|\ell|$. Substitution of the convergent formal exponential preserves this assertion, including convergence on $|s|\le1$.

A polynomial in the masses, after multiplying (5) by a power of $st$, gives a polynomial in $t$ with coefficients analytic in $s$ on a single closed disk. Its zero set on the unit square has measure zero unless it vanishes identically there. This follows by taking fibers and applying the one-variable identity theorem to one nonzero coefficient. The zero set is closed, hence its prime samples have upper density zero in the former case. In the latter case the proposed relation holds for all $\alpha\in\mathcal O$ in that class and prime to $\ell$, with $\pi,\bar\pi$ replaced by $\alpha,\bar\alpha$ in (3). This interpolation uses the fixed auxiliary place, independently of the ordinary prime at which the original mass is read.

Consider all $\alpha$ on a subprogression fixing a unit residue modulo $\ell$. The vectors $([\alpha]P_1,\ldots,[\alpha]P_r)$ are dense in the complex product torus and meet every open subset at arbitrarily large $|\alpha|$. Indeed an annihilating character for the finite-index multiple of $\mathcal O(P_i)_i$ would give a CM-linear relation modulo torsion by pairing with both generators of the Eisenstein lattice, as in the [two-place elliptic trace test](2026-12-13-a-fixed-rescaling-excludes-every-periodic-representative-of-the-original-jet-class-by-a-density-one-elliptic-trace-test.md). In a linear relation on all $\alpha$, first let $|\alpha|\to\infty$ along values staying away from the finitely many pole divisors. It gives $\sum c_{ij}G([a_{ij}]P_i)=0$. The supposed relation then yields the exact functional identity
$$
                 \sum_{ij}c_{ij}G([a_{ij}]Z_i)=0.
$$
In any variable having a nonzero row choose $a=a_{ij}$ maximal under divisibility among indices with nonzero coefficients. The corresponding function has an actual pole at $Z_i=-\Omega/(fa)$ in the lattice $\Omega\mathcal O$. A term involving $a'$ in that variable can have a pole there only if $a\mid a'$. The associate representatives are distinct. Thus this pole cannot cancel and the identity is impossible. This proves (4).

For a nonzero polynomial relation among the $r$ independent-center masses, expand the polynomial at $(G(P_i))_i$ and take its first nonzero homogeneous piece $D$. Denote the denominator in (3) by $\lambda$. Along sequences as above $\lambda\to\infty$ in absolute value. Multiply by $\lambda^{\deg D}$ and let the vectors of CM multiples tend to any regular point of the product torus. This gives $D((-G(Z_i))_i)=0$ everywhere there. Nonconstant $G$ on each independent factor is dominant onto $\mathbf P^1$, contradicting $D\ne0$. This proves the polynomial assertion. These arguments hold on every fixed residue class and hence on relative density one among split ideals. Removing the images of both exceptional sets ensures both marks over a retained rational prime.

## Exact Mellin order

Use the logarithmic variable $z$, so $\rho_\delta$ on the trivial tame Mellin component multiplies by $\exp(z\log_p\delta)$, and likewise for $\epsilon$. The coefficient of $z^k$ in (1) equals
$$
 \sum_{ij} m_{[a_{ij}]P_i}(\pi)\,
              D_{ij}(\log_p\delta,\log_p\epsilon),                    \tag{6}
$$
where $D_{ij}$ is the degree-$k$ homogeneous part of $C_{ij}(1+X,1+Y)$. All preceding coefficients vanish. Some coefficient vector of these binary forms is nonzero. Applying (4) to that vector shows that the weighted binary form in (6) is a nonzero polynomial over $\overline{\mathbf Q}$ on relative density one. At every individual eligible prime the two logarithms are linearly independent over $\overline{\mathbf Q}$ by Baker–Brumer, since they are rationally independent by multiplicative independence modulo roots of unity. A nonzero binary homogeneous polynomial splits into algebraic linear factors, so (6) is nonzero there. For degree zero this is just (4). This proves the precise order assertion. The same binary argument gives the exact multiplier order $k_0$ for $C_0$. Two nonzero series of unequal orders have sum of the lesser order, giving (2). The implication for the original primary uses $d_p\ge2+\operatorname{corank}_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty]$ and even excess. The unshifted center $O$ has identically zero algebraic mass in (3), so it is excluded from the independent-center assertion.
