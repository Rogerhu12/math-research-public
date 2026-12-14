# R3490 — Two individual residues at five on a fixed rank-zero twist and one physical row for the entire original second coefficient

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-individual-residues-at-five-on-a-fixed-rank-zero-twist-and-one-physical-row-for-the-entire-original-second-coefficient.md)。以下保留全部证明正文。

# Two individual residues at five on a fixed rank-zero twist and one physical row for the entire original second coefficient

Let $f$ be the primitive form of $E:y^2=x^3+225$, let $\chi=(\,\cdot\,/5)$ and let $k$ be the primitive form of the quadratic twist $E^{(5)}:y^2=x^3+28125$. The original central value of $k$ is nonzero. These two forms and their period conventions are compared in [the fixed real quadratic geodesic](../notes/2026-12-09-a-single-real-quadratic-geodesic-and-a-rank-zero-normalization-for-the-native-ordinary-central-row.md). Both have additive reduction at $5$ and their Fourier coefficients at multiples of $5$ vanish. In particular the primitive twists in both directions already have the full coefficient identity $a_n(k)=\chi(n)a_n(f)$ and $a_n(f)=\chi(n)a_n(k)$ for every $n$. Fix integral even symbols $F_k,F_f$ using their respective real periods and fixed clearing factors. Write $B=F_k(0)\ne0$.

Use $T_7g(z)=7g(7z)$ for the degeneracy. For an integer $d\ge0$ let $h_d=(1-T_7)^d k$. Write $F_{h_d}$ using the same modular integration and normalizing factor as $F_k$. At a good prime $q\nmid 35$ and for an odd prime power $M=p^a\mid q-1$, use the order-$M$ quotient $G$ of $\mathbf F_q^\times$ and write $[y]$ for its group elements. In the full ring $\mathcal R=\mathbf Z_p[G]$ put
$$
 C_{x,d}=\sum_{y\in\mathbf F_q^\times}
          F_{h_d}(u/(5q))[y],\qquad
            u\equiv x\bmod5,\quad u\equiv y\bmod q .
 \tag{1}
$$
The old label $x$ in (1) is **one single residue class**. There is a nonzero fixed rational $\lambda$, depending only on the two chosen Betti normalizations, such that
$$
\begin{aligned}
 4C_{1,d}&=-[5](1-[7]^{-1})^d\Theta_q(k)
         +\chi(q)\lambda[5](1+[7]^{-1})^d\Theta_q(f),\\
 4C_{2,d}&=-[5](1-[7]^{-1})^d\Theta_q(k)
         -\chi(q)\lambda[5](1+[7]^{-1})^d\Theta_q(f).
\end{aligned} \tag{2}
$$
Here both right-hand symbols mean the images of the true prime-conductor tables. The identities are integral away from fixed denominators. They do not discard any nontrivial character of $G$.

For a surjective $j:G\to\mathbf Z/M$, let $H(\Xi;j)$ denote the second coefficient after $[y]\mapsto(1+X)^{j(y)}\bmod(M,X^3)$. In particular $H_q(f;j)=H(\Theta_q(f);j)$ is the original symbol. A single fixed cusp form of the rank-zero Hecke system now has, at the one physical residue $1\bmod5$,
$$
                   H(C_{1,4};j)=4\chi(q)\lambda H_q(f;j).
 \tag{3}
$$
The residue $2$ gives its negative. This holds for every such $q,M,j$. In contrast, the *ordinary* prime-conductor second coefficient of $h_4$ itself vanishes everywhere, since $h_4$ has four actual degeneracies. Its Dirichlet series has central order exactly four, since $L(k,1)\ne0$.

## Both old projections and their normalization

Under $u\mapsto-u$, evenness of $F_{h_d}$ and $[-1]=1$ on $G$ give $C_{x,d}=C_{-x,d}$. There are just two pairs in $\mathbf F_5^\times$. Therefore the total old trace is $2(C_{1,d}+C_{2,d})$ and the primitive quadratic old trace is $2(C_{1,d}-C_{2,d})$.

For the first trace one must use the bad operator at $5$. For any rational $r$,
$$
                 \sum_{i=0}^4 F_k((r+i)/5)=0 .
$$
Indeed the Fourier expansion of the modular integral picks out the coefficients $a_{5m}(k)=0$; equivalently this is the integral form of $U_5k=0$. At a rational cusp it follows by the limiting modular integral. Summing at $r=y/q$ and omitting the unique $i$ with $5\mid y+iq$ leaves the negative of the old value with numerator $5^{-1}y\bmod q$. Thus the unweighted old trace is $-[5]\Theta_q(k)$ at $d=0$.

For the other trace, the primitive Gauss sum and the primitive twist back to $f$ give the identity of actual paths
$$
                 \sum_{i=0}^4\chi(i)F_k(z+i/5)=\lambda F_f(z)
 \tag{4}
$$
for rational $z$. To check the real sign, take the modular integral with Fourier expansion $\sum_{n>0}a_n(k)e(nz)/n$. The inner sum over $i$ is $\chi(n)\sqrt5$. The twist $\chi$ is even, so taking the real component commutes with this calculation. If the real periods are $\Omega_k,\Omega_f$ and clearing factors $D_k,D_f$, then $\lambda=\sqrt5 D_k\Omega_f/(D_f\Omega_k)$ in these conventions. It is nonzero and rational, either by the quadratic-twist isomorphism over $\mathbf Q(\sqrt5)$ and the differential scales, or directly from (4) at a rational cusp with nonzero rational $F_f(z)$. Write an old numerator as $u=5v+iq$ with $v\equiv5^{-1}y\bmod q$. Its old character is $\chi(i)\chi(q)$. Summation in (4) gives exactly $\chi(q)\lambda[5]\Theta_q(f)$.

The change of variable in an integral gives the complete multiplier $[7]^{-1}$ on the tables under $T_7$, at both conductor coordinates. The two fixed old character evaluations of this multiplier are $+1$ and $\chi(7)=-1$. Applying each projector to the $d$-fold degeneracy and using the two traces above proves (2). The original $\Theta_q(f)$ has zero augmentation by $L(f,1)=0$, and its first coefficient is zero modulo $M$ by Fricke symmetry and oddness of $M$. The unit factor in its term of (2) therefore acts on the second coefficient by $2^d$. At $d=4$ the first term has vanishing second coefficient. This proves (3). In general the entire old-trivial contribution lies in the $d$-th augmentation power.

## A positive-density subfamily on the original full division branch

Restrict now to a sufficiently large split study prime $p$ for the original CM field. On any attainable identity-Frobenius branch of $E[M]$ with fixed, invertible two-point Kummer matrix $V$, one can prescribe $\chi(q)=-1$ and vary $x=j(7)$ uniformly in $\mathbf Z/M$ using marked Frobenius. Here $j$ is marked by reduction of a fixed primitive $M$-th root. For clarity, over $K=\mathbf Q(\sqrt{-3})$ the ordinary inertia groups at the two primes above $p$ generate the two full axes of the split Cartan on $E[M]$. Hence $K(E[M])$ has no nontrivial extension of $K$ inside it unramified at both primes over $p$. The field $K(\sqrt5)/K$ is quadratic, nontrivial and unramified at $p$. Adjoining the divisions of the two points over $K(E[M])$ has $p$-power degree, so their field is still disjoint from $K(\sqrt5)$ over $K$. All these fields are unramified over $7$. Tame inertia over $7$ in the extension obtained by also adjoining $\sqrt[M]7$ is the entire $M$-th root-of-unity group. Chebotarev proves the assertion, including uniformity of the lifts of a fixed marked element. This is the quadratic version of the independence calculation in the [fixed oldspace comparison](../notes/2026-12-14-the-original-second-tame-coefficient-on-the-entire-oldspace-and-a-nonzero-rank-zero-quadratic-test-on-every-original-unit-wedge-branch.md).

At such primes the action on the quadratic twist at $M$ is $-I$, and $a_q(k)-2=-4\bmod M$. Thus the $d=2$ formulas become exactly
$$
 \begin{aligned}
 H(C_{1,2};j)&= Bx^2-\lambda c_p\det(V)^2,\\
 H(C_{2,2};j)&= Bx^2+\lambda c_p\det(V)^2
 \end{aligned}\qquad\bmod M .
 \tag{5}
$$
We used $\operatorname{aug}\Theta_q(k)=(a_q(k)-2)B$ and the [original squared Weil-pairing formula](R3309-one-common-integral-scalar-for-the-actual-prime-conductor-second-symbols-and-the-squared-weil-pairings-at-all-identity-frobenius-primes.md). In a symplectic marking $\det(V)$ is the indicated Weil-pairing coordinate. The $p$-adic valuation of $c_p$ is the original usual primary length including the value $+\infty$. Since the two scalar rows in (5) are an invertible linear change of the two summands, at each $1\le h\le a$ the relative proportion with both physical second coefficients zero modulo $p^h$ is
$$
        {\bf1}_{v_p(c_p)\ge h}\,p^{-\lceil h/2\rceil}.
 \tag{6}
$$
A single row is a unit on a subset of relative proportion at least $1-2/p$, irrespective of this length. Both are units on a subset of relative proportion at least $1-4/p$. These bounds follow by counting at most two roots of each monic-up-to-unit quadratic over $\mathbf F_p$. In particular abundant single-row units from the genuine quadratic stabilization occur even when the original shift is zero.

## Division on the full character circle

Keep $\chi(q)=-1$, and impose $x\in(\mathbf Z/M)^\times$. Then $D=1-[7]^{-1}$ generates the augmentation ideal $I$ of $\mathcal R$, and the augmentation of $\Theta_q(k)$ is a unit, so $\Theta_q(k)$ is a unit in the local group ring. Formula (2) gives $(C_{1,2}+C_{2,2})\mathcal R=I^2$. The original $\Theta_q(f)$ belongs integrally to $I^2$. Indeed its augmentation is zero in $\mathbf Z_p$, and $I/I^2\simeq\mathbf Z/M$ records precisely its first coefficient, which is zero. Both rows accordingly belong to $I^2$.

Let $\mathcal N_G=\sum_{g\in G}[g]$. Multiplication by $D^2$ induces an isomorphism from $\mathcal R/(\mathcal N_G)$ to $I^2$ as $\mathcal R$-modules. To check the kernel, multiplication by $D$ kills exactly $\mathbf Z_p\mathcal N_G$ by comparing coefficients around the cyclic group. If $Du$ belongs to $\mathbf Z_p\mathcal N_G$, its zero augmentation and the torsion-freeness of $\mathbf Z_p$ imply $Du=0$. Thus division of each row by $D^2$ is canonical in this quotient order. Their sum there is a unit. If $c_p=0\bmod p$, their difference after division belongs to the maximal ideal: its residue is zero by (5), because the coefficient of $X^2$ in $D^2$ is $x^2$, a unit. Hence both normalized rows are units and their quotient reduces to $1$. This quotient is a square in $\mathcal R/(\mathcal N_G)$ by Hensel's lemma, the complete local order having odd residue characteristic. This holds at once in the single order for every nontrivial character, including its integral congruences between conductor layers.

Equations (2) and (3) specify which one physical cusp row carries the original coefficient, and (5) separates it from an independently nonzero rank-zero contribution. Proving a nonzero reading in (3) for infinitely many distinct study primes remains open.
