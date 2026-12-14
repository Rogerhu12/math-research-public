# R4043 — Five true Frobenius traces put the entire unknown ordinary digit on one fixed logarithmic differential after explicit old-unit terms

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-five-true-frobenius-traces-put-the-entire-unknown-ordinary-digit-on-one-fixed-logarithmic-differential-after-explicit-old-unit-terms.md)。以下保留全部证明正文。

# Five true Frobenius traces put the entire unknown ordinary digit on one fixed logarithmic differential after explicit old-unit terms

On $E:y_E^2=x_E^3+225$ retain $t=-x_E/y_E$, $\alpha=G\,dz$ and the actual split CM Frobenius $\Phi=[\pi]$ of the [canonical jet formula](../notes/2026-12-14-two-canonical-arithmetic-jets-of-the-fixed-elliptic-parameter-give-the-third-witt-digit-of-the-original-central-moment.md). Put $e=p-1$, $g_e=[z^e]G$, and
$$
 Y=\frac{\Phi^*t-t^p}{\pi t},\qquad
             \beta=\frac{\alpha}{t^p}\left(3-3Y^p+Y^{2p}\right).
$$
Use the fixed old field over which $D=E[90]$ splits and exclude its finitely many bad primes. If $\mathcal U$ is the primitive old pole set and $r_U=\operatorname{Res}_U\alpha$, define, at the label $W=\Phi^5U$,
$$
             s_W=r_U\,t(U)^{-p}(3-3Y(U)^p+Y(U)^{2p}).                 \tag{1}
$$
All $t(U)$ are units and $Y(U)$ is an integral Fermat quotient of fixed old values, with $\Phi U$ a permutation of the fixed set.

Let $\eta_p$ be the unique $\mu_6$-invariant logarithmic differential with residues $s_W$ at the primitive old marks and $-(\sum_Ws_W)/3$ at each of the three nonzero points of order two, with no other poles. It is an explicit combination of fixed old logarithmic differentials: for one nonzero point $B$ of order two take functions with divisor $90(W)-90(B)$, weight their logarithmic derivatives by $s_W/90$, and average over the six rotations. Then, as global meromorphic differentials **modulo $p^3$**,
$$
 \boxed{\displaystyle
              (\Phi^5)_*\beta-\eta_p
                 \equiv \frac{g_e}{4}\,d\log(x_E/y_E^2).}              \tag{2}
$$
The actual $g_e$ is in $p^2\mathcal O$, and $-2g_e/(hp^2)\bmod p$ gives the original normalized quadratic moment, $h=p/\pi$. Thus (2) identifies its one remaining direction with a fixed rational logarithmic differential on $E$. It does not identify its coefficient independently of the original moment.

## Uniform local bounds for the genuine trace

Each of the fixed zeros and poles of $t$ has order one. Write $D_i=(\Phi^i)^*D$. Since $Y$ is integral at the generic point of the special fiber by the Frobenius congruence, $\beta$ has no vertical pole there. Its horizontal poles are bounded by
$$
               A_0 D_0+A_1D_1,\qquad
        A_0=2p(p+1)+p+1,\quad A_1=2p .
$$
In fact the poles of $Y$ are bounded by $(p+1)D_0+D_1$, and the remaining factor is $t^{-p}\alpha$. This bound allows cancellation but does not require it.

On the residue disc of $S\in D$ let $F_i(P)=t(\Phi^i(P-S))$ for $i=0,1,2$. The local zero divisor of $F_i$ is precisely the portion of $D_i$ in this disc. Multiplication of $\beta$ by $F_0^{A_0}F_1^{A_1}$ gives an integral regular relative differential in the completed local ring. Indeed the horizontal pole bounds and the absence of a vertical pole give regularity in codimension one, and regularity follows from normality of the smooth integral model (the relative dualizing sheaf is invertible). This step includes the divisions by $\pi$ in $Y$ before any powers are taken.

For $i=0,1$ one has $F_2\equiv F_i^{q_i}\bmod p$ with $q_i=p^{2-i}$. At precision $p^b$, $F_2^{\,\lceil A_i/q_i\rceil+b-1}/F_i^{A_i}$ lies in the image of the regular ring in its localization modulo $p^b$. Expand the numerator binomially from $F_2=F_i^{q_i}+pH_i$ with $H_i$ integral. All terms with fewer than $b$ factors of $p$ have nonnegative $F_i$ exponent. All others vanish in that localization. Hence multiplication by $F_2^{M_b}$ makes $\beta$ regular modulo $p^b$, where one may take
$$
                    M_b=3+2+2(b-1)=2b+3
$$
for all sufficiently large $p$. The trace of regular relative differentials for the finite flat isogeny preserves regularity, also modulo $p^b$. Locally this is the dualizing trace: the formal map is finite of degree $p^2$ on this disc, and dividing by its derivative gives the inverse different before taking the ordinary field trace. Equivalently apply finite duality to the completed relative dualizing modules and reduce; the trace is compatible with localization. As $F_2$ is a pullback of the parameter at $\Phi^2S$, the projection formula proves that at each old target mark any Laurent coefficient of pole order $k>M_b$ in $(\Phi^2)_*\beta$ has valuation at least $b$. Elsewhere the trace is regular. This is a congruence of integral forms on the punctured model; in characteristic zero trace need not decrease pole orders.

In particular $b=3$ gives the fixed module $H^0(E,\Omega(9D))\bmod p^3$ after two traces. Integral lifting from the reduction of this module is valid since $H^1(E,\Omega(9D))=0$, by positive degree and Serre duality. On such a lift, three further traces leave only simple poles modulo $p^3$. Indeed a pole of order $2\le k\le9$ at an old point, in the translated invariant parameter $z_S$, has its principal coefficient multiplied by $\pi^{3(k-1)}$. The old points are permuted, the other branches over that old point are regular, and the parameter change through the required principal part is integral for $p>11$. The simple coefficient is permuted without any multiplier. These same traces are integral on the open complement modulo $p^3$, so the result is independent of the lift. We have therefore obtained a vector in $H^0(E,\Omega(D))\bmod p^3$.

## All residues outside the two-point orbit of order three and the three-point orbit of order two

At a primitive mark only the original simple pole of $\alpha$ contributes: no inverse image of a zero or pole of $t$ has that image under $\Phi^5$. The traced residues there are exactly (1). All remaining possible poles map to a zero or pole of $t$. The zeros are $O$ and $S_\pm=(0,\pm15)$; the poles are the three points $B_i$ of order two. The zero set is the CM subgroup of order three, which $\Phi$ permutes. At each zero $S$, $Y$ is regular on its whole disc: $t$ has a simple zero there and $\Phi^*t$ also vanishes there. In particular $\beta$ has only the single potential pole $S$ in that disc. Thus its local residue accounts for the entire residue over $\Phi^5 S$, without any missing connected preimages.

At these zeros $Y(S)=1$. Indeed the $z$-slope of $t$ is $1$ at $O$ and $-2$ at either $S_\pm$ by the curve equation; the slope is the same at $\Phi S$. In the Taylor expansion about $S$, in an integral uniformizer and modulo its $p$th power, $Y^p-1$ is divisible by $p$. As $Y(S)=1$ the difference between $3-3Y^p+Y^{2p}$ and $Y^{-p}$ is $(Y^p-1)^3/Y^p$, and thus makes zero contribution modulo $p^3$ to $\operatorname{Res}_S\beta$.

At $S=O$ the preceding residue is therefore $g_e\bmod p^3$ by the canonical jet formula. At $S=S_\pm$ the same residue is $(-2)^{-p}[z^e]G(S+\exp_E z)\bmod p^3$. Here is the parameter check. These two points are fixed by the cubic CM units, so the local series for $t$ at either has first term $-2z$ and next possible degree four. Consequently $(Yt)(S+\exp_E z)\equiv -2z\bmod(p^3,z^p)$: through degree less than $p$ it equals $\pi^{-1}t(\Phi S+\exp_E(\pi z))$. The invariant logarithm and its inverse are integral through those degrees. For the residue one can change to this unit-linear parameter divided by $-2$; the possible error from its degree $p$ in the differential vanishes because $G(S)=0$.

For this last vanishing and the required high derivatives, the sum of $G(P+S)$ over the subgroup of order three is identically zero. Indeed the primitive old weight at the ramified prime over three has zero sum on the deepest lifts; the translated sum thus has no poles. Its constant must vanish by commuting with the norm-one old character trace for multiplication by $91$, whose action on elliptic functions is $\sum_{T\in E[91]}G(P+T)=91G(91P)$. The [primitive source and its old distribution](../notes/2026-12-13-rigidity-of-the-primitive-source-and-the-exact-single-prime-cost-of-a-spurious-central-order.md) specify these weights. Now $G$ is even, $G(O)=0$, and $e$ is even. Hence $G(S_\pm)=0$, and at either of them the coefficient $[z^e]G(S_\pm+\exp_Ez)$ is exactly $-g_e/2$. Since $g_e$ is divisible by $p^2$ and $(-2)^{-p}\equiv -1/2\bmod p$, each traced residue at order three is $g_e/4\bmod p^3$.

Finally $\beta$ is invariant under $\mu_6$ because $\alpha$ has character one in the exponent convention, $t$ has that same character, $p\equiv1\bmod6$, and $Y$ is invariant. The three *full traced* residues at $B_i$ are therefore equal. Their common value follows from the global residue theorem: it is $-g_e/2-(\sum_Ws_W)/3\bmod p^3$. This uses all inverse images above the orbit and does not replace their individual Laurent expansions by a linear local parameter. Subtract $\eta_p$. The remaining residue vector has weights $g_e$, $g_e/4$, $-g_e/2$ at $O$, each $S_\pm$, each $B_i$ respectively. Since
$$
 \operatorname{div}(x_E/y_E^2)=4(O)+(S_+)+(S_-)-2\sum_i(B_i),
$$
they are the residues in (2). A $\mu_6$-invariant holomorphic differential is zero, also modulo $p^3$ for large $p$, as a primitive sixth root acts on $\omega_E$ by a unit different from one modulo $p$. This proves (2). The degree-two orbit data are accounted for by symmetry and residue balance, so they do not supply an independent lower bound for $g_e$.
