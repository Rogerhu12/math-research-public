# R1317 — 典范普通 Frobenius 与原留数的权十四形式

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-canonical-ordinary-frobenius-and-a-weight-fourteen-form-for-the-original-heegner-residue.md)。以下保留全部证明正文。

# The canonical ordinary Frobenius and a weight-fourteen form for the original Heegner residue

Let $p$ be a sufficiently large prime inert in $\mathbf Q(\sqrt{-3})$, $N=(p+1)/3$, and $Y=j$. Work with the actual old toric numerator for $B=E_{-8}$ on the fixed marked cover in R1295 and R1296. Write $\omega_B=\mathcal P_B^*\omega_A$ for its invariant differential, including the original old translates and twist through $A=E_{-72}$. On the marked canonical disk write $dL=\omega_B$ and let $\ell(Y)$ be the trace of its centered elliptic logarithm through the three branches of $Y=6912t^3/(27+4t^3)$. The differential $d\ell$ is the trace of $\omega_B$. All fixed fine markings, maps, and coefficients have good integral models away from finitely many primes. Over a residue field large enough for these data we use absolute Cartier, with the inverse-Frobenius convention on coefficients.

We compute the original third digit $3C_p/p^2$ of R1305, equivalently $-3h_{B,p+1}/(p\lambda_p)$ modulo $p$. Here $C_p$ is the complete original first-shell residue. The calculation identifies the full weighting as a difference of two readings of the canonical Frobenius and returns its product with the original differential to weight fourteen on the same fixed level. It leaves the frequency of a nonzero original reading open.

## The native principal part

Use the characteristic-zero polynomials of R1312. Thus $H_{-3p^2}(Y)=Y^N-pU(Y)$ is monic Eisenstein, $\deg U<N$, and $\Phi_p(0,Y)=H_{-3p^2}(Y)^3$ for the symmetric classical modular polynomial. Put $U_0=U(0)$, a unit, and define $V$ by
$$
 \Phi_{p,X}(0,Y)=-Y(1+pV(Y))+c_0,\qquad c_0=\Phi_{p,X}(0,0)\in p^3\mathbf Z_p .
$$
Indeed symmetry gives $c_0=3H(0)^2 H'(0)$. Write $V_0=V(0)$, $q=U/Y^N$, and $\operatorname{pp}$ for the strictly negative Laurent powers in $Y$. A logarithm of a formal series with constant $1$ inside a principal part below uses only its indicated finite Taylor truncation. Its needed coefficients through degree $N-1$ are integral since $N<p$. Set
$$
 Q_p=-\frac32q^2+
 \operatorname{pp}\left(q\left\{\frac{\log(U/U_0)-1}{N}-(V-V_0)\right\}\right)\pmod p. \tag{1}
$$
Its pole has exact order $2N$ and leading coefficient $-3U_0^2/2$. We have
$$
 3C_p/p^2=\operatorname{Res}_{Y=0} Q_p(Y)\,d\ell(Y)\qquad\bmod p. \tag{2}
$$
For the verification use the four terms in R1312 and $D=Y\partial_Y$. The quadratic term uses $U(NU-DU)=(2N-D)U^2/2$. In degree $N$ one can move $D$ from one series onto the other as $N-D$. In particular $(N-D)\{U(\log(U/U_0)-1)/N\}=-U+(U-DU/N)\log(U/U_0)$. The $V$ term in that result is exactly $-[Y^{N-1}]U(V-V_0)\ell'$. Applying these identities to each $\ell_kY^k$ gives (2). All derivative indices $1\le k\le2N$ are $p$-units. No first-shell branch or old character has been removed in the integration by parts.

## The canonical Frobenius at the punctured ordinary generic point

Take the $p$-adic completion of $\mathbf Z_p[[Y]][1/Y]$. Modulo $p$ this is the Laurent field $\mathbf F_p((Y))$. There is a unique $X=\varphi(Y)\equiv Y^p\bmod p$ satisfying $\Phi_p(X,Y)=0$: at $X=Y^p$, the reduced polynomial $(X^p-Y)(X-Y^p)$ has derivative $Y^{p^2}-Y$, a unit. This is the ordinary connected-subgroup branch. More explicitly one may first Hensel lift over the $p$-adic completion of $\mathbf Z_p[Y,(Y^{p^2}-Y)^{-1}]$. Its special fibers are in the ordinary locus since the supersingular invariants lie in $\mathbf F_{p^2}$. The ordinary quotient by the canonical subgroup reduces to relative Frobenius on every fine elliptic-curve chart and satisfies the modular polynomial. The uniqueness just proved descends its $j$-value and maps it into our punctured Laurent ring. This use of formal Laurent digits imposes no analytic continuation of the periods through the supersingular center.

Write $G=\varphi(Y)/Y^p\in1+p\widehat{\mathbf Z_p[[Y]][1/Y]}$. Choose any integral polynomial $K=1+O(Y)$ whose truncation modulo $(p,Y^N)$ agrees with
$$
 \left[\left(\frac{\Xi(Y)}{\xi Y}\right)^{-1/3}\right]_{<N};
$$
here $\Xi=\tau^3$ and $\xi=[Y]\Xi$ in the fixed algebraic period frame of R1313. That result proves this truncation integral, with reduction $U/U_0$. Put
$$
 r(Y)=Y/K(Y)^3,\qquad G_r=\frac{r(\varphi(Y))}{r(Y)^p},\qquad c=[Y^0]G.
$$
Then the complete principal part is
$$
 Q_p=\frac{\operatorname{pp}\bigl(\log G-(1-3p)G_r/c+1\bigr)}{3p^2}\pmod p. \tag{3}
$$
The assertion includes divisibility of the displayed principal part before reduction. The constant of the expression inside $\operatorname{pp}$ need not be divisible by $p^2$.

Here are precision details for (3). Substitute $X=Y^pG$ into the modular polynomial and divide by $Y^{p+1}$. Its constant and linear pieces give $(1-pq)^3-(1+pV)G\bmod p^3$. Each term of degree $a\ge2$ in $X$ is $A_a(Y)Y^{(a-1)p-1}G^a$, $A_a$ integral. Its reduction, summed over $a\ge2$, is zero at $G=1$, since the full special polynomial vanishes there. The derivative of the full reduced equation at $G=1$ is a unit of $\mathbf F_p[[Y]]$ with constant $-1$. To second order write $G=1+p g_1+p^2g_2\bmod p^3$, choosing coefficient lifts successively. At order $p$ the residual at $1$ has pole at most $N$, because the higher-degree sum at $1$ lies in $pY^{p-1}\mathbf Z_p[[Y]]$. Division by the reduced derivative gives a representative $g_1$ with pole at most $N$. After insertion of that representative the residual for $g_2$ has pole at most $2N$, by the quadratic binomial expansion and the preceding bound. This also gives an integral lift of $g_2$ with pole at most $2N$. Inserting both into the higher-degree sum now shows that its $p$ term begins at $Y^{p-1-N}$ and its $p^2$ term begins at $Y^{p-1-2N}$. Both exponents are positive and the former exceeds $N$. These bounds hold for the sum before reduction by subtracting its term at $G=1$ (already divisible by $pY^{p-1}$); choosing integral coefficient lifts within a given Laurent lower bound never worsens that bound. Dividing by $1+pV$ shows that $G$ agrees to this precision with $(1-pq)^3/(1+pV)$ up to errors $pY^{p-1-N}$ and $p^2Y^{p-1-2N}$. Such errors do not affect the principal part of either $G$ or $\log G$ through $p^2$, and give $c\equiv1-pV_0\bmod p^2$.

In particular $\operatorname{pp}\log G=\operatorname{pp}(-3pq-3p^2q^2/2)\bmod p^3$. In $G_r=G K(Y)^{3p}/K(\varphi)^3$ the nonconstant coefficients of $K(\varphi)$ at the successive digits $i=0,1,2$ begin at least at $Y^{p-iN}$. Its inverse has the same bounds. After multiplying by a series whose digit $i$ has pole at most $iN$, no such term affects a principal part through digit two, since $p-2N>0$. Also $K(Y)^{3p}\equiv1\bmod(p,Y^{2N+1})$, and $K(Y)^{3p}\equiv1+3p\log K(Y)\bmod(p^2,Y^N)$, as $N<p$. Consequently
$$
 \operatorname{pp}(G_r/c)=
 \operatorname{pp}\{-3pq+p^2(3q^2+3q(V-V_0)-9q\log K)\}
 \pmod{p^3}.
$$
Subtract as in (3), use $N^{-1}=3$ in the residue field and $\log K\equiv\log(U/U_0)\bmod(p,Y^N)$. This proves (3) with its given sign and scalar. Only the integral truncated horizontal gauge has been used. It does not assert that a globally fixed rational coordinate is equal to the full period.

## A fixed weight and the original marked jet

Let $X$ be a fixed smooth full tame cover on which the several old translates defining $\mathcal P_B$ are maps. Sum the pullbacks of $\omega_A$ with the specified original coefficients; all are holomorphic differentials. This can equivalently be done linearly over the fixed coefficient field on one common cover. At the selected CM point $P_*$ the trace-residue identity for the completed map $t\mapsto Y$ gives
$$
 \operatorname{Res}_{P_*}Q_p(j)\omega_B
   =\operatorname{Res}_{Y=0}Q_p(Y)d\ell .
$$
There is no further factor of three: $d\ell$ is the trace. Cartier kills all local exponents except those of the form $pi-1$, sending $b\,t^{pi-1}dt$ to $b^{1/p}t^{i-1}dt$. Thus the $p$th root of (2) is the residue of $\mathcal C(Q_p(j)\omega_B)$ at $P_*$. This differential has poles only at $j=0$, of order at most three, since $j$ has order three on the whole fine fiber and $3(2N)=2p+2$. It is holomorphic at every cusp.

In the modular-form trivialization let $f_B$ denote the exact weight-two cusp form corresponding to $\omega_B$ under Kodaira--Spencer (all coefficients and old translates retained). Write $Q_p=\sum_{k=1}^{2N}q_kY^{-k}$. On the same fine level form the cusp form of weight $12p+2$
$$
 D_p=f_B\sum_{k=1}^{2N}q_k E_4^{\,3(p-k)}\Delta^k .
$$
Its coefficient section is $E_4^{3p}Q_p(j)\omega_B$, since $j=E_4^3/\Delta$. Relative Cartier with the projection formula yields the cusp form
$$
 g_p=E_4^3\,\mathcal C\{Q_p(j)\omega_B\},\qquad
 g_p\in S_{14}(X). \tag{4}
$$
In this notation the corrected weight of a differential under Kodaira--Spencer is two. Indeed $E_4$ has a simple zero along the fine $j=0$ fiber and no other zeros away from it, for $p>3$, which clears the poles just bounded. At a cusp with fixed parameter $v$ and fixed Tate trivialization, a differential $a(v)\,dv/v$ is carried to the series $\sum a_{pn}^{1/p}v^n\,dv/v$. Applying this to $D_p$ with the $p$th-power factor $E_4^{3p}$ proves the same coefficient extraction for (4); a cusp-width normalization, if needed, is the fixed Kodaira--Spencer scalar in both expressions. Thus a fixed number of initial $pn$-indexed coefficients suffices, by the injectivity of a fixed cusp jet on $S_{14}$ (away from finitely many primes this also follows from an integral basis and a fixed nonzero maximal minor). On a disconnected full-level model use one cusp on every relevant component.

Finally, in any fixed uniformizer $t$ at $P_*$ and any fixed Hodge trivialization, let $E_4=t e(t)$, $e(0)\ne0$, and write $g_p=\widetilde g_p(t)\,dt$ after trivializing the extra twelfth power. The original scalar, with inverse Frobenius on coefficients, is exactly
$$
 (3C_p/p^2)^{1/p}=[t^2]\bigl(\widetilde g_p(t)/e(t)^3\bigr). \tag{5}
$$
The weight and the linear functional in (5) are fixed at the original old mark (or its transported conjugate). The vector $g_p$ and its full coefficient kernel still depend on $p$. The nonzero highest pole of (1) does not establish a nonzero value of the functional. No infinite-prime nonvanishing is deduced here.
