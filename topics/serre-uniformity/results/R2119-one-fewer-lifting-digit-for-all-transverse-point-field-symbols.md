# One fewer lifting digit for all transverse coordinate symbols

Let $p>37$, $q=p^2$, and let $n\ge2$. Let $E:y^2=x^3+Ax+B$ be a good supersingular short equation over $\mathbf Z_p$, write $t=-x/y$, and let $P_n$ have order $p^n$. Put $P_r=[p^{n-r}]P_n$. Work over
$$
       L_r=\mathbf Q_{p^2}(E[p^r]),\qquad
       Q=q^{n-1},\qquad e_n=(q-1)Q,\qquad s=e_n+(p+1)Q .
$$
On $L_n$ use the valuation normalized to have value group $\mathbf Z$, a uniformizer $\pi=t(P_n)$, and the unit filtration $U_i=1+\pi^i\mathcal O_{L_n}$. The labels used below are
$$
                        X=[a]P_n+T,\qquad T\in E[p].
$$

**Theorem (proved).** Suppose a second such short equation $E'$ has $(A',B')\equiv(A,B)\bmod p^{n+1}$. There is a unique additive identification of $E[p^n]$ with $E'[p^n]$ matching the formal parameters to precision strictly greater than $Q$ in the normalized valuation. The fields $L_n$ agree. Under this matching, the $p$-Hilbert symbol in $L_n$ of any two multiplicative ratios of differences
$$
                    x(X)-x(Y)
$$
with the above labels is unchanged, taking the same number of nonzero differences above and below and omitting identity points. This holds also for pairs of [the norm-compatible functions](R2119-exact-universal-norms-on-the-point-and-cyclic-subgroup-towers.md) $\Delta/(x(X)-x(2X))^6$. The comparison is for the indicated short equations and matching, with no assertion that the coarse invariant alone gives that precision at the two elliptic invariants.

## 1. Field structure and filtration

Here the formal $[-p]$ reduces to $T^q$, by trace zero on the rational supersingular fibre. Over the unramified quadratic base the formal group is Lubin–Tate for $-p$. It follows that $L_r/\mathbf Q_{p^2}$ is totally ramified of degree $(q-1)q^{r-1}$, with Galois group the units of the unramified quadratic ring modulo $p^r$ acting simply transitively on the primitive points. The formal parameter of any point of exact order $p^r$ has valuation $q^{n-r}$ in $L_n$. These statements also follow from [the parameter construction of the point tower](R2119-the-all-depth-point-fields-and-their-exact-unramified-torsion-quotients.md). In particular $L_r$ contains the $p^r$th roots of unity by Weil pairing.

Write $D=s-Q-1$. We use these filtration properties of the $p$-Hilbert symbol, written multiplicatively:
$$
 \begin{split}
 &U_{s+1}\subset L_n^{\times p},\qquad
       (U_i,U_j)_p=1\quad\text{if }i,j>0,\quad i+j>s,\\
 &(U_D,L_{n-1}^\times)_p=1.                                        \tag{1}
 \end{split}
$$
For the first line, $s=e_n p/(p-1)$ so logarithm and division by $p$ give the $p$th powers claimed. For $u=1+a$, $v=1+b$ of positive depths, the Steinberg identity on $-a(1+b)$ gives $(1+a,1+b)_p=(-a(1+b),1+ab/(1+a))_p$ when $a\ne0$, proving the assertion. For the second line, the different exponent of $L_n/L_{n-1}$ is $(q-1)Q=e_n$. In fact the nontrivial automorphisms translate $P_n$ by nonzero $p$-torsion, so $v(\sigma\pi-\pi)=Q$. The different formula for a uniformizer gives the assertion. The trace of an element of valuation $\ge D$ has valuation $\ge\lfloor(D+e_n)/q\rfloor$ in $L_{n-1}$ by trace-duality with the inverse different. This exceeds $s/q$, the critical depth in $L_{n-1}$. Applying logarithm, trace and exponential shows $N_{L_n/L_{n-1}} U_D\subset L_{n-1}^{\times p}$. Here $D>e_n/(p-1)$, so logarithm and exponential preserve the relevant depths. Norm functoriality gives the second line of (1).

There is an involution acting as residue Frobenius and fixing $P_n$. Indeed $\mathbf Q_p(\pi)$ is totally ramified of degree $e_n$ by the valuation and the upper bound on the primitive orbit, and $L_n$ is its unramified quadratic extension. The involution acts on $\mu_p$ by inversion, as seen on $E[p]$ by the first formal labels with $P_1$ as unit label. In those labels its action is $u\mapsto u^p$ of determinant $-1$ over $\mathbf F_p$. In particular any two elements of the fixed field have trivial symbol.

We shall also use a scalar inertia element $\sigma$ taking $P_n$ to $[c]P_n$ with $c\in\mathbf Z_p^\times$ a Teichmüller unit and $\bar c^2\ne1$. Then $\sigma$ acts on $\mu_p$ by $\bar c^2$ and
$$
                           \sigma\pi=c\pi(1+O(\pi^4)).
$$
The absence of terms of relative degrees one through three follows from the short formal group, whose nonlinear part starts in total degree five. Consequently for $i$ divisible by $p-1$, any $u=1+b\pi^i+O(\pi^{i+3})$ with $b\in\mathbf Z_{p^2}$ satisfies $\sigma u/u\in U_{i+3}$. The integers $D$, $Q-1$ and $s-2$ are all divisible by $p-1$. It follows that
$$
 \begin{split}
  (1+b\pi^D+O(\pi^{D+3}),\,1+b'\pi^{Q-1}+O(\pi^{Q+2}))_p&=1,\\
  (1+b\pi^{s-2}+O(\pi^{s+1}),\,\pi)_p&=1 .                         \tag{2}
 \end{split}
$$
In the first line applying $\sigma$ preserves the symbol by (1), since $D+Q-1=s-2$. In the second it does so since $c$ is a $p$th power and $(s-2)+4>s$. Both values are therefore fixed by a nontrivial action on $\mu_p$.

## 2. Matching and the leading deformation

Write $[p]_E$ for the formal multiplication series in $t$. One has
$$
        [p]_{E'}(Z)-[p]_E(Z)=p^{n+1} H(Z),\qquad H\in Z\mathbf Z_p[[Z]] .
$$
Modulo $p$ the derivative of $H$ is zero. Indeed $[p]_E'$ is $p$ times a ratio of two units obtained from the invariant differential, an integral expression in the equation and the series $[p]_E$ itself. These ratios for the two equations agree modulo $p^{n+1}$. With $h=[Z^p]H$ we therefore have
$$
              H(z)=h z^p+O(z^{2p})+O(p)
$$
at parameters of positive valuation.

Take a compatible chain of order $p^r$ points with parameters $z_r$, $1\le r\le n$, and $z_0=0$. Match them successively by solving $[p]_{E'}(z'_r)=z'_{r-1}$ close to $z_r$. We claim
$$
           z'_r-z_r=-p^{n+1-r} h z_1^p
                      +O(\pi^{(n+1-r)e_n+pQ+4}).                   \tag{3}
$$
At $r=1$ the residual at $z_1$ has valuation at least $(n+1)e_n+pQ$, and the derivative is $p(1+O(z_1^4))$. For $r>1$ the residual is $p^{n+1}H(z_r)-(z'_{r-1}-z_{r-1})$, with first term of valuation at least $(n+1)e_n+p q^{n-r}$, greater by at least four than $(n+2-r)e_n+pQ$. In all cases the lower bound $(n+2-r)e_n+pQ$ for the residual exceeds twice the derivative valuation. Hensel gives the solution in $L_n$, and the nonlinear error in the first Newton step has valuation at least $2((n+1-r)e_n+pQ)-e_n$, sufficient for (3). This proves (3) inductively. The matched points have the same exact orders, and two distinct torsion parameters of orders dividing $p^n$ have differences of valuation at most $Q$ by formal subtraction. Thus the matching is unique, is Galois equivariant, and gives all the torsion of the new equation over $L_n$. It respects addition by the coefficientwise congruence of the formal laws and uniqueness at this precision. The field equality follows also from the degree. In particular the reflection fixing $P_n$ fixes its match $P'_n$.

The parameter approximations used below are
$$
        t(P_1)=(-1)^{n-1}\pi^Q(1+O(\pi^4)),\qquad
                        p=\pi^{e_n}(1+O(\pi^4)).
$$
The first follows by iterating the reduction $[p]_E(Z)\equiv-Z^q\bmod p$, since the error at each step has valuation $\ge e_n$. For the second use $[p]_E(t(P_1))=0$ and $([p]_E(Z)+Z^q)/(pZ)=1+O(Z^4)$. Every $T\in E[p]$ has $t(T)=b_T\pi^Q+O(\pi^{Q+4})$ for some $b_T\in\mathbf Z_{p^2}$, by the first approximation and the fact that these parameters lie in $L_1$.

For a label $X$ put $z_X=t_E(X)$, $z'_X=t_{E'}(X')$. If the order of $X$ is less than $p^n$ then $z'_X/z_X\in U_{s+1}$ for $X\ne O$ by (3). If $X$ is primitive write $X=X_0+T$ with $X_0=[a]P_n$ and $a$ a unit. Then
$$
 \begin{split}
    z_{X_0}&=a\pi(1+O(\pi^4)),\\
    z_X/z_{X_0}&=1+b\pi^{Q-1}+O(\pi^{Q+3}),\\
    z'_{X_0}/z_{X_0}&=1+b'\pi^D+O(\pi^{D+4}),\\
    \frac{z'_X/z_X}{z'_{X_0}/z_{X_0}}
                       &=1+b''\pi^{s-2}+O(\pi^{s+1}),               \tag{4}
 \end{split}
$$
with $b,b',b''\in\mathbf Z_{p^2}$. The first two formulas use the formal group and its total-degree-five bound, noting that every nonlinear term in the translation includes a factor $t(T)$. The third follows from (3). For the last, one needs precision in the *difference* of the variations. Namely formal addition gives
$$
          (z'_X-z_X)-(z'_{X_0}-z_{X_0})=O(\pi^{s+2}).                \tag{5}
$$
Indeed $t_{E'}(T')-t_E(T)$ has valuation at least $n e_n+pQ$ by (3), and the nonlinear terms involving $z'_{X_0}-z_{X_0}$ also contain a factor $t_E(T)$ and at least three further degrees. Their valuation is at least $D+1+Q+3=s+3$. The change of the formal law itself contains $p^{n+1}$. Now divide (5) by $z_X$ and use the preceding lines of (4), obtaining the last line since $D+Q-1=s-2$.

## 3. Differences and conclusion

On the short formal group there is an integral two-variable series
$V_E(Z,W)\in1+(Z,W)^4\mathbf Z_p[[Z,W]]$ with
$$
             x(X)-x(Y)=-
               \frac{z_{X+Y}z_{X-Y}}{z_X^2 z_Y^2} V_E(z_X,z_Y).       \tag{6}
$$
Indeed $x(Z)=Z^{-2}(1+O(Z^4))$ is even, so after multiplication by $Z^2W^2$ the difference factors by $W^2-Z^2$ with unit quotient of the given order. Each formal sum or difference is the corresponding linear form times a unit of that same order, since inversion is negation. All these constructions are integral in the short coefficients. In particular $V_{E'}\equiv V_E\bmod p^{n+1}$.

For the factor $V_E(z_X,z_Y)$ use as scalar references $X_0=[a]P_n$, $Y_0=[b]P_n$ after removing the respective offsets. These references may be zero, using $z_O=0$ for evaluation of $V_E$. Put $V=V_E(z_X,z_Y)$ and write $V_0,V',V'_0$ with the corresponding meanings. Then
$$
 V\in U_4,\quad V/V_0\in U_{Q+3},\quad
             V'/V\in U_{D+4},\quad (V'/V)/(V'_0/V_0)\in U_{s+1}.       \tag{7}
$$
Each offset changes an input additively in depth $\ge Q$. Each deformation changes an input in depth $\ge D+1$, and the difference of these changes is in depth $\ge s+2$ by (5), or by (3) alone for imprimitive inputs. Expanding each monomial of total degree at least four proves the estimates. In particular a mixed term with separate factors for offset and variation has depth at least $Q+D+1+2=s+2$. The change in the coefficients is negligible by their congruence.

It suffices to prove the claim on all the factors $z_X$ for nonzero labels and $V$ from (6). For each factor $f$ write $\delta f=f'/f$. We have $\delta f\in U_D$. If a second factor $g$ is an imprimitive parameter $z_Y$, it belongs to $L_{n-1}^\times$ and $(\delta f,g)_p=1$ by (1). Otherwise use its scalar reference $g_0$ from (4) or (7). For $f$ an imprimitive parameter the variation is already a $p$th power, so we may suppose that $f$ also has a scalar reference $f_0$.

The two scalar factors $\delta f_0$ and $g_0$ are fixed by the reflection of §1, whence their symbol is trivial. The correction $\delta f/\delta f_0$ is trivial modulo $p$th powers or has the last form in (4). Its symbol with $g_0$ vanishes by (1)–(2), since $g_0$ is a unit of depth at least four or is $\pi$ times a rational unit times such a deep unit. A rational unit is itself a Teichmüller $p$th power times an element of $U_{e_n}$. Finally $(\delta f,g/g_0)_p=1$ by (1) for a factor $V$ on either side, and by the first line of (2) for two primitive parameters, using (4). This proves $(\delta f,g)_p=1$ in every case. As $2D>s$, the product of two variations also pairs trivially. Bilinearity and (6) now prove the claimed invariance. For the extra factor $\Delta$ the ratio of the discriminants is in $1+p^{n+1}\mathbf Z_p$ and the argument for rational units applies, proving the assertion including the functions of order twelve.
