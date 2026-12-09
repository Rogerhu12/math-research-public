# Two fixed split primes at arbitrary flag depths for the original definite weight-two row

Take $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and the rational toric weight-two quaternionic vector $f$ of [the global old component](2026-12-09-the-original-global-old-component-of-the-two-split-flag-vectors.md). The definite algebra has discriminant three and the Euclidean order is $\mathcal O_K+j\mathcal O_K$, with $j^2=-1$. The complete original toric character of $f$ is trivial. The two auxiliary primes $\ell_1,\ell_2$, the distinguished primes $\lambda,\beta$ above them, the left and right torus axes $x_i,y_i$, and the old normalization of $f$ are fixed once. This includes the choice in that source which makes the depth-one projected marked value nonzero. In particular $\lambda$ is on the full old normal ray. The two incidence conditions at positive depths $e,d$ are now
$$
 k_1 y_1=x_1\bmod\ell_1^e,\qquad k_2 y_2=x_2\bmod\ell_2^d.
$$
All four axes are represented by the same coordinate lines over the local integers as at depth one. At an actual quaternion generator $q=a+jb$, the two conditions on $k_i=q_i^{-1}$ read $\lambda^e\mid a$ and $\beta^d\mid b$, provided its norm is a unit at the auxiliary primes. The resulting global function $F_{e,d}$ is the left-$\mathcal O^\times$ average of the product of the two indicators with the original old compact function $\phi(k)=f(k_{\rm old})$. The average has the same right old symmetries as before: in particular $\delta=\sqrt{-3}$ acts on the left test lines after right translation by the ramified old torus uniformizer, and is diagonal at both split primes at arbitrary depth.

## An explicit global old projection at all depths

For either of the two primes write $\ell$ for its rational norm, $R$ for right translation by the torus element whose standard lattice is the neighbor $y$, and $r\in K^\times$ for the rational generator whose standard lattice is the neighbor $x$. Its powers produce the successive vertices along the same axis. Define the real, rational, periodic sequence
$$
 c_j=\frac{\int\phi(k)\phi(r_{\rm old}^{-j}k_{\rm old})\,dk}
            {\int\phi(k)^2\,dk},\qquad
 c_0=1,\quad c_{-j}=c_j .
$$
The period comes from the finite old compact quotient on which $\phi$ is defined. At $\ell_1$ all $c_j=1$. Set $a=a_\ell(E)$, $s=a/(\ell+1)$, $d_b=(\ell+1)\ell^{b-1}$ for $b\ge1$, and
$$
 D_1=1-s^2,\qquad D_2=(1-\ell^{-2})(1-s^2).
$$
The Hasse bound makes both positive. Put
$$
 w_0(X)=1,\qquad w_1(X)=X-s,\qquad
 w_j(X)=X^{j-2}(X^2-aX/\ell+1/\ell)\quad(j\ge2).
$$
Then the original global automorphic projection is
$$
 P_\Pi F_{e,d}=V_{1,e}(R_1)V_{2,d}(R_2)\,f,                         \tag{1}
$$
where the single-prime factor at depth $b\ge1$ is
$$
 V_{\ell,b}(X)=\frac1{d_b}\left(1+\frac{c_1-s}{D_1}w_1(X)
 +\frac1{D_2}\sum_{j=2}^{b}
       (c_j-a c_{j-1}/\ell+c_{j-2}/\ell)w_j(X)\right).              \tag{2}
$$
Here $\Pi$ has at its old places the physical $E$-toric line, at both marked places its unramified local representation, and at every other finite place the same spherical vector. In particular the original prime three is still part of (1).

For the proof, the $K_0(\ell^b)$-fixed space of the unramified generic principal representation has dimension $b+1$. For example, in its induced model the double quotient of the maximal compact by the two Borels (one modulo $\ell^b$) has $b+1$ orbits, indexed by the truncated intersection length with the standard line. The inducing characters are unramified. The vectors $f_j=R^j f$, $0\le j\le b$, are fixed by this congruence stabilizer in the selected axis convention. Their normalized Gram entries are $\Phi_{|i-j|}$ where $\Phi_0=1$, $\Phi_1=s$ and
$$
                 \ell\Phi_{k+1}=a\Phi_k-\Phi_{k-1}\quad(k\ge1).
$$
This is the spherical adjacency recursion on the tree. Thus $w_j(R)f$ is orthogonal to all $f_i$ with $i<j$: for $i\le j-2$ this follows from the recursion and for $i=j-1$ from $(1+1/\ell)s=a/\ell$. Its normalized squared norm at $j=1$ is $D_1$. At $j\ge2$ it is its pairing with $f_j$, namely $1-as/\ell+\Phi_2/\ell=D_2$. This proves both linear independence and the asserted diagonalization.

The measure of the depth-$b$ incidence is $1/d_b$, the reciprocal of the number of primitive lines modulo $\ell^b$. On its support $k$ maps *every* point of the segment from the central vertex to vertex $b$ of the $y$-axis to the corresponding point on the $x$-axis. For the test vector $R^j f$ this permits rational reduction by $r^{-j}$ at the old components, valid for all $j\le b$. For two primes together the rational generators commute and each is a unit on the other marked apartment. The old integrals factor as $1\cdot c_j$ since $r_1$ is on the full normal ray. These are exactly the pairings with the two triangular bases in (2). Compact integration can be done before the left-unit average. The local multiplicity-one torus conditions at the old places complete the global projection proof. Thus the only possible denominators of **all** (2), independent of depth, are supported at a fixed finite set: the old correlation denominators, $\ell$, $\ell-1$, $\ell+1$, and the divisors of $(\ell+1)^2-a_\ell^2$ for the two fixed primes.

## An arbitrarily long mixed-norm block with no new primes

Use the fixed dyadic scaling $2^h$, $h>0$, and the old factor $B=2^{d_2}\delta^{d_3}5^{d_5}$ of [the two split-axis markings](2026-12-09-the-full-weight-two-projection-of-the-definite-theta-row-and-two-split-axis-markings.md). It was chosen so that $q_i=\lambda+j\,2^{hi} B\beta$ for $i=0,1,2$ have one nonzero old value $w_*$, unchanged by independent unit rotations. Take $d\equiv1$ modulo the period of $\beta$ in a common finite old congruence quotient. Write
$$
 b_i=2^{hi} B\beta^d,\qquad n_i=N\lambda^e+Nb_i.
$$
The old value on $\lambda^e+jb_i$ is still $w_*$. For any finite $M$ one can choose $d,e$ successively large enough that
$$
             \ell_2^d>M,\qquad \ell_1^e>M\max_i Nb_i.                \tag{3}
$$
These requirements are compatible with any fixed positive arithmetic progressions through $1$ for both depths. The indices $n_i$ are units at both auxiliary primes and at $2,3,5$, by their fixed old residues.

For every $m\le M$ coprime to $30\ell_1\ell_2$, the nonaxial marked generators of norm $mn_i$ are precisely
$$
       a'=\lambda^e C,\quad b'=b_i C',\qquad NC=NC'=m.              \tag{4}
$$
Indeed $Na'=g\ell_1^e$ for some $1\le g\le m$ by (3). Reducing the norm equality modulo $\ell_2^d$ forces $g\equiv m\bmod\ell_2^d$. Thus $g=m$, $Nb'=mNb_i$. Removing $\beta^d$ leaves precisely the prescribed factors over the old primes: $2,5$ are inert and $3$ ramified in $K$, so the norm determines their ideal valuations, and $m$ is prime to them. This proves the two divisibilities and both norm equalities. Conversely (4) gives all solutions and both marks.

Fix a sufficiently large split study prime $p$ on the full old ray and an arbitrary $H\ge2$, with $M\ge p^H$. For (4) at $m=p^H$ the two coordinates $C,C'$ have the shapes $u\pi^j\bar\pi^{H-j},v\pi^k\bar\pi^{H-k}$. For a primitive unit-slope image at $p^H$ exactly one column generates its line with both entries units. The two possibilities are $j=k=0$ and $j=k=H$, with $36$ unit rotations each. Their distinguished slope lifts are unit rotations of $\lambda^e/b_i$ and $-\bar b_i/\bar\lambda^e$, respectively. Since the full old orbit is fixed by the study ray, the raw marked sum of squared logarithms on these actual lifts is
$$
        36 w_* \bigl(\log_p(\lambda^e/b_i)^2+
                              \log_p(\bar b_i/\bar\lambda^e)^2\bigr).
$$
Other lifts give the same result modulo $p^{H+1}$ after excluding fixed old denominators. The second difference in $i$ is therefore congruent to the nonzero $p$-adic number $144 w_* h^2\log_p(2)^2$ at this precision. This is an unbounded-depth reading with the **same two rational auxiliary primes** for every study prime. Its flag depths and mixed indices change.

## Simultaneous approximation of the depth-one projected measure

The slope translation induced by $R$ on the original pure wild measure is $X=[\langle u/\bar u\rangle]$ for the rational $K$-generator of the $y$-axis, in the column and pushforward conventions of (1). This applies to both endpoints of the ordinary edge; hence $R^j$ gives $X^j$, with the original unit root and parent term. At every sufficiently large split $p$ all the polynomial operators (2) are integral in the principal Iwasawa algebra. For any prescribed finite quotient modulo $p^a$ and $\Gamma_p^{p^s}$ of that algebra one can arrange simultaneously
$$
 V_{1,e}(X_1)=V_{1,1}(X_1),\qquad
 V_{2,d}(X_2)=V_{2,1}(X_2)                                         \tag{5}
$$
in the quotient, and (3) for any $M$.

Indeed for each prime let $L$ be a common multiple of the old periods and of the order of $\ell$ in $(\mathbf Z/p^a)^\times$. If $b-1$ is divisible by $L p^{s+a}$ then $\ell^{b-1}\equiv1\bmod p^a$. The terms at $j\ge2$ in (2) have the form $u_j X^{j-2}(X^2-a_\ell X/\ell+1/\ell)$ with $u_j$ periodic modulo $L$. A whole block of $L p^s$ terms repeats in the specified quotient, and the number of blocks is divisible by $p^a$. This proves (5), and arbitrarily large depths can be chosen in these same progressions. In particular the full original-component measures converge in the completed group ring to the depth-one projected measure along such choices, including simultaneous convergence at any fixed finite set of finite characters. Its multiplicative factor relative to the native measure has the depth-one augmentation computed in the cited global projection.

There is also an integral comparison at the selected generators before taking any sphere average. Let $T_{\rm old}$ on the fixed integral compact table act by $\phi(k)\mapsto\phi(r_{\rm old}^{-1}k)$. It has finite order, so the block proof works in the group ring of this finite cyclic group as well, taking $L$ also divisible by this order. On any generator satisfying both prescribed flags, rational reduction gives exactly the old compact evaluation of $V_{1,e}(T_{1,\rm old})V_{2,d}(T_{2,\rm old})\phi$. The two surviving corners in (4), including their rotations, have the same compact reading as the three selected base generators by the old ray, the dyadic sign invariance and the original complete torus invariance. Thus their common projected value is congruent modulo $p^a$ to the nonzero depth-one value (5) of the cited global projection. In particular it is a unit for all sufficiently large $p$ after the fixed choices. The finite angular read obtained **with the same two incidences inserted** therefore continues to see the logarithmic square when the input has been projected onto the original $\Pi$. On the unmarked study tree its projected measure instead has the precise value in (1), (2) and (5). The global projection and the additional two line tests occur at different positions in these equalities. To transfer the finite angular read to the native quadratic coefficient still requires an identity removing the two incidences after projection. No variation in the two auxiliary rational primes is required for this remaining problem.