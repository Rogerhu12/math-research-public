# The real sizes of the two endpoints and their ordered factors

Retain the actual $a,b,X,Y,P,N$ and factors $A,B,L$ of the same-index half theorem. Put $h_H=\widehat h_{y^2=x^3-12x}(6,12)>0$ and $D(N)=\log(3+|N|)\log\log(8+|N|)$. There is an effective absolute constant $C$ such that each rational half in this branch, even with $a=1$, satisfies

$$
\begin{aligned}
\max_{T=a,b}\left|P\log T-2N^2h_H\right|&\le CD(N),\\
\max_{T=X,Y}\left|P\log T-N^2h_H\right|&\le CD(N).
\end{aligned}                                                        \tag{10}

$$
The first pair uses $b=XY$ for the half of $P_-$; interchange $a,b$ for $P_+$. In particular a unit endpoint implies effective absolute bounds for both $N$ and $P$, regardless of whether a rotation character is missing. In the missing-rank case $|N|<p\sqrt{\log p}$, so both positive ratios $a/b,X/Y$ differ from $1$ by $O(\log p\,\log\log p/P)$ for large $p$.

The earlier [size estimate for the original endpoints](../notes/2026-12-08-the-size-of-two-original-endpoints-with-a-rational-half.md) already controls $|\log(u/v)|$ and the real approach of $u,v$ to their diagonal, with a fourth power of the iterated logarithm. In particular fixed-gap and unit-endpoint consequences for $a,b$ follow in the ranges stated there. The [Gaussian contact theorem](R2117-exact-Gaussian-contacts-and-a-large-original-pole.md) also gives the main term for $\log\max(a,b)$. Here the same comparison with the **ordered** $X,Y$ gives the two individual main terms in the second line, a single power of $\log\log |N|$, and lower bounds from the actual coefficient-place congruence for absolute gaps between the endpoint and ordered factors, including the mixed differences below.

Here are the archimedean estimates, including the two different real limits. Write $C:y^2=x^3-12x$. Since $N$ is odd and $H=(6,12)$ belongs to the identity component, the positive abscissa $x=x([N]H)=6A/B=6\cdot3^{2e_3}(X/Y)^{2P}$ is at least $\sqrt{12}$. Its logarithm is $O(D(N))$: the uniformizing torus distance from $[N]H$ to the origin is at least $\exp(-C D(N))$ by Bosser–Surroca, Theorem 4.2 (David); the abscissa has a double pole there. To apply that theorem use the fixed logarithm of $H$ and choose the two period coefficients to minimize the distance, both $O(|N|+1)$ by equivalence of norms on the period lattice. The logarithm is nonzero since $H$ is not torsion. Thus $P|\log(X/Y)|\ll D(N)$.

Normalize the real pair $(c,d)$ on the unit circle. Its forms are $A=c^2+2cd+3d^2>0,\ B=c^2-2cd-5d^2>0,\ L=c^2-3d^2$. In particular $A$ is bounded above and below by positive constants, while $B,|L|$ are bounded above. The homogeneous invariant $AB/L^2=(b/a)^{2P}$ does not change under this normalization. If $b\le a$, then $B/A=(L/A)^2(b/a)^{2P}\ll(b/a)^{2P}$. Hence $P\log(a/b)\le \tfrac12 \log^+x+O(1)\ll D(N)$.

If $b>a$, put $\eta=(a/b)^P$. Values bounded away from zero give nothing to prove. Otherwise $|L|=\sqrt{AB}\eta\ll\eta$, so by compactness and the simple zeros of $L$ the ratio $s=c/d$ lies $O(\eta)$ from one of $\pm\sqrt3$. At $s=+\sqrt3$, one has $A/B=-\sqrt3<0$, incompatible with our positive $B$ in a fixed neighborhood. Thus only $s_0=-\sqrt3$ remains. Write $t=3^{1/4}>0$ and $\phi_t:C\to C_0:y^2=x^3-36x$ for $(x,y)\mapsto(t^2x,t^3y)$. At $s_0$, $x(\phi_t[N]H)=t^2 6A/B=18$, the abscissa of $\pm R=(18,\pm72)$. The rational function has no pole at $s_0$; consequently $|x(\phi_t[N]H)-18|\ll\eta$. In a neighborhood of each of these points the abscissa is an analytic local coordinate since $y=\pm72\ne0$. Thus for one sign the distance on the fixed complex torus from $[N]\phi_t H$ to $\pm R$ is $\ll\eta$. It is nonzero: the abscissa of $[N]\phi_tH$ is $\sqrt3$ times a positive rational whereas $18$ is rational. In particular no independence assumption or separation bound varying with the half is required. Apply the same Theorem 4.2 to the two fixed algebraic points $\phi_tH,R$, coefficients $N,\pm1$ and two periods with coefficients $O(|N|+1)$. Their field has degree at most four. The distance is at least $\exp(-C D(N))$, giving $P\log(b/a)\ll D(N)$ in this remaining case.

Finally the height comparison on the fixed curve gives $h(x([N]H))=2N^2h_H+O(1)$. Since $X,Y$ are coprime positive integers, multiplying $(X/Y)^{2P}$ by either fixed ratio $6\cdot3^{2e_3}$ changes its absolute logarithmic height by $O(1)$, and so $P\log\max(X,Y)=N^2h_H+O(1)$. The two estimates for the real ratios just proved and $b=XY$ give (10). All constants are effective: the elementary real bounds follow on compact semialgebraic sets, the point heights and fixed curve height comparison are effective, and the elliptic logarithm lower bound is effective. If a coordinate endpoint equals one, (10) gives $N^2\ll D(N)$ and bounds $N$ effectively. The nonunit endpoint has $X,Y>1$ in the half-$P_-$ orientation, so $X\ge2$ and the second line of (10) bounds $P$. The missing-rank consequence follows by inserting the actual bound on $N$ and exponentiating as $(\log p)(\log\log p)/P\to0$.

Primary archimedean input: V. Bosser and A. Surroca, *Upper bound for the height of S-integral points on elliptic curves*, Ramanujan J. 32 (2013), Theorem 4.2, [arXiv:1208.2693, pp. 5–6](https://arxiv.org/pdf/1208.2693). The existing same-index theorem provides the two real curves, the ordered factorization, and the exact identities used here.

## Absolute gaps at the real diagonals

For the same constants up to effective enlargement one has

$$
 \log |a-b|\ \ge\ {2N^2 h_H\over P}-C D(N)-\log(2P),\qquad
 \log |X-Y|\ \ge\ {N^2 h_H\over P}-C D(N)-\log(2P).                 \tag{11}

$$
Both differences are nonzero by coprimality and $X,Y>1$. Take the single original exponent $P=p$. If $p\mid\operatorname{ord}_{E_3(\mathbf Z/p^2)}G$, then for all sufficiently large $p$ both $|a-b|$ and $|X-Y|$ exceed $\exp(c p)$ for an effective absolute $c>0$. In particular each half with either difference polynomially bounded in $p$ restricts all sufficiently large original primes to the elliptic Wieferich primes of the fixed point $G$. The assertion applies before imposing any missing-rank hypothesis.

We check the diagonal estimate on the ordered factors first. For positive coprime $V,W$ put $\delta(V,W)=|V-W|/\max(V,W)$. If $P\delta(X,Y)$ stays above any fixed small constant, the desired lower bound $P\delta(X,Y)\gg\exp(-C D(N))$ already holds. Otherwise $|(X/Y)^{2P}-1|\ll P\delta(X,Y)$ by the mean value theorem for the exponential. Consequently $x([N]H)$ is $O(P\delta(X,Y))$ from $6\cdot3^{2e_3}$. This is the abscissa of $H=(6,12)$ for $e_3=0$ and $3H=(54,-396)$ for $e_3=1$, with nonzero ordinates in both cases. The corresponding torus distance to either sign of one of the two points satisfies the same upper bound.

For the original endpoints use $T=P\delta(a,b)$. It suffices again to take $T$ small. The quantity $(b/a)^{2P}=AB/L^2$ then equals $1+O(T)$. On the normalized unit circle the identity

$$
                 AB-L^2=-8d^3(2c+3d)                                  \tag{12}

$$
shows that the real line $(c:d)$ lies $O(T^{1/3})$ from $(1:0)$ or $(-3:2)$. Indeed the two linear forms do not vanish together on that circle; near the first point $2c+3d$ is bounded away from zero and near the other $d$ is bounded away from zero. At both points $B\ne0$, and $6A/B$ takes the respective values $6$ and $54$. It follows that the distance from $[N]H$ to one of $\pm H,\pm3H$ is $O(T^{1/3})$.

None of these four distances vanishes. If $|N|\in\{1,3\}$, comparison of $x([N]H)\in\{6,54\}$ with $6\cdot3^{2e_3}(X/Y)^{2P}$ would give $X=Y$ or $(X/Y)^P=3^{\pm1}$, both impossible for coprime $X,Y>1$ and $P>37$. For any other $N$, translation on the torus reduces these four distances to the distances from $[N\pm1]H,[N\pm3]H$ to zero. Applying the same one-point elliptic logarithm bound gives a lower bound $\exp(-C D(N))$ for each. Combining the preceding inequalities and (10) gives (11), with a change of constant to account for the third-order contact in (12).

The original coefficient-place calculation gives $N\equiv\pm1$ or $N\equiv\pm3$ modulo $\operatorname{ord}_{E_3(\mathbf Z/p^2)}(1,2)$. This condition concerns the same $N$ as (10)–(12). Thus $p$ dividing that order implies $|N|\ge p-3$. For $P=p$ and $|N|\ge p-3$, $p D(N)/N^2$ tends uniformly to zero as $p\to\infty$, for example by monotonicity of $D(x)/x^2$ for $x$ large. Also $p\log(2p)/N^2\to0$. Hence (11) yields both lower exponential bounds. One may use any sufficiently small fixed $c<h_H$ after increasing the effective threshold. No assumption on the number, sizes or splitting types of the actual pole primes enters (11).


For precision, let $P=p^h$ be the endpoint exponent and suppose the signed pole congruence $q\equiv(-3/q)\bmod p^g$ is known for every $q\mid XY$, for an integer $1\le g\le h$. The original first exceptional layer already gives $g=1$; an attained Cartan level $p^h$ gives $g=h$. An endpoint valuation divisible by $p^h$ alone does not imply that latter assertion. Both cases have the following common formulation. One has $X/Y\equiv\pm1\bmod p^g$, and raising its square to $P$ gives $(X/Y)^{2P}\equiv1\bmod p^{h+g}$. The exact abscissa and the unit ordinates at $H$ and $3H$ show that $[N]H\equiv\pm[u]H\bmod p^{h+g}$, $u=1$ or $3$ according to $e_3=0$ or $1$. The sign is allowed to depend on the half. Let $m_p=\operatorname{ord}_{C(\mathbf F_p)}H$ and $d_p=v_p(t([m_p]H))$, where $t=-x/y$ is the formal parameter. The reduction group has even order by rational two-torsion, and Hasse's bound leaves no multiple of $p$ in its interval other than $p$ for $p>37$; consequently $p\nmid m_p$. The formal logarithm is an isometry on $p\mathbf Z_p$, so the $p$-part of the order modulo $p^{h+g}$ is exactly $p^{\max(0,h+g-d_p)}$. Hence, whenever $h+g>d_p$,

$$
                     |N|\ge p^{h+g-d_p}-3 .

$$
This also proves the previous mod $p^2$ assertion directly; the prime-to-$p$ isogeny between $H$ and $G$ preserves the $p$-part of each finite order. When $d_p\le g$, $P\le |N|+3$. Absorbing the logarithmic terms in (11) gives

$$
                |a-b|,\ |X-Y|\ \ge \exp(c\,p^{h+2g-2d_p})

$$
for all sufficiently large $P$, with effective absolute constants. Thus for the actual full level $g=h$ and $d_p\le h$, the exponent is $c\,p^{3h-2d_p}$. For $g=h=1$ the hypothesis is exactly $d_p=1$, the non-Wieferich case. No upper index bound from a missing character at level $p$ is transferred to level $p^h$.


## The mixed comparisons

Both mixed differences $|a-X^2|$ and $|a-Y^2|$ are positive by $(a,b)=1$ and $X,Y>1$. They satisfy the bound

$$
       \min\{\log |a-X^2|,\log |a-Y^2|\}
                \ge {2N^2 h_H\over P}-C D(N)-\log(2P).               \tag{13}

$$
Thus the proved signed level $p^g$ with $d_p\le g$ forces both mixed gaps to be at least $\exp(c p^{h+2g-2d_p})$. At the actual full level $g=h$ this becomes $\exp(c p^{3h-2d_p})$. This still concerns the ordered factors of the half. No arbitrary square near $a$ is used.

Indeed the exact formulas give $(a/X^2)^P=3^{e_3}|L|/A$, $(a/Y^2)^P=3^{-e_3}|L|/B$. Work on the same real unit circle. If $v=P\delta(a,X^2)$ or $P\delta(a,Y^2)$ is small, the corresponding ratio differs from one by $O(v)$. Hence one of the finitely many integral binary quadratics $3^{e_3} L\pm A$, $L\pm3^{e_3}B$ is $O(v)$. None vanishes identically, by the coefficients of $cd$. Each has at most two projective real zeros and at each zero has order at most two. Where a form has no real zero it stays bounded away from zero on the circle. Otherwise the actual projective parameter lies $O(\sqrt v)$ from one of its fixed real algebraic zeros $\xi$.

The rational map $s\mapsto 6A(s)/B(s)$ is defined as a map to $\mathbf P^1(\mathbf R)$ at every point (the positive form $A$ never vanishes there). Therefore in the spherical metric its value at $s$ lies $O(\sqrt v)$ from its value at $\xi$. The abscissa map $C\to\mathbf P^1$ has ramification index at most two, including at infinity. It follows by the local uniformizers at the two preimages, or at the single ramified preimage, that $[N]H$ lies within $O(v^{1/4})$ of a point in the finite, fixed algebraic set of these fibers. Nonreal singletons that cannot be approached by real points can be discarded; using complex torus distance gives the same bound. If $[N]H$ equals any member $Z$ of this set, then $N^2 h_H=\widehat h(Z)$ bounds $N$ effectively and (10), $X,Y>1$ bound $P$. These finitely bounded inputs are absorbed by enlarging $C$, since the mixed differences are positive integers. In all remaining cases the two-point elliptic logarithm estimate with fixed points $H,Z$ gives the lower bound $\exp(-C D(N))$ for the torus distance. All the points have bounded degree and fixed effective heights, even above a branch value or infinity. Thus $P\delta(a,X^2), P\delta(a,Y^2)\gg\exp(-C D(N))$. The estimate for the heights in (10) proves (13).
