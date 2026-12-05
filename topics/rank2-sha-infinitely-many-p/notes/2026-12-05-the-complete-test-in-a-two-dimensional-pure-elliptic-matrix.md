# The complete original test in a two-dimensional matrix of pure elliptic coefficients

For $E:y^2=x^3+17$ use the original elliptic primitive $g(w)=\sum_{n\ge0}b_nw^{6n}$ with $b_0=0$, $D=d/dw$, and $\kappa_p=D^{p-1}g(O)$. The following simultaneous row and column differences use only the ordinary coefficients $b_n$ and fixed polynomials, without a radial primitive. For the original unit Mellin transform and Selmer comparison see [the four original samples](2026-12-05-four-original-elliptic-samples-for-the-complete-test.md). The one-dimensional procedure is given in [the common prefix windows](2026-12-05-integral-full-minors-for-a-common-five-row-window.md).

Take $4\Delta+1<M$ and $S_j=[-2\Delta+j(M+\Delta),2\Delta+jM]\cap\mathbb Z$, $0\le j\le2$. Retain all the row and column positions. Form the single square rational matrix
$$
 B_{(j,a),(k,b)}=
 \binom{j+k}{j}\,(6(a+b))_{\underline{4-j-k}} b_{a+b},
 \quad a\in S_j,\ b\in S_k .
 \tag{1}
$$
Set the entry to zero at $a+b<0$. For any sufficiently large split $p=6H+1$, $M\le H\le M+\Delta$, put $e=p-1$ and choose the original Frobenius $\pi$ with $\pi\bar\pi=p$. For a physical row $(m,a)$ put $i=a-mH$ and define
$$
 (Tu)_{m,a}=p^{-m}\sum_{j=0}^m(-1)^{m-j}\binom mj\bar\pi^{-j}(jp)!\,u_{j,i+jH}.
$$
The same $T$ applies on columns. All needed predecessors belong to their bands. The matrix $T$ is triangular by type with unit determinant locally, since the diagonal at type $m$ is $\bar\pi^{-m}(mp)!/p^m$.

Write $E_{mn}(i,l)$ for the $(m,i+mH),(n,l+nH)$ entry of $TBT^t$ when those two positions are present. The whole matrix $TBT^t$ is $p$-integral. For any $i+l=0$ at which both required entries occur,
$$
 v_p(\kappa_p)<4
 \quad\Longleftrightarrow\quad
 v_p\!\left(E_{12}(i,l)-\frac54pE_{22}(i,l)\right)<2 .
 \tag{2}
$$
The choice $i=l=0$ is present throughout the window. If the whole usual $\Sha(E/\mathbb Q)[p^\infty]$ is infinite, then $E_{12}(i,l)\in p^2\mathbb Z_p$ and $E_{22}(i,l)\in p\mathbb Z_p$ on this antidiagonal. The indices selecting the entries in (2) in the physical matrix depend on the study prime. This slice of extra divisibility does not by itself give an extra divisor of the full determinant.

## The two factorial blocks

Write $d=6(i+l)$; here $|d|\le24\Delta<p$. A summand of the joint difference at $j,k$ has $m'=j+k$, $N=d+m'e$. After multiplication by the two factorials from $T$, it is
$$
 J_{j,k}\,\frac{(m'p)!}{(m'p+d-4)!}\,\bar\pi^{-m'}D^N g(O),
 \qquad
 J_{j,k}=\binom{j+k}{j}\frac{(jp)!(kp)!}{((j+k)p)!} .
 \tag{3}
$$
This factorial expression applies when $N\ge4-m'$. When $d\le0$ its multiplier is interpreted as $(m'p)_{\underline{4-d}}$; it vanishes automatically at sub-threshold physical indices. For $N=0$, $m'=4$ the factor $(4p)!$ absorbs $p^4$. Positive physical orders are at least six.

For $0\le h\le4$ let $U_h=(hp)!/(p^h h!((p-1)!)^h)$. Then $J_{j,k}=U_j U_k/U_{j+k}$. Put $H_r=\sum_{a=1}^{p-1}a^{-r}\in\mathbb Z_p$. Reduction in the multiplicative residue group gives $H_2,H_3\in p\mathbb Z_p$ for $p>5$. Pairing $a$ and $p-a$ gives $2H_1\equiv-pH_2\bmod p^2$, hence $H_1\in p^2\mathbb Z_p$. Expanding the product over complete blocks therefore gives
$$
 \log U_h=\sum_{v=0}^{h-1}\sum_{a=1}^{p-1}\log(1+vp/a)
 \equiv pH_1\sum_{v=0}^{h-1}v-\frac{p^2H_2}{2}\sum_{v=0}^{h-1}v^2
 \pmod {p^4}.
$$
In particular $J_{j,k}\equiv1+p^3P(j,k)\bmod p^4$ with $P$ of total degree at most three and integral coefficients. Thus this fourth-precision discrepancy has the same degree filtration as the other factors. Replacing the two factorial blocks by the single block with literal equality would omit $J_{j,k}$.

Let $\mathfrak b$ be the original unit formal period and $\mu$ the integral Amice measure of $g$. For unit $x$ put $q_x=\mathfrak b^e x^e/\bar\pi\in1+p\widehat{\mathcal O}^{\rm nr}$ by [the finite-period normalization](2026-12-05-the-finite-weil-pairing-and-the-original-log-lattice.md). On the grid $v=p(j+k)$, the remaining factors in (3) agree modulo $p^4$ with
$$
 \begin{split}
 F_d(v)&=P_d(v)\,\mathfrak b^d
       \int_{\mathbb Z_p^\times}x^d\exp\!\left(v\frac{\log q_x}{p}\right)d\mu(x),\\
 P_d(v)&=\left[\prod_{a=1}^{d-4}(v+a)\right]^{-1}\quad(d\ge 4),\\
 P_d(v)&=(v)_{\underline{4-d}}\quad(d\le0).
 \end{split}
 \tag{4}
$$
The omitted nonunit moments are divisible by $p^N$ for $N>0$. For $N<4-m'$ the preceding falling factorial vanishes, and the exceptional order-zero case was covered above. The factors in the inverse product in (4) have unit constant terms. Expanding at $v=0$ gives integral coefficients through degree three and higher terms in $p^4$ at $v=p(j+k)$; use $n-v_p(n!)\ge4$ for $n\ge4$ and $p$ large. In particular modulo $p^4$ the degree-$h$ terms in $j,k$ have coefficients in $p^h$. Multiplication by the above expression for $J_{j,k}$ preserves the property. A monomial of total degree $<m+n$ is killed by $\Delta_j^m\Delta_k^n$, which proves the integrality after division by $p^{m+n}$ for all $m,n\le2$.

## Reading the central moment

For $d=0$, (4) at $v=pu$ is
$$
 (pu)_{\underline4}(\mathfrak b^e/\bar\pi)^u\mathcal M(eu),
$$
where $\mathcal M$ is the actual tame-trivial Mellin branch. To read one additional digit at this centre we can use the exact one-variable formula at the positive integers $1\le u\le4$: its Euler correction is $(1-\pi^{ue+1}/p)^{-1}$ and is one to every fixed precision for all sufficiently large $p$. At $u=0$ both the raw and the displayed central value vanish. Write $\alpha=[x^2]\mathcal M(x)$, $\beta=[x^3]\mathcal M(x)$, so $v_p(\alpha)\ge2$, $v_p(\beta)\ge3$, and $\mathcal M(eu)\equiv e^2\alpha u^2+e^3\beta u^3\bmod p^4$.

Because the sampled functions depend on $j+k$, the joint differences act as the ordinary difference of order $m+n$ once $J_{j,k}$ is removed to the required central precision. If $v_p(\alpha)=2$, the sampled central value is $-6p e^2\alpha u^3\bmod p^4$. Thus $E_{12}\equiv-36e^2\alpha/p^2\bmod p$ is a unit, and $pE_{22}$ is integral and divisible by $p$.

If $v_p(\alpha)\ge3$, modulo $p^5$ the central summand is
$$
 -6p\bigl(e^2\alpha u^3+e^3\beta u^4\bigr).
$$
Indeed the factor $(pu-1)(pu-2)(pu-3)$ is $-6\bmod p$, the period has unit drift $1\bmod p$, and every discarded correction now multiplies a moment in $p^3$ and the factor $pu$. In both cases $J_{j,k}-1\in p^3$ multiplies the original central summand in at least $p^3$; this also suffices for the $pE_{22}$ precision. The third differences of $u^3,u^4$ at zero are $6,36$, and the fourth differences are $0,24$. Hence
$$
 E_{12}-\frac54pE_{22}
   \equiv -36\,\frac{e^2\alpha+e^3\beta}{p^2}
   \equiv -36\,\frac{\mathcal M(e)}{p^2}\pmod{p^2}
 \quad(v_p(\alpha)\ge3).
$$
The original $\kappa_p$ differs from $\mathcal M(e)$ by a unit. This proves (2) in both cases. If the whole usual primary group is infinite, its actual Mellin zero has order at least four by the ordinary Selmer and parity comparison in [the four original samples](2026-12-05-four-original-elliptic-samples-for-the-complete-test.md). The central raw summands then lie in $p^5$, giving the two separate bounds in the statement.

## Boundary terms of a separated row and column division

The pure matrix (1) carries no inverse Euler factors. If one divides rows by $(6a+j)^A$ and columns by $(6b+k)^B$ to match angular derivatives, the two denominators separate in every determinant, but the boundary terms still depend on the original measure. Here are those terms to any needed fixed jet order. Write $t=pj$, $s=pk$. In (3) write $J(t,s)$ for a polynomial jet of the factorial discrepancy with $J(t,0)=J(0,s)=1$. Such integral jets exist to each fixed precision as $p$ increases. For precision $p^D$ expand $\log U_h$ through powers $(vp)^d$, $d<D$. The sums of $a^{-d}$ are in $p\mathbb Z_p$ for $1\le d<D$ when $p>D+2$. The polynomial $\sum_{v=0}^{h-1}v^d$ has degree $d+1$ with denominators bounded in terms of $D$. Thus substituting $h=t/p$ in these finitely many terms gives integral coefficients. Exponentiating the resulting integral jet to the same fixed precision, and forming the quotient for $j,k,j+k$, gives the claim on the grid. For precision above four (4) is to be used on positive physical orders large enough for the nonunit error, or supplemented with its original nonunit moment at the finitely many smaller orders.

On the row axis $i=0$, $l\ne0$, the principal part in $t$ of the fixed-jet expression is
$$
 \sum_{h=0}^{A-1}t^{h-A}\,
 \frac{[t^h]\{J(t,s)F_{6l}(t+s)\}}{(6l+s)^B}.
$$
On the column axis $l=0$, $i\ne0$ it is
$$
 \sum_{h=0}^{B-1}s^{h-B}\,
 \frac{[s^h]\{J(t,s)F_{6i}(t+s)\}}{(6i+t)^A}.
$$
At $i=l=0$ put $N(t,s)=J(t,s)F_0(t+s)$, and let $P_t,P_s$ retain powers in $t$ below $A$ and in $s$ below $B$, respectively. The full union of principal parts is
$$
 (P_tN+P_sN-P_tP_sN)/(t^A s^B).
$$
The complementary regular term at zero is $[t^A s^B]N$. For $A+B=3$, the double zero of the original Mellin branch makes this $\binom3A(-6)e^2\alpha/p^2$; it vanishes under the stronger infinite-primary hypothesis. Supplying the complete row at $t=0$ after removal of its principal part would also require the coefficient of degree $A$, and likewise degree $B$ on the column axis. The two displayed single-axis expressions use the noncentral $x^{6l}$ or $x^{6i}$ moments and their logarithmic derivatives, which have not been shown to vanish for this $g$. A bordered determinant insensitive to arbitrary additions $W_R H^t+G W_C^t$ is also insensitive to $cW_R W_C^t$; that elementary fact concerns such a choice of border, and imposes no impossibility result on other identities for the actual source. An extra common divisor or a positive height comparison for one nonzero two-dimensional determinant remains to be proved.