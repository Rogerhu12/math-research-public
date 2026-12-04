# R11. A period-free étale formula for the first two possible CLS digits

**Proved intermediate result.** For each of the two original marked curves we give both potentially nonzero digits of R6 (3) by a quadratic sum and a cubic sum on the first *étale* division group. The same four rational functions on the fixed elliptic curve work for all sufficiently large split primes. The formula has no ordinary period, even modulo the fourth power. It gives an unconditional finite test at each such prime. Infinitely many nonzero tests remain to be proved.

Write $I=\mathbf Q(i)$, $E=E_1:y^2=x^3-x$, $\partial=d/dz$ for $dx/(2y)$, $\Lambda=\beta\mathbf Z[i]$, $d=137,219$ separately, $\lambda=(1+i)^3$. Use R6's entire orbit $P_b=\beta(1+\bar\lambda b)/(d\bar\lambda)$, $\gamma_b=(N(1+\bar\lambda b)/d)$, $b\in\mathbf Z[i]/d$. Zero weights can be dropped. Fix the integer $N=8d$ killing all these points. For a split ordinary study prime let $p=\pi\bar\pi$, with primary $\pi$ connected at the chosen place. All congruences are there. Put $\alpha=\bar\pi$, $\chi=(p/d)$, $m=p-1$, $A_2=m^2/2$, $A_3=m^2(m-3)/6$. The symbols $A_2,A_3$ here are R6's $A,C$. Fix a compatible pair of embeddings of algebraic numbers into $\mathbf C$ and $\overline I_\pi$, so torsion values on either side are identified.

Use the actual $T=\iota_p(\zeta_p-1)$ of R6. Complex-uniformize $T=\beta u/\pi$ with $u\bmod\pi$ a unit. Put $\mathcal A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$ and $\langle z,w\rangle=\exp((z\bar w-w\bar z)/\mathcal A)$. For $a\in\mathbf F_p$ define $W_a\in E[\bar\pi]$ by
$$
 \langle\beta b,W_a\rangle=\zeta_p^{-a(b/u\bmod\pi)}
 \quad (b\in\mathbf Z[i]),\qquad V_a=[N^{-1}\bmod p]W_a.
$$
These characters identify $\Lambda/\pi\Lambda$ with the dual of $E[\bar\pi]$, and $W_a=[a]W_1$. In particular the signs and the choice of the opposite line are fixed by R6's Fourier exponent. Write $U(W)=\zeta_\Lambda(W)-\bar W/\mathcal A$ (on torsion this is the canonical lift coordinate on $E^\natural$). For $a\ne0$ let $Y_a=\pi U(W_a)$. By [R49 (1), (4)](../../Astra-2Sha-a091f83b-20261203/results/R49-the-original-ordinary-weights-from-universal-extension-torsion.md), $Y_a$ is a local unit and $Y_a/Y_1\equiv a\bmod\pi$; R49 proves its assertion at every depth at the conjugate of our place, so we conjugate the generators. The exact division-polynomial rule below makes all digits of these inputs algebraic.

For each fixed $P=P_b$ let $h_{0,P}$ be the rational function with divisor $[N]^*([-P]-[O])$ and principal part $1/(Nz)$ at $O$ in the invariant logarithm coordinate. For the slope $L(P,w)=(y(P)-y(w))/(x(P)-x(w))$, put
$$
 h_{r,P}(V)=h_{0,P}(V)(\partial_P+L(P,[N]V))^r1,\qquad
 h_{r,d}=\sum_b\gamma_b h_{r,P_b}\quad(0\le r\le3).
$$
Only the slope expression is differentiated before specializing $P=P_b$. For all sufficiently large study primes these fixed functions have integral evaluations at $V_a$, $a\ne0$. Define
$$
 D_a=\frac{Y_a/(\omega(a)Y_1)-1}{\pi},\quad
 J_{r,a}=\frac{h_{r,d}(V_a)}{(\omega(a)Y_1)^r},\qquad
 Q_s=\sum_{a\ne0}\sum_{r=0}^s {s\choose r}D_a^{s-r}J_{r,a}.
$$
These expressions lie in unramified local integers. With the precise $c_p(d)$ of R6 (1) we have
$$
 \boxed{\;
 \frac{\bar\pi\,(\bar\lambda\sqrt d)^p m!}{\chi\,Y_1^m}
 \frac{c_p(d)}{\pi^2}
       \equiv A_2Q_2+\pi A_3Q_3\pmod{\pi^2}.\;}                 \tag{1}
$$
In particular $Q_2\bmod\pi$ gives the first possible digit up to the displayed units. The right side nonzero modulo $\pi^2$ implies finite usual $\Sha(E_d/\mathbf Q)[p^\infty]$ by R6. Both sides use the same selected place. For the RHS the only moving algebraic points are in the first étale group. The kernels retain the complete prime-to-$p$ marks.

## The cyclic Fourier transform and its phase

Let $K_n(P,w,s)=\sum_{\delta\in\Lambda}\langle\delta,w\rangle\overline{P+\delta}^{\,n}|P+\delta|^{-2s}$ with continuation when required, and $E_n(P)=K_n(P,0,n)$. The normalized Kronecker theta function is $\Theta(P,w)=\theta(P+w)/(\theta(P)\theta(w))$, with odd reduced theta and $\theta'(0)=1$. We use [Bannai–Kobayashi–Tsuji, arXiv:0711.1701v2, §1.1, Proposition 2.2, Appendix A Lemma A.1](https://arxiv.org/pdf/0711.1701). Its formulas give $K_1(P,w,1)=e^{-P\bar w/\mathcal A}\Theta(P,w)$ for $w\notin\Lambda$ and $E_1(P)=U(P)$ for $P\notin\Lambda$. The $\partial_P$-derivative gives $K_{j+1}(P,w,j+1)=(-1)^j\partial_P^j K_1(P,w,1)/j!$. At $w=0$ use the continued kernels (so $E_2$ is regularized). Put $H_{n,P}(V)=\langle NP,V\rangle K_n(P,NV,n)$.

Multiplication of the marks by primary $\pi\equiv1\bmod\bar\lambda$ permutes the marked orbit: write $\pi P_b=P_{b'}+\ell_b$, $\ell_b\in\Lambda$, and $\gamma_b=\chi\gamma_{b'}$. In the lattice sum for $E_n(P_b+tT)$, multiply the lattice index by $\pi$ and set $\delta=\ell_b+\beta tu+\pi\gamma$, $\gamma\in\Lambda$. The pair $(t,\gamma)$ runs over the full lattice once. Its Fourier factor is $\langle\delta-\ell_b,W_a\rangle$, and $\langle-\ell_b,W_a\rangle=\langle NP_{b'},V_a\rangle$ because $N\ell_b=\pi NP_b-NP_{b'}$. Thus
$$
 \sum_{b,\,t\bmod p}\gamma_b\zeta_p^{-at} E_n(P_b+tT)
     =\chi\pi^n\sum_{b'}\gamma_{b'} H_{n,P_{b'}}(V_a).
                                                                    \tag{2}
$$
Here $b$ runs over the original $\mathbf Z[i]/d$ marks and only $t$ is modulo $p$. For $n=2$ perform this change where $\Re s>1+n/2$; the scalar before specializing is $|\pi|^{2s}/\bar\pi^n$, yielding $\pi^n$ at $s=n$. Continuation agrees with differentiation of the completed $K_1$. Fixed nonzero frequencies have $W_a\ne O$.

Indeed $v=y/x$ satisfies $v(Z)=-E_1(Z)-E_1(T_0-Z)$, $T_0=(0,0)$: their principal parts match and both sides change sign under $Z\mapsto-Z$. Since $P_b\mapsto T_0-P_b$ preserves $\gamma_b$, the true $f_d=2\sum_b\gamma_b v(P_b+Z)$ is $-2(S_1(Z)+S_1(-Z))$, where $S_1(Z)=\sum_b\gamma_b E_1(P_b+Z)$. Its $j$th derivative has the two terms $-2(-1)^jj!\sum_b\gamma_b(E_{j+1}(P_b+Z)+(-1)^j E_{j+1}(P_b-Z))$. The R6 double Fourier expression weights $a$ by $\omega(a)^{-j}$, so the substitution $(a,t)\mapsto(-a,-t)$ combines those two contributions only after summation.

## Algebraic functions and the exact étale matrix elements

On this square lattice $\theta'/\theta=\zeta_\Lambda$ since the regularized weight-two constant vanishes under multiplication by $i$. From the theta expression,
$$
 h_{0,P}(V)=e^{-N\bar P V/\mathcal A}\Theta(P,NV).
$$
Its multipliers under translation of $V$ by the lattice are $\langle NP,\gamma\rangle=1$. Its divisor and its specified principal part give precisely the algebraic function above, independent of the lift of $P$. The divisor and its normalization give descent to the old torsion field. The zeta addition formula gives $\partial_P\Theta(P,w)/\Theta(P,w)-\zeta_\Lambda(w)=L(P,w)$. Consequently, first differentiating the unphased $K_1$ and then multiplying by the phase gives
$$
 H_{j+1,P}(V)=\frac{(-1)^j}{j!}
  \sum_{r=0}^j {j\choose r} U([N]V)^{j-r}h_{r,P}(V).              \tag{3}
$$
This expresses the real-analytic kernel on the torsion section of a rational polynomial in the additive fiber coordinate. The fixed coefficients have poles only on $E[N]$ of order at most $r+1$. To check this, $(\partial_P-\zeta_\Lambda(w))^r\Theta(P,w)$ is regular away from $w\in\Lambda$, including $w=-P$, and has pole order at most $r+1$ at $w\in\Lambda$; the phase is a holomorphic nonvanishing factor in $V$. Thus $V_a$ reduces away from all poles for large good $p$, as its reduction has order $p$. The $t=0$ term can be inserted in the double Fourier expression because $\sum_{a\ne0}\omega(a)^{-j}=0$ for $1\le j\le3<p-1$. From (2), (3), and the full R6 parity combination just proved,
$$
 M_j=-\frac{4\chi}{\bar\pi}\Omega_1^j B_j,\quad
 B_j=\sum_{a\ne0}\omega(a)^{-j}
       \sum_{r=0}^j {j\choose r}\pi^rY_a^{j-r}h_{r,d}(V_a).
                                                                    \tag{4}
$$
The factor $\pi^{j+1}/p$ from (2) and R6 accounts for both $\pi^r$ and $1/\bar\pi$. Equation (4) is an exact equality.

For an explicit local formula put $F_\alpha(X)=\prod_{\{W,-W\}\subset E[\alpha]\setminus\{O\}}(X-x(W))$, taking each unordered pair once. The division identity underlying [R51 (5)](../../Astra-2Sha-a091f83b-20261203/results/R51-fixed-rational-traces-and-the-original-ordinary-first-digit.md) is
$$
 C_\alpha(z)=\zeta_\Lambda(\alpha z)-\pi\zeta_\Lambda(z)
            =\alpha^{-1}\partial\log F_\alpha(x(z)).
$$
The two sides are elliptic, odd, and have the same residues at every kernel point (at $O$ the residue is $-(p-1)/\alpha$). At $z=W+t$ for $W\in E[\alpha]\setminus\{O\}$ the constant after $1/(\alpha t)$ on the left is $-\pi U(W)$, by the quasi-period of $\alpha W\in\Lambda$. The same constant on the right uses $x'=2y$, $x''=2(3x^2-1)$. Hence
$$
 \pi U(W)=-\frac{1}{\alpha}\left(
     \frac{3x(W)^2-1}{2y(W)}
        +y(W)\frac{F_\alpha''(x(W))}{F_\alpha'(x(W))}\right).      \tag{5}
$$
The roots and coefficients are integral at the selected prime and the denominators are units. Indeed the étale kernel points are distinct after reduction and the only coincidences in their $x$-coordinates come from the unordered pairs. None has order two. Formula (5) is an exact finite-part evaluation of the old division identity. Its second digit, or further digits needed to compute (1), can be obtained on the same first layer.

## Complete trace cancellation and the Igusa period

For each fixed $P$ there is a unique $P_0\in E[N]$ with $[\pi]P_0=P$. The distribution relation on the full étale group is
$$
 \sum_{v\in E[\bar\pi]}h_{0,P}(V+v)=\bar\pi\,h_{0,P_0}([\bar\pi]V).
                                                                    \tag{6}
$$
To prove it use $h_0=H_1$ and the continued lattice kernel. In the absolutely convergent half-plane the character sum over $v$ is zero except if $N(P+\gamma)\in\pi\Lambda$, where it is $p$. Writing $P+\gamma=\pi(P_0+\delta)$ in this class and using $\langle\pi z,V\rangle=\langle z,\bar\pi V\rangle$ gives the claimed formula after evaluation at $s=1$, with scalar $p/\pi$. Alternatively continue the formula initially at a generic $V$ away from the kernel and then take the meromorphic limit. The Laurent expansion at the origin is $h_{0,P}(V)=1/(NV)+U(P)+O(V)$. Taking its constant in (6) gives $\sum_{v\ne O}h_{0,P}(v)=\bar\pi U(P_0)-U(P)$. The weighted sums of both terms vanish: $\sum_b\gamma_b U(P_b)=-f_d(O)/4=0$ by rank two and R6, and the pullback $P\mapsto P_0$ permutes these old marks up to their common Jacobi sign. Therefore $Q_0=0$ exactly.

The role of the Igusa normalization can be removed using just the same first layer. Let $W^\vee$ be R49's matched frame with $e_p(T,W^\vee)=\zeta_p$ and $e_p(Z,W)=\langle pZ,W\rangle$. As $pT=\beta u\bar\pi$, we have $W_1=[-\pi]W^\vee$ by the character convention. On $E[\bar\pi]$, $[-\pi]$ is the residue integer congruent to $-\pi$ at $\bar\pi$, whose value at our place is congruent to $-\bar\pi\bmod\pi$. Thus R49 (1), (4) yield $Y_1\equiv-pU(W^\vee)\equiv\Omega_1^{-1}\bmod\pi$. This uses only R49's first digit.

Set $c_1=3A_3-2A_2$, $c_2=A_2-3A_3$, $c_3=A_3$. In this paragraph $c_j$ are combination coefficients, distinct from $c_p(d)$. The zero mass and zero logarithmic moment of R6 (5) give
$$ M_j=\int_{\mathbf Z_p^\times}e^{j\log_p x}\,d\mu_d
     \equiv (j^2/2)\int_{\mathbf Z_p^\times}(\log_p x)^2d\mu_d
                   \pmod {p^3}.
$$
As $\sum c_j j^2=m^2$ and $\sum c_j j^3=m^3$, we have $\sum c_j(j-m)M_j\in p^3$. For every $\kappa\equiv1\bmod p$ the binomial expansion now gives
$$ \sum c_j\kappa^{j-m}M_j\equiv\sum c_j M_j\pmod {p^4}.          \tag{7} $$
Indeed the quadratic error is in $p^4$ because all $M_j\in p^2$. Inserting $\kappa=Y_1^{-1}/\Omega_1$ shows that after division of R6 (3) by $\Omega_1^m$ we may replace every occurrence of $\Omega_1$ by $Y_1^{-1}$. Such a replacement in an isolated $M_j$ would in general change its fourth digit.

Finally $B_j/Y_1^j=\sum_{s=0}^j{j\choose s}\pi^sQ_s$ by the binomial theorem. In $\sum c_j B_j/Y_1^j$ the constant term is zero by (6). The degree-one coefficient is zero because $\sum j c_j=0$. The coefficients of the second and third terms are $\sum{j\choose2}c_j=A_2$ and $\sum{j\choose3}c_j=A_3$. Substitution in (4) and R6 (3) proves (1). Thus (1) tests the original second and third digits with division polynomial (5), fixed tame rational functions, and no $p$-adic period or higher division layer.

R49 already supplies the étale additive-coordinate unit, its linear reduction, its Igusa normalization at arbitrary depth, and a distinct anticyclotomic full trace. R51 gives the governing division identity. Here the cyclic Fourier change, the original marked phase, (6), and the scale cancellation (7) give (1) for R6's individual curves and its actual CLS coefficient. The second and third moments in (1) remain sums over varying étale torsion; their nonvanishing for infinitely many $p$ is open here.

## A generator-free trace in the old field

As a check on the indexing, changing $W_1$ to $[b]W_1$ gives
$$
 D'_a=\frac{D_{ab}-D_b}{1+\pi D_b},\qquad
 J'_{r,a}=\frac{J_{r,ab}}{(1+\pi D_b)^r},\qquad
 Q'_s=(1+\pi D_b)^{-s}\sum_{k=0}^s{s\choose k}(-D_b)^{s-k}Q_k.
$$
Formula (4) for $j=1$, $Q_0=0$ and $M_1\in p^2$ imply $Q_1\in\pi\mathcal O$. Thus $Q_2\bmod\pi$ is independent of the chosen generator.

In fact the whole two-digit test can be computed by a trace over the original field with no generator or Teichmüller indices at all. On the ordinary special fiber the $p$-power Frobenius is $[\pi]$: here $\pi=\psi_1(\mathfrak p)$ is R6's Frobenius for this model, at its connected prime. For $W\in E[\bar\pi]\setminus\{O\}$, coefficients of (5) lie in $I$ and arithmetic Frobenius raises integral residues to their $p$th powers. Its action on these étale points is $[\pi]$, whose integer scalar is $\bar\pi\bmod\pi$ at our chosen place. Thus $Y(W)^p\equiv Y([\pi]W)\equiv\bar\pi Y(W)\bmod\pi$. Since $Y(W)$ is a unit, we can set
$$
 X(W)=\left(Y(W)^m/\bar\pi\right)^{1/m}\in1+\pi\mathcal O,\quad
 \tau(W)=Y(W)/X(W),\quad D(W)=(X(W)-1)/\pi .
$$
The indicated root in the principal units is unique, as $p\nmid m$. Now $\tau(W)^m=\bar\pi$. For $W=[a]W_1$, the ratio $\tau(W)/\tau(W_1)$ is in $\mu_m$ with reduction $a$, hence equals $\omega(a)$. Moreover $\tau(W_1)\equiv Y_1\bmod\pi$. In (7) choose the equally valid period substitute $\tau(W_1)^{-1}$. With $H=E[\bar\pi]\setminus\{O\}$, define
$$
 \mathcal Q_s=\sum_{W\in H}\sum_{r=0}^s {s\choose r}
       D(W)^{s-r} X(W)^r
       \frac{h_{r,d}([N^{-1}\bmod p]W)}{Y(W)^r}.
$$
Exactly the expansion after (7), now using $\tau(W_1)^m=\bar\pi$, gives
$$
 \boxed{\quad
 \frac{(\bar\lambda\sqrt d)^p m!}{\chi}\frac{c_p(d)}{\pi^2}
       \equiv A_2\mathcal Q_2+\pi A_3\mathcal Q_3\pmod{\pi^2}.
       \quad}                                                       \tag{8}
$$
Even extracting local roots is unnecessary for this precision. Compute $L(W)=(Y(W)^m/\bar\pi-1)/\pi$ in the ring of integral functions on the finite étale scheme $H$. The congruence just proved at every geometric point ensures exact divisibility by $\pi$ in this ring. Then
$$
 D(W)\equiv L(W)/m+\pi{1/m\choose 2}L(W)^2\bmod\pi^2,
 \qquad X(W)=1+\pi D(W).
$$
These formulas respect Galois and give (8) by ordinary algebra traces of explicit elements of the finite étale algebra, after adjoining the fixed tame marks if needed. Thus its value modulo $\pi^2$ lies in the old coefficient ring. The exponent $m$, the divisor polynomial in (5), and the rank of the finite étale algebra still vary with $p$. Field descent has not bounded the rational heights of representatives or proved nonvanishing.

For a direct trace polynomial let $l=L(W)$ and $H_r=h_{r,d}([N^{-1}\bmod p]W)/Y(W)^r$. Writing $\operatorname{Tr}$ for the sum over the geometric points of $H$, the exact two-digit RHS of (8) is
$$
 \begin{split}
 \operatorname{Tr}\bigg[&
       \tfrac12 l^2 H_0+m l H_1+\tfrac12m^2 H_2\\
   &+\pi\Big(-\tfrac13l^3 H_0+
       \tfrac12m(m-1)l H_2 + A_3 H_3\Big)\bigg]\pmod{\pi^2}.
 \end{split}                                                       \tag{9}
$$
Indeed $D=l/m+\pi (1-m)l^2/(2m^2)\bmod\pi^2$ and $X=1+\pi l/m\bmod\pi^2$. Substitution in the two binomials for $\mathcal Q_2,\mathcal Q_3$ gives zero for the correction in $\pi l^2H_1$. Its other three correction coefficients are $-1/3$, $m(m-1)/2$, and $A_3$. In particular the first possible digit of (8) is $\tfrac12\operatorname{Tr}(l^2H_0-2l H_1+H_2)\bmod\pi$. Formula (9) uses only the first étale torsion scheme of order $p$ with the identity removed, rational operations, the fixed marked functions, and the exact division defining $l$.