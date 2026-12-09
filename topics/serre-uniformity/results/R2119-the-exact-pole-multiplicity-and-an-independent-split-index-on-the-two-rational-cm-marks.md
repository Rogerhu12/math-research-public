# A common multiplicity at the first split CM divisor and a bound independent of the iteration depth

Let $B_M,B_I,R_M,R_I$ denote the two actual rational marked curves of the [inherited-contact theorem](R2119-inherited-contacts-and-simultaneous-kummer-extensions-for-two-rational-cm-marks.md). Their fixed normalized models are $A_M:y^2=x^3+1,\ A_I:y^2=x^3-x$, with quotient coordinates $f_M=-1728x^3,\ f_I=1728x^2$ and pole orders $w_M=6,w_I=4$. Let $N$ be a product of attained nonsplit-normalizer levels on one non-CM original curve, all its underlying primes being $>37$. Every true pole $q$ obeys $N\mid d_q=-v_qJ,\ q^2\equiv1\bmod N$, and for every $p^a\mid N$ with $p$ prime, $q\equiv\pm1\bmod p^a$. No prime over $6N$ is a true pole. Write $H=h(J)$.

**Exact multiplicity.** Suppose $p^a\mid N$ and $R_L=[p^t]G,\ t\ge1$ on one of the two rational twists, with $p$ split in $L=M$ or $I$, and $R_L$ nontorsion. Then for all sufficiently large $p$, with $h_G=\widehat h(G)$,

$$
 N\log\max(2p^a-1,\sqrt{N+1})\ \le\ 2p h_G+C,\qquad
 H\ \ge\ \frac{w_L}{2}p^{2t}\frac Np
              \log\max(2p^a-1,\sqrt{N+1})-C p^{2t-1}.
\tag{1}

$$
For $M$ the lower bound for the finite denominator likewise has leading coefficient $3$ in place of $1/2$:

$$
         \log\operatorname{den}J\ \ge\ (3-o(1))p^{2t}\log p
              \qquad(p\to\infty),
\tag{2}

$$
uniformly in $t\ge1$. No finite-denominator archimedean recovery is needed for the Gaussian conclusions of the preceding paper.

Indeed its proof of (10), or [the split Mordell division proof, §2](R2119-global-division-of-the-original-mordell-point-at-a-split-prime-forces-distinct-poles.md), gives a new place for $[\pi]G$ and its rational prime $q\nmid6p$. This $q$ splits in $L$, and the **rational twist is good** in its rational power-free short equation. It was essential there that the original $G\bmod q$ have exact geometric CM annihilator $(\pi)$, which excludes ramified twist inertia. Thus the fixed good normalization is achieved over an unramified local extension. The original mark is now a formal point of **integral positive depth**. Its quotient coordinate has pole order $w_L$, exactly, and therefore $w_L\mid d_q$. Since $(w_L,N)=1$, one has the stronger $w_L N\mid d_q$ at this same new place. This step would not hold at an arbitrary pole of a ramified short twist. At all places over the selected one of the two primes of $L$, the formal depth of $[\pi]G$ equals that of the original mark (unit remaining differential). Their total absolute weight is $1/2$, and the fixed $x$ has pole order two. Hence

$$
                2p h_G+C\ge \frac{d_q}{w_L}\log q\ge N\log q.

$$
Use $H=w_L p^{2t}h_G+O(1)$ and the original Tate congruences to obtain (1).

For clarity, to recover (2) let $n=p^t$. It is enough to consider $\log\operatorname{den}J\le 4n^2\log p$. On the fixed Mordell model the [finite-height argument, (3),(4),(8),(9)](R2119-the-prime-to-six-divisibility-of-the-original-mark-and-the-denominator-of-j.md) then bounds $h_G\ll n^2\log p\le O(n^3)$ and gives

$$
 \log\operatorname{den}J\ge
       6n^2 h_G-C(\log(2n))^8\max(1,h_G)-C.

$$
Its elliptic-logarithm estimate only needs $\log(2+h_G)\ll\log n$, so the displayed polynomial bound for $h_G$ suffices exactly as in the earlier split-division proof. The positive bounded-degree minimum for $h_G$ absorbs $\max(1,h_G)$ into a constant multiple of $h_G$. Now $2h_G\ge(N/p)\log(2p^a-1)-C/p$ by (1). These estimates imply (2), since $(\log(2n))^8/n^2=o(1)$ uniformly for $n\ge p\to\infty$.

## An independent split index, arbitrary other factors, and the exact exponent correction

Choose $L=I$ or $M$ and any nontorsion rational point $G$ on a rational quartic or sextic twist, respectively. Write $f_B$ for the twist-invariant quotient, so in rational short coordinates $f_B=1728x^2/d$ for $B:y^2=x^3-dx$ and $f_B=-1728x^3/c$ for $B:y^2=x^3+c$. Let $J_0=f_B(G)$. Let $m$ be any positive integer, $r$ any sufficiently large prime divisor of $m$ **split in $L$**, and suppose $J=f_B([m]G)$ is the invariant of an original curve with a nonempty product $N$ of actual levels. The prime index $r$ need not be exceptional and need not be the largest divisor of $m$. Put

$$
 Q_N=\max\{\sqrt{N+1},\,\max_{p^a\Vert N}(2p^a-1)\},

$$
where the latter maximum ranges over the full prime powers. Then a true pole $q=q_r$ exists such that the twist $B$ is good at $q$, $q$ splits in $L$, $\bar G$ has exact order $r$, and

$$
 \begin{split}
   &q\ge Q_N,\qquad q\ge(\sqrt r-1)^2,\qquad q>r\quad\text{if }L=I,\\
   &\big(N-\langle v_q(m)\rangle_N\big)\log q
                            \le 2r\,\widehat h(G)+C ,
 \end{split}
\tag{3}

$$
with $0\le\langle x\rangle_N<N$. Distinct eligible prime divisors $r$ of the **same** $m$ require distinct true $q_r$, since they are the exact orders of the reduction of the same rational point. In particular the correction from an extra prime in $m$ is its exact valuation modulo $N$, not $\log m$ or a height of the complementary multiple $[m/r^{v_r m}]G$.

Here are explicit consequences.
* If no true pole divides $m$, the factor on the left in (3) is $N$. This includes $P^+(m)<Q_N$, and also the case where all underlying primes of $m$ are exceptional coefficient primes. More generally it suffices that $N\mid v_q(m)$ for every true $q\mid m$. If every such exponent has residue at most $k<N$, the factor is at least $N-k$. In particular a squarefree index times any $N$-th power loses at most one, without a smoothness restriction.
* For $L=I$ take $r$ to be the largest split prime divisor of $m$. The guaranteed $q_r$ is split and larger than $r$, hence $q_r\nmid m$. Unconditionally in the other exponents,

$$
                N\log\max(r,Q_N)\le 2r\widehat h(G)+C .
\tag{4}

$$
In particular the full actual product is $O_{B,G}(r/\log r)$, uniformly in the Gaussian split-exponents and in **all the inert prime factors** of $m$. This includes every $m=r^t$ with $t\ge1$, and permits coefficient primes $p\ne r$ in every congruence class.
* For either $L$, if the left side of (3) with factor $N$ is too large, then this particular $q_r$ divides $m$ and

$$
           v_{q_r}(m)\ \ge\
              N-\frac{2r\widehat h(G)+C}{\log q_r}.
\tag{5}

$$
These are simultaneous lower bounds at distinct primes for different $r$, and each such prime must have $\chi_L(q_r)=1,\ q_r^2\equiv1\bmod N$. For $L=I$ the required divisors $r\mapsto q_r$ strictly increase as long as (5) forces a new divisor of $m$.
* In rational-parameter language let $\mathcal L_m^L$ be the Lattès map induced by $[m]$ on the corresponding fixed CM unit quotient with the coordinate $f_L$. Any $J_0\in\mathbf Q-\{0,1728\}$ has the rational realization (1) of the inherited-contact paper, and $h(J_0)=w_L\widehat h(G)+O(1)$. Let $p>37$ split in $L$, suppose $p\mid m$, and put $J=\mathcal L_m^L(J_0)$. If $P^+(m)<2p-1$, then actual exceptionality at this $p$ forces $h(J_0)\ge(w_L/2)\log(2p-1)-C$ for large $p$; the result also holds with arbitrary additional primes if $m$ is squarefree, with the factor $1-1/p$ in this lower bound. Thus for every $\eta>0$, $h(J_0)<(w_L/2-\eta)\log p$ directly excludes this coefficient $p$ for all sufficiently large $p$, subject to the stated nontorsion and index conditions. No height bound on the output $\mathcal L_m^L(J_0)$ and no missing character are assumed. For $L=I$, if $r$ is the largest Gaussian split prime divisor of $m$ and $h(J_0)<(2-\eta)\log r$, (4) precludes **every actual product $N\ge r$**, not merely the coefficient $r$.

To prove (3), normalize the rational power-free model on the fixed $A_L$, denote the images of $G,[m]G$ by $P,Z$, choose $r=\rho\bar\rho$, and put $W=[\rho]P$. All conjugates of $P$ differ by CM units. Choosing $u\rho+v\bar\rho=1$ with $|u|+|v|\ll\sqrt r$ in the Gaussian or Eisenstein lattice, the argument on the fixed complex torus gives $h_\infty(x(W))\le h_\infty(x(P))+\log r+C$. At $2,3$, any negative $x$-valuation of $W$ persists at $Z$ to at least its previous depth by integrality of every CM endomorphism on the formal group. Here no local-unit differential of the complementary multiple is needed. The input's $J$ is integral at both small primes, whence their total cost for $x(W)$ is absolutely bounded on the fixed normalized equation by (2) of the inherited-contact paper. At primes outside $6r$ where $P,W$ are both formal their depths agree. At $r$ a pole inherited from $P$ can increase the $x$-height by at most $2\log r$: the valuation of a nonzero formal parameter of $P$ is at least $1/w_L>1/(r-1)$, by the radical degree and the splitting of $r$ in $L$. The formal logarithm on the good fixed equation is an isometry here and the differential of $\rho$ has valuation zero or one.

If there were no place outside $2,3$ formal for $W$ but not for $P$, one obtains $2(r-1)\widehat h(P)\le3\log r+C$. This contradicts the uniform positive lower bound for nontorsion points of bounded degree on the respective fixed curve for all sufficiently large $r$. Let $q$ lie under a new place. The reduction of $P$ there is nonzero with exact CM annihilator $(\rho)$, since $[\rho]\bar P=O$. This argument also makes sense in residue characteristic $r$ on the geometric points of the special fibre. Ramified twist inertia would kill $\bar P$ by a nontrivial CM unit minus one of norm at most four; this cannot kill a point of order $r$. Thus the rational twist is good at $q$. Its rational $\bar G$ has order $r$, and the prime splits in $L$, since an inert Frobenius fixing that point would exchange its distinct annihilator and its conjugate. As $m/\rho$ is an integral endomorphism preserving the formal group, $Z$ is formal. Thus $q$ is a true pole, so $q\ge Q_N$ and $q\nmid6N$. Hasse gives $q\ge(\sqrt r-1)^2$. For Gaussian twists, the extra rational nonzero two-torsion gives $2r\le q+1+2\sqrt q<2q$ at these true poles, so $q>r$; this also rules out a new Gaussian place at $r$, without treating an inherited place at $r$ as cost-free.

Let $u>0$ be the formal depth of $W$ at the selected prime of $L$. It is integral since the rational twist is good and the normalization unramified locally. If $q=r$, the chosen endomorphism $\rho$ must have unit differential at this place: on the good ordinary special fibre an isogeny of prime degree $r$ with zero differential is purely inseparable and has no nonzero geometric point in its kernel. If $q\ne r$ this differential is automatically a unit. Thus at every new place the differential of $m/\rho$ has valuation precisely $v_q(m)$. The formal logarithm is an isometry at integral positive depth since $q>3$. The resulting depth and height calculations are exact:

$$
          d_q/w_L=u+v_q(m),\qquad
                    u\log q\le 2r\widehat h(G)+C.
\tag{6}

$$
The latter inequality uses the twofold absolute $x$-pole and all extensions of the chosen split place of $L$, with total weight $1/2$. The depth is constant on these extensions by CM-unit conjugacy of $P$. Since $N\mid d_q$ and $(N,w_L)=1$, (6) gives $u\equiv-v_q(m)\bmod N$; its smallest possible positive value is $N-\langle v_q(m)\rangle_N$, as claimed.

The earlier [four fixed Mordell index theorem](R2119-the-split-prime-index-of-an-original-mordell-denominator-and-its-full-rotation-representation.md) used an Eisenstein prime index on four prescribed generators and one perfect-power exponent. Here the other factors of $m$ may include new true poles and the target twist and initial point may vary. For a fixed integral illustration, $B_2:y^2=x^3-2x,\ G=(2,2)$ has $J_0=3456$ and $G$ is nontorsion: doubling gives $[2]G=(9/4,-21/8)$, which is nonintegral on the integral short equation, so the Nagell–Lutz theorem excludes torsion. The invariants $\mathcal L^I_m(3456)$ have unbounded height and are distinct for distinct positive $m$, since equal values would identify $[m]G,[n]G$ under a CM unit, impossible for nontorsion and $m\ne n$. Estimate (4) is uniform even if $m$ also has arbitrarily large inert prime powers. No assertion that an exceptional prime occurs on these examples is needed.