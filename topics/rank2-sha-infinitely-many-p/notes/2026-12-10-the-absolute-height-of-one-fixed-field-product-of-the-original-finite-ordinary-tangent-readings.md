# The absolute height of one fixed-field product of the original finite ordinary tangent readings

Let $q=\pi a$ be a sufficiently large ordinary split prime, $K=\mathbf Q(\sqrt{-3})$, $g=1+q$, $N=q^s$ and $D=q^{s-1}$, with $s\ge2$. Keep the true single-section sum [whose opposite denominator is known](2026-12-10-the-exact-opposite-prime-denominator-of-the-single-original-ordinary-tangent-approximation.md). For $u\in(\mathbf Z/D)^\times$ use the generator $g^u$ and write $A_{s,u}$ for that sum. Its coefficients on units are the least nonnegative representatives of $u^{-1}\ell(x)\bmod D$, where $\ell(x)=\log\langle x\rangle/\log g$. Its coefficient on nonunits is zero. Choose a fixed old field over $K$ containing the normalization, and let $L_s$ contain that field and the $a^s$-division line. Define
$$
 Z_{q,s}=\operatorname{N}_{L_s/K}
        \left(\prod_{u\in(\mathbf Z/D)^\times} \frac{A_{s,u}}D\right),
 \qquad T_s=[L_s:K]\varphi(D).
$$
Enlarging $L_s$ raises both the product and its degree normalization by the same power. This norm is taken to the imaginary quadratic field, so the two study places remain distinct.

Let $m_\pi$ be the actual native tangent at $\pi$. Let $\mu,\lambda$ be the content valuation and the residual Weierstrass degree of the nonzero opposite unit Mellin series in the preceding source. For $\lambda\ge2$ set $w=\lambda-1+\lceil(\lambda-1)/(q-1)\rceil$. For $D>w$ the product is nonzero, and its absolute logarithmic Weil height satisfies
$$
 \begin{split}
 b_{q,s}\ \le\ \frac{h(Z_{q,s})}{T_s}
     &\le b_{q,s}+\tfrac12\log(1+C_1q)+C_2,\\
 b_{q,s}&=\frac{\log q}{2}
   \left[(s-1-v_\pi(m_\pi))_+
                    +(s-\mu-w/D)_+\right].                            \tag{1}
 \end{split}
$$
The constants are absolute for the fixed physical section, in particular independent of the prime and the depth. A vanishing $m_\pi$ contributes zero in its positive-part expression. When $\lambda=1$, the same bounds hold with $w=0$ at all depths with $\sum_{e=0}^{s-2}\kappa_a^e\not\equiv0\bmod q$. This gives infinitely many depths. Thus for each fixed prime the limit of $h(Z_{q,s})/(T_s s\log q)$ is $1$ if $m_\pi\ne0$ and $1/2$ if $m_\pi=0$, through all the indicated depths.

## The two finite valuations survive in the norm

The true ordinary section is rational in its fixed reduced frame, up to its specified fixed scalar. Over the old field the primitive $a^s$-point is acted on by the full unit group modulo $q^s$ (already by inertia at $a$). Over any old embedding the masses are the same marked conjugate mass vector, with a scalar reindexing and the fixed old normalization. For the rational $C=\sigma^{90}P_{225}(x^3)$ any change of Igusa generator acts by a unit on the argument. A principal logarithm then acquires a constant which is killed by the zero unit mass. In particular for every conjugate over $K$ the negative valuation at $\pi$ of $A_{s,u}/D$ equals $(s-1-v_\pi(m_\pi))_+$. If the latter is positive all the valuations have the same negative sign and the same size. Otherwise all are integral.

At $a$ the transformation from $g$ to $g^u$ multiplies the logarithmic coordinate by a unit. The opposite Mellin series undergoes the substitution $(1+Y)^{u^{-1}}-1$, which preserves $\mu,\lambda$. In the proof by base-$q$ digits, replacing $g^z$ by $g^{uz}$ multiplies the leading digit coefficients by the nonzero residue of $u$ to the corresponding digit sums, so the first surviving degree is unchanged. Equivalently, the operator $\sigma^u-1$ equals $(\sigma-1)$ times a unit power series in $\sigma-1$. Thus formula (1) of the preceding source applies to every orientation and conjugate. Their common valuation at $a$ after division by $D$ is $\mu-s+w/D$; in the stated case $\lambda=1$ it is $\mu-s$. The geometric sum specifying the depths does not depend on $u$. Conjugating the primitive division generator only introduces a unit reindexing inside that formula. These exact valuations also give nonvanishing. It follows that the two normalized negative valuations in (1) persist under multiplication and the norm. Each has weight $\log q/2$ in the absolute height on $K$.

At every remaining place the integer coefficients of $A_{s,u}$ add no denominators. The model norm of the physical holomorphic section at prime-to-residue-characteristic torsion is integral away from a fixed old set. At the old places one fixed scalar bounds it, by potential good reduction and the rigidified line bundle. The factor $\eta_{\pi,C}^s/a^s$ is a unit outside the study prime. The exterior finite height of the product divided by $T_s$ is therefore at most a fixed $C_2$. See [the connected and opposite torsion evaluations, final section](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md).

## Removing the depth from the archimedean error

At a complex embedding the same torsion evaluation yields $|m_j|\le C/\sqrt N$ for the additive masses $m_j$, uniformly at every old embedding. Put $E_i=\sum_{\epsilon\in\mu_{q-1}}m_{\epsilon g^i}$ for $i\in\mathbf Z/D$. Then $\sum_i E_i=0$ and $\sum_i|E_i|^2\le (q-1)C^2$. The conjugates over the old field sample all cyclic shifts $i\mapsto i+r$ uniformly. The extra tame reindexing permutes the finite sum defining $E_i$.

Let $a_u(i)=[u^{-1}i]_D/D$, with the least nonnegative residue, and use the unnormalized Fourier transform on $\mathbf Z/D$. The coefficient at a nontrivial character $\chi$ has modulus $|1-\chi(u)|^{-1}$, by summing an arithmetic progression. If $\chi$ has order $f=q^l>1$, averaging its squared modulus over $u$ gives exactly
$$
    \frac1{\varphi(f)}\sum_{\zeta\ {\rm primitive\ of\ order}\ f}
                       |1-\zeta|^{-2}
           =\frac{f(1+1/q)}{12}.                                      \tag{2}
$$
Indeed the sum over all nonidentity $f$th roots is $(f^2-1)/12$, by twice logarithmically differentiating $(X^f-1)/(X-1)$ at $1$ and using $|1-\zeta|^{-2}=-\zeta/(1-\zeta)^2$. Subtracting the corresponding sum for $f/q$ proves (2).

Parseval for the shifts supplies a factor $D^{-2}$ on the squared coefficient sum. Since the trivial character of $E$ vanishes, (2) gives
$$
 \frac1{D\varphi(D)}
     \sum_{r\bmod D}\sum_{u\in(\mathbf Z/D)^\times}
       \left|\sum_i a_u(i)E_{i+r}\right|^2
 \ \le\ \frac{1+1/q}{12}\sum_i|E_i|^2
 \ \le\ \frac{C^2(q-1/q)}{12}.                                       \tag{3}
$$
The quantities inside the absolute value are exactly the conjugates of $A_{s,u}/D$. Applying $\log^+|z|\le\frac12\log(1+|z|^2)$, and then concavity of $\log$, bounds the positive logarithm of the norm divided by $T_s$ by $\frac12\log(1+C_1q)$. This proves (1), including its lower bound since the two known finite negative valuations alone contribute $b_{q,s}$.

One may instead use a single compatible generator $g^u$ through all depths for almost every $u\in\mathbf Z_q^\times$. At depth $s$ let $H_s(u)$ be the archimedean part of $h(A_{s,u}/D)$. Jensen applied over the embeddings gives $\mathbf E_u e^{2H_s(u)}\le1+C_1q$. For any $\delta>0$ the proportion with $H_s(u)>\frac12\log(1+C_1q)+(\frac12+\delta)\log(s+1)$ is at most $(s+1)^{-1-2\delta}$. Summability gives the asserted compatible choice and the same two limiting slopes. The fixed-field product in (1) requires no choice of a generator. The strict separation in these height slopes tests $m_\pi$ individually; to obtain the desired infinitude one still needs the larger slope for infinitely many study primes.