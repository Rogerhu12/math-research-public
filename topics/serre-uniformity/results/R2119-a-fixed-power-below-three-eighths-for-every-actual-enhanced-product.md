# A fixed power below three eighths for every actual enhanced product

**Theorem (proved).** There are absolute constants $c>0$ and $C$ with the following property. For a non-CM elliptic curve $E/\mathbf Q$ fix any one actual nonsplit Cartan sign field $K$ of class number $>1$, of discriminant $-D$. Use any nonempty set of exceptional primes $p>37$ of this field and any attained normalizer depths $h_p\ge1$. Let $N$ be the gcd of the pole orders $-v_q(j(E))$ over all finite true poles, with $N=0$ if $j(E)$ is integral. Then
$$
 P_0=\prod_p p^{h_p},\qquad
 P=\prod_p p^{\min(2h_p,v_p(N))},\qquad
                         P\le C D^{3/8-c}.                         \tag{1}
$$
Here $v_p(0)=\infty$. In particular $P_0\mid P$ and
$$
             P_0^2\mid N\quad\Longrightarrow\quad
                   P_0\le\sqrt C\,D^{3/16-c/2}.                    \tag{2}
$$
The constants are ineffective. The saving $c$ is fixed, with no dependence on the curve, field, set of primes, depths, or number of poles. The discriminant still occurs and this does not resolve uniformity.

## 1. The sequence and the trace input

Let $\delta>0$ be supplied at $b=2$ by [the shorter interval theorem](R2119-a-strictly-shorter-interval-of-split-primes-from-positive-logarithmic-convolution.md). Fix
$$
                     0<c<\min(0.005,\delta/8).
$$
If (1) fails for every $C$, by [the three-eighths theorem](R2119-three-eighths-for-every-enhanced-product-by-excluding-the-entire-common-ideal-fibre.md) we may pass to $D\to\infty$ with
$$
        P=D^{\theta+o(1)},\qquad 3/8-c\le\theta\le3/8 .
$$
In particular $\theta>0.37$. All primes dividing $P$ are inert in $K$. A split true pole is $1\bmod P_0$, with $P_0\ge\sqrt P$. Thus removing every split true pole at a cutoff $X$ costs $O(1+X/P_0)$ rational primes.

Use the diagonal character $\Phi$ of [R2118, §4](R2118-effective-same-class-primes-and-all-original-Cartan-depths.md), taking the twelfth powers at the enhanced levels and combining by CRT. It is defined on all fractional ideals prime to $P$ with $\Phi((z))=z^{12}$ modulo $P$ for $P$-units $z$. For every such integral ideal $a$ one may choose a unit $A_a$ modulo $P\mathcal O_K$ with
$$
                  A_a^{12}=\Phi(a),\qquad N_{K/\mathbf Q}A_a=Na
                          \pmod P.                                 \tag{3}
$$
Indeed choose a Frobenius lift at each prime ideal in the factorization, take its diagonal coefficient and multiply. The norm of the diagonal coefficient is the cyclotomic determinant by [the doubled character theorem](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md). Its twelfth power is independent of the lift at this modulus. For a split nonpole we can moreover choose the same good Frobenius lift at all coefficient primes, so that its trace is the reduction of an integer of absolute value at most twice the square root of the rational prime.

Here is the precise use of [the common value theorem, §§2–3](R2119-many-small-dual-ideals-sharing-one-enhanced-artin-value.md). In any class $y$ suppose there are at least $(T/\sqrt D)D^{-o(1)}$ prime ideals of distinct split nonpole rational prime norms $\le 2T$, with $1/2+\epsilon\le\log_D T\le2\theta-\epsilon$ for some fixed $\epsilon>0$. For $x=y^{-1}$ we obtain
$$
 \begin{gathered}
 I_x=(z_x)\mathfrak b_x,\quad [\mathfrak b_x]=x,\quad
 NI_x\le D^{1+o(1)},\quad I_x\text{ integral},\\
 z_x\equiv r_x\sqrt{-D}\lambda_x\bmod P,\qquad
 \lambda_x^{12}=\Phi(\mathfrak b_x)^{-1},\qquad
 1\le r_x\le D^{o(1)} .                                           \tag{4}
 \end{gathered}
$$
Take $\mathfrak b_x$ primitive hence prime to $P$. Indeed after retaining a single twelfth-root choice, rank three of the trace graph gives $P\ll\sqrt T D^{o(1)}$ by the lattice packing there, which is impossible. The plane and its trace dual then give (4). Only the upper bound for each prime norm is used in this argument. The estimates are uniform over the indicated classes. We retain (4) before raising to twelfth powers, including when $r_x$ is not a unit.

## 2. A full supply at some shorter exponent

Suppose along a subsequence there are $D^{u+o(1)}$ primitive ideals of norm $\le D^{u+o(1)}$ for some fixed $0<u<0.24$. Take the split primes of the shorter interval theorem. They have $T\ge D^{(2+\delta)/4}$ and $\sqrt T\le D^{3/8-\delta/8}$, with $TD^{-o(1)}$ remaining after removal of the poles. Choosing one orientation for each, no class contains more than $O(1+T/\sqrt D)$ by the angular separation of distinct prime norms in the common value theorem. The class number is $D^{1/2+o(1)}$, so thresholding at half the average gives $D^{1/2-o(1)}$ classes satisfying the hypotheses of (4). Make $r_x$ constant by pigeonhole on these classes.

Now $1/4+u/2<0.37<\theta$. Apply [the tensoring theorem, §3](R2119-tensoring-the-short-columns-on-dense-edges-at-every-positive-exponent.md) to contradict (4). For precision, the $D^{o(1)}$ slack on the norm cutoff there changes the bounds on coordinates only to $D^{1/4+u/2+o(1)}$. In the ratio energy count at any fixed power $k$ with $ku\ge1/4$, it changes the norm of the principal ideal only to $D^{4ku+o(1)}$. Thus both comparisons used in that theorem apply with the moving cutoff here.

## 3. Scarcity at every shorter exponent

Otherwise use [the matched products theorem](R2119-matching-prime-rich-classes-to-two-short-factors-in-the-scarce-ideal-case.md), excluding all split true poles up to $D^{0.501}$ as allowed by §1. Its pairs $a,b$ form a dense graph with
$$
           0.239\le\alpha\le0.252,\qquad
           \beta=0.505-\alpha\in[0.253,0.266].
$$
For each such pair the class $y=[ab]/[s]$ has the required sample at $T=D^{0.501}$ for a single primitive $s$ with $Ns=D^{o(1)}$. Use (4) on all these classes. Keep a single $r_x=r$ on a dense set of edges. Put $J=\bar s$, so $Jab I_x$ is principal. Choose $\gamma_{ab}$ generating this ideal by multiplying a generator of $Jab\mathfrak b_x$ by $z_x$. With (3) applied to $J,a,b$, we have
$$
 \gamma_{ab}\equiv r\sqrt{-D}\,\zeta_{ab} A_J A_a B_b\bmod P,
                          \qquad\zeta_{ab}^{12}=1.
$$
In fact the ratio of the generator of $Jab\mathfrak b_x$ times $\lambda_x$ to $A_J A_a B_b$ is a unit of twelfth power one. This comparison avoids dividing by $r$. Fix the root $\zeta$ by thinning the graph, which costs at most $12^{\omega(P)}=D^{o(1)}$. Each
$$
 w_{ab}=\frac{\gamma_{ab}-\bar\gamma_{ab}}{\sqrt{-D}}\in\mathbf Z
$$
satisfies
$$
 |w_{ab}|\le 2\sqrt{NJ\,Na\,Nb\,NI_x/D}\le D^{(\alpha+\beta)/2+o(1)},
 \qquad w_{ab}\equiv r\operatorname{Tr}(\zeta A_J A_a B_b)\pmod P.
$$
The two families have sizes $D^{\alpha+o(1)},D^{\beta+o(1)}$ by the edge count and the norm upper bounds. Their ideals are primitive, hence prime to $P$. Now $\beta>1/4$ and $\beta<\theta$. This contradicts [scalar rigidity](R2119-scalar-rigidity-for-dense-graphs-of-ideal-products.md) with $M=12$, $k=2$, and constant unit $\zeta A_J$ in the trace. This finishes the second alternative and proves (1). Equation (2) follows from $P=P_0^2$ in its stated range.
