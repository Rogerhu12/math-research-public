# Three fixed unit translates and the exact tame depth of the native middle-annulus trace

Let $p=\pi\bar\pi$ be a sufficiently large ordinary prime. Write $\alpha=\pi/\bar\pi$, $z_*^2=\alpha^{-1}$, and retain the actual evaluation $H_p$, native integral $I_{\log}$, measure $\nu$, moments $I_n$ and Weyl normalization $\kappa$ from [the middle-annulus trace](2026-12-10-the-middle-annulus-trace-of-the-native-tangent-in-unramified-tame-samples.md). For any positive integer $k\equiv6\bmod(p-1)$ with $p\nmid k$ and any $v\in\mathbf Z_p^\times$ put
$$
                    A_k(v)=\frac1k\sum_{\omega^k=1}H_p(v\omega z_*).
$$
All the roots used here are tame. The following exact valuation holds, with $v_p(0)=+\infty$:
$$
           \min_{v\in\{1,2,3\}}v_p A_k(v)
                         =\min\{v_p I_{\log},\,k/2\}.                 \tag{1}
$$
More generally, of the $(p-1)/6$ possible sixth-power residues $\bar v^6$, at least $(p-1)/6-2$ give exactly the right side of (1), for **every** lift of that residue. If $v_p I_{\log}<k/2$, every unit $v$ gives equality.

Indeed use the Laurent expansion on $1<|z|_p<p$ with $z=v\omega z_*$. Orthogonality of all $k$th roots gives the constant $-I_{\log}$ and the other terms
$$
      \sum_{r\ge1}\frac{\alpha^{kr/2}}{kr}
       \big(\Omega^{kr}I_{-kr}v^{-kr}+\kappa D^{kr}C(0)v^{kr}\big).
                                                                    \tag{2}
$$
The Igusa period is a unit. Both $I_{-kr}$ and $D^{kr}C(0)$ are integral, the latter by the positive moment interpolation and the connected Euler unit at positive weights. All $r\ge2$ terms have valuation strictly greater than $k/2$ since $k(r-1)/2>v_p r$. Crucially the coefficient $\kappa D^k C(0)$ for $r=1$ is a unit. The unit-ball $k$th power equals the sixth power modulo $p$, and $I_6\bmod p=35\cdot6!\,\Omega^6$ comes from the first term of the original $E_{225}$ section. The exact Euler identity gives $I_k=(1-\kappa\alpha^k)\Omega^k D^k C(0)$. This choice of $k$ preserves the native constant term while guaranteeing one nonzero coefficient at the first visible nonconstant frequency.

If $v_p I_{\log}\ge k/2$, divide the sum by $\alpha^{k/2}/k$ and reduce. With $Y=\bar v^6$ the reduction has the form
$$
                         aY+c+bY^{-1},
$$
where $a=\overline{\kappa D^k C(0)}\ne0$, $b=\overline{\Omega^k I_{-k}}$ and $c=\overline{-k\alpha^{-k/2}I_{\log}}$. Thus at most two nonzero residues $Y$ can cancel the first term. The three fixed integers $1,2,3$ have distinct sixth powers modulo all primes outside the finite set dividing their pairwise differences. This proves (1), including the case of equal valuations. If the constant has lower valuation than $k/2$, it dominates (2) independently of $v$.

There is a sequence giving arbitrarily high precision at fixed $p$ with explicitly controlled local fields. For $j\equiv1\bmod (p-1)/6$ choose
$$
                   k=6\,\frac{p^j-1}{p-1}.
$$
It satisfies $k\equiv6\bmod(p-1)$ and divides $p^j-1$. Each $H_p(v\omega z_*)$ for $v=1,2,3$ belongs to the unramified extension of $\mathbf Q_p$ of degree $j$: it belongs to $\mathbf Q_p(\omega,z_*)$ by local equivariance, and evenness fixes the sign of the ramified square root. Each average belongs to $\mathbf Q_p$ by Galois invariance. The global algebraic input points have heights at most $(\log p)/4+\log3$, independent of $j$. Their values are local periods. Formula (1) gives exact truncated precision for the original tangent from these three averages. At a zero tangent the minimum grows as $k/2$ at every depth, with the stated bound on exceptional unit residues. At a nonzero tangent all averages eventually have its fixed valuation after the original $\log_p(1+p)$ normalization is restored. No distribution assumption on the unknown negative sixth-power moment is involved.
