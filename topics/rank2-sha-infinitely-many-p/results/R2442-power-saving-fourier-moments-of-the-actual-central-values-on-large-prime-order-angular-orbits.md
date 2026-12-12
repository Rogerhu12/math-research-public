# R2442 — Power-saving Fourier moments of the actual central values on large prime-order angular orbits

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-power-saving-fourier-moments-of-the-actual-central-values-on-large-prime-order-angular-orbits.md)。以下保留全部证明正文。

# Power-saving Fourier moments of the actual central values on large prime-order angular orbits

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$. Take the type-one Hecke character $\psi$ of $E$ over $K$, so $|\psi(\mathfrak a)|=\sqrt{\mathrm N\mathfrak a}$ away from the old conductor and $\psi((m))=\varepsilon_K(m)m$ for positive rational integers prime to $30$. Write $L^{(30)}$ for omission of the factors at $2,3,5$. In contrast to the [one-sided orbit](../notes/2026-12-10-a-large-prime-order-one-sided-orbit-with-simultaneous-central-nonvanishing-and-a-bound-for-its-integral-order.md), the characters here are anticyclotomic, ramified at **both** places over $q$.

Fix $2/3<\beta<1$, $\rho=3\beta/2-1$ and $\delta=\rho/8$. Consider good split $X<q\le2X$ with $r=P^+(q-1)>X^\beta$, and let $\mathcal X_q$ be the order-$r$ character group of the ring class group at $q$. Put $L_\chi=L(\psi\chi,1)$ in arithmetic normalization. Call $u\in\mathcal O$ primitive if its two integral basis coordinates are coprime. Discarding $O_\beta(X^{1-2\delta})$ primes, one has **simultaneously** for every primitive $u$ prime to $30$ with $|u|\le X^\delta$
$$
       \frac1{r-1}\sum_{\substack{\chi\in\mathcal X_q\\\chi\ne1}}
                   L_\chi\,\overline{\chi((u))}
        =2L^{(30)}(1,\varepsilon_K)\frac{\psi((u))}{|u|^2}
                          +O_\beta(X^{-\delta}).                   \tag{1}
$$
At these same primes there is no nonunit primitive $u$ prime to $30$ of size at most $X^\delta$ whose ideal has trivial order-$r$ projection. For each $2/3<\beta<0.6759$ the conclusions hold on $\gg_\beta X/\log X$ primes up to $X$ with $r>X^\beta$, interpreting the estimates dyadically. The same proof permits a fixed progression $q\equiv1$ modulo a multiple of three.

## The angular projection of the central series

For $\chi\ne1$ the unitary Hecke character is self-dual under conjugation and has root number $+1$. In fact $\psi$ has sign $+1$ for this rank-two curve. At the old nonsplit primes an unramified anticyclotomic character of odd order is trivial. At the two split primes over $q$ the new characters are inverses of conductor exponent one. The unramified unitary factors there have product one, and the normalized Gauss sums multiply to $\chi_{\mathfrak q}(-1)=1$. This proves the sign assertion by the local functional equations. The induced weight-two form has conductor $N_E q^2$ with $N_E$ fixed. Splitting its Mellin integral at the symmetry point gives the exact formula
$$
 L_\chi=2\sum_{(\mathfrak a,30q)=1}
            \frac{\psi(\mathfrak a)\chi(\mathfrak a)}{\mathrm N\mathfrak a}
                   \exp(-c\,\mathrm N\mathfrak a/q),\qquad
                   c=2\pi/\sqrt{N_E}.
$$
Here the arithmetic dual sum equals the original by conjugation of ideals. All primes above $30$ are in the fixed conductor. The nontrivial-character average has multiplier $1$ on the selected coset and $-1/(r-1)$ elsewhere. Bounding the latter by the full absolute sum costs $O(\sqrt X/r)$, by lattice counting.

Use class number one and write the ideals uniquely as $(m v)$, $m\ge1$ and $v$ primitive modulo the six units. The projection condition is
$$
                \frac{v\bar u}{\bar v u}\pmod{\mathfrak q}\ \in H_q ,
          \qquad |H_q|=(q-1)/r\le G=2X^{1-\beta},                 \tag{2}
$$
where $H_q$ is the subgroup of $r$th powers in $\mathbf F_q^\times$. This follows from the two split coordinates and kills all unit choices. The ideal $(u)$ gives the diagonal direction. Its contribution is
$$
   2\frac{\psi((u))}{|u|^2}
       \sum_{(m,30q)=1}\frac{\varepsilon_K(m)}m
                                 \exp(-c m^2 |u|^2/q)
   =2\frac{\psi((u))}{|u|^2}L^{(30)}(1,\varepsilon_K)+O(X^{-1/2}).
$$
Indeed the character with the fixed factors deleted has bounded partial sums, giving the Gaussian cutoff error $O(|u|/\sqrt q)$ before multiplication by $|u|^{-1}$, and the omitted multiples of $q$ are exponentially small. Each remaining direction has absolute weight at most $O(\log(2X)e^{-c'|v|^2/X}/|v|)$ after summing its rational multiples.

## Short directions averaged over the conductor

Let $T=X^{\beta/2}$. For $|v|\le T$ outside the diagonal the number $v\bar u/(\bar v u)$ is not a root of unity. Indeed if it is a sixth root then $v/u$ is a rational multiple of a unit or of a unit times $\sqrt{-3}$. The latter is excluded by the valuations at the ramified prime over three, since both are prime to three. The former gives associates by primitivity. Thus (2) forces a prime above $q$ to divide the nonzero algebraic integer
$$
                   \prod_{1\le j\le G}
               ((v\bar u)^j-(\bar v u)^j).
$$
The logarithm of its absolute norm is $O(G^2\log X)$ uniformly over the indicated $u,v$. For each pair at most $O(G^2)$ rational primes in the interval occur. Summing the absolute weights first over $q$, then over $v$, gives $O(G^2 T\log(2X))=O(X^{1-\rho}\log(2X))$ for each $u$. There are $O(X^{2\delta})$ choices of $u$. Hence the set at which any one of the short off-diagonal sums of absolute weights exceeds $X^{-\delta}$ has size $O(X^{1-\rho+3\delta}\log(2X))$. The same product argument for $u=1$ and all nonunit $v$ prime to $30$ with $|v|\le X^\delta$ excludes $O(G^2 X^{2\delta})$ further primes. Both costs are $O(X^{1-2\delta})$.

## Long directions at an individual prime

For each $h\in H_q$ the equation in (2) with right side $h$ is a single projective direction modulo $q$ in the two integral coordinates of $v$. The corresponding rank-two lattice has index $q$. The number of primitive vectors of length at most $Y$ in such a lattice is $O(1+Y^2/q)$ uniformly. Indeed below its second minimum all vectors are collinear and only two primitive vectors can occur; at or above it the elementary successive-minima bound gives $O(Y^2/q)$. Summing on dyadic annuli $Y\ge T$ with the Gaussian weight bounds the long contribution by
$$
               O\big(G\log(2X)(T^{-1}+X^{-1/2})\big)
                           \ll X^{-\rho}\log(2X).
$$
This is uniform in the coset. Together with the short estimate, the diagonal and the trivial-character error this proves (1).

For the positive-proportion assertion use the fixed-progression argument at the end of the one-sided orbit proof, based on the published averaged Brun–Titchmarsh estimates in [Konyagin–Pomerance–Shparlinski, proof of Lemma 3.3](https://doi.org/10.4153/CJM-2010-020-4). It gives $\gg_\beta X/\log X$ primes $q\le X$ in that progression with $P^+(q-1)>X^\beta$. Discard $q$ below a sufficiently small fixed fraction of $X$ and apply the bounds on the finitely many remaining dyadic intervals.

## The limiting measure on finitely many split prime angles

For any distinct fixed split rational primes $l\nmid30$ choose generators $\pi_l$ of one prime above each and put $z_l=\chi((\pi_l))$, $a_l=\psi((\pi_l))/l$. A Laurent monomial in the $z_l$ is the ideal character of a primitive product of the $\pi_l$ or their conjugates. The normalized averages weighted by $L_\chi$ therefore have the Fourier coefficients of the independent circle densities
$$
                        \frac{1-|a_l|^2}{|1-a_l z_l|^2}.
$$
Indeed the coefficient tested against $\bar z_l^j$ is $a_l^j$ for $j\ge0$, and the negative indices are conjugate. Without weights the same tested monomials have the Haar means up to $O(1/(r-1))$, by the short-relation exclusion. The $L_\chi$ are nonnegative by [Lapid–Rallis, Theorem 1](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n3-p05.pdf): the induction is cuspidal by infinity type and its central character is trivial, so the exterior square has a pole. Thus these moment statements give weak convergence also for continuous test functions. Formula (1) includes polynomially growing monomials under the stated norm restriction.
