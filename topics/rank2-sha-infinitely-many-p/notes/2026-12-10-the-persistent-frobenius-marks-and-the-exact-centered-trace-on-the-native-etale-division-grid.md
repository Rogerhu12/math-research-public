# The persistent Frobenius marks and the exact centered trace on the native étale division grid

Let $E:y^2=x^3+1$ be the fixed oscillator curve, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and $p=6k+1>7$. Use the marked ordinary generator $\pi$ giving Frobenius on $E\bmod p$ and the unit $\alpha=\bar\pi$ at the chosen place. On the complement of $O$ and $x=0$, the canonical coordinate regulator of [the native residue calculation](2026-12-10-the-scalar-theta-trace-and-a-global-polynomial-primitive-for-the-native-ordinary-residue.md) is
$$
 R^x_p(P)=\frac1{2p}\log_p\frac{x(P)^p}{x([\pi]P)},\qquad
 \overline{R^x_p}=t^{-k}Q_c(t)/H,\quad t=x^{-3},\quad
                  H=\alpha\bmod p,\quad \deg Q_c=3k .              \tag{1}
$$
We take $\log_p(p)=0$. Where $x$ is a good unit the quotient in (1) is a principal unit. The reduction in (1) is the actual divided Frobenius used in the rational logarithmic differential for $E_{225}$. We identify its persistent marks, its first reduction on the entire primitive étale tower, and an exact nonzero centered reading of the same regulator on that tower.

## An elementary global classification on the coordinate curve

For a torsion point $P\ne O$ of $E(\overline{\mathbf Q})$,
$$
 x(P)\in\mu_\infty
        \quad\Longleftrightarrow\quad
                  P\in E[2]\setminus\{O\}.                          \tag{2}
$$
Indeed even $x(P)\in\mathbf Q^{\mathrm{ab}}$ forces $P\in E[4]\cup E[2\delta]$. To prove this stronger bound use the commuting action on this abelian coordinate of complex conjugation and an arithmetic Frobenius in $G_K$ at a prime above 7. On all prime-to-7 torsion that Frobenius acts by its CM generator $\pi_7$, and complex conjugation changes this to $\bar\pi_7$. The group commutator fixes $x(P)$, hence sends $P$ to $P$ or $-P$. On the prime-to-7 part of $P$ this forces multiplication by $\pi_7-\bar\pi_7$ or $\pi_7+\bar\pi_7$ to annihilate the point. Likewise the commutator at 13 gives the same alternative for the 7-primary part, now with $\pi_{13}$. These comparisons need no assertion about the ramified action of either Frobenius on torsion of its own residue characteristic.

At 7 and 13 all three nonzero two-torsion points are rational, as is the point $(0,1)$ of order three. The Hasse intervals and divisibility by 12 therefore give order 12 in each field. Thus $\pi_7=-2\pm\delta$ and $\pi_{13}=1\pm2\delta$. Neither $2$ nor $4\delta$ has norm divisible by 7, so the 7-primary part vanishes. The calculation at 7 gives the claimed alternatives $E[4]$ and $E[2\delta]$. To finish (2), the coordinates on $E[\delta]\setminus\{O\}$ have $x=0$. On $E[2\delta]$ the other points outside $E[2]$ are obtained by adding $(0,\pm1)$ to $T_e=(e,0)$, $e^3=-1$, giving $x=-2e$. On $E[4]\setminus E[2]$ set $x=e u$ with $[2]P=T_e$. The duplication formula is $(x^4-8x)/(4(x^3+1))$; it gives $(u^2-2u-2)^2=0$. Neither $1+\sqrt3$ nor $1-\sqrt3$ has absolute value one. The three values $e$ are roots of unity, proving (2).

## Lifting the roots of the divided coordinate

Every point $P_0\in E(\overline{\mathbf F}_p)$ has its canonical torsion lift $\widetilde P_0$ over the integers of the maximal unramified extension. For the prime-to-$p$ part this is the usual étale lift. For the $p$-primary part use the étale summand of the split CM $p$-divisible group, i.e. the $\bar\pi$-primary summand at the marked place. Over each finite residue extension splitting a point and its endomorphism action these lifts are unique in the indicated summands. In particular $[\pi]\widetilde P_0=\varphi\widetilde P_0$ for Witt Frobenius $\varphi$, by the corresponding relation after reduction. The lift is an algebraic torsion point; the finite local extensions here do not change the global classification (2).

Suppose $x(P_0)\ne0,\infty$, write $u=x(\widetilde P_0)$, and let $[x(P_0)]$ denote its Teichmüller representative. For every $n\ge0$ one has
$$
 v_p\big(R^x_p(\widetilde P_0)\big)\ge n
           \quad\Longleftrightarrow\quad
             u/[x(P_0)]\in1+p^{n+1}\mathcal O_{\mathrm{nr}}.         \tag{3}
$$
In fact $2pR^x_p=(p-\varphi)\log_p u$, and $v_p((p-\varphi)b)=v_p(b)$ for $b\ne0$ since $\varphi$ is isometric. The ordinary logarithm is an isometry on the principal units in this unramified ring. The same valuation identity holds for $\log_p(x(\widetilde P_0)^{p^j}/x([\pi]^j\widetilde P_0))/(2p)$ at every $j\ge1$, using $p^j-\varphi^j$ in place of $p-\varphi$. Thus the points remaining in (3) for every $n$ are precisely the three nonzero two-torsion marks, by (2). For a fixed $p$, already the $n=1$ locus off $x=0,\infty$ is finite by (1). Taking the maximum of the finitely many finite valuations shows that for sufficiently large $n$ the locus in (3) consists just of these three marks.

This assertion concerns the same canonical torsion lifts at every depth. Roots of a lift of the single polynomial $Q_c$ in an unspecified formal disk can deform with depth. Its simple roots lift without imposing the canonical torsion condition, so that procedure by itself gives no such exclusion.

## Every sufficiently deep primitive disk

Let $P$ have exact order $\bar\pi^m$ on the original étale tower. One may also add any fixed old prime-to-$p$ torsion mark $A$. Put
$$
                       e_p=v_p(\alpha^{p-1}-1).
$$
Then for $m>e_p$ all the $t(A+P)$ avoid the entire zero set of $Q_c$ after reduction, and
$$
                   v_p(\log_p x(A+P))=1 .                          \tag{4}
$$
Indeed the fiber of $t=x^{-3}$ on the elliptic curve is a single orbit under $\mu_6$; none of these points meets a branch with stabilizer or $x=0,\infty$ since its residue has a nonzero $p$-primary component. If $f$ is the residue degree of $t(A+P)$, Frobenius to the $f$th power sends $A+P$ to a sixth-root multiple. Projecting to the $p$-primary part gives $\pi^fP=\zeta P$. On the étale CM summand this requires $\alpha^{6f}\equiv1\bmod p^m$, under the conjugate marking on that summand. The order of the principal-unit part of $\alpha\bmod p^m$ is $p^{m-e_p}$ when $m>e_p$. Thus $p\mid f$, impossible for a root of $Q_c$ of degree $3k<p$. Applying (1) and (3) proves (4) on all these disks. There is an explicit depth bound $e_p\le k$. Choose $\zeta\in\mu_6$ congruent to $\alpha^k$ at the marked place. Since $p\nmid6$, $v_p(\alpha^k-\zeta)=e_p$. Its nonzero integral norm has absolute value at most $(p^{k/2}+1)^2<p^{k+1}$. This proves the bound, without a non-Wieferich assumption.

## A complete primitive sum at the actual two-torsion mark

Write $\lambda_m=\bar\pi^m$ and $P\in E[\bar\pi^m]^{\mathrm{prim}}$ for the difference of the full kernel and its parent. The original $x$ has divisor $[(0,1)]+[(0,-1)]-2[O]$. Both CM generators preserve it; they fix $(0,1)$ since this is rational, Frobenius fixes it, and $p\equiv1\bmod3$. The norm under $[\lambda_m]$ is consequently a scalar times $x$. The scalar is fixed by the original CM division polynomial:
$$
       \prod_{P\in E[\lambda_m]}x(Z+P)
                        =\psi_{\lambda_m}(0)^2\,x([\lambda_m]Z),
             \qquad \psi_{\lambda_m}(0)^3=2^{p^m-1}.                \tag{5}
$$
For the first equality compare leading coefficients at $Z=O$. The even division polynomial $\psi_{\lambda_m}(x)$ has leading coefficient $\lambda_m$ and its simple roots are the signed pairs of nonzero kernel points. Thus $\prod_{P\ne O}x(P)=\psi_{\lambda_m}(0)^2/\lambda_m^2$. For the second equality commute the normalized $\psi_{\lambda_m}$ with $\psi_2=-2y$ at $(0,1)$ as in [the canonical-coordinate calculation](2026-12-10-both-coordinates-of-the-canonical-cm-frobenius-and-the-native-ordinary-residue.md), using $2(0,1)=-(0,1)$.

Take $T=(-1,0)$, which is fixed by $\bar\pi$. Taking logarithms and subtracting consecutive levels in (5) gives
$$
 \begin{aligned}
 \sum_{P\ {\rm prim}}\log_p x(T+P)
       &=\tfrac23(p^m-p^{m-1})\log_p2,\\
 \sum_{P\ {\rm prim}}\log_p x(P)
       &=\tfrac23(p^m-p^{m-1})\log_p2-2\log_p\bar\pi.
 \end{aligned}                                                       \tag{6}
$$
The first formula holds also at every fixed old mark regular for $x$ which is itself fixed by $\bar\pi$. The same equations at $m=1$ use the singleton kernel at level zero, with the product excluding the origin equal to one. Since all the sums in (6) belong to $\mathbf Q_p$ at the marked split place, applying $(p-\varphi)/(2p)$ yields the exact nonzero difference
$$
 \sum_{P\ {\rm prim}}
       \big(R_p^x(T+P)-R_p^x(P)\big)
               =\frac{p-1}{p}\log_p\bar\pi \ne0 .                  \tag{7}
$$
The unit $\bar\pi$ is an algebraic number of complex absolute value $\sqrt p$, so it is not a root of unity and its $p$-adic logarithm does not vanish.

More generally let $g$ be a fixed rational function on $E$ with divisor supported on old torsion fixed by $\bar\pi$, and take two such fixed centers $A,B$. In every complete primitive sum the translated evaluations are defined and nonzero, since they have a nontrivial $p$-primary component. In the Laurent parameter at a center of order $r=\operatorname{ord}_A(g)$, taking the leading term of the norm identity $\prod_Pg(Z+P)=C_m g([\lambda_m]Z)$ gives $\prod_{P\ne O}g(A+P)=C_m\lambda_m^r$. The leading coefficient of $g$ itself cancels also for $r=0$. The scalar $C_m$ is common at every center. Hence the complete primitive $\log g$ sums at $A$ minus those at $B$ equal $(\operatorname{ord}_A g-\operatorname{ord}_B g)\log_p\bar\pi$. Equation (6) is the instance with orders zero and $-2$.

Equations (4) and (7) concern all the indicated primitive points with their actual multiplicities. The final ordinary second Cartier reading additionally weights moving poles by the polynomial trace of the primitive and has a separate differential term, as in (6) of the scalar theta trace. Its weights are not the unweighted sums in (6)–(7). Infinite nonvanishing of that reading, or of the ordinary derivative for $E_{225}$, remains open.
