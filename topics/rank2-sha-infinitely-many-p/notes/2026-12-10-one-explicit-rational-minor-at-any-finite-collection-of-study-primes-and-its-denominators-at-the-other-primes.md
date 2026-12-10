# One explicit rational minor at any finite collection of study primes and its denominators at the other primes

Let $U(z)=\sigma(z)^{90}P_{225}(\wp(z)^3)=\sum u_nz^n$ be the Néron-marked unary section on $E_1:y^2=x^3+1$ for the arithmetic curve $E:y^2=x^3+225$. For positive multiples $r$ of six write $D_r=r^2-1$, $c_r=90[z^r]\log(\sigma(z)/z)$ and
$$
 Z(r,m)=A(r,m)-B(r,m),\qquad
 \begin{aligned}
 A(r,m)&=\tfrac12D_r^{2m-2}(2m)!\,u_{2rm},\\
 B(r,m)&=2D_r^{2m-2}m!c_r^m u_{rm}.
 \end{aligned}                                                       \tag{1}
$$
Thus $Z(r,m)$ is the row indexed by $r/6$ in the [matrix for both reductions](2026-12-10-a-rational-matrix-for-both-reductions-and-the-growth-of-its-arithmetic-rows.md). We retain the primitive Katz and signed interpolations in that proof. Choose distinct integers $r_1<\cdots<r_d$ in $[R,2R-12]$ divisible by six. For each $i$ choose a sufficiently large prime $p_i=r_i+1$ or $r_i-1$. Fix $1\le n_1<\cdots<n_d<\min_i p_i$. Our single minor is
$$
                  \Delta(L)=\det\bigl(Z(r_h,n_jL)\bigr)_{h,j=1}^d .   \tag{2}
$$
The scale $L$ is an ordinary positive integer. We take it through common multiples of all $r_i$ for which $v_{p_i}(L)\longrightarrow\infty$ at each of the chosen primes. This is an explicit cofinal sequence, for instance $L=\operatorname{lcm}(r_i)(\prod_i p_i)^a$. There is no appeal to a choice of column indices witnessing complex linear independence. For all sufficiently large $L$ in this sequence, $\Delta(L)\ne0$.

At each $p_i$ the unique term of least valuation in the determinant pairs the $i$th row with the *smallest* column $n_1L$, and pairs all remaining rows and columns in increasing order. After division by specified rational factors, each one of the $d$ matched rows reads the local order of the **same** original curve. The slope against $v_{p_i}(L)$ equals $d$ if the entire usual primary group is finite. If it is infinite, the slope is at least $2d$ in ordinary reduction and at least $2d+1$ in supersingular reduction. We also compute the actual linear denominator cost at any finite set of other sufficiently large primes on the same minor.

## An integral sigma estimate on the entire interval

The original $c_r$ are nonzero and rational by the $\wp''=6\wp^2$ recurrence in the preceding matrix proof. They satisfy, for any sufficiently large prime $q$ and $r<2q-2$,
$$
     v_q(c_r)\ge-1,\qquad v_q(c_r)\ge0\quad\text{if }r<q-1.          \tag{3}
$$
Indeed [Ônishi, *Universal elliptic functions*, Theorem 2.10](https://arxiv.org/pdf/1003.2927) gives Hurwitz integrality of $\sigma$ over $\mathbf Z$ for the model $y^2=x^3+1$; its full Weierstrass coefficients are $a_1=a_2=a_3=a_4=0,\ a_6=1$. Its invariant bidifferential uses the same sigma here. In particular the possible quadratic exponential change of analytic sigma is one in the cubic-invariant normalization. The coefficient of $z^j$ in $\sigma(z)/z$ has denominator dividing $(j+1)!$. The first nonconstant exponent is six. In a term of its logarithm up to $r<2q-2$, at most one factor has exponent at least $q-1$. Its factorial has just one $q$. The number of factors is at most $r/6<q$, so the logarithmic denominator is a unit. This proves (3).

We record also a bound covering **all** rational primes. Since $\wp\sigma^2=(\sigma')^2-\sigma\sigma''$, the integers $b_j$ in $P_{225}(X)=\sum_{j=0}^{14}b_jX^j$ give
$$
 U=\sum_j b_j\sigma^{90-6j}\big((\sigma')^2-\sigma\sigma''\big)^{3j}.
$$
The Hurwitz-integral series are closed under differentiation and multiplication. Thus $h_s=s!u_s\in\mathbf Z$ for every $s$. Write $t_r=\operatorname{den}(c_r)>0$ in lowest terms. If all columns are at most $M$, one integral multiplier for row $r$ through $M$ is
$$
                 2t_r^M\frac{(2rM)!}{(2M)!}.                         \tag{4}
$$
In fact $(rm)!/m!$ divides $(2rm)!/(2m)!$, since $(2rm)!/(rm)!$ is a multiple of $(rm)!$ and $rm\ge2m$. Further, $(2rm)!/(2m)!$ divides $(2r(m+1))!/(2(m+1))!$: the numerator in the quotient contains $r(2m+1)$ and $r(2m+2)$. Formula (1) now proves (4). Using $M=n_dL$ and taking a product of (4) over the rows clears the entire determinant in $\mathbf Z$. This upper bound makes no assertion that all its factors are needed.

## The two leading terms at a general place

Write $\chi(q)=1$ for a split prime of $K=\mathbf Q(\sqrt{-3})$ and $\chi(q)=-1$ for an inert one. Define
$$
 \gamma_q=\begin{cases}1/(q-1),&\chi(q)=1,\\ q/(q^2-1),&\chi(q)=-1.\end{cases}
$$
Suppose $q-\chi(q)$ divides $L$ and $v_q(L)\to\infty$. For fixed $r$ and $j$, and $s=r n_j L$ or $2r n_jL$, the original local formulas give
$$
                       v_q u_s=-\gamma_q s+O_{q,r,n_j}(\log L).      \tag{5}
$$
For split $q$ write $s=b(q-1)$. The [ordinary primitive interpolation, (5)](2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md) gives $2v_q h_s=v_q\mathscr A_q(v^b-1)$, where all period, scale and Euler factors are units and $v_q(v-1)=1$. The order of this nonzero analytic series at zero is finite by the original nonzero Taylor progressions. Hence $v_q h_s=O_q(1+v_q b)$ for $q$-adically small $b$. Together with Legendre's digit formula for $s!$ this proves (5). For inert $q$ put $s=b(q+1)$. The actual [signed Newton series, (1), (5)](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) gives
$$
                u_s=c_{q+1}^{\,b}M_q(b)/b!,\qquad v_q c_{q+1}=-1.
$$
Again $v_q M_q(b)=O_q(1+v_q b)$ at sufficiently small nonzero $b$; $M_q$ is nonzero by the same Taylor progressions. Applying the factorial formula now gives the other value of $\gamma_q$.

For $m=n_jL$, (1) and (5) show
$$
 \begin{aligned}
 v_q A(r,m)&=\big(2v_q D_r+2/(q-1)-2\gamma_q r\big)m+O(\log L),\\
 v_q B(r,m)&=\big(2v_q D_r+1/(q-1)-\gamma_q r+v_q c_r\big)m+O(\log L).
 \end{aligned}                                                       \tag{6}
$$
The constants can depend on the fixed row and place. At a study place $q=p_i$, every row $h\ne i$ has $v_q D_{r_h}=0$. In fact the interval contains no other multiple of six equal to $q-1$ or $q+1$, and $r_h+1<2q$. On a row $r_h<q-1$, (3) makes the first rate in (6) strictly smaller. On a row $r_h>q+1$, one has $\gamma_q r_h>1+1/(q-1)$ in both reductions, and (3) gives the same strict inequality. These two cases cover all $h\ne i$. Consequently $A$ is the unique term of least valuation on every such row. Its rate $2/(q-1)-2\gamma_q r_h$ is negative and strictly decreasing in $r_h$.

For $r_i=q-1$, $v_q D_{r_i}=1$ and $v_q c_{r_i}=-1$ in the original curvature comparison. The two rates in (6) for this row are $2/(q-1)$ and $1/(q-1)$, respectively. Thus the $B$ term has strictly smaller valuation and the row rate is positive. For $r_i=q+1$ the two rates coincide. Here (1) has the exact value
$$
 Z(r_i,m)=\tfrac12D_{r_i}^{2m-2}c_{r_i}^{2m}J_q(m),\qquad
                         J_q(X)=M_q(2X)-4M_q(X).                     \tag{7}
$$
The outside factor has valuation $-2$ independently of $m$. The series $J_q$ is nonzero. If it vanished identically, then the entire row would vanish at the positive integers by (7), contradicting the complex growth of that same row proved in the matrix source. Its finite order at zero gives $v_q Z(r_i,m)=O(\log L)$ on these columns. Thus the rate of this row is zero. In each reduction the study row has larger rate than all the others.

## Exact local normalization of the one determinant

For $q=p_i$, write $m_h$ for the column index paired to row $h$ by the permutation described after (2). The rearrangement inequality gives a strict minimum for the rate of the product at this permutation. The rates of the rows are all distinct, and so are the $n_j$. The gap to every other permutation grows linearly with $L$, whereas all errors in (6) and (7) grow at most logarithmically. It follows that the valuation of $\Delta(L)$ is exactly that of the selected product for sufficiently large $L$. This proves nonvanishing over $\mathbf Q$ and identifies the local reading without a cancellation estimate.

For split $q=p_i$, the following rational number contains all factors in that product other than the marked $h_s$:
$$
 E_{q,L}=
 \left(\frac{2D_{r_i}^{2m_i-2}m_i!c_{r_i}^{m_i}}{(r_i m_i)!}\right)
 \prod_{h\ne i}\frac{D_{r_h}^{2m_h-2}(2m_h)!}{2(2r_hm_h)!}.         \tag{8}
$$
Write $d_q=\operatorname{ord}_0\mathscr A_q$, $a_q=[T^{d_q}]\mathscr A_q(T)$ in the indicated primitive normalization. All $r_h$ and $n_j$ are $q$-units: $r_h$ is a positive multiple of six strictly below $2q$, different from $q$. Thus the arguments $b=r_i m_i/(q-1)$ and $b=2r_hm_h/(q-1)$ have precisely $v_q(L)$ as their valuation. Evaluating the leading analytic term at $v^b-1$ in (5), and accounting for every row, gives
$$
           v_q(\Delta(L)/E_{q,L})
              =\frac d2\{d_q(1+v_q L)+v_q a_q\}.                     \tag{9}
$$
This is an equality for all sufficiently large indices of the same sequence of $L$. In particular the normalization (8) contains the entire factorial of each selected entry.

For inert $q=p_i$, put $b_h=2r_hm_h/(q+1)$ for $h\ne i$. Use instead
$$
 E_{q,L}=\tfrac12D_{r_i}^{2m_i-2}c_{r_i}^{2m_i}
       \prod_{h\ne i}
        \frac{ D_{r_h}^{2m_h-2}(2m_h)!c_{r_i}^{b_h} }{2b_h!}.
                                                                         \tag{10}
$$
Let $e_q=\operatorname{ord}_0 M_q$ and $e_q^\Delta=\operatorname{ord}_0 J_q$; write $a_q,b_q'$ for their respective first nonzero monomial coefficients. Combining the matched $M_q(b_h)$ with (7) gives the exact equality
$$
 \begin{split}
 v_q(\Delta(L)/E_{q,L})={}&((d-1)e_q+e_q^\Delta)v_q(L)\\
                         &+(d-1)v_q(a_q)+v_q(b_q').
 \end{split}                                                         \tag{11}
$$
Here $v_q(b_h)=v_q(m_i)=v_q(L)$. When the usual primary group is finite, $e_q=1$ and $e_q^\Delta=1$. If it is infinite, $e_q\ge2$ and $e_q^\Delta\ge3$, because the quadratic cancels exactly in (7). On the ordinary side $d_q=2$ is equivalent to finiteness of that group, and otherwise $d_q\ge4$, by the mixed-height comparison. These facts give the slopes in the statement. If a single rational scaling for all chosen places is desired, $\prod_i p_i^{v_{p_i}E_{p_i,L}}$ has exactly the local valuations in (8) and (10).

## Sharp denominator costs on any other finite set

Let $S$ be any finite set of additional sufficiently large primes $q>\max(r_d+1,n_d)$, outside the fixed exclusions of the two comparisons. Impose at the same time $(q-\chi(q))\mid L$ and $v_q(L)\to\infty$ for every $q\in S$. Multiplying the initial fixed least common multiple and the base of its growing powers by the corresponding integers suffices. Every row at $q\in S$ has $v_qD_r=0$, $v_q c_r\ge0$, so $A$ again has strictly smaller rate. The unique minimizing permutation is now the increasing pairing $r_h\leftrightarrow n_h$ for all $h$. In particular
$$
 \lim_{L\to\infty}\frac{-v_q\Delta(L)}{L}
            =2\gamma_q\sum_h r_h n_h-\frac2{q-1}\sum_h n_h>0
                       \qquad(q\in S).                               \tag{12}
$$
These are actual denominators of the same rational minor. For example take $S$ to contain all eligible external primes up to $B$. Writing $\gamma_q=1/(q-1)-\mathbf1_{\chi(q)=-1}/(q^2-1)$, the sum of (12) with weights $\log q$ is
$$
                 2\sum_h(r_h-1)n_h\log B+O_{r,n}(1)                 \tag{13}
$$
by the elementary Mertens estimate for $\sum_{q\le B}\log q/(q-1)$ and the convergence of the quadratic correction. Taking increasingly large $B$ and then sufficiently deep $L$ for each $B$ proves that the denominators of these minors have no bound of the form $\exp(C_{r,n} L)$ along all the allowed scales. This lower bound uses neither a finiteness nor an infinitude assumption on any usual primary group.

Thus (9) and (11) measure a common global minor at arbitrarily many prescribed primes, with one arithmetic order contribution from each row. The scales enforcing simultaneous positive-weight interpolation may be very large. Formula (4) pays for every external prime, while (12)–(13) show part of the cost is unavoidable for these raw minors. These comparisons do not establish that their normalized study valuations contradict their global height, or that there are infinitely many finite usual primary groups.
