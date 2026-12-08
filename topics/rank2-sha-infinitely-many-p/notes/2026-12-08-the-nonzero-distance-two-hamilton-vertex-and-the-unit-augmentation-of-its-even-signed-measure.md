# A nonzero value at the distance-two Hamilton vertex and the unit augmentation of its even signed measure

Take the fixed Hamilton vector $f$ for the pair $E_{225},E_{400}$ in the transfer of $E_{300}$. Its global finite test is $\Omega=\eta_{3/4}$, $E_d$ has short equation $y^2=x^3+d$, and $K=\mathbf Q(\sqrt{-3})$. Write $u_\#=P_{\Omega^\#} f_2$, $\Omega^\#=\Omega(\chi_5\circ N_{K/\mathbf Q})$, where $\chi_5$ is the quadratic character of conductor five. Here $f_2$ is obtained by applying $(2+3b)^{-2}$ at the three old primes $2,3,5$ and keeping the good spherical lines, with $b^2=-2$, $b\delta=-\delta b$. We use the exact finite test decomposition from [the six Hamilton translates](2026-12-08-the-six-translates-on-the-hamilton-apartment-and-the-complete-even-and-odd-angular-tests.md). With unit Haar idempotents its coefficient on the original line is $1/4$. Its other contributing component $u_\#$ is nonzero. Both vectors are fixed independently of the study prime.

For all sufficiently large inert $p$, in a fixed algebraic normalization, one has
$$
       f_2(o)=u_\#(o)\ne0,\qquad
       \Theta_{f_2}^-(0)=\Theta_{u_\#}^-(0)=(p+1)u_\#(o)
               \in\mathcal O^\times.                                  \tag{1}
$$
The signed measure uses the full tame sum in the same boundary normalization on each line. On the positive-density ray of the Hamilton construction with $h=b\pi$, $N\pi=p$, $\pi\equiv3-b$ to the prescribed old precision, this gives the actual value $f(h_p^2 o)=u_\#(o)$ on one specified depth-two vertex of the *original* class function, with a common nonzero value for all these primes. The unit in (1) supplies the complete contribution of the even reference at augmentation.

## The second central value

The primitive factors of $\vartheta\Omega^\#,\vartheta/\Omega^\#$, $\vartheta=\theta_{300}$, are the quadratic twists by $5$ of $E_{225}$ and $E_{400}$. They are $E_{28125}$ and $E_{50000}$. The former has strictly positive central value by [the four-curve genus-factor certificate](2026-12-08-one-specified-genus-factor-for-both-physical-derivatives-and-four-certified-companion-values.md). For the second curve the integral substitution $x=4X$, $y=8Y+4$ gives $Y^2+Y=X^3+781$. Tate reduction in the [verification script](../scripts/certify_hamilton_even_companion.py) gives minimal coefficients $[0,0,1,0,781]$, conductor $675$ and root number $+1$. The exact positive modular symbol of this curve evaluated on the path $[\infty,0]$ equals $1$. The defining normalization of this symbol identifies its value on $[0]-[\infty]$ with $L(E,1)/\Omega_E^+$, for $\Omega_E^+$ the positive real period of the Néron differential. In particular this proves exact nonvanishing over $\mathbf Q$. [PARI's modular-symbol normalization, entry msfromell](https://pari.math.u-bordeaux.fr/dochtml/html/Modular_symbols.html#msfromell).

An independent interval check uses the primitive weight-two functional equation. Write $c=2\pi/\sqrt{675}$ and $q=e^{-c}$. Splitting the Mellin integral at the symmetric point and using the positive root number gives
$$
       L(E_{50000},1)=2\sum_{n=1}^{350}\frac{a_n}{n}q^n+R,\qquad
       |R|\le \frac{4q^{351}}{1-q}.
$$
The two equal halves are included. The bound follows from $|a_n|\le d(n)\sqrt n\le2n$ including the bad Euler coefficients. The 350 coefficients are the exact integers of the minimal curve. The program encloses $\pi$ by rational Machin bounds and $\sqrt{675}$ by integer square roots. Its negative exponential uses outward rational bounds from the [pinned interval kernel](../scripts/certify_a102_actual_conductor.py). In particular the geometric majorant uses a lower bound on $c$ in both exponential evaluations. The certified absolute tail is at most $0.0000000000000000000000000000000000025384$, and the final enclosure is
$$
     1.386098212083\ \le L(E_{50000},1)\le\ 1.386098212084 .
$$

The [Actions run and complete job](https://github.com/Rogerhu12/math-research-public/actions/runs/48132369129/job/147711658781) completed at commit `e14c31e4a741f0782c2b762d3727748769db010a`. Its verification digests are:

| Object | SHA-256 |
| --- | --- |
| Verification program | `632b494e739e5bb91fbe4dcfa0090c7432378523e5fc137e43e123e39e4d39ac` |
| Interval kernel | `7f30297fea7bad31bd074db35c5fc97852fbb4dcfa69ba1a4591c64d11d4f1c5` |
| 350 coefficients in increasing index | `46ca5703265f364c6757db27cadab5e86d148fd660e6a7c8e0696a84a750bfc9` |
| Complete output JSON | `128801633e3e1885709fdc717e5893262658b49546cca2472083a51b8e294eae` |

## Recovering the full root and its augmentation

Consider the global period of the fixed vector $u_\#$ against $\Omega^\#$ on $K^\times \mathbf A_{\mathbf Q}^\times\backslash\mathbf A_K^\times$. Every finite idele of $K$ becomes a unit idele after multiplication by a principal element since $h_K=1$. In this representative the spherical components are fixed at the good places, and the old unit components act on $u_\#$ by the inverse testing character. The archimedean line is the constant line. The two full global characters are trivial on the principal element used to reduce the ideal class (including the ramified-uniformizer sign), so the integrand equals $u_\#(o)$ throughout the torus quotient, up to the single fixed choice of vector/character convention. Hence the period is its nonzero volume times $u_\#(o)$.

At the three nonsplit old places the matching torus is compact modulo the center. Integration of the Hermitian matrix coefficient of its full eigenvector against the matching character gives its positive squared norm times the torus volume. This applies to the actual projected vector at 5 and the opposite-sign vector at 3, both nonzero by the old decomposition. At the other finite places the unramified newvector has nonzero normalized local toric integral, and the constant infinite type also has nonzero pairing. The explicit Waldspurger formula consequently gives a nonzero period, since both primitive central factors just identified are nonzero. Applying the same formula to $f$ uses $L(E_{225},1)=0$ and gives $f(o)=0$. The complete old decomposition for the root evaluation is $f_2(o)=f(o)/4+u_\#(o)$, proving the first part of (1). This evaluation is a fixed nonzero algebraic number from a finite class table with fixed algebraic old projectors. Its valuation is zero at every place over sufficiently large rational primes. [Cai–Shu–Tian, §2 and Theorem 1.9](https://arxiv.org/pdf/1408.1733).

For the signed normalization take $\alpha^2=-p$ and the stabilized shadow masses $\alpha^{-m}(v(x)-\alpha^{-1}v(\widehat x))$ at depth $m$. Their sum on the first sphere for $v=f_2$ or $u_\#$ is $\alpha^{-1}T_pv(o)-(p+1)\alpha^{-2}v(o)=(p+1)v(o)/p$. Both vectors are supported on the even norm genus. Their two stabilizations have identical distributions, giving $\Theta_{\alpha,v}=\log_p^+(1+T)\Theta_v^-$ with $\log_p^+(1)=1/p$. Thus the bounded integral signed series has constant term $(p+1)v(o)$, proving its unit property. Torus probability in place of the full tame sum changes the common normalization by the corresponding $p$-unit. [Signed decomposition, Definition 4.6 and Proposition 4.7](https://arxiv.org/pdf/2408.13932).

Along the specified rational ray the finite components of $h^{-2}$ away from $p$ act just as the defining fixed translate. Rational left invariance therefore gives $f_2(o)=f(h_p^2o)$. The two eigenvalues of $h_p$ on its split apartment have valuations zero and one, and the apartment contains $o$, so this vertex is at distance exactly two. For the logarithm one still has the full decomposition $M_2=M_0/4+M_{u_\#}$. The unit augmentation supplies no value for $M_{u_\#}$, and the original even derivative requires the difference $4(M_2-M_{u_\#})$.

