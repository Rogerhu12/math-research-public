# A common elliptic coordinate for the original four marks and the full opposite Lang product

Let $d=219$, $E:y^2=x^3-d^2x$, $P=(-144,1980)$, $Q=(507,10296)$, $D=[i]P=(144,1980i)$ and $S=Q+D$. Use the original packet of R57.128, $k=\mathbf F_q$, $i\in k$, the primary Gaussian prime $\pi=a+bi$, and the fixed exclusions at bad or coincident markings. In particular $q=13\bmod24$ and $73$ is a nonsquare in $k$. Write $k_2=\mathbf F_{q^2}$, $s^2=-219$, $\bar s=-s$, and $N=N_{k_2/k}$ in the local coordinate formulas. Write $n_+=q+1+2a$, $n_-=q+1-2a$ for the two orders in R57.128. We use its actual chord $c$ and $A_-=\prod_{T\in\ker(1+\Phi_E)}\operatorname{lc}_T c$. The parameter at $O$ is $-x/y$, and the leading value there of $c$ is one. Separately, $C$ ranges over all the original lines in $S_0[q]$ for $S_0:y^2+y=x^3/\mathbf F_4$, with its true Vélu colour $h(C)$ from R57.124.

On the elliptic curve $E'_1:V^2=U^3+4U$, set

$$
                 X=\frac{V}{2U},\qquad T_0=(0,0),\qquad \xi=\frac{12}{s}.

$$
The three nonconstant four-colour readings in R57.126, relative to its first physical mark, are

$$
 r_i(C)=\frac{66N(X_C-1)}{N(sX_C-12)},\quad
 r_j(C)=\frac{66N(X_C+1)}{N(sX_C-12)},\quad
 r_k(C)=\frac{363N(X_C)}{N(sX_C-12)}.                              \tag{1}

$$
Here $X_C$ is specified individually below. Its complete set consists of the $q+1$ distinct solutions of

$$
            s X_C^q(3sX_C-14)=146-14sX_C.                           \tag{2}

$$
The fixed denominator $\xi$ is also one of the three actual tests for $A_-$. Let $\varphi:E'_1\to E_1:y^2=x^3-x$ be the degree-two isogeny given in (5) below. The full subgroup $G'=\varphi^{-1}(E_1(k))$ has order $2n_-$. Put

$$
 L_q(Z)=\prod_{U'\in G'\setminus\{O,T_0\}}(Z-X(U')),\qquad
 \delta=\frac{13i}{\sqrt{73}},\qquad \vartheta=\frac{65+96i}{11\sqrt{73}}.

$$
Then in $k^\times$ one has the exact formula

$$
                 A_-^2=-d^{\,n_--1}
                       \frac{L_q(\xi)L_q(\delta)}{L_q(\vartheta)}. \tag{3}

$$
Here $L_q$ is even and monic, so the two square-root choices do not affect this expression. The formulas retain different moving divisors on the same $X$-line. We describe the divisor on each side and the marked preimages of $\xi$ explicitly.

## The original four quadratics

Let $M=m_0=(-5,5,-13)$, $m_i=(13,-1,-7)$, $m_j=(1,-13,-7)$ and $m_k=(7,-7,11)$ as in R57.126. Their norms are $d$. Since $-d$ is a nonsquare, $M$ makes the two-dimensional symplectic module $S_0[q]$ a line over $k_2$, with $M$ acting by $s$. In any coordinate on that line write $m_t(v)=\mu_t s v+b_t\bar v$. The commuting projection is $\mu_t s$, where $\mu_t=\langle M,m_t\rangle/d$, by quaternion multiplication. Because $m_t^2=-d$ and $s v$ anticommutes with the conjugate-linear part, $Nb_t=d(\mu_t^2-1)$. The standard alternating form and $(\bar v w-v\bar w)/(2s)$ are nonzero multiples of one another. For $v$ a generator of $C$ put $\tau=\bar v/v$. The ratio of the two determinant readings is therefore

$$
 \frac{W_{m_t}(v)}{W_M(v)}
   =\mu_t+\frac{b_t\tau-\bar b_t/\tau}{2s}
   =\frac{1+\mu_t}{2}N(1-u_t/\tau),
 \qquad u_t=\frac{s(1-\mu_t)}{b_t}.

$$
In particular $Nu_t=(\mu_t-1)/(\mu_t+1)$. The expression $u_t/\tau$ is independent of the $k_2$-coordinate and the choice of the $k$-generator. All $\tau$ in the norm-one torus occur. For the three indices the relevant $\mu_t$ are $7/73,7/73,-71/73$.

The scalar ratios of the $u_t$ are fixed. If $n_t=\langle M,m_t\rangle$, multiplication of their anticommuting parts gives

$$
 \frac{u_t}{u_i}=
 \frac{d\langle m_i,m_t\rangle-n_i n_t-s\langle M,m_i\times m_t\rangle}
      {(d-n_i)(d+n_t)} .

$$
For $t=j,k$ the pairs $(\langle m_i,m_t\rangle,\langle M,m_i\times m_t\rangle)$ are $(75,3024)$, $(21,432)$. This gives $u_j/u_i=(37-7s)/110,\ u_k/u_i=\eta=4(21-s)/11$, with $u_j/u_i=\eta/\bar\eta$. The parameter $y=u_k/\tau$ runs through $Ny=-72$. In this parameter the three ratios are respectively

$$
 \frac{11}{24\cdot73}N(y-\eta),\qquad
 \frac{11}{24\cdot73}N(y-\bar\eta),\qquad \frac{1}{73}N(y-1).

$$
The product over all $C$ of each single ratio is one: $\prod_{\tau}(1-u_t/\tau)=1-Nu_t$, and $((1+\mu_t)/2)(1-Nu_t)=1$. Hence if $r_0=1$, the canonical root of R57.126 is $D_q=(\prod_C r_{h(C)}(C))^4$, and $\mathcal B_q=D_q^{12}$.

Finally set $X_C=12(y-1)/(s(y-12))$. Since $(\eta-1)/(\eta-12)=s/12$, the three marked points $1,\eta,\bar\eta$ map to $0,1,-1$ and their harmonic fourth point $12$ maps to infinity. The first physical mark still enters through the common denominator in (1). Indeed $y-12=132/(sX_C-12)$, $N(12+s)=N(12-s)=363$, and $Ns=219$, which give every coefficient in (1). The identity $\bar y=-72/y$ gives (2). Its right side as a fractional linear expression for $X_C^q$ has nonzero derivative, so each intersection on the $X$-line has multiplicity one. None is infinite, because $Ny=-72\ne 144$. None of the readings in (1) vanish. The possible ramification values of $X:E'_1\to\mathbf P^1$ are $\pm1,\pm i$; at any $k$-rational solution of (2) one must have $X^2=-2/9$, so these are avoided outside the fixed exceptional primes. Thus the lifted intersection on $E'_1$ has all $2(q+1)$ geometric points.

For a check on the physical chart, take $j_3^2=-3,\ b_\pm=(1\pm r_*)/6,\ r_*=s/j_3$, so $r_*^2=73$. If $z$ is the coordinate of R57.126, including $0,\infty$ at its two boundary lines, then

$$
                  y=(1-r_*)\frac{z-b_+}{z-b_-}.                    \tag{4}

$$
To verify it, use $t=1+6(z-2/z)$. Then $y+\bar y=-71-73r_k=-2(t+143)/(3-t)$ and $y-\bar y=s(r_i-r_j)=-4s j_3(z+2/z)/(3-t)$. Substitution and cancellation give (4), including the boundary values by continuation. In particular the physical pole $X=\xi$, or $y=\infty$, is the geometric old zero $z=b_-$ of the first quadratic. The norm-two half turn $v=(1,1,0)$ of R57.126 sends $y$ to $\bar y$: it fixes $r_k$ and interchanges $r_i,r_j$. It thus sends $X_C$ to $-X_C^q$; negated Frobenius on the whole pair of lifts over $C$ gives the lifts over $vC$. Their unnegated Frobenius squares either fix a lift or send it to $T_0$ minus that lift. These two alternatives follow from the degree-two map $X$, without assigning either alternative from its colour.

## The elliptic marks and the two original points

The map and deck operations on the elliptic curve above are

$$
 \varphi(U,V)=\big(X^2,\ X(U-4/U)/4\big),\qquad
 X(U'+T_0)=-X(U'),\qquad X(T_0-U')=X(U').                         \tag{5}

$$
The identity for the Weierstrass equation follows by $4X^2=U+4/U$. The map takes $O$ to $O$, its two poles over the origin are $O,T_0$, and it separates the two signs of the second coordinate, so it is the degree-two isogeny with that kernel. The zero-cycle of zeroes of $X$ is $[(2i,0)]+[(-2i,0)]$. Those of $X-1,X+1$ are $2[(2,4)]$ and $2[(2,-4)]$, respectively. Each pole divisor is $[O]+[T_0]$. The two roots above $X=\xi$ instead have

$$
              U=(-96\pm110i)/73,\qquad V=2\xi U .

$$
They map to $\pm(-144/d,1980/(d\sqrt d))$ under (5), with the sign meaning elliptic negation. Here one can take $s=i\sqrt d$; reversing that choice interchanges their readings. Indeed $U-4/U=\pm220i/73$. At the fixed primes of the ray these $U$'s are rational and $V^q=-V$. This is the anti-invariant marking on the *untwisted* curve, which becomes rational on $E_{219}$.

The same physical $X$ also recovers the joint marked cover in R57.91. On

$$
 r^2=(1-2X^2)/(1+X^2),\qquad Y^2=X^2(X^4-1)

$$
the points $(X^2,Y)$ and $(1-2X^2,2rY)$ lie on $E_1$. Since $X^2=(1-r^2)/(r^2+2)$, these are precisely the two abscissas of R57.91 after untwisting. At $X=\xi,\ r=13/5,\ Y=1980/(d\sqrt d)$ they give $P,Q$ under the quadratic twist. Adjoining $v_0^2=73/(1-X^2)$ also gives $r^2=(146-v_0^2)/(2v_0^2-73)$ and the old marked $v_0=73/11$ of R57.102. These are identities of the marked functions, including their physical fourth point.

## The whole opposite Lang polynomial on this coordinate

Use $\theta=(x,y)\mapsto(dx,d\sqrt d\,y)$ after $[i]\circ\varphi$. Then $\theta(G')=\ker(1+\Phi_E)$, by the nonsquare twist and surjectivity over the algebraic closure of the isogeny (5). Every fibre on $G'$ has two points, whose $X$-coordinates are opposites. The fibre above the origin is $\{O,T_0\}$, so every factor in $L_q$ is finite. Its evenness follows by negation, and Frobenius preserves the group. The original abscissa of $\theta(U')$ is $-dX(U')^2$. The squares of $\xi,\delta,\vartheta$ are respectively $-x(D)/d,-x(Q)/d,-x(S)/d$, using $x(S)=(14973-37440i)/121$. Since $Q,D,S$ are rational and are not two-torsion on the reductions in use, all three evaluations of $L_q$ are units.

For $T\ne O$ in the opposite grid, let $U'$ be either lift. The two line values at $T,-T$ give

$$
 c(T)c(-T)=
 -\frac{(x(T)-x(Q))(x(T)-x(D))}{x(T)-x(S)}
 =d\,\frac{(X(U')^2-\xi^2)(X(U')^2-\delta^2)}
           {X(U')^2-\vartheta^2}.

$$
The three nonzero two-torsion points are included individually. Each $T\ne O$ contributes the factors at both lifts to the monic polynomials in (3). Their product for a test $e$ is $e^2-X(U')^2$. There are $n_--1$ such $T$, an odd number. With the leading value one for $c$ at $O$, this proves (3) with its minus sign. It uses the original uncompressed chord; the odd-subgroup formula of R57.128 uses the different function $c_\gamma$.

There is a complete expression for this polynomial on rational lines. Let $\chi$ be the quadratic character of $k$, extended by zero, and regard $sk$ as the trace-zero line of $k_2$. Then

$$
 L_q(Z)=\prod_{x\in k}(Z-x)^{1+\chi(x^4-1)}
        \prod_{x\in sk}(Z-x)^{1-\chi(x^4-1)}.                       \tag{6}

$$
Indeed $\Phi U'=U'$ or $U'+T_0$ is the condition on the lifts. For a rational $X=x$ the two prospective abscissas $U$ solve $U^2-4x^2U+4=0$ and the ordinate is $2xU$. Their rational count is $1+\chi(x^4-1)$. For $x^q=-x$, translation by $T_0$ inverts $U$ to $4/U$ and negates $X$. This gives the other count in (6). The point $x=0$ has two rational points from the first factor and zero multiplicity from the second; there is no double counting. All branch points $\pm1,\pm i$ are rational. For any of the actual three tests $e=\xi,\delta,\vartheta$, we have $e\in sk$, $e\ne0$, and $L_q(e)\ne0$, so $\chi(e^4-1)=1$. The complete unweighted rational product is $e^q-e=-2e$, and the punctured trace-zero product is the derivative of $Z^q+Z$, namely one. In particular

$$
 L_q(e)=-2e\,
 \frac{\prod_{x\in k}(e-x)^{\chi(x^4-1)}}
      {\prod_{x\in sk,\ x\ne e}(e-x)^{\chi(x^4-1)}} .

$$
For a check of (3) and (6), taking the least positive roots for $i,j_3$ and $s/j_3=\sqrt{73}$, at $q=157$ the three polynomial values are $26,73,96$ and the resulting $A_-^2=52$ equals $113^2\bmod157$. At $q=2293$ they are $87,131,1467$, giving $182=1573^2\bmod2293$.

The monic polynomial of the complete old set is

$$
 B_q(Z)=Z^{q+1}-\frac{14}{3s}Z^q+\frac{14}{3s}Z-\frac{146}{3s^2}.

$$
On $k$ it takes the fixed values $B_q(x)=x^2+2/9$, and on $sk$ it takes $B_q(x)=-x^2+28x/(3s)-146/(3s^2)$. Both are units everywhere on their respective slices. Indeed $(-2/q)=-1$ on this ray. For the second polynomial put $u=sx\in k$; its zero condition is $3u^2-28u+146=0$, with discriminant $-8\cdot11^2$. Thus the two full moving supports in (2) and (6) are disjoint, even before imposing any old colour. In particular $B_q(0)=2/9,\ B_q(\pm1)=11/9,\ B_q(\xi)=242/657$. There is an exact cross-resultant without any common-root convention:

$$
 \prod_C L_q(X_C)
  =\prod_{x\in k} (x^2+2/9)^{1+\chi(x^4-1)}
      \prod_{x\in sk} \bigl(-x^2+28x/(3s)-146/(3s^2)\bigr)^{1-\chi(x^4-1)}.

$$
This follows by interchanging the two finite products; the old degree is $q+1$, so the sign is positive. The uncoloured resultant does not give the three separate Vélu counts at the linear marks in (1); these are retained in the original value.

The two sides of the original comparison now have the same fixed $X$, one identical physical test and explicitly described remaining tests. Formula (2) carries the original colours; (6) carries two quartic-character counts. Their weighted products have yet to be compared for unbounded study primes.


## Independent verification and scope

The root reader checked the full argument independently of its author; the dedicated global reviewer also read the entire draft. The independent exact-arithmetic certificate [r131-independent-common-elliptic-coordinate-check.mjs](../scripts/r131-independent-common-elliptic-coordinate-check.mjs) constructs every inverse image under (5) from the complete rational group of $E_1/\mathbf F_{157}$. It checks the curve equation, the two points in every fibre, and the actual Frobenius or translated-Frobenius condition, then verifies all multiplicities in (6), including zero and every two-torsion point. It independently enumerates the complete norm torus for (2), verifies all three constants in (1), and evaluates the whole cross-resultant in both orders. Its exact result is $L_q(\xi),L_q(\delta),L_q(\vartheta)=26,73,96$, $A_-^2=52$, and cross-resultant $120$. These finite checks verify the formulas' normalization; they are not an infinite-prime nonvanishing argument.
