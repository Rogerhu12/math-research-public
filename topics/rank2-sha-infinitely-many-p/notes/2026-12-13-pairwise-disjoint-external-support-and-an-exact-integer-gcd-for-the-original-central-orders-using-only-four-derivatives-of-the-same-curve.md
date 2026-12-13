# Pairwise disjoint external support and an exact integer gcd for the original central orders using only four derivatives of the same curve

Write $J_n=\partial^n G_0(O)$, where $G_0$ is the fixed rational normalization of the conductor-$90$ source on $E:y^2=x^3+225$ and the differential is $dx/(2y)$. For positive multiples $r,s$ of six put
$$
       B(r,s)=\frac{(s+1)\cdots(s+6)}{(r+1)\cdots(r+6)}
                  \frac{J_{r+6}J_s}{J_rJ_{s+6}}\in\mathbf Q_{>0}.    \tag{1}
$$
These are actual uncorrected derivatives with no finite Euler deletion. Fix a nonempty finite set $\mathcal P$ of sufficiently large ordinary primes. Let $L=\prod_{p\in\mathcal P}p$, and let $d_p=\operatorname{ord}_{X=0}C_p$ for the original unit-restricted trivial tame series. For **every** disjoint finite set $\mathcal T$ of rational primes one can take $r_b,s_b\to\infty$ such that
$$
  \begin{array}{ll}
      B(r_b,s_b)\longrightarrow L^{d_p}& \text{in }\mathbf Q_p,\quad p\in\mathcal P,\\
      B(r_b,s_b)\longrightarrow 1&\text{in }\mathbf Q_\ell,\quad\ell\in\mathcal T,\\
      B(r_b,s_b)=1+O(2^{-\min(r_b,s_b)/2})&\text{in }\mathbf R .
  \end{array}                                                        \tag{2}
$$
The external primes may include inert primes and $2,3,5$. In particular there is a sequence of reduced positive fractions $a_i/b_i$ of the form (1) with pairwise disjoint prime supports outside $\mathcal P$ for the **combined** integers $a_i b_i$, for which
$$
       \gcd(a_i,a_j)=\prod_{p\in\mathcal P}p^{d_p}
                            \qquad(i\ne j\ \text{both sufficiently large}).
                                                                         \tag{3}
$$
The denominators eventually avoid $\mathcal P$, are pairwise coprime in the tail, and are then also coprime to every other tail numerator. Both the numerators and denominators have arbitrarily large exterior prime divisors.

A [two-source simultaneous limit](2026-12-13-one-rational-two-weight-quotient-converges-to-the-actual-central-order-powers-at-arbitrarily-many-ordinary-primes-after-unrestricted-euler-deletion.md) gives the limits at $\mathcal P$ after arbitrary conjugation-stable Euler deletion. The [balanced original ratio](2026-12-13-one-positive-rational-sequence-has-every-original-ordinary-order-as-an-exact-denominator-slope-and-a-simultaneous-smooth-part-threshold.md) uses three neighboring derivatives at one base weight. Formula (3) rests on the additional local control of (1) at all prescribed exterior places, including those where the elliptic formal group has height two.

## A nonzero unit-restricted moment at each exterior place

Fix $\ell$ and a place of $K=\mathbf Q(\sqrt{-3})$ above it. Put $K_v=\mathbf Q_\ell$ at a split prime, and otherwise take the quadratic completion. Choose a generator $\varpi$ of the corresponding prime ideal in $K$ and put $q=|\mathcal O_{K_v}/\varpi|$. At a split prime use the connected CM factor. Take potential good reduction after a finite extension and work over $\mathbf C_\ell$. The formal group is a one-dimensional height-one formal $\mathcal O_{K_v}$-module for its tangent embedding. Indeed the connected CM kernel of $[\varpi]$ has order $q$: at a split prime this is the ordinary connected factor, whereas at an inert or ramified prime supersingularity puts the whole $\varpi$-kernel in the formal group. The $\mathcal O_{K_v}$ action extends from the global CM endomorphisms over potential good reduction. The uniqueness of the height-one deformation after fixing the special fiber identifies the formal module over $\mathcal O_{\mathbf C_\ell}$ with a Lubin--Tate module in an integral parameter. For the deformation statement one may first pass to the completion of the maximal unramified extension of a finite field of good definition, so its base is a complete discrete valuation ring with algebraically closed residue field, and then extend to $\mathbf C_\ell$. The universal deformation ring of relative height $h$ has $h-1$ parameters; see [Strauch, Galois actions on torsion points of universal one-dimensional formal modules](https://arxiv.org/abs/0709.3542).

The function $G_0$ is analytic on this entire open formal disk. Its poles have CM annihilator $(90)$; at every finite place their prime-to-$\ell$ part is nontrivial and survives on reduction, even at the old bad primes. By the [Schneider--Teitelbaum Fourier isomorphism, Theorems 2.3 and 3.6](https://arxiv.org/abs/math/0102012), $G_0$ on the disk is the Fourier transform of a $\mathbf C_\ell$-valued locally $K_v$-analytic distribution $\nu_v$ on $\mathcal O_{K_v}$. If $u_v\ne0$ is its Lubin--Tate period in the original differential, then
$$
                      \int x^n\,d\nu_v=u_v^{-n} J_n.                 \tag{4}
$$
This follows by differentiating the character kernel at zero in the original invariant coordinate. The same differentiation at a formal torsion point $T$ gives the moment against its finite character. No bounded-measure assertion at the supersingular places is needed.

For every positive multiple $n$ of six the unit moment
$$
                        I_v(n)=\int_{\mathcal O_{K_v}^\times}x^n\,d\nu_v
$$
is nonzero. In fact the normalized sum of the characters attached to the $q$ formal $\varpi$-division points is the indicator of $\varpi\mathcal O_{K_v}$. Thus the nonunit moment is $u_v^{-n}q^{-1}\sum_{[\varpi]T=O}\partial^nG_0(T)$. Away from the old conductor, the exact distribution of the original function has
$$
             \sum_{[\varpi]T=O}G_0(W+T)=\varpi t(\varpi)^{-1}
                                             G_0([\varpi]W)+\text{constant}.
$$
At primes of the old conductor the left side is constant. Indeed in each old pole fiber the primitive local residue character sums to zero, by summing units modulo $\varpi$ at conductor exponent one or over the last congruence kernel at higher exponent. The sum has only simple poles before this cancellation and is elliptic. In the first case (4) therefore gives
$$
        I_v(n)=u_v^{-n}J_n
                 \big(1-\varpi^{n+1}/(q\,t(\varpi))\big).
$$
The parenthesis is a local unit for $n\ge6$ at all these places. At old conductor primes it is replaced by $1$. Finally $J_n\ne0$, since the original lattice derivative is a nonzero scale times the absolutely convergent Euler product at norm exponent $(n+1)/2$. Thus $I_v(n)\ne0$ for all needed $n$.

For completeness, if $m\to\infty$ in the usual order, $m\equiv n\bmod q-1$ and $m\to n$ in $\mathbf Z_\ell$, then
$$
                         u_v^{-m}J_m\longrightarrow I_v(n).           \tag{5}
$$
The functions $x^m$ on the units converge to $x^n$ in a fixed locally analytic Banach step. Partition the units into sufficiently small residue balls, writing $x=x_0(1+t)$ there. The constants $x_0^m$ converge by the two exponent conditions, and the binomial expansions of $(1+t)^m$ converge in the analytic norm on each such ball by coefficientwise convergence and the uniform geometric tail. On $\varpi\mathcal O_{K_v}$ the functions $x^m$ have analytic norm at most $|\varpi|^m$ using $x=\varpi y$ on the single ball. Applying the continuous distribution proves (5), with the same conclusion after adding a fixed integer to the exponents. This argument keeps the full Lubin--Tate period in (4); only ratios with matching total degree will cancel it.

## Compatible weights and local limits

Take $D$ divisible by $6$, by all $p-1$ with $p\in\mathcal P$, and by every $q-1$ occurring at $\mathcal T$. Put $r_b=D m_b,\ s_b=D n_b$, using positive integers with
$$
 \begin{split}
       m_b&\equiv L^b,\quad n_b\equiv L^{b+1}
                                 \pmod {p^{2b+2}}\qquad(p\in\mathcal P),\\
       m_b&\equiv n_b\equiv1\pmod{\ell^b}\qquad(\ell\in\mathcal T).
 \end{split}                                                         \tag{6}
$$
The Chinese remainder theorem provides them and permits $s_b>r_b$. At each $\ell\in\mathcal T$ apply (5) at the fixed weights $D,D+6$. They have nonzero unit moments. All four period powers in (1) cancel, so the derivative ratio tends to $I_v(D+6)I_v(D)/(I_v(D)I_v(D+6))=1$. The six elementary factors tend to one as well, including when $\ell$ divides some $D+i$.

At $p\in\mathcal P$ take the usual bounded ordinary distribution in its multiplicative marking. For the two weights $r_b,s_b$ the nonunit error has valuation at least the weight, while the unit moments are $C_p(X_{r_b}),C_p(X_{s_b})$ for $X_m=(1+p)^m-1$. Dividing by the common marking period to each respective weight gives exactly these statements for $J_m$. Since $s_b/r_b\to L$, the ratio $X_{s_b}/X_{r_b}\to L$ by the exponential series. The quotient of the two unit moments thus tends to $L^{d_p}$. Their valuations are $d_p(1+v_p m)+O_p(1)$ along these sequences, so the nonunit errors are negligible even after division. For $r_b+6,s_b+6$, use (5) at $n=6$ and the common nonzero limit there. The marking powers in the two ratios cancel exactly. These arguments at study primes also work for any sequence satisfying $p-1\mid r,s$, $r,s\to0$ $p$-adically, $s/r\to L$, and $r,s\to\infty$ in the usual order. This proves the finite-place limits of (2).

For the real bound write $\mathscr E_n=\prod_{\mathfrak l=(a)\nmid90}(1-t(a)/a^{n+1})^{-1}$. Then $J_n$ is a fixed nonzero scale times $n!(90/\Omega)^{n+1}\mathscr E_n$ at multiples of six. Consequently (1) equals $\mathscr E_{r+6}\mathscr E_s/(\mathscr E_r\mathscr E_{s+6})$ with all phases and factorials already removed. The conjugate factors give positivity, and $\mathscr E_n=1+O(2^{-n/2})$ follows from absolute convergence, for example by extracting $2^{-(n-6)/2}$ from each term of the absolutely convergent logarithmic tail.

## Disjoint support and exact gcd

Start with any finite exterior set to avoid. At step $i$ add all exterior primes dividing the numerators or denominators already selected. Use (6) with this finite $\mathcal T$ and increase $b\ge i$ until the new fraction is a unit at every such place. This terminates by (2) with the step's fixed $D$. One may also include all exterior primes up to $i$. The resulting fractions have the asserted pairwise disjoint exterior supports. As the steps grow, their study exponents still satisfy $v_p(r),v_p(s)\ge i$, and $s/r=n_b/m_b=L+O(p^{b+2})$ by (6), independently of the variable $D$. The preceding ordinary limit therefore holds throughout the selected sequence. Since $v_p(L)=1$, the valuations of its reduced numerators eventually equal $d_p$ at all study primes and its reduced denominators are prime to them. This proves (3).

Finally $d_p\ge2$ for each study prime. Hence the fractions eventually differ from $1$, while their real values tend to $1$ exponentially in the smaller weight. Their reduced denominators, and then also their reduced numerators, tend to infinity. The study contribution to the numerators is eventually fixed, and every earlier exterior support is excluded. This proves the assertion on new exterior prime divisors. The eventual gcd isolates the original central orders. A proof that infinitely many of those orders equal two remains necessary for the rank-two question.
