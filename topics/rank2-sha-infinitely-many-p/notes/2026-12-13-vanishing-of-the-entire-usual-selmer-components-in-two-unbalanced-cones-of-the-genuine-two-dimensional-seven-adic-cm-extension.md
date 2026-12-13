# Vanishing of the entire usual Selmer components in two unbalanced cones of the genuine two-dimensional seven-adic CM extension

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $7=\lambda\bar\lambda$, and let $K_\infty^{(2)}$ be the compositum of the two one-sided $\mathbf Z_7$-extensions of $K$. Label a finite character $\phi=(\phi_1,\phi_2)$ by the exact orders $7^n,7^m$ of its two components. Fix any function $f:\mathbf Z_{\ge1}\to\mathbf R$ tending to infinity. In the two cones
$$
  \max(n,m)\ \ge\ 2\min(n,m)+f(\min(n,m)),\qquad \min(n,m)\ge1,    \tag{1}
$$
there is a finite, characteristic-zero-defined set of exceptions $\mathcal Z$. For a set of relative natural density one among rational study primes $p$ split in $K$, every character in (1) outside $\mathcal Z$ has zero usual $p^\infty$-Selmer component at every finite layer containing it. The character component is taken over the integers of the unramified study extension containing its values. The exceptional set can be taken to consist of the actual zeros of the two central CM values, including inverses according to the Hom convention. The [one-sided theorem](2026-12-13-one-fixed-layer-supports-the-entire-usual-selmer-group-in-two-one-sided-seven-adic-towers-for-density-one-of-the-ordinary-study-primes.md) treats the axes.

The proof gives an all-$p$ analytic estimate before the density exhaustion. Away from a fixed finite set of bad primes for the old data, let $c=v_7(p^6-1)$, $N=\max(n,m)$ and $M=\min(n,m)$. For an absolute constant $d$ depending only on the old data, every smoothed primitive central value for the above characters is a study-prime unit when
$$
             N+1>\max(M,c)+M+c+\log_7 d+2.                             \tag{2}
$$
The two growing conductor coordinates occur in the same Fourier coefficient. For comparison, the two-variable result of Kundu and Lei obtains a Zariski-dense set of characters of fixed valuation under its hypotheses. [D. Kundu and A. Lei, *Non-vanishing modulo $p$ of Hecke $L$-values over imaginary quadratic fields*](https://arxiv.org/abs/2302.13751).

## Finite Fourier table

It suffices to take $n\ge m$. Put $D_i=(1+7\mathbf Z_7)/(1+7^{i+1}\mathbf Z_7)$, and let $T_1,T_2$ be primitive division points of orders $\lambda^{n+1},\bar\lambda^{m+1}$. The old points are $V^\sigma$, with $V$ primitive of a fixed old modulus $\mathfrak g$ divisible by the conductor and coprime to 7. The orbit supplies representatives of the old primitive points modulo $\mu_K$. Write $H=\partial\log\gamma_u$ for a fixed integral smoothing element of norm greater than one, prime to $6\mathfrak g7$ and congruent to one modulo the old conductor. The table on $D_n\times D_m$ is
$$
 F(a,b)=\sum_{\epsilon,\delta\in\mu_6}\sum_\sigma
                  H([\epsilon a]T_1+[\delta b]T_2+V^\sigma).           \tag{3}
$$
Fix identifications at both factors with $\mathbf Z_7$. In particular $[\delta b]$ on $T_2$ uses the embedding at $\bar\lambda$ and $[\epsilon a]$ on $T_1$ uses the embedding at $\lambda$. Both tame groups are the images of actual CM automorphisms.

The $\phi$-Fourier coefficient in (3) equals the smoothed imprimitive algebraic central value up to units at the permitted study primes. To see the change from Lamplugh's one-prime Theorem 6.5, take a generator $t$ of $\mathfrak g\lambda^{n+1}\bar\lambda^{m+1}$ and $\rho=\Omega/t$. In the partial $L$-series each ideal with a given ray class is represented exactly once by a generator in the corresponding residue class modulo $(t)$, as in his Theorem 6.2. The partial central value is $\rho E_1^*(\psi(\mathfrak b)\rho)$ in the same convention. The log-derivative distribution identity of Theorem 6.3 gives the factor $N(u)-u\phi(\operatorname{Art}(u))$. By the Chinese remainder theorem the full primitive orbit is the old section times the two independently varying unit groups on $T_1,T_2$. Tracing the two tame parts and the old section gives (3). The remaining factors come from $(t)$ and roots of unity and are study units. All points avoid the poles because their large division components are nonzero and the old and smoothing orders are prime to 7. [J. Lamplugh, §§6.3 and 7](https://doi.org/10.1112/jlms/jdv004).

Suppose its Fourier coefficient vanishes at a marked split study prime. Frobenius fixes the old orbit sum, acts by independent unit scalars on the two division lines, and acts on $\phi$ by $p$-th power. Thus all coefficients at $\phi^v$ for $v\equiv1\bmod7^c$ vanish as well. Put $L=\ker(\phi:D_n\times D_m\to\mu_{7^n})$. Its projection to $D_m$ is an isomorphism, since $\phi_1:D_n\to\mu_{7^n}$ is faithful. Every $h=(h_1,h_2)\in L$ has $h_1\equiv1\bmod7^{n+1-m}$. On $(D_n\times D_m)/L$ apply the projection for the primitive restriction to its order-$7^c$ subgroup. In the range (2) this subgroup can be parametrized in the first coordinate by $1+7^{n+1-c}t$, $t\bmod7^c$, with addition on $t$. For a suitable primitive $\xi\in\mu_{7^c}$ we obtain
$$
 \sum_{h\in L}\sum_{t\bmod7^c}\xi^t
       F(jh_1(1+7^{n+1-c}t),h_2)=0 \quad(j\in D_n).                 \tag{4}
$$

For $j\equiv1\bmod7^{\max(m,c)}$ define
$$
 w_{h,t}=h_1(1+7^{n+1-c}t),\qquad S_{h,t}=[w_{h,t}-1]T_1.
$$
Since $w_{h,t}-1$ is divisible by $7^{n+1-\max(m,c)}$, one has $[jw_{h,t}]T_1=[j]T_1+S_{h,t}$. The left side of (4) on this set is the value at $Z=[j]T_1$ of a single rational function on $E$,
$$
  \sum_{h,t,\epsilon,\delta,\sigma}\xi^t
          H([\epsilon]Z+[\epsilon]S_{h,t}+[\delta h_2]T_2+V^\sigma). \tag{5}
$$
Its polar degree is at most $d\,7^{m+c}$ for fixed $d$. It has a pole after good reduction. Indeed choose a pole coming from a nonzero $u$-division point of $H$. In the decomposition into prime-to-7, $\lambda$-primary and $\bar\lambda$-primary coordinates, the old $\mathfrak g$-coordinate of the pole determines $(\epsilon,\sigma)$, since the $V^\sigma$ are a section of the unit orbits. With $\epsilon$ known the $\bar\lambda$-coordinate determines $\delta$ and $h_2$ by the tame and wild decomposition, hence determines $h$ uniquely. The $\lambda$-coordinate now distinguishes all $t$, since different $t$ give different $S_{h,t}$ for fixed $h$. The remaining smoothing coordinate identifies the particular pole of $H$. The orders of all torsion points used in this calculation are prime to $p$, so all the separations persist after reduction. Its residue coefficient is nonzero. But (4) supplies $7^{n+1-\max(m,c)}$ distinct zeros of (5), in contradiction with (2). This proves the estimate. Exchanging the two marked primes gives the other cone.

## Density and the usual Selmer group

For any fixed $C$, (2) fails on only finitely many pairs in (1) when $c\le C$. If $\min(n,m)\ge C$, this follows from $f(s)\to\infty$; for each of the remaining finitely many smaller coordinates (2) holds as the larger coordinate tends to infinity. Applying (2) at one permissible study prime therefore makes the characteristic-zero zero set finite on (1). The smoothing factor cannot vanish in characteristic zero since $|N(u)/u|>1$. At the finitely many remaining pairs for a chosen $C$, nonzero algebraic values are units away from a finite set of rational primes. Thus every genuine character outside the fixed zero set has a study unit simultaneously throughout (1), apart from finitely many exclusions on $c\le C$.

For the arithmetic comparison use the arbitrary finite abelian base $K_0$ in Lamplugh §7.1, here the compositum of the finite one-sided layers. Its degree is a power of 7, it is unramified at $p$, and the residue degrees above $p$ are powers of 7. As in the one-sided proof, the anomalous possibilities on $c\le C$ have density zero by $p\mid a_p(E)^{7^C}-1$. Choosing the second smoother congruent to one at the full finite conductor with $N(u')-u'$ a study unit proves integrality of the unsmoothed imprimitive value and meets the elliptic unit congruence of §7.3. Theorem 7.7 for $k=1$, Theorem 7.1 and the absence of finite submodules then kill the full $\phi\theta_{\mathfrak p}$ component of the one-place ramified class module over $K_0(E[\mathfrak p^\infty])$. In the Hom description of Theorem 7.11 only the indicated tame study component contributes. The usual Selmer group injects into the modified group, and passage to Hom inverts the auxiliary character. Taking both study places and both orientations costs only a finite union of exceptional sets. Prime-to-$p$ descent identifies components over larger layers. Finally let $C\to\infty$, since $c>C$ occupies relative density $7^{-C}$ among the split study primes. The trivial character, on which the original rank-two Selmer group lies, is outside (1).
