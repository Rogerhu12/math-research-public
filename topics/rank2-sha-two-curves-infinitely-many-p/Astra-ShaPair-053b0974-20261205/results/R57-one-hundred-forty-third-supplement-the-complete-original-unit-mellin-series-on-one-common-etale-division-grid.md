# The complete original unit Mellin series on one common etale division grid

**Status: proved.** The identities below retain the complete original measures and both original markings. They do not prove horizontal nonvanishing.

Write $\mathcal O=\mathbb Z[i]$, $L=1+i$, $\lambda=L^3$, and $E:y^2=x^3-x$ with invariant differential $dz=dx/(2y)$. Use its marked analytic uniformization $\mathbb C/\Omega\mathcal O$ from [R6](https://github.com/Rogerhu12/math-research-public/commit/5d6dee71ae6b10db023076615340280e5d6102c5). In the following, $d=137$ or $219$, $\chi_d(r)=(r/d)$ is the Jacobi symbol including its zero values, and $b$ runs through $\mathcal O/d\mathcal O$. Put

$$
 P_b=\Omega\frac{1+\bar\lambda b}{d\bar\lambda},\qquad
 \chi_b=\chi_d(N(1+\bar\lambda b)),\qquad
 f_d(z)=2\sum_b\chi_b w(P_b+z),\quad w=y/x .
$$

The nonzero weights select exactly the original old primitive support. We use $T_0=(0,0)=\Omega L/2$, and use the same lift $\Omega L/2$ below. The two residues of $w\,dz$ are $-1$ at $O$ and $+1$ at $T_0$. Translation by $T_0$ negates $w$. The registered original identities give $f_d(O)=0$, and the ordinary unit Mellin series $\mathscr F_d$ belongs to $(T^2)$.

Let $p=\pi\bar\pi>5$ be a good split study prime prime to $d$, with $\pi$ primary and connected at the chosen study embedding. Fix one Igusa isomorphism $\theta:\widehat{\mathbb G}_m\longrightarrow\widehat E$ over the completed unramified coefficient ring and compatible comparisons of the algebraic torsion points with their complex and $p$-adic realizations. The Amice transform of $\mu_d$ is $f_d(\theta(X))$. Here $X$ is the coordinate with identity $0$ and multiplicative coordinate $1+X$. Put $U_n=(\mathbb Z/p^n)^\times$, $\Gamma_n=U_n/\mu_{p-1}$, with $[u]$ the group-ring basis element given by a unit. The finite image of the complete unit transform is

$$
 \Phi_{d,n}=\sum_{a\in U_n}\mu_d(a+p^n\mathbb Z_p)[a].
$$

There is a common compatible generator $S_n\in E[\bar\pi^n]$, specified below, for which the following is an exact integral identity at every $n\ge1$:

$$
 \boxed{\displaystyle
 \Phi_{d,n}=[2dL]\left(\frac{\chi_d(p)}{\bar\pi}\right)^n
       \sum_{a\in U_n}f_d(aS_n)[a]\quad\text{in }\mathcal O_p[\Gamma_n].}       \tag{1}
$$

Here $\mathcal O_p$ can be the ring of integers of the completed maximal unramified extension of $\mathbb Q_p$. The same $S_n$ works for both original rows. At any ray with $\pi\equiv\pm1$ modulo each of 137 and 219 both values $\chi_d(p)$ are $+1$ because $p=N\pi$. The signs of $\pi$ on individual old division points need not agree.

## Rigidified finite Fourier transform

For the lattice $\Lambda=\Omega\mathcal O$ put $A=\mathrm{area}(\mathbb C/\Lambda)/\pi_{\rm circ}$ and
$\langle z,w\rangle=\exp((z\bar w-w\bar z)/A)$, so
$\langle\Omega x,\Omega y\rangle=\exp(2\pi_{\rm circ}i\,\mathrm{Im}(x\bar y))$.
Use the normalized Kronecker theta function
$\Theta(z,w)=\vartheta(z+w)/(\vartheta(z)\vartheta(w))$ with $\vartheta'(0)=1$ and set $K(z,w)=\exp(-z\bar w/A)\Theta(z,w)$. The reduced-theta transformation law of [Kenichi Bannai and Shinichi Kobayashi, *Algebraic theta functions and p-adic interpolation of Eisenstein-Kronecker numbers*, Duke Math. J. 153 (2010), 229–295, Section 1.2, equations (8) and (10)](https://arxiv.org/pdf/math/0610163) gives, for $\gamma\in\Lambda$,

$$
 K(z+\gamma,w)=\langle w,\gamma\rangle K(z,w),\quad
 K(z,w+\gamma)=K(z,w),\quad
 K(z,w)=\langle w,z\rangle K(w,z).
$$

For fixed $w\notin\Lambda$ it has a simple pole at $z=0$ with residue $1$. This additive coordinate is the one specified by the algebraic differential.

Let $\alpha=\pi^n$, $S\in E[\bar\alpha]$, and
$\xi_S(U)=\langle\alpha\widetilde U,\widetilde S\rangle$ on $U\in E[\alpha]$, where tildes denote complex lifts. This is independent of the lifts and a perfect pairing: with the convention $e_m(X,Y)=\langle m\widetilde X,\widetilde Y\rangle$ it equals
$e_{p^n}([\bar\alpha]^{-1}U,S)$. In particular it is algebraic and $G_{\mathbb Q(i)}$-equivariant. Define $S_n$ by the *inverse* character
$\xi_{S_n}(U)=(1+\theta^{-1}(U))^{-1}$, comparing the finite roots of unity. This is a primitive character. Restriction to $E[\pi^n]$ gives $\bar\pi S_{n+1}=S_n$. Finite additive Fourier inversion applied to the Amice transform is exactly

$$
 \mu_d(a+p^n\mathbb Z_p)=p^{-n}\sum_{U\in E[\alpha]}\xi_{a S_n}(U) f_d(U). \tag{2}
$$

Write $W_0=T_0$, the nonzero element of $E[\bar L]$. For arbitrary $S$ put $S'=[\bar L]^{-1}S$ in the $p$-primary group and $T'=W_0+S'$. Then

$$
 \sum_{U\in E[\alpha]}\xi_S(U)w(z+U)=-L\alpha K(L\alpha z,T').              \tag{3}
$$

Indeed both sides are elliptic in $z$, with possible poles in $E[L\alpha]$ and residue $-1$ at $0$. Translation by $U_0\in E[\alpha]$ multiplies both by $\xi_S(U_0)^{-1}$ since $\bar L W_0=0$ on $E$. Translation by $T_0$ negates both: $\langle S',L\alpha T_0\rangle=\langle\bar\alpha S',LT_0\rangle=1$ as both arguments on the right have lattice lifts; $\langle W_0,L\alpha T_0\rangle=-1$ since $\alpha T_0=T_0$ on $E$ and $\langle W_0,LT_0\rangle=-1$. These translations exhaust the poles. The holomorphic difference is a constant negated by $T_0$, hence is zero. The case $\alpha=1,S=0$ is included.

## The fixed algebraic dual function and all four dyadic residue classes

Take $N=2d$, $R_b=LP_b$. In this calculation the required integrality is $NR_b\in\Lambda$: indeed $\bar\lambda=-2L$ gives $R_b=-\Omega(1+\bar\lambda b)/(2d)$. Killing $P_b$ itself by $N$ is unnecessary. Define

$$
 H_d(Y)=\sum_b\chi_b\,\langle W_0,R_b\rangle K(W_0+NY,R_b).                \tag{4}
$$

Only nonzero-weight terms are included. Each $R_b$ is nonzero on $E$. The expression is elliptic as a function of $Y$ by $NR_b\in\Lambda$. Translating the lift of $W_0$ by a period changes the phase and $K$ by inverse factors, and $R_b\mapsto R_b+L\gamma$ leaves the expression unchanged because $\bar L W_0\in\Lambda$ and $K$ is periodic in its second argument.

For $S=aS_n$ set $Y=[N\bar L]^{-1}S$ in the etale $p$-primary subgroup; then $T'=W_0+NY$. Swapping the two arguments of (3) at $z=P_b$ gives the factor $\langle W_0,\alpha R_b\rangle$: the additional phase $\langle NY,\alpha R_b\rangle=\langle\bar\alpha Y,NR_b\rangle$ is $1$. The primary $\alpha$ fixes the common dyadic component since $\alpha\equiv1\bmod\lambda$ and takes $P_b$ to another $P_{b'}$ modulo $\Lambda$. Concretely $1+\bar\lambda b'\equiv\alpha(1+\bar\lambda b)\bmod d$, so the weights transform by $\chi_d(N\alpha)=\chi_d(p)^n$. The possible displacement of $\alpha R_b$ from $R_{b'}$ is in $L\Lambda$. Thus (2) and (3) give the full-mass formula

$$
 \mu_d(a+p^n\mathbb Z_p)=-2L\left(\frac{\chi_d(p)}{\bar\pi}\right)^n
                   H_d(aY_{d,n}),\qquad Y_{d,n}=[N\bar L]^{-1}S_n.          \tag{5}
$$

The factor $\alpha/p^n=1/\bar\pi^n$ is a study unit. At $\alpha=1,S=0$ the same identity gives $H_d(0)=0$ from $f_d(0)=0$.

We now identify (4) including its algebraic scale. Put $t_d=(-1)^{(d-1)/2}$, $v=(t_dd-1)/2$, so $v$ is an even integer, $v\equiv-1/2\bmod d$, and $v/L\equiv\bar\lambda^{-1}\bmod d$. Reindex by $c=1+\bar\lambda b\bmod d$; for any integral lift of $c$,

$$
 R_b/\Omega\equiv-t_d/2+vc/d\pmod{L\mathcal O}.
$$

The possible poles are simple at $Y=\Omega(\omega-L/2)/(2d)$ with $\omega\in\mathcal O$; write $s=2\omega-L$. Using both the phase of (4) and the residue of $K$ at the period $\Omega\omega$, the residue of $2d H_d\,dz$ there is

$$
 \sum_b\chi_b\langle R_b,\Omega(\omega-L/2)\rangle
 =(-i)^{t_d}(-1)^{\mathrm{Im}\,\omega}
  \sum_{c\bmod d}\chi_d(Nc)\exp\!\left(\frac{2\pi_{\rm circ}i}{d}
                   \mathrm{Im}(c\,\overline{vs/2})\right).
$$

Here $vs/2\in\mathcal O$. For every $\ell\mid d$, the corresponding finite sum with additive parameter $u$ is $\ell\chi_\ell(Nu)$. For $u$ invertible this follows by a change of variable and the central sum at $u=1$. In that central sum the inner sum over the real part $a$ of $c=a+ib$ is $\ell-1$ at $b=0$, and $-1$ for $b\ne0$ by counting $(h-a)(h+a)=b^2$. The outer nontrivial additive character then gives $\ell$. At $u=0$ the sum is zero. At a nonzero nonunit in the split algebra one of the two quadratic character factors has trivial additive parameter and sums to zero. This handles both inert and split $\ell$. The Chinese remainder additive rescalings are nonzero rational scalars at each prime, with square norm; and $v/2\equiv-1/4\bmod d$ also has square norm. The full residue is therefore

$$
 \operatorname{res}_Y H_d\,dz=
       \frac{(-i)^{t_d}}{2}(-1)^{\mathrm{Im}\,\omega}\chi_d(Ns).             \tag{6}
$$

At the same candidate poles $f_d(Y)\,dz$ is supported on $s\equiv\bar L,-\bar L\bmod4$, with respective residues $-2,+2$ times $\chi_d(2)\chi_d(Ns)$. Indeed $Y=-P_b$ gives $s=\bar L-4b=\bar L(1+\bar\lambda b)$ modulo $4d$; the other pole $T_0-P_b$ adds $2dL$ to this class. The differential $f_d(iY)\,dz$ is supported at $s\equiv-L,+L\bmod4$, with respective residues $+2i,-2i$ times the same weight; here the change of parameter is $z\mapsto iz$. In the order $\bar L,-\bar L,-L,+L$ the four signs $(-1)^{\mathrm{Im}\,\omega}$ are $+,-,+,-$. The residues including their zero values agree at every point in

$$
 \boxed{\displaystyle H_d(Y)=\frac{i\,t_d\chi_d(2)}4
                              \big(f_d(Y)+i f_d(iY)\big).}                  \tag{7}
$$

The difference is constant and both sides vanish at $O$. Thus this is an algebraic rational function on the given elliptic curve with its given differential; its evaluation requires no period multiplier. In fact $f_d/\sqrt d$ lies in $\mathbb Q(i)(E)$: the $\lambda$-torsion is rational over $\mathbb Q(i)$ (besides the rational $2$-torsion its four points have $x=\pm i$ and $y=\pm(1\mp i)$). At odd $d$ a Galois element over $\mathbb Q(i)$ acts by an invertible Gaussian scalar $c$ on $E[d]$ and multiplies the old row by $\chi_d(Nc)$. The determinant $Nc$ acts cyclotomically, giving the character of $\sqrt{t_dd}$ by the elementary quadratic Gauss sum; $i$ is already in the ground field. This proves the same descent for $H_d/\sqrt d$.

## The full angular sum

On $E[\bar\pi^n]$ a Gaussian endomorphism acts as its complex conjugate in the chosen connected $p$-adic embedding. Thus $Y_{d,n}$ is the scalar $(2dL)^{-1}S_n$ in this cyclic group and $[i]$ acts there by the scalar $-i$. For any scalar $u$ the sum with $f_d(uaS_n)$ is $[u]^{-1}$ times the sum with $f_d(aS_n)$ by reindexing. In $\Gamma_n$ the element $[-i]$ is $1$. Substitution of (7) in (5) consequently gives the scalar

$$
 -2L(1+i)\,\frac{i t_d\chi_d(2)}4=t_d\chi_d(2)=1
$$

for **each** of $137\equiv1\bmod8$ and $219\equiv3\bmod8$. This proves (1) including its old translation. The values there are integral at all sufficiently large good split study primes: the functions have good models away from a fixed finite set, and the reduction of the etale $p$-primary grid misses the prime-to-$p$, nonidentity old poles.

For clarity, choose $b_0$ with $v_p(b_0^{p-1}-1)=1$ and use $\ell(a)=\log(a^{p-1})/\log(b_0^{p-1})$. The Iwasawa parameter sends $[a]$ to $(1+T)^{\ell(a)}$. Writing $M_{2,d}=[T^2]\mathscr F_d(T)$, the exact characteristic-zero limit from (1) is

$$
 \boxed{\displaystyle M_{2,d}=\lim_{n\to\infty}
      \left(\frac{\chi_d(p)}{\bar\pi}\right)^n
        \sum_{a\in U_n}\binom{\ell(a)}2 f_d(aS_n).}                         \tag{8}
$$

For each $n$ the right-hand sum uses any unit lifts of the residue classes and is correct modulo $p^{n-1}$. Indeed (1) makes the normalized sums the finite images of the single integral Iwasawa series $[2dL]^{-1}\mathscr F_d$. This series has its constant and linear coefficients zero, so its quadratic coefficient is $M_{2,d}$ exactly. Changing a lift changes $\ell(a)$ by an element of $p^{n-1}\mathbb Z_p$; the binomial polynomial is integral and preserves this congruence since $p$ is odd. These observations prove both the error estimate and convergence.

Arithmetic unramified Frobenius acts on this etale grid by the unit root $\bar\pi$ in the chosen connected embedding for the CM Frobenius $\pi$. By (1) and the old Galois character proved above it acts coefficientwise on the complete series by

$$
 \mathrm{Fr}_p(\mathscr F_d(T))=
       \chi_d(p)(1+T)^{-\ell(\bar\pi)}\mathscr F_d(T),\qquad
 \mathrm{Fr}_p(M_{2,d})=\chi_d(p)M_{2,d}.                                  \tag{9}
$$

Here the first formula uses the group ring reindexing before passing to the limit. The quadratic coefficient formula uses both lower coefficients of the complete series. It puts $M_{2,d}/\sqrt d$ in $\mathbb Q_p$ for this normalization of the two ordinary rows.

If both original usual primary groups are infinite, the registered fourth-order vanishing implies that both actual, common-grid weighted sums in (8) vanish modulo $p^{n-1}$ for every $n$. A nonzero limit for either row suffices for the first original usual-primary goal. The two exact signs in (1), the coefficient descent in (9), and the pole separation in (7) by themselves give no lower bound on either complete sum.

[Previous complete unit Mellin comparison, R141](https://github.com/Rogerhu12/math-research-public/commit/2cec1a1cd1809889b66b439b83ce05d81ae76596).

## The two primitive-character values under actual complex conjugation

For a character $\nu$ of $\Gamma_n$ of exact conductor $p^n$, $n\ge2$, define $X_d(\nu)=\sum_{a\in U_n}\nu(a) f_d(aS_n)$. All terms are algebraic. Let $c$ be actual complex conjugation for the chosen comparisons, and put $\zeta_n=1+\theta^{-1}(cS_n)$, a primitive $p^n$-th root of unity. Use $\tau_\zeta(\rho)=\sum_{a\in U_n}\rho(a)\zeta^a$. In coordinates $P_b/\Omega=-\bar L/(4d)+b/d$, so $\overline{P_b}=iP_{-i\bar b}$ with unchanged original weight, as $-i\bar\lambda=\lambda$. The real rational function $w$ satisfies $w(iY)=-iw(Y)$; $f_d$ is even by the $T_0-P_b$ involution on the original weights. Therefore $f_d^c(Y)=-if_d(iY)$.

Complex conjugation first changes $\nu(a)$ to $\nu^{-1}(a)$. Applying the Amice transform at the connected point $cS_n$ now gives

$$
 cX_d(\nu)=-i\int_{\mathbb Z_p}
      \sum_{a\in U_n}\nu^{-1}(a)\zeta_n^{i a x}\,d\mu_d(x).
$$

For nonunit $x$ the inner sum is zero by primitivity, on cosets of the last principal-unit kernel. For unit $x$ substitute $b=i a x$. Then $\nu^{-1}(a)=\nu^{-1}(b)\nu(ix)=\nu^{-1}(b)\nu(x)$ since $\nu(i)=1$. This second inversion returns the positive input character. Hence with $\mu_d(\nu)=\int_{\mathbb Z_p^\times}\nu(x)d\mu_d(x)$,

$$
 cX_d(\nu)=-i\tau_{\zeta_n}(\nu^{-1})\mu_d(\nu)
   =-i\tau_{\zeta_n}(\nu^{-1})\nu(2dL)
           \left(\frac{\chi_d(p)}{\bar\pi}\right)^n X_d(\nu).
$$

Both identities hold in the algebraic comparison field, including when a value vanishes. In particular, writing $\epsilon=(\chi_{137}(p)\chi_{219}(p))^n$, the factors from the Gauss sum and the study uniformizer cancel in

$$
 cX_{137}(\nu)X_{219}(\nu)
  =\epsilon\,\nu(137/219)\,X_{137}(\nu)cX_{219}(\nu).
$$

If $X_{219}(\nu)\ne0$, multiplying $X_{137}(\nu)/X_{219}(\nu)$ by the unique square root of $\nu(137/219)$ in the group of $p$-power roots of unity gives a real value for $\epsilon=1$ and a purely imaginary value for $\epsilon=-1$. More precisely, $(X_{137}/\sqrt{137})/(X_{219}/\sqrt{219})$ belongs to $K(\nu)$. An element of $G_{K(\nu)}$ multiplies the two normalized functions only through the same scalar action $S_n\mapsto uS_n$, which contributes $\nu(u)^{-1}$ to each sum. This is a statement about the genuine finite-character traces. It supplies no upper bound on the order of vanishing at the trivial character.
