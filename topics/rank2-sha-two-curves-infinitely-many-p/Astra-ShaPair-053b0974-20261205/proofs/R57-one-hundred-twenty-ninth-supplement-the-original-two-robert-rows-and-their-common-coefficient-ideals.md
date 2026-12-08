# A fixed algebraic relation for the original two Robert rows and their common coefficient ideals

Work with $E:y^2=x^3-x$, $K=\mathbf Q(i)$, its fixed invariant differential and strict elliptic logarithm $z$. Use [R6](../results/R6-first-division-moment-formula.md), proof blob 5d6dee71ae6b10db023076615340280e5d6102c5. With $\lambda=(1+i)^3$, its two actual rows are

$$
 f_d(Z)=2\sum_{b\bmod d}\left(\frac{N(1+\bar\lambda b)}{d}\right)
     v(P_b+Z),\quad v=y/x,\quad
 P_b=\frac{\beta(1+\bar\lambda b)}{d\bar\lambda}\bmod\beta\mathbf Z[i],
 \qquad d=137,219.

$$
They are even and vanish at the marked origin as in R6 and R123. Set $c_{d,k}=[z^{2k}] f_d$ and $a_{d,k}=(2k)!c_{d,k}/2$. Let $L$ contain the old marks and $K$. Every exclusion of primes below is fixed, independent of the jet order.

## The two polar divisors

At $O$ and $T_0=(0,0)$ the function $v$ has simple poles. Its orders follow from $x$ and $y$ at $O$ and the simple local parameter $y$ at $T_0$. All points with nonzero weight in the displayed R6 sum have primitive $d$-component in the free rank-one $\mathbf Z[i]/d$ module. They share one fixed dyadic component $P_{d,2}$ of exact annihilator $(\bar\lambda)$, independent of $b$, since $P_b-P_0=\beta b/d$. Also $[2]P_{d,2}=T_0$. Thus the two sets of pole locations are $-P_{d,2}+E[d]^{\rm prim}$ and $+P_{d,2}+E[d]^{\rm prim}$. The two dyadic components are distinct and the primitive odd components traverse their sets exactly once. It follows that the poles are simple with neither repetition nor cancellation. Their total numbers are $2(137-1)^2=36992$ and $2(3^2-1)(73-1)^2=82944$. The polar divisors are disjoint.

In fact the value of $f_{137}$ at **every** pole of $f_{219}$ is finite and nonzero. For each of its two dyadic components, the primitive odd components form one Galois orbit over $K(E[\bar\lambda],E[137])$. To see this with the original CM character, prescribe any unit class modulo $219$ and take by CRT a Gaussian integer $\alpha$ in it that is $1$ modulo $137\bar\lambda$. The principal ideal $(\alpha)$ is prime to these moduli and to $2$. Its Artin element acts on the old torsion through the primary generator $\alpha$, or through its inverse with inverse reciprocity convention. All required unit classes occur with either convention. In particular the $41472$ points of a single such orbit cannot all be zeros of the nonzero function $f_{137}$ of degree $36992$. This proves the assertion orbit by orbit. These finitely many values are units at every finite place outside a fixed finite set.

For example, form the fixed polynomial $P(X)=\prod_{T\in{\rm poles}(f_{219})}(1-X/f_{137}(T))$. It has constant term one. For any integer $h\ge1$, let $Q_h(X)=P(X)\sum_{j<h}[X^j](1/P)X^j$. Then $Q_h\equiv1\bmod X^h$ and $f_{219}Q_h(f_{137})$ has poles only at the original 137 poles, of order at most $\deg P+h-1$. At the marked origin it agrees with $f_{219}$ through degree $2h+1$ in $z$. At all good places the polynomial coefficients are integral. At each complex embedding they are $O(C^h)$ for a fixed $C$ by the usual Taylor bound for the reciprocal of a fixed polynomial regular at zero. This replacement is an equality of finite jets, with the indicated growing pole order.

## The first nonlinear coefficient

The even functions belong to $L(u)$ for $u=1/x$, with $u=z^2+O(z^4)$. Since $c_{137,1}\ne0$, $U=f_{137}(u)$ has an inverse as a formal power series in $U$. Write $A(U)=f_{219}(u(U))$. This is an algebraic series over $L(U)$. Both original rational functions have Taylor coefficients integral outside a fixed finite set; after that set also includes the divisors of $c_{137,1}$, formal inversion uses only units. In particular every $A_j=[U^j]A$ belongs to the same ring of $S$-integers. The series converges in a nonempty complex disk in every embedding, by the inverse function theorem. Its first coefficient is $A_1=c_{219,1}/c_{137,1}$.

Here $A_2$ is also nonzero, with the true $d$-dependent normalization. At odd $n=2k+1\ge3$ write

$$
 H_d(n)=\sum_{\alpha=a+bi\ {\rm primary}}\frac{(N\alpha/d)}{\alpha^n}.

$$
This is the R6 Hecke series $L(\bar\psi_d^n,n)$: each odd ideal has its unique primary generator and the quadratic twist weight persists for odd $n$. It is real by conjugation and absolutely convergent. Thus R6(1), with $c_n(d)=(\beta/\sqrt d)^{-n}H_d(n)$, gives

$$
 c_{d,k}=-4(d\bar\lambda/\beta)^{2k+1}H_d(2k+1).

$$
In particular there is a factor $(219/137)^2$ in the ratio of the two quotients $c_{d,2}/c_{d,1}$.

Here are rational bounds certifying the separation. At radius $R=120$ the primary conditions are $b$ even and $a+b\equiv1\bmod4$, and there are $5658$ such lattice points of squared norm at most $14400$. For each pair $(d,n)=(137,3),(137,5),(219,3),(219,5)$ the sums of the termwise floors of $10^{12}(N\alpha/d)\operatorname{Re}(\bar\alpha^n)/(N\alpha)^n$ are, in order,

$$
 815316764094,\quad 1027071828107,\quad 1203271171015,\quad 978932326377.

$$
These integer sums can be reproduced by looping over $-120\le a,b\le120$ with the displayed conditions, starting $x=1,y=0$, replacing $(x,y)$ with $(ax+by,ay-bx)$ exactly $n$ times, and adding the floor of $10^{12}(m/d)x/m^n$, $m=a^2+b^2$. Each upper bound is its stated sum plus $5658$, divided by $10^{12}$. To bound the tail, attach the unit square centered at every lattice point beyond $R$. On each square $\lvert x\rvert/\lvert\alpha\rvert\le1+\sqrt2/(2R)$, and its points lie beyond $R-\sqrt2/2$. Integrating over the entire exterior disk gives the absolute tail bound

$$
 \frac{2\pi}{n-2}\left(1+\frac{\sqrt2}{2R}\right)^n
                   (R-\sqrt2/2)^{2-n}.

$$
The independent integer certificate [r129-independent-robert-nonlinearity-check.mjs](../scripts/r129-independent-robert-nonlinearity-check.mjs) reproduces all four floor sums and bounds the tail entirely in rational arithmetic by
$
 B_n=\frac{44}{7(n-2)}\left(\frac{12071}{12000}\right)^n
                       \left(\frac{100}{11929}\right)^{n-2}.
$
Here $\sqrt2/2<71/100$ follows by squaring. For completeness, $\pi<22/7$ follows by expanding the positive integral $\int_0^1 x^4(1-x)^4/(1+x^2)\,dx=22/7-\pi$. Thus no floating-point estimate is used in the enclosure or the comparison. The resulting respective open intervals are $(.760,.870)$, $(1.02706,1.02708)$, $(1.148,1.259)$ and $(.97892,.97895)$. They give

$$
 \frac{c_{219,2}/c_{219,1}}{c_{137,2}/c_{137,1}}
 =\left(\frac{219}{137}\right)^2
 \frac{H_{219}(5)H_{137}(3)}{H_{219}(3)H_{137}(5)}>1.46.

$$
Consequently $A_2=(c_{219,2}-A_1 c_{137,2})/c_{137,1}^2\ne0$. The number $2A_2c_{137,1}$ is a unit after one more fixed enlargement of $S$.

## The exact large-prime ideal

Put $C_k=c_{137,k}$. For $k\ge3$ and a place outside $S$ of residue characteristic $\ell>2k$, the true coefficient ideal satisfies

$$
 (a_{137,k},a_{219,k})
 =
 \big(C_k,\ 2A_2 C_1 C_{k-1}
            +P_k(C_1,\ldots,C_{k-2})\big).

$$
To define $P_k$, expand $[s^k]\sum_{j=2}^k A_j(\sum_{r=1}^{k-2}X_r s^r)^j$. The characteristic-zero identity $f_{219}=A(f_{137})$ shows that the omitted terms in the second column are precisely $A_1C_k$ and $2 A_2 C_1 C_{k-1}$. In the quadratic power the two indices $(1,k-1)$ and $(k-1,1)$ are distinct because $k\ge3$. For higher powers every index is at most $k-2$. At $\ell>2k$ the logarithm and its inverse are integral to the needed order, and the multiplier $(2k)!/2$ is a unit. The conclusion follows in the actual local coefficient ring. At $k=2$ the second entry after subtracting $A_1 C_2$ is $A_2 C_1^2$, a fixed unit outside $S$.

By [R57.123](R57-one-hundred-twenty-third-supplement-one-integral-dilation-matrix-for-the-two-original-robert-functions.md), formula (2), at $\ell>2M$ the valuation of the full joint determinant ideal is the sum of the valuations of these explicit ideals over $k\le M$. The formula fixes the nonzero coefficient of the immediately preceding 137 moment at every such place. It does not bound simultaneous divisibility of the two displayed entries, the total common-prime contribution or the usual primary groups.

## A block of the actual large-prime ideals

Write $f_d=N_d/D_d$ using pairs of homogeneous polynomials in the two coordinates of the $u$-line, of respective equal degrees $m_{137}=18496$ and $m_{219}=41472$ within each pair. These degrees are half the polar degrees on $E$, because $E\longrightarrow E/\{\pm1\}$ has degree two and both functions descend. There is no common zero of the two homogeneous denominators, including at infinity, since their polar sets on $E$ are disjoint. Form the binary homogeneous resultant

$$
 \Phi(X,Y)={\rm Res}\big(N_{137}-X D_{137},\,N_{219}-Y D_{219}\big).

$$
It vanishes at the actual pair $(f_{137},f_{219})$. Its degrees in $X,Y$ are bounded by $m_{219},m_{137}$ respectively. The coefficient of $X^{m_{219}}Y^{m_{137}}$ is up to sign $\operatorname{Res}(D_{137},D_{219})\ne0$, by bihomogeneity in the coefficients of the two forms. Enlarge $S$ to make this coefficient a unit and every coefficient of $\Phi$ integral. Set $D=m_{137}+m_{219}=59968$.

For every $k\ge1$ and every place outside $S$ of residue characteristic $\ell>2Dk$, the ideal generated by **all** the $a_{137,j},a_{219,j}$ for $k<j\le Dk$ is the unit ideal locally. Suppose instead they all vanished in the residue field. Use $s=z^2$, and let $P(s),Q(s)$ be the reductions of the two original series truncated to index $k$. They are nonconstant since both their linear coefficients are fixed units outside $S$. Through index $Dk$ the passage between the two integral germs and the logarithmic coordinate is integral at $\ell$, and each $(2j)!/2$ is a unit. Thus both full expansions agree with $P,Q$ modulo $s^{Dk+1}$ in this range, and $\Phi(P,Q)$ is zero to that order. It is a polynomial of degree at most $Dk$. On the other hand, for the actual positive degrees $e_1,e_2$ of $P,Q$, the unique contribution at degree $m_{219}e_1+m_{137}e_2$ is the unit corner coefficient times the nonzero leading coefficients to these same powers. This contradiction proves the claim. In particular, for $\ell>2M$ outside $S$, each of the disjoint intervals $(D^b,D^{b+1}]$ contained in $[1,M]$ supplies an index with unit joint ideal. The block assertion allows different unit indices for different places. It does not control the sum of the separate valuations in R123(2).

The algebraic composition used here is in the coordinate of the actual elliptic germs. The ordinary implication of simultaneous usual-primary infinity is the Mellin divisibility in R123(3)--(5). The block bound and the triangular coefficient formula leave open the global sum of the individual large-prime valuations.
