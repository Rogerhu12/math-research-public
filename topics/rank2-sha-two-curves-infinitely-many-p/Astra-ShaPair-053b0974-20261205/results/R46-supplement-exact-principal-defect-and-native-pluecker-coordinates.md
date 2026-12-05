# R46 supplement: the exact principal defect and a native Plücker coordinate at every depth

**已证明的中间结论。** This gives exact local information for the original functions, not cross-prime nonvanishing. Sources are [R43 integral measures](R43-supplement-the-original-integral-sigma-measures-and-signed-moments.md), [R45 original annuli](R45-original-annular-measures-and-integral-entire-dilation-primitives.md), and [R46 integral combinations](R46-integral-combinations-across-nongenerating-original-dilations.md).

Fix one original signed theta factor $P=P_d$ and a sufficiently large split study prime $p$, with $p=\pi\bar\pi$ oriented by $v_p(\pi)=1$. Write $\varepsilon=\varepsilon_d(\pi)$, $\alpha=\pi/\bar\pi$, $\rho=\varepsilon/\bar\pi$, $\gamma=1+p$, and $\Omega=\Omega_p$ for the fixed ordinary frame unit. Write $W=W(\overline{\mathbf F}_p)$. By the original annular theorem, for each positive integer $m$ the additive moment equals the unit moment divided by $1-\rho\alpha^m$. In particular if $p-1\mid m$, then
$$
             \Omega^m P^{(m)}(0)=M_d(\gamma^m-1)/(1-\rho\alpha^m).       \tag{1}
$$
The denominator is a unit for every $m>0$. On the other tame classes (1) uses the respective integral Mellin component. Always $M_d(0)=0$.

## The common principal profile across a pool

Keep the fixed bases and depth two from [the integral-combinations theorem](R46-integral-combinations-across-nongenerating-original-dilations.md). For each non-Wieferich base $b$, write $\ell_b=\log\langle b\rangle/\log\gamma$. Choose $c_b\in\mathbf Z_p$, zero on the omitted bases, satisfying all its nontrivial tame-character pole equations. Put $C=\sum_b c_bY_{b,2,d}$ and $\lambda=\sum_b c_b/\ell_b^2$. Then as an equality of actual formal series in the native coordinate $t=-x/y$,
$$
 C(z(t))=I_c(t)+\lambda M'_d(0)\mathcal E_{p,d}(z(t)),\qquad I_c\in W[[t]],
$$
where the universal centered profile is
$$
 \mathcal E_{p,d}(z)=
 \sum_{\substack{m>0\\p-1\mid m}}
  \frac{\Omega^{-m}z^m}{m!(\gamma^m-1)(1-\rho\alpha^m)}.                \tag{2}
$$
Indeed the sole remaining negative Laurent term of the unit Mellin product is $\lambda M'_d(0)/T$ in the trivial tame component. Subtracting it leaves an integral power series: $T/((1+T)^{\ell_b}-1)$ is a unit and its constant term is $\ell_b^{-1}$. All other components are integral by the stipulated equations. Transport this integral unit measure $\iota^\times$ to all annuli by the original $\rho^j[\alpha^j]_*$ law. The integral of a continuous $f$ on $\mathbf Z_p$ is defined by the convergent sum of the annular integrals against $f-f(0)$; this centers the extension and does not assume zero mass on each annulus. Its positive moments are the unit moments divided by $1-\rho\alpha^m$, and its zero moment is zero. Its additive Amice transform in the ordinary frame is $I_c$. The moment identities give (2) term by term. In particular formal translation carries the same $I_c$ and the same scalar multiple of (2) at every order. For one individually topological generator $b$, no nontrivial tame equation is necessary, and $\lambda=\ell_b^{-2}$ is a unit.

## Exact rational determinant on the original native rows

Take one fixed integer $b$ which individually generates $\mathbf Z_p^\times$ and the very same globally defined entire $Y=Y_{b,2,d}$. No new averaging or auxiliary conductor is used. Put
$$
 V_j(t)=[T^{2j}]Y(z(t)+z(T)),\qquad
 z(T)=\int_0^T(1+4u^4)^{-1/2}du .
$$
Fix $L\ge0$ and $k=(p-1)p^e>4L$; the prescribed rows are $n_i=k-2i$ for $0\le i\le L$, in that descending order. If $M_d'(0)\ne0$, put $v=v_p(M'_d(0))$, choose $e\ge0$ with $e+1>v$, and write $D_{p,e,L}$ for the determinant of the rational matrix $([t^{n_i}]V_j(t))_{0\le i,j\le L}$. Then
$$
 v_p(D_{p,e,L})
 =-(L+1)(e+1-v)-\sum_{i=0}^L v_p((k-2i)!)-\sum_{j=0}^L v_p((2j)!).      \tag{3}
$$
If $M'_d(0)=0$, every entry of that very same block is $p$-integral at every such $e,L$; the native theorem for $Y$ and integral formal translation give this. The equality in (3) is a local statement about an exact finite, native Plücker coordinate of a globally defined rational matrix. The row list is permitted to depend on $p,e$.

To prove (3), set $B_{n,h}=n![t^n]z(t)^h/h!$. All $B_{n,h}$ are rational integers, as seen from the exponential Bell polynomial and the integer derivatives $(4u+1)![t^{4u+1}]z(t)=(-1)^u(4u)!\binom{2u}{u}$; the other positive derivatives vanish. The diagonal satisfies $B_{n,n}=1$. The exact native entries are
$$
 n_i!(2j)![t^{n_i}]V_j(t)=
       \sum_{u\le n_i,\ l\le2j} B_{n_i,u} B_{2j,l}\,y_{u+l},\qquad
 y_m= P^{(m)}(0)/(b^m-1)^2\ (m>0),\quad y_0=0.                         \tag{4}
$$
Every index here is $<2k$. If $p-1\nmid m$, the denominator of $y_m$ is a unit because $b\bmod p$ is primitive, so $y_m\in\mathbf Z_p$. If $p-1\mid m$, write $s=1+v_p(m)$. Both $b^m-1$ and $\gamma^m-1$ have valuation $s$ by the full generating assumption. For $s>v$, the linear term in $M_d(T)=M'_d(0)T+T^2W[[T]]$ strictly dominates at $T=\gamma^m-1$, giving $v_p(y_m)=v-s$ by (1). For $s\le v$, every term in $M_d(\gamma^m-1)$ has valuation at least $2s$, hence $y_m$ is integral. In the interval $1\le m<2k$ the only positive multiple of $p-1$ with $s\ge e+1$ is $k$. Consequently $p^{e+1-v}y_k$ is a unit and this same scalar multiple of every other $y_m$ in the interval belongs to $p\mathbf Z_p$.

Multiply the matrix in (4) by $p^{e+1-v}$ entrywise. At $j<i$, $n_i+2j<k$, so the entry vanishes modulo $p$. At $j=i$ the contribution at $m=k$ comes only from the top pair with both Bell coefficients equal to one. The reduction is upper triangular with unit diagonal. Taking its determinant gives precisely (3). In particular no arbitrary bound on $v_p(M'_d(0))$ is implicit: the required $e$ is explicit in that unknown finite valuation.

The same proof works for the pool combination $C$ above whenever $\lambda\ne0$, with $v$ replaced by $v_p(\lambda M'_d(0))$. The regular native term has integral positive Hurwitz coefficients (in the $\Omega$-frame), so it cannot affect the strictly negative terms used after normalization. To see this independently from native coordinates, the ordinary-frame series of a bounded measure has integral moments; multiplication by $\Omega^{-m}$ preserves their integrality. The coefficients of $C$ may then be $p$-adic. If $\lambda$ is a unit, the local depth in (3) is the original $v$.

## Plücker consequences and precision

For $M'_d(0)\ne0$, the columns $V_0,\ldots,V_L$ have no nontrivial $\mathbf Q_p$-linear combination with bounded native coefficients. Indeed for arbitrary such coefficients transform first to the $\mathbf Q_p$-equivalent invariant derivatives $D^{2j}Y$. If $j_0$ is the largest remaining shift, take positive $m=(p-1)p^e-2j_0$ and let $e\to\infty$. The $\Omega$-framed moment of the top shift has valuation $v-1-e$ up to its fixed scalar. Each smaller shift has bounded-below moment valuation: in the same tame character $v_p((p-1)p^e+2j-2j_0)$ eventually stabilizes, and on other tame characters there is no pole. A bounded native series is the transform of a bounded measure over the ordinary frame, so all its moments must be bounded. This contradiction proves the assertion. When $M'_d(0)=0$, all $L+1$ columns are integral. This gives an exact local rank difference at unbounded depth, as well as the finite size in (3).

For a fixed nonzero derivative the first guaranteed record includes $k=(p-1)p^e$ with $e+1>v$. Distinct study primes usually use different rows; in particular, (3) is not an identity for the lexicographically first global nonzero minor. If $p>H+1$, no positive degree $m\le H$ meets the support in (2), so none of the original data through that degree can detect this particular defect there. At $m\le H$ the largest possible $s$ on its support is $1+\lfloor\log_p(H/(p-1))\rfloor$ when $H\ge p-1$. If $v$ is at least this large, all the profile moments multiplied by $M'_d(0)$ are integral through degree $H$; this last assertion concerns moments, not divided native Taylor coefficients. For $H<2(p-1)$ there is at most the single positive support degree $p-1$, and $v\ge1$ makes all its native Taylor coefficients integral through $H$ as well, since $z(t)^{p-1}/(p-1)!$ has integral coefficients through $H<2(p-1)$: the first nonintegral coefficient of $z(t)$ can occur at $t^p$, which would contribute first in degree $2p-2$. The same observation applies to the two-variable translation through total degree $H$. These finite-window limitations coexist with the exact asymptotic rank distinction.

No assertion here gives an infinite set of nonzero original derivatives. A global determinant or Plücker norm still has to combine the controlled original native data with all the other places on a common characteristic-zero object.
