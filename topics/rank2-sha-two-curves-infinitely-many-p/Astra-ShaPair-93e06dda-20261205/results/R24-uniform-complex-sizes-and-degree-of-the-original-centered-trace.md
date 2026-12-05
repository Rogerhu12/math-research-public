# R24. Uniform complex sizes and field degree of the complete centered ordinary trace

**Status: proved intermediate result. The required infinitude of study primes is not proved here.**

Use the actual split-prime trace of [the common-frame computation](../../Astra-ShaPair-053b0974-20261205/results/R14-common-dyadic-coordinate-for-the-original-gaussian-trace.md), commit 3b12d0e4e6aa01b06fbcc6af5d3870baad79066f, and [the fixed-source sieve](../../Astra-ShaPair-c9c9d1e4-20261205/results/R35-a-fixed-division-source-at-infinitely-many-split-primes.md), commit b1c914ee3c05638b48b2c0695e2ace7eb9ab6c3f. For $d=137,219$ separately, let $p=\pi\bar\pi$ be a sufficiently large good study prime with $p\equiv1\bmod4$. Put $m=p-1=4n$. On the full nonzero étale group $\mathscr H=E_1[\bar\pi]\setminus\{O\}$ keep the original frame $\tau$ and tame marked kernels $g_{r,d}(V)$, $V=[(d\lambda)^{-1}\bmod\bar\pi]W$, $\lambda=(1+i)^3$. Set
$$
 u_0=\frac1m\sum_{\mathscr H}U(W)/\tau(W),\qquad
 L_c(W)=u_0-U(W)/\tau(W),
$$
$$
 S_j=\sum_{W\in\mathscr H}\sum_{r=0}^{j}
       {j\choose r}(-L_c(W))^{j-r}\frac{g_{r,d}(V)}{\tau(W)^r},
 \quad j=2,3,\qquad
 C_d=S_2-\frac{4\pi}{3}S_3 .                                             \tag{1}
$$
Thus $L_c=\mathcal L-e_G\mathcal L$ exactly. It is integral at the original matched place since the original $\mathcal L=(\kappa-\pi U/\tau)/\pi$ is integral there. The unit-group quotient in R14 is the full sum (1) divided by four: $U(W)/\tau(W)$ is invariant under $\mu_4$, and its original $J_r$ is the four-point average of $g_{r,d}(V)/\tau(W)^r$. The permitted common shift is precisely the one proved for the full decision in that paper. Since the original coefficient ratio $A_3/A_2=(p-4)/3$, replacing it by $-4/3$ after its outer factor $\pi$ preserves the answer modulo $\pi^2$. Consequently $C_d\not\equiv0\bmod\pi^2$ is the same genuine two-digit witness for finiteness of the original usual primary group.

For **every sufficiently large good split study prime**, each of the two complete centered components in (1) is nonzero in characteristic zero on each original curve. Uniformly in **every** complex embedding $\sigma$ their sizes, and that of their actual combination, satisfy
$$
     |\sigma S_2|\asymp_d \sqrt p,\qquad
     |\sigma S_3|\asymp_d \sqrt p,\qquad
     |\sigma C_d|\asymp_d p.                                             \tag{2}
$$
With $I=\mathbf Q(i)$ and $F=I(E_1[N])$ containing the fixed tame marks for both rows, let $L=F(E_1[\bar\pi],\mu_m)$, an abelian extension of $I$. Then $[L(C_d):L]\ge (p-1)/12$. This applies, in particular, to the actual short representatives on the thirteen-source subfamilies. A specified low $\pi$-adic valuation is still necessary for the usual primary conclusion. Below, under actual infinitude of the usual primary group, (9) gives a separate necessary valuation at each of the two centered components.

## Exact homogeneous components and Kummer action

Take the generator $W_1$ and the matched choice $l=\tau(W_1)$, so $\tau([a]W_1)=l\omega(a)$ and $l^m=\bar\pi$. Write
$$
 E_j=\sum_{W\in\mathscr H}\sum_{r=0}^j{j\choose r}
              \frac{U(W)^{j-r}g_{r,d}(V)}{\tau(W)^j},\quad 0\le j\le3.
$$
Here $E_0=0$ exactly by the marked distribution calculation in [R11, (6)](../../Astra-ShaPair-053b0974-20261205/results/R11-period-free-etale-formula-for-original-cls-digits.md). Binomial expansion gives
$$
 S_2=E_2-2u_0E_1,\qquad S_3=E_3-3u_0E_2+3u_0^2E_1.                    \tag{3}
$$
In the notation $A_{j,d,p}=M_j/\Omega_1^j$ of [R6, (2), (6)–(10)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md), the exact identity R11 (4) with $Y(W)=\pi U(W)$ is
$$
 E_j=-\frac{\bar\pi}{4\chi(\pi l)^j} A_{j,d,p},\quad
                \chi=(p/d),\qquad 1\le j\le3.                           \tag{4}
$$
The change from the integer $N$ in the original four functions to the displayed Gaussian $d\lambda$ is exactly [R12, first section](../../Astra-ShaPair-053b0974-20261205/results/R12-centered-gaussian-harmonic-test-for-original-cls-digits.md), so the tame phases are included. All three $A_{j,d,p}$ are nonzero by R6. The exact source commits are 1c4c43efba5ba369a493347f953430250ea39acb for R6, 9e3424b83bdb55919b3f37557defa43dba629469 for R11, and e245b4dd4dc690c83809e0ca0075cf8d383148b3 for R12.

The CM action over $I$ puts the Galois action on the full torsion into Gaussian scalar units; thus $L/I$ is abelian. The original $U(W)$ belongs to $L$ by the exact division-polynomial formula R11 (5); the fixed kernels have the indicated fixed tame fields of definition, as proved in R11–R12. The field $K=I(\mu_m,l)$ is Galois over $I$. At every prime over $\bar\pi$ the cyclotomic extension $I(\mu_m)/I$ is unramified, so $X^m-\bar\pi$ is Eisenstein there. The Kummer translations over $I(\mu_m)$ are therefore all of $\mu_m$. Write $m=2^a m_0$, $m_0$ odd, $a\ge2$. Choose a cyclotomic automorphism $k\equiv5\bmod 2^a$, $k\equiv2\bmod m_0$. It fixes $I$ and has a lift to $K$. Conjugation on translations sends $\zeta$ to $\zeta^k$. Since $\gcd(k-1,m)=4$, the commutator contains the whole $\mu_n$. As $K\cap L$ is abelian over $I$, all those translations extend to $KL$ fixing $L$.

For the resulting $\sigma_\zeta$, $\zeta\in\mu_n$, all actual nodes, original kernels and $\omega(a)$ are fixed, and $\tau(W)$ is multiplied by $\zeta$ on the entire étale line. Thus $u_0,L_c$ are multiplied by $\zeta^{-1}$ and $S_j$ by $\zeta^{-j}$, giving
$$
                 \sigma_\zeta C_d=\zeta^{-2}S_2-
                                      (4\pi/3)\zeta^{-3}S_3 .            \tag{5}
$$
For $n>1$, $C_d=0$ if and only if both $S_2,S_3$ vanish: if (1) and one nontrivial transform (5) both vanish, their two linear equations have nonzero determinant. If at least one is nonzero, any value in (5) has at most three preimages in $\mu_n$, by multiplying the equation by $\zeta^3$. This proves the degree bound once exact vanishing is excluded.

## Uniform cancellation of the actual center, and the size of both components

Use the square complex torus with its invariant Euclidean measure normalized to mass one. The periodic coordinate
$$
                    U(z)=\zeta_\Lambda(z)-\bar z/\mathcal A
$$
is locally integrable, harmonic outside $O$, and has a simple pole there. Its Fourier coefficients at nonzero frequencies $h$ of the dual lattice satisfy $|\widehat U(h)|\ll (1+|h|)^{-1}$. Indeed distributional $\bar\partial$ of $1/z$ is a fixed delta mass, and away from the origin $\bar\partial U$ is constant; by periodicity its distribution on the torus is a fixed multiple of $\delta_O-d{\rm Haar}$. On a nonzero Fourier mode the symbol of $\bar\partial$ has absolute value a fixed multiple of $|h|$.

Choose a nonnegative radial smooth bump of mass one, supported in a disk of radius $\delta$ smaller than the injectivity radius, and write $U_\delta$ for the convolution. By the mean-value property for its two harmonic components, $U_\delta=U$ outside the $\delta$-disk about $O$. Inside, $|U_\delta|\ll 1/\delta$ by the local $1/z$ singularity and the scaled integral bound. The grid $\mathscr H$ is a fixed square lattice scaled by $p^{-1/2}$, rotated and taken modulo the original period lattice, with its origin omitted. Its nearest distance to $O$ is $\gg p^{-1/2}$. For $\delta\ge p^{-1/2}$ up to a fixed lattice factor, grouping points in annuli of thickness comparable to $p^{-1/2}$ gives
$$
   \frac1m\sum_{W\in\mathscr H}|U(W)-U_\delta(W)|
                    \ll\delta+p^{-1/2}.
$$
Indeed annulus $j$ contains $O(j+1)$ points, each $|U(W)|\ll\sqrt p/(j+1)$ there, and the disk contains $O(1+p\delta^2)$ points for the $U_\delta$ bound. Smooth convolution also gives
$$
             \sum_{h\ne0}|\widehat U_\delta(h)|
             \ll_B\sum_{h\ne0}|h|^{-1}(1+\delta|h|)^{-B}\ll \delta^{-1}
                      \quad (B>2).
$$
The restriction of the additive mode $h$ to $W_a=[a]W_1$ is an additive character of $\mathbf F_p$. Against any nontrivial multiplicative character $\xi(a)$ its complete sum over $a\ne0$ is zero for the trivial additive character and has magnitude $\sqrt p$ otherwise. This also kills the zero frequency. Hence
$$
 \left|\frac1m\sum_{a\ne0}\xi(a)U(W_a)\right|
            \ll \delta+p^{-1/2}+p^{-1/2}\delta^{-1}
            \ll p^{-1/4},\qquad \delta=p^{-1/4}.                          \tag{6}
$$
All implied constants come from the fixed square lattice. Under any embedding $U(W)$ is the corresponding genuine torsion value by R11 (5), using the conjugate group if $i$ is conjugated. The frame is $l\omega(a)$ with $|\sigma l|=p^{1/(2m)}$, and reindexing the transported generator changes only a common phase. Its character remains faithful and in particular nontrivial. Formula (6) proves $|\sigma u_0|\ll p^{-1/4}$ at every embedding.

R6 (8) and (4) give $|\sigma E_2|,|\sigma E_3|\asymp_d\sqrt p$ in every embedding; these are the genuine two nonzero Euler products and their full Gauss factors. Also $|\sigma E_1|\ll_d\sqrt p\log p$. Indeed the connected Gauss transform in R6 (2) for $A_{1,d,p}$ has prefactor of magnitude $p^{-1/2}$ and a sum of values of the fixed $\partial f_d$ with poles of order at most two at fixed tame marks. The grid stays at distance $\gg_d p^{-1/2}$ from those poles by their fixed coprime order and the Gaussian lattice: an unequal grid point and mark differ by a nonzero element of the period lattice divided by $N\pi$ (or $N\bar\pi$). The same annular count gives a sum of absolute values $O_d(p\log p)$. Equation (4) preserves this bound on passing to $E_1$, since $|\pi|=|\bar\pi|=\sqrt p$ and $|l|=p^{1/(2m)}$.

In (3) each center correction now has magnitude $o(\sqrt p)$ uniformly in embeddings. This proves both separate two-sided estimates in (2). Since $(4/3)|\sigma\pi|=(4/3)\sqrt p$, its coefficient on $S_3$ makes that term dominate $S_2$, giving the last estimate in (2). In particular neither component vanishes as an algebraic number, and the degree conclusion of (5) applies.

## Divisibility at the matched place

There is a stronger necessary componentwise divisibility under **actual infinitude** of the usual primary group, not merely under the two-digit vanishing congruence. In that case [Coates–Liang–Sujatha, (31),(32),(37) and the proof of Theorem 2.2](https://arxiv.org/pdf/0901.3832#page=8) give $s_{\mathfrak p}\ge4$ for the two original rank-two curves under their already verified parity and local assumptions. In particular for $n_k=1+(p-1)p^k$, their interpolation and R6 (4) give divisibility of the true unit-restricted Mellin values by $p^{4(k+1)}$ as in the proof of R6 (5) with order four. Nonunits in the original moment have valuation at least $n_k-1$. The analytic function $j\mapsto\int_{\mathbf Z_p^\times}\exp(j\log_p x)d\mu_d$ therefore has a zero of order at least four at zero (a nonzero coefficient of lower initial degree contradicts these evaluations as $k\to\infty$). Since $\log_p x\in p\mathbf Z_p$, the integral moments of orders $0,1,2,3$ vanish exactly and $M_1,M_2,M_3\in p^4$ by the exponential series and $p>5$. Equation (4) gives $v_\pi(E_j)\ge4-j$. Although $u_0$ can have valuation $-1$, all $U(W)$ have valuation $-1$ here and the frames are units, so (3) gives
$$
    S_2\in\pi^2\mathcal O,\qquad S_3\in\pi\mathcal O,\qquad
    \sigma_\zeta C_d\in\pi^2\mathcal O\quad(\zeta\in\mu_n) .             \tag{9}
$$
All the last congruences hold at the same selected place. The exact product of that orbit with multiplicities is $S_2^n-(4\pi S_3/3)^n$ for every $n$ (factor $\zeta^{-2}$ out of each term first). Its divisibility in (9) concerns that place; the abelian field below the Kummer orbit still contains the growing $\mu_m$. The archimedean estimates also hold at other character embeddings, whose local conditions and moments have not been identified with the matched trivial-Teichmüller branch. Thus the nonzero short representative and its degree and size do not alone prove either original digit nonzero for infinitely many primes.
