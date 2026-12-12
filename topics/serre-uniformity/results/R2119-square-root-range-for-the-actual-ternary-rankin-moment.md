# Square-root range for the actual ternary Rankin moment

**Theorem (proved).** Take $F=\mathbf Q(\sqrt{-3})$, $J\in\mathbf Q^\times\setminus\mathbf Q^{\times3}$, $\eta$ either nontrivial character for $F(\sqrt[3]{J})/F$ and $\rho=\operatorname{Ind}_F^{\mathbf Q}\eta$. Assume $J\in\mathbf Q_3^{\times3}$. For a prime $p>3$ put
$$
               C=\prod_{q\nmid3p,\ 3\nmid v_q(J)}q .
$$
For every fixed $\delta>0$, when $C\le p^{1/2-\delta}$ and $p$ is sufficiently large in terms of $\delta$, every character $\alpha$ of $\mathbf F_p^\times$ of order greater than six occurs as the principal pair $\alpha,\alpha^{-1}$ of a weight-two newform $g$ of trivial character, level $9p^2$, with the order-four cuspidal type at three and $L(g\otimes\rho,1)\ne0$. There is no ramification or splitting hypothesis at $p$.

We improve [the first-moment calculation](R2119-the-actual-ternary-rankin-first-moment-at-each-principal-type.md) by retaining both the angular integral in the continuous Fourier transform and the common norm constraint on its translated frequencies. We give the estimates in a form permitting a fixed binary factor below.

## 1. The moment and local completion

The resolvent calculation in [the local sign calculation](R2119-the-actual-ternary-artin-resolvent-and-the-overlapping-rankin-sign.md) only needs the local cube at three, the odd dihedral representation and absence of cancellation of the $p$-inertial characters. These conditions hold since the latter have order dividing three on $\rho$ and order greater than six on the principal pair. Thus the sign is positive, the conductor is $(3pC)^4$ and the Euler factors at all primes dividing $3pC$ are one. Use the same first moment as in [the first-moment calculation](R2119-the-actual-ternary-rankin-first-moment-at-each-principal-type.md), with $X=9p^2 C^2$. Its diagonal is
$$
        2L^{(3pC)}(1,\chi_{-3})+O_\epsilon((pC)^\epsilon X^{-1/4})
                     \gg 1/\log\log(3pC).
$$
The pointwise estimates there for $p^2\mid c$ and for $c>p^{10}$ give a total $O_\epsilon(p^{-1+\epsilon}C^2+p^{-7/4+\epsilon}C^2)$. For the tail with $p\parallel c$, extracting $p^{-10/4}$ from $c^{-2}$ leaves the additional $p^{-5/4}$ from summing the non-three part over multiples of $p$, which gives the stated second term.

For the other moduli put $Q=3c=pk$, $(k,p)=1$. Separate the auxiliary periodic factor on $z\in\mathcal O_F$ of period $B=3C$. In the notation of [the first-moment calculation](R2119-the-actual-ternary-rankin-first-moment-at-each-principal-type.md) this includes the principal-ideal character away from $p$, the coprimality restrictions away from $p$, and the bounded function of $Nz\bmod3$ in the finite matrix coefficient. Expand it as
$$
       \sum_{b\in\Lambda/B\Lambda}\gamma_b
           e(\operatorname{Tr}(bz)/B),\qquad
       \Lambda=\mathcal O_F^\vee=(\sqrt{-3})^{-1}\mathcal O_F .
$$
In fact **each** $|\gamma_b|\ll1/C$. At each prime of $C$ the normalized Fourier transform of the unit character extended by zero is bounded by $1/q$. In the inert case this is one quadratic-field Gauss sum divided by $q^2$. In the split case both components are ramified with opposite cubic characters, giving two ordinary Gauss sums divided by $q^2$. At three the bounded weight costs an absolute factor. This works unchanged for a rational quadratic twist included in the norm, with $C$ enlarged by the new ramified primes away from $2,3,p$ and $B\asymp C$ allowing fixed powers of two and three. At a new prime the quadratic residue character on the norm is nontrivial on each field component, and at a common prime it cannot cancel a cubic character.

For a frequency $h\in\Lambda$ the $p$-factor of the complete transform is $O(p^{3/2})$ unless $h=0\bmod p\Lambda$, in which case it is $O(p^2)$. To check this, the local weight $\Theta(z)=\alpha(Nz)\eta_p(z)$, possibly times a quadratic character on the norm, satisfies $\Theta(t)=\alpha^2(t)$ on rational units. It is nontrivial on each field component. The substitution $z=tw$ and summation over $t$ give $p$ times the character sum on
$$
                 A+D Nw+\operatorname{Tr}(hw)=0,\qquad AD\ne0
$$
over the residue algebra, with harmless unit scalings of $h$. At an inert prime with $h\ne0$ the proof in [the first-moment calculation](R2119-the-actual-ternary-rankin-first-moment-at-each-principal-type.md) uses only the nontrivial coordinate monodromy, so it holds also for trivial $\eta_p$. In the split algebra both coordinate characters are nontrivial. When the two coefficients of the linear part are nonzero the same simple zero proves nontrivial monodromy in the smooth case. In the degenerate case each line has a free coordinate with a nontrivial character, giving zero up to the intersection. When just one coefficient is nonzero one solves $w_1(w_2+v)=a$, $v a\ne0$, or its transpose, and uses the two distinct linear factors in the multiplicative Weil bound. The trivial estimate on the norm fibre suffices at zero.

After the $p$-factor is removed the complete sum is bounded by a constant times $k\,w(h)$. By the quadratic completions in [the first-moment calculation](R2119-the-actual-ternary-rankin-first-moment-at-each-principal-type.md) one can take $w(h)$ a gcd with $k$, restricting to integral $h$ at three. More precisely, every $e\mid w(h)$ imposes one specified congruence
$$
                      3N(h)\equiv a_e\pmod e .                     \tag{1}
$$
This follows locally from the Ramanujan sum bounds, since the coefficient of $N(h)$ is a unit. The possible induced quadratic Gauss sum at three costs only a fixed factor. The residues may depend on the modulus.

## 2. Zero frequency and the norm count

Put $d_0=(B,k)$ and use, for each $b,h$, the **integral lattice frequency**
$$
               H=(B h-pk b)/d_0\in\Lambda.
$$
Its archimedean argument is $d_0H/(BQ)$. All terms with $H=0$ cancel together. Indeed by Fourier inversion their complete factor is proportional to the mean of the original periodic summand modulo $BQ$, even when the periods share divisors. Since $F$ has class number one the nontrivial finite order character $\eta$ must ramify at some finite rational prime. On the local units there take $v$ with nontrivial value and put $u=v/\bar v$, of norm one and with $\eta(u)=\eta(v)^2\ne1$. This also works in the split algebra. Use this local unit and the identity elsewhere modulo $BQ$. The substitution $z\mapsto uz$ preserves every factor depending on the norm, together with all unit restrictions, and multiplies the character by a nontrivial scalar. The cancellation holds before the summation in the Kloosterman variable.

Fix $H$. There are at most $d_0^2$ possible pairs $(b,h)$, using fixed representatives for $b$, by the congruence $pk b\equiv-d_0H\bmod B\Lambda$. Also $H\equiv(B/d_0)h\bmod (k/d_0)\Lambda$. A gcd with $k$ is at most $d_0$ times the corresponding gcd with $k/d_0$. For $e\mid k/d_0$ occurring in this smaller gcd, (1) gives a single necessary residue for $3N(H)$ modulo $e$, since $3N$ is an integral polynomial on $\Lambda$. This does not require that $B/d_0$ be a unit. The positive integer $3N(H)$ has $O_\epsilon((3N(H))^\epsilon)$ representations on this lattice, by the ideal divisor bound in $\mathcal O_F$.

Let $L\ge1$ be polynomially bounded in $p$, as are all the moduli in use. For $0<|H|\le BL/d_0$ the total weight summed over the pairs is therefore
$$
 \sum_{b,h}|\gamma_b|w(h)
 \ll_\epsilon \frac{p^\epsilon d_0^3}C
         \sum_{e\mid k/d_0} e\left(1+\frac{B^2 L^2}{e d_0^2}\right)
 \ll_\epsilon p^{2\epsilon}\left(d_0 C L^2+\frac{d_0^2 k}C\right).       \tag{2}
$$
Here and below the epsilon may be decreased at the outset. For the exceptional local frequencies $p\mid h$ we have $H=pv$, $0\ne v\in\Lambda$, since $p\nmid B$. The same proof with $v$ in place of $H$ divides the first term of (2) by $p^2$ and preserves the second. The exceptional box is empty unless $BL\gg p d_0$.

## 3. Radial transform and summation

In a dyadic interval $Nz\asymp M$ set $x=\sqrt M/p$ and $y=x/k$. We may take $x\le C p^\epsilon$ up to absolute constants by rapid decay. We separate the factor $M^{-1/2}$ from the radial weight as in [the first-moment calculation](R2119-the-actual-ternary-rankin-first-moment-at-each-principal-type.md). In the continuous Fourier transform, writing $s=|h-Qb/B|$, we have the bound
$$
           \ll_A M \min(y,1/y)
                 \left(1+\frac{s}{1+1/y}\right)^{-A}.              \tag{3}
$$
For $y\le1$ this is the earlier rescaled smooth bound. For $y\ge1$ angular integration gives, up to a fixed constant, $M$ times
$$
          \int W(r) J_1(4\pi yr)J_0(4\pi ysr)\,dr
$$
with $W$ supported on a fixed compact subinterval of $(0,\infty)$ and having uniformly bounded derivatives. The factor $4\pi$ in the second Bessel function is from the trace Fourier pairing. On $1/2\le s\le2$ the large-argument bounds for the two Bessel factors give $O(1/y)$. If $s<1/2$, keep the angular integral for $J_0$ and use the two oscillatory phases of $J_1$. The radial derivative of each combined phase has size $\gg y$ so integration by parts gives the result. For $s>2$ use both oscillatory expansions and the derivative $\gg ys$. Here we use the classical fixed-order Hankel expansions $J_j(t)=\sum_\pm e^{\pm it}a_{\pm,j}(t)$ with $a^{(m)}_{\pm,j}(t)\ll_m t^{-1/2-m}$ on $t\ge1$ (equivalently stationary phase at the two nondegenerate critical points of the angular integral). This proves (3).

Take $L=p^\epsilon(1+k/x)$ in (2). By (3) the discarded tails are negligible on taking $A$ sufficiently large, since the complete sums, moduli and coefficients have polynomial bounds. Include $1/(c\sqrt M)$, the Poisson factor $Q^{-2}$, the factors $p^{3/2}k$ and (3). Apart from $p^{O(\epsilon)}$ the ordinary contribution for one $k$ is at most
$$
          \frac{x}{\sqrt p\, k^2}\min(x/k,k/x)
              \left(d_0 C(1+k/x)^2+d_0^2 k/C\right).
$$
The first term sums to $O_\epsilon(p^\epsilon C/\sqrt p)$, since
$\sum_{k\le 3p^{10}}(k,B)/k\ll\tau(B)\log(2p)$. After multiplication by $\sqrt p$ the second term sums to at most a constant times
$$
       \frac1C\left(\sum_{k\le x} d_0^2+
                       x^2\sum_{k>x}\frac{d_0^2}{k^2}\right)
       \ll \frac{xB\tau(B)+x^2\tau(B)}C.
$$
Indeed grouping multiples of divisors $d\mid B$ bounds the first sum by $x\sum_{d\mid B}d$ and the infinite sum by $\zeta(2)\tau(B)$.

For the exceptional frequencies remove the front $1/\sqrt p$ but divide the first term by $p^2$, at total cost $\ll p^{O(\epsilon)}C/p^2$. Nonemptiness requires $k\gg p^{1-\epsilon} d_0 x/C$, since $C p^\epsilon=o(p)$. In particular $k>x$. For the second term sum on $k=d_0 j$ with $d_0\mid B$. It costs at most
$$
     \ll \frac{x^2}C \sum_{d_0\mid B}\ \sum_{j\gg p^{1-\epsilon} x/C} j^{-2}
       \ll \tau(B)\frac{x}{p^{1-\epsilon}} .
$$
This inequality is also valid when the lower threshold is below one. Dyadic summation and the harmonic weights of the determinant Euler factor cost only logarithms. After decreasing $\epsilon$ at the start, the total off-diagonal is
$$
                    O_\epsilon\left(p^\epsilon
                          (C/\sqrt p+C^2/p)\right).
$$
It is smaller than the diagonal for the stated range. The spectral identification in [the first-moment calculation](R2119-the-actual-ternary-rankin-first-moment-at-each-principal-type.md) now proves the theorem.
