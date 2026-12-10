# R1764 — Removing the entire ordinary division orbit from the original tangent digit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-removing-the-entire-ordinary-division-orbit-from-the-original-tangent-digit.md)。以下保留全部证明正文。

# Removing the entire ordinary division orbit from the original tangent digit

On $E_1:y^2=x^3+1$ let $d=90$, $P=P_{225}(x^3)$ and $C=\sigma^d P$ in the reduced Néron frame. At a sufficiently large ordinary prime $q=\pi a$, with Frobenius $\pi$ at the selected place, put $H=\overline a=\pi+a\bmod q$. Bars over scalars in residue formulas denote native reduction. The original connected Euler factor uses the marked unit $\eta$, and $k_1=\eta/a$. Write $D_\omega=d/\omega$ and put
$$
       F=x^2y P_{225}'(x^3)=D_\omega P/6,\qquad C_F=\sigma^dF,\qquad
       \mathcal I C(z)=z^{-1}\int_0^z C(v)\,dv .
$$
The pole orders of $P,F$ at $O$ are $84,85$ respectively. Denote the cubically identified operator on the fixed degree-$90$ space by $\mathcal W_\pi=a^{-1}\operatorname{Tr}_{[a]}[\pi]^*$. In this orientation $\mathcal W_\pi C=\eta^{-1}C$, by the [opposite-ray Euler identity](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md).

For the full tame-trivial native tangent $m_\pi$ on the units one has
$$
 \boxed{\left(\overline{m_\pi/k_1}\right)^q
    =[z^{q-2}]\left\{-\overline\eta^{-1}(\zeta(z)-1/z)
        \mathcal I C(Hz/d)+\frac6{H^2}\mathcal W_\pi C_F(z)\right\}
           \pmod\pi .}                                                \tag{1}
$$
The coefficient of the actual old operator on $C_F$ is reduced at the same place. For the argument $H$ one may lift by the integer $\pi+a$. No study-prime torsion points or varying cyclic generators remain on the right. Only integral coefficients are used in its window.

## The full cyclic logarithm

Use the [residue-field formula for the tangent](../notes/2026-12-10-the-original-ordinary-tangent-digit-from-one-residue-field-division-polynomial.md). At each $U\ne O$ in $E_1[a]$ write $\Gamma=-qZ(U)$, $\gamma=\overline\Gamma$, $\Theta_U=\overline{a/D_\omega\psi_a(U)}$. One has $\gamma^q=H\gamma$ and $\Theta_U=\overline{s_a(U)^q}$ for the actual opposite marking. With $N=(q-1)/6$ and $Z=\gamma^6$, the zero-mean reduction $t$ of the logarithmic weight is represented by $\sum_{j=1}^{N-1}t_j Z^j$, where $Z^N=H$. Define $b_k=k![z^k](\zeta(z)-1/z)$. Its Fourier coefficients are exactly
$$
                t_j=H^k b_k/(q-1),\qquad k=q-2-6j.                   \tag{2}
$$

To see this, choose $r$ generating $\mathbf F_q^\times/\mu_6$ and write $J_r=D_\omega\log\psi_r$. The difference equation for $\Gamma$ and the explicit power basis give
$$
  t_j=-\frac{(L_r)_j}{r^{6j}-1},\qquad
  (L_r)_j=\frac{1}{(q-1)r^2 H}
                \sum_{U\ne O}J_r(U)\gamma(U)^{q-2-6j}.               \tag{3}
$$
Indeed $(L_r)_j$ is the average of $J_r/(r^2\gamma)$ times $Z^{-j}$ over the $q-1$ actual points.

For a lift of a nonzero torsion point $B$ put
$$
 S_B(z)=\exp(-\bar Bz/A_\Lambda)\sigma(B+z)/\sigma(B),\qquad
 A_\Lambda=\operatorname{area}(\Lambda)/\pi_{\mathbf R}.
$$
Its value is independent of the chosen lift. When $rB=O$ and $q\nmid r$, it is integral in a good formal parameter. In fact $(S_B/\sigma)^r$ is the rational function with divisor $r([-B]-[O])$ normalized to have leading coefficient one. Its Laurent unit at $O$ is integral on the good model: the horizontal zero section is disjoint from $O$, and the leading coefficient removes any vertical divisor of this rational function on the irreducible special fiber. Taking the $r$th root of the normalized Laurent unit preserves integrality. Ordinary sigma is integral in that parameter as well. The conversion to additive $z$ is integral through degrees less than $q$.

Take the coefficients in the shift variable $z$ of the rational differential in $V$
$$
                J_r(V)\,\frac{\psi_a(V+z)}{\psi_a(V)}\,\omega(V).
$$
Thus for $l\le q-2$ the quotient coefficient is $(D_\omega^l\psi_a)/(l!\psi_a)$ before taking residues. Its only possible poles after multiplication by $J_r$ are $E[a]\setminus\{O\}$, $E[r]\setminus\{O\}$ and $O$. At $U$ in the first set one has the characteristic-zero identity
$$
          \psi_a(U+z)/(D_\omega\psi_a(U))=(\sigma(az)/a) S_U(z)^{-q}.
$$
The linear logarithmic coefficient of $S_U$ is $Z(U)$; its derivatives of the logarithm of orders $2\le l\le q-1$ are $-D_\omega^{l-2}x(U)$, all integral. Thus $S_U^{-q}$ reduces to $\exp(\gamma z)$ in the truncated window. At the nonzero $r$-torsion points the quotient is $S_{aB}(az)/S_B(z)^q$. The denominator reduces to one in the stated range and the residue of $J_r\omega$ there is one.

For the origin use a good odd parameter $v$ with derivative one in the point variable. By the sigma ratio for $\psi_a$, the quotient contains the factor $(\sigma(V)/\sigma(V+z))^q$. Express sigma and addition in the good parameter. The factor reduces to one modulo $z^q$ over the Laurent field in $v$. The remaining factor is the quotient of sigma at $[a]V+[a]z$ by sigma at $[a]V$. Its denominator has a simple zero in $v$, with odd expansion starting $av$. Thus its coefficient of $v^{-1}$ is $\sigma(az)/a$ and the constant term in $v$ is $\sigma'(az)$. The latter assertion also follows before reduction from the linear term in the point variable in the numerator. Since $J_r(V)=(1-r^2)/v+O(v)$ and $\omega=(1+O(v^2))\,dv$, the residue is precisely $(1-r^2)\sigma'(az)$ in our window.

The residue theorem and the permutation $B\mapsto[a]B$ on $E[r]$ give
$$
 \frac{\sigma(az)}a\sum_{U\ne O}J_r(U)e^{\gamma(U)z}
       =(r^2-1)\sigma'(az)-\sum_{B\in E[r]\setminus\{O\}}S_B(az).
$$
On the complex torus there is the exact identity
$$
     (r^2-1)\zeta(v)-\sum_{B\in E[r]\setminus\{O\}}S_B(v)/\sigma(v)
            =r^2\zeta(v)-r\zeta(v/r).
$$
At $\lambda\in\Lambda$ the residues of $S_B/\sigma$ are the Weil characters of $\lambda\bmod r\Lambda$. The sum over all nontrivial characters is $r^2-1$ on $r\Lambda$ and $-1$ on its complement in $\Lambda$. This proves equality of polar parts. Under translation by $r\lambda$ both sides gain $(r^2-1)r\bar\lambda/A_\Lambda$; the elliptic difference is constant and is odd, hence zero. Division by $\sigma(az)/a$ in the previous truncated identity gives
$$
        \sum_{U\ne O}J_r(U)\gamma(U)^k=H^{k+1}(r^2-r^{1-k})b_k
        \quad (k=q-2-6j,\ 1\le j<N).                                \tag{4}
$$
Here $5\le k\le q-8$, so the division costs no needed precision. Since $r^2-r^{1-k}=r^2(1-r^{6j})$ in the residue field, the whole varying denominator of (3) cancels. This proves (2).

In particular $b_5=5!/35=24/7$, so $t$ has exact degree $N-1$ in $Z$ for all sufficiently large $q$. Every $b_{6i-1}$ is nonzero in characteristic zero by the recurrence for $\wp$ in the [Frobenius trace polynomials](../notes/2026-12-10-the-trace-polynomials-and-the-first-witt-coefficient-of-the-ordinary-division-kernel.md). The same source's parameter bounds for $\zeta(z(w))$, $w(z)$ and $k!$ bound the logarithms of its numerator and denominator by $O(k\log(k+2))$. For $Y\le q\le2Y$ at most $O(K^2\log(2K)/\log Y)$ primes can therefore divide any nonzero numerator with $5\le k\le K$, $k\equiv5\bmod6$, $K<Y-7$. This follows by taking the product of those numerators. The needed $b_k$ are integral at the primes where they occur by the same ordinary window. Thus all upper modes with $k\le Y^{1/2-\varepsilon}$ are simultaneously nonzero for a relative-density-one set of ordinary primes. The native scalar still takes their weighted sum.

## Returning every marked moment to the old theta space

For $f=P,F$ put $C_f=\sigma^d f$ and $M_k(f)=\sum_{U\ne O}\Theta_U^d f(U)^q\gamma(U)^k$. Then
$$
        M_k(f)=H(-H/d)^k\,\overline{(\mathcal W_\pi C_f)^{(k)}(0)}
                        \qquad(0\le k\le q-1).                        \tag{5}
$$
Indeed the unnormalized target in its rational frame is
$$
 \widetilde f(Q)=\operatorname{Tr}_{[a]}((\psi_\pi/\psi_a)^d f\circ[\pi])(Q),
 \qquad \sigma^d\widetilde f=a\mathcal W_\pi C_f .
$$
Evaluate its germ at $Q=[a]z$. The summand with $U=O$ is precisely $C_f(\pi z)$ in the sigma frame. It vanishes on reduction through degree $q-1$: $C_f$ is integral in that additive window, as follows by first using $w=x^{-1/2}$ and its integral inverse in this range, and $C_f$ vanishes to order at least five. For the other summands the exact expression is
$$
   \left(\frac a{D_\omega\psi_a(U)}\right)^d S_U(z)^{dq}
                     \psi_\pi(U+z)^d f([\pi](U+z)).
$$
The reduction of $\psi_\pi$ away from $O$ is a nonzero constant $\kappa$, since $[\pi]$ reduces to Frobenius. To check the scalar, evaluate at nonzero $\delta$-torsion. The marked endpoint computation for the multiplier $\pi$ gives a sixth root of unity times $2^{(q-1)/3}$. Its reduction is in $\mu_6$, hence $\kappa^d=1$. This value also rules out any vertical factor. The last factor reduces to $f(U)^q$ through $z^{q-1}$ because $f$ has rational coefficients and $[\pi]$ reduces to the actual Frobenius. The middle logarithmic factor $S_U^{dq}$ reduces to $\exp(-d\gamma(U)z)$ through the same degree by the expansion used in (4). Comparing Taylor coefficients proves (5). In particular $\gamma^{q-1}=H$ and $M_0(P)=0$ imply $C^{(q-1)}(0)\equiv0\bmod\pi$.

The first residue of the original tangent, raised to the $q$th power, is
$$
    \left(\overline{m_\pi/k_1}\right)^q
       =\sum_{j=1}^{N-1} t_j H^{6j} M_{6j}(P)
                          -\frac{M_{q-2}(F)}{15H^2}.
$$
This is the full marked formula, since $1/\gamma^q=\gamma^{q-2}/H^2$. Insert (2) and (5). The sum becomes $\overline\eta^{-1}(q-1)^{-1}\sum_{n=6j} b_{q-2-n}(H/d)^n C^{(n)}(0)$. For $n+k=q-2$, $6\mid n$, Wilson's theorem and $\binom{q-2}{n}=(-1)^n(n+1)\bmod q$ give $n!k!=1/(n+1)\bmod q$. As $C(0)=0$ and only multiples of six occur in $C$, this is exactly the first term of (1). The other term uses $(-H/d)^{q-2}=-d/H$, giving the displayed $6/H^2$.

On the fixed ray $\pi\equiv a\equiv1\bmod 2d$, the marked operator commutes with the translations and modulations of the full degree-$d$ Heisenberg representation: the isogenies act identically on the rigidified $2d$-level structure. Hence it acts by one scalar, determined on $C$ as $\eta^{-1}$. Such ordinary primes have positive density, for instance by splitting in the fixed old division field. Since $6C_F=C'-d\zeta C$ and $[z^{q-1}]C=0\bmod\pi$ by (5), formula (1) simplifies to
$$
 \overline\eta\,\left(\overline{m_\pi/k_1}\right)^q
    =-[z^{q-2}](\zeta(z)-1/z)
           \left(\mathcal I C(Hz/d)+\frac d{H^2}C(z)\right).          \tag{6}
$$
This has only the original section. If $c_n=[z^n]C$, the same expression is $c_{q-1}/q\bmod q$. In fact the marked all-ball $n$th moment is $\Omega^n n!c_n$ with the common ordinary logarithm scale $\Omega$. On the units $x^{q-1}\equiv1+(q-1)\log\langle x\rangle\bmod q^2$, the total unit mass is zero, and the nonunits contribute zero modulo $q^2$ to this positive moment. Hence $m_\pi\equiv-\bar\Omega^{\,q-1}C^{(q-1)}(0)/q$. The markings identify the multiplicative invariant derivative with $\bar\Omega D_\omega$. Taking restricted $q$th powers and using $D_\omega^q=H D_\omega$ gives $\bar\Omega^{q-1}=H^{-1}$. Now use $k_1=\eta/a$, $q\mid c_{q-1}$ and Wilson's theorem. This proves the actual second-precision congruence
$$
 \frac{c_{q-1}}q\equiv-[z^{q-2}](\zeta(z)-1/z)
           \left(\mathcal I C(Hz/d)+\frac d{H^2}C(z)\right)\pmod q . \tag{7}
$$
Its right side uses only lower integral Taylor coefficients. A nonzero value tests the original native tangent at this prime. The nonvanishing of this signed coefficient for infinitely many ordinary primes remains to be established.
