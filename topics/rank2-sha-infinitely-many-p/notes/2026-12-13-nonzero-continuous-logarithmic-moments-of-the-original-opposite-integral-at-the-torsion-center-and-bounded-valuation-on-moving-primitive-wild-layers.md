# Nonzero continuous logarithmic moments of the original opposite integral at the torsion center and bounded valuation on moving primitive wild layers

Use $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $L=K(A[90])$. Work at the **original old torsion center**. Fix a sufficiently large split $p$, a marking at $\pi\mid p$, and either $\lambda=\pi$ or $\lambda=\bar\pi$. Choose $S_b$ of exact annihilator $(\lambda^{b+1})$, with $[\lambda]S_b=S_{b-1}$. Write $\omega$ for Teichmüller lift on ordinary integer labels. On the connected axis put $\eta=\omega^{-1}$, and on the opposite axis put $\eta=\omega$. In both cases $\eta(u)$ cancels the original old residue character on the six CM units in the respective marking.

On the opposite axis the normalized values $t(\lambda)^b\log_p\mathbf f(jS_b)$ of the fixed integral below define an actual bounded measure on $\mathbf Z_p^\times$. Its genuine continuous moments
$$
 I_k=\int_{\mathbf Z_p^\times}\eta(j)
                 \big(\log_{1+p}\langle j\rangle\big)^k\,d\mu(j)
$$
are nonzero for **every $k\ge0$**. In fact $I_k/I_0$ is a polynomial of exact degree $k$ in one transcendental unramified period $I_1/I_0$, over a finite local field. This moment statement takes place at the original study prime and uses no truncation of the weight. A second assertion gives integral Kummer information with all low wild layers removed on either axis.

For every fixed $k\ge1$ there are finite integers $r,C$ depending on $p,k$ and the marking, for which the following holds for **every sufficiently large $b$**. On the genuine old integral, keep only its top $r$ wild conductor layers in the angular variable. Weight the unit labels by $\eta(j)z_b(j)^k$, where
$$
 z_b(j)=\log_{1+p}\langle j\rangle\bmod p^b,\quad 0\le z_b(j)<p^b .
$$
The unnormalized trace subtraction in (3) below admits division by $p^b$ **on the actual integer coefficient of every label**. The resulting unit tensor $Y_{b,k,r}$ satisfies
$$
           v_\pi(\log_p Y_{b,k,r})\le C .                              \tag{1}
$$
Its Kummer class has order at least $p^{b-C}$ modulo $p^b$th powers, even after adjoining the full local abelian $p$-division tower. The constants in (1) are uniform in the moving conductor $b$. For the opposite axis the marked logarithms and all the normalized sums are integral. The proof does not presume anything about the original usual primary group.

## The fixed integral and the first nonzero label

Let $\mathcal U$ be the primitive conductor-ninety marks. Clear the denominators in the original residues $r_U=t(d)/90$, $t(u)=u$ on $\mu_6$, and multiply by $90$ once more. This gives fixed $d_U=c\,r_U\in\mathcal O_K$. Expand in a fixed integral basis of $\mathcal O_K$. For each of the two integer components, the divisor $\sum_U d_U^{(i)}[-U]$ has degree zero by oddness and trivial Abel sum by the last factor $90$. Take its rational function over $L$, normalized to be one at $O$. Write $\mathbf f$ for this pair in $L(A)^\times\otimes\mathcal O_K$, using additive notation in the multiplicative group in formulas involving sums. The fixed scalar $c$ is a unit at every study prime under consideration. Write $[j]S_b$ as $jS_b$.

Both component functions satisfy $f_i(-Z)=f_i(Z)^{-1}$. For any $\beta$ of odd norm prime to $90$, one has the exact tensor identity
$$
      \sum_{H\in A[\beta]}\mathbf f(Z+H)
                        =t(\beta)^{-1}\mathbf f([\beta]Z).             \tag{2}
$$
The divisors agree by the old permutation $U\mapsto\beta U$, and at $O$ the factors at $H,-H$ cancel. Furthermore the original old weighted quotient $\sum_U d_U B_\alpha(U+Z)$, for $B_\alpha=\Psi_\alpha/\Psi_{\bar\alpha}$ in this additive notation, equals
$t(\alpha)^{-1}\mathbf f([\alpha]Z)-t(\bar\alpha)^{-1}\mathbf f([\bar\alpha]Z)$. Compare divisors and evaluate at $O$, using evenness of $B_\alpha$. Thus $\mathbf f(jS_b)$, up to an invertible scalar and a permutation by a unit, is the genuine single-axis part of the original integrated logarithmic differential.

With coefficients mapped by the study embedding, put $x_{b,j}=\mathbf f(jS_b)$ for $j\in D_b=(\mathbf Z/p^{b+1})^\times$, and $e_0=\sum_{j\in D_0}\eta(j)x_{0,j}$. At the study place every entry is a unit: at good reduction the old divisor stays away from the reductions of the $p$-primary points, and the functions have unit normalization at $O$. The true logarithm of $e_0$ is nonzero. This is the compatible character in the [original six-unit support theorem](2026-12-13-complete-nonconstant-angular-logarithm-support-at-each-genuine-old-point-and-the-exact-six-unit-support-after-the-original-residue-trace.md). Directly, $\log|f_i|$ is the sum of the local Green functions with the same signed divisor, up to fixed normalization and an additive constant. The nontrivial new Fourier projection kills the constant. The CRT character with local factors $t,\eta$ is primitive at $90$ and at $\lambda$ and trivial on global units. The second Kronecker limit formula evaluates the resulting Green projection as a nonzero Gauss factor times the nonzero value at one of a nontrivial finite-order Hecke character. This proves that its algebraic multiplicative tensor is nonzero. Baker–Brumer transfers this to the marked logarithm: the entries are units there, so rational logarithmic relations come from roots of unity.

## The true opposite measure and its continuous moments

On the opposite axis $\lambda=\bar\pi$, the old field and all the torsion entries lie in unramified extensions of $\mathbf Q_p$ for the study marking. Thus each marked logarithm belongs to $p\mathcal O_{\mathrm{ur}}$. The values
$$
      \mu(j+p^{b+1}\mathbf Z_p)
           =t(\lambda)^b\log_p\mathbf f(jS_b),\qquad j\in D_b ,
$$
are uniformly bounded and define a measure with values in the completed unramified field by (2). Its $\eta$-mass is exactly $I_0=\log_p e_0\ne0$. Choose a local Galois element $\sigma$ fixing the old and first-level fields and acting on the opposite Tate module as $\gamma^{p^h}$, for some finite $h\ge0$ and $\gamma=1+p$. Such an element exists since the unramified CM eigenvalue is a Weil number of complex absolute value greater than one. After taking a power to remove the tame and old parts its generated closed group contains $1+p^{h+1}\mathbf Z_p$.

Reindexing the integrals shifts the logarithmic coordinate by $-p^h$, so
$$
   (\sigma-1)^k I_k=(-1)^k k!p^{hk} I_0,\qquad
        v_\pi(I_k)\le v_\pi(I_0)+hk+v_p(k!).
$$
For the polynomial assertion put $u=I_1/I_0$, so $\sigma u=u-p^h$, and let
$$
      J_l=I_0^{-1}\int\eta(j)
                  \big(\log_{1+p}\langle j\rangle-u\big)^l\,d\mu(j).
$$
All $J_l$ are $\sigma$-invariant, with $J_0=1$ and $J_1=0$. The fixed field in the completed opposite tower is a finite unramified extension of $\mathbf Q_p$: the subgroup generated by $\sigma$ is open on the tower, and an invariant Witt expansion has its residue digits in the finite fixed residue field. The element $u$ is transcendental over $\mathbf Q_p$, since its iterates $u-np^h$ are distinct, whereas every algebraic element in this field has a finite orbit. Finally
$$
     I_k/I_0=\sum_{l=0}^k\binom{k}{l} J_l u^{k-l}
$$
is monic of degree $k$. In particular all $I_k/I_0$ are linearly independent over $\overline{\mathbf Q}_p$, inside $\mathbf C_p$. The centered quantities $J_l$ are separate invariants: for instance the genuine first uncentered moment is nonzero while $J_1$ vanishes exactly.

## Integral removal of all the lower conductors

Let $1\le r<b$ and $\gamma=1+p$. Let $T_r x_{b,j}$ denote the sum of the $p^r$ entries with labels congruent to $j$ modulo $p^{b-r+1}$. It equals $t(\lambda)^{-r}x_{b-r,j}$ by (2). Over characteristic zero $p^r-T_r$ kills precisely the old character spaces of this angular table and acts as $p^r$ on characters nontrivial on this top subgroup. Define
$$
      p^bY_{b,k,r}=\sum_{j\in D_b}\eta(j) z_b(j)^k
                                      (p^r x_{b,j}-T_r x_{b,j}).     \tag{3}
$$
We specify the division as a formula on the original entries, so there is no choice of roots of units. Write $x=z_b(j)=u+p^{b-r}h$, $0\le u<p^{b-r}$, $0\le h<p^r$. The integer coefficient after moving the trace operator onto the polynomial weight, before the factor $\eta(j)$, is
$$
 y(x)=p^{-b}\left(p^r x^k-
                \sum_{H=0}^{p^r-1}(u+p^{b-r}H)^k\right).
$$
It is integral and, if $b-r\ge m+1$, it satisfies
$$
       y(x)\equiv k u^{k-1}\big(h-(p^r-1)/2\big)\pmod {p^m}.         \tag{4}
$$
The constant term cancels. The linear term in $h$ gives the displayed expression exactly. For degree $d\ge2$, $\sum_{H\bmod p^r}H^d$ is divisible by $p^{r-1}$, by induction on $r$ after grouping by reduction. After division, the term has valuation at least $(d-1)(b-r)-1$. This proves (4), and integrality holds already for $b-r\ge1$.

## A local difference recovers the low class without reintroducing low spectrum

Let $k_1$ be the local field obtained from the marked completion of $L$ by adjoining $A[p]$, and $k_\infty=k_1(A[p^\infty])$ its algebraic division tower. Its Galois group over $k_1$ is abelian and its cyclotomic image contains $1+p\mathbf Z_p$, by ordinary inertia on the connected factor. Write $M_n(H)=H^\times/H^{\times p^n}$ for an algebraic local extension $H$. Inflation-restriction injects the kernel of $M_n(k_1)\to M_n(k_\infty)$ into $H^1(\operatorname{Gal}(k_\infty/k_1),\mu_{p^n})$ (indeed identifies the two). The central element with cyclotomic character $1+p$ kills this cohomology after multiplication by $p$: on a cocycle, multiplication by its scalar action minus one is a coboundary. Thus there is a finite bound on the divisibility of $e_0$ in this entire tower. Precisely, the first-level completed local unit group modulo torsion is finite free over $\mathbf Z_p$ and $e_0$ is nontorsion there by its logarithm. Allowing the tower can increase its finite divisibility by at most one. All $p$-power roots of unity belong to $k_\infty$, so taking classes modulo roots of unity gives the same test there.

In the marked local Galois action choose $\sigma$ acting on the chosen axis by $\gamma^{p^h}$ for some fixed $h\ge0$ and fixing the old field. On the connected axis take $h=0$ by inertia. On the étale axis the image of unramified Frobenius is open in the wild units after killing the fixed tame and old part. Its CM eigenvalue is a positive power of a Weil number of complex absolute value greater than one, so its wild logarithm is nonzero. A generator of the indicated closed subgroup is attained by a profinite power. The actions fix the coefficients, which are elements of $\mathbf Z_p$ in Kummer groups. For $b-r\ge h$ let $\tau=\sigma^{p^{b-r-h}}$. Reindexing by $\tau$ subtracts $1$ from the top digit $h$ of (4) cyclically, leaving $u$ fixed (the digit is separate from the fixed exponent of $\sigma$). If $r\ge m$ this wrap changes no residue modulo $p^m$. Then
$$
  (\sigma-1)^{k-1}(\tau-1)Y_{b,k,r}
       =(-1)^k k!\,p^{h(k-1)}\, t(\lambda)^{-b} e_0
                         \quad\text{in } M_m(k_\infty).              \tag{5}
$$
Indeed after the first difference the coefficients are $-k u^{k-1}$. Reindexing by $\sigma$ subtracts $p^h$ from $u$ modulo $p^{b-r}$, which is a valid translation modulo $p^m$. Taking the remaining finite differences yields the displayed constant. The sum of $\eta(j)x_{b,j}$ is $t(\lambda)^{-b}e_0$ exactly by successive applications of (2).

Choose $m$ so the right side of (5) is nonzero, using the finite first-layer divisibility and the unit $t(\lambda)$. Fix $r\ge m$ and let $b$ increase subject to $b-r\ge\max(h,m+1)$. Then $Y_{b,k,r}$ survives modulo $p^m$ for every such $b$. Modulo roots of unity the multiplicative group is torsion-free, so its class modulo $p^b$ has order at least $p^{b-m+1}$. The same argument applies with completed unit entries: at each finite layer a $\mathbf Z_p$ power of a unit is represented by its principal-unit power, up to a root of unity, and all roots of unity have $p^b$th roots in the full tower. If the marked log had valuation greater than $m+1/(p-1)$, the convergent exponential of $\log_p(Y_{b,k,r})/p^m$ in its own finite local field would give a $p^m$th root modulo roots of unity. This proves (1) on both axes. On the opposite axis the fixed good old functions and all the $\lambda$-torsion lie over unramified local extensions, so the logs themselves belong to $p\mathcal O$.

The opposite measure has nonzero original Teich mass, whereas the native tame-trivial measure of the differentiated elliptic source has zero mass. Its local Frobenius translation also accounts for the transcendental uncentered period. An identification after centering and point differentiation would require further input. The support assertion concerns the characteristic-zero trace subtraction in (3). Its division by $p^b$ produces the top digit in (4); this is not the original Mellin derivative at the trivial character. For example the signed distribution $\delta_{-1}-2\delta_0+\delta_1$ on the additive integers has first moment zero. Represent its inputs modulo $p^b$ by $0,\dots,p^b-1$. The centered top digit at these three inputs has weighted sum $p^r-1$ for $b-r\ge1$. It is a $p$-unit even though the true first moment vanishes exactly. For the elliptic problem (1) proves bounded valuation at the specified study place for the actual highest wild layers of the old integral. Recovering the native center would require a further identity that accounts for this top digit and for the passage from differentiating the point to differentiating the weight.
