# A tame study prime on the first level of the original crossed Gaussian tree

Let $q=\alpha\bar\alpha$ be a sufficiently large Gaussian split auxiliary prime, with the orientation of R99. Put $U=\mathbf F_q^\times$. Write $W=\sum_{c\in U}W_1(c)[c]$ for the exact, unaveraged R99 Gaussian alphabet and keep its original integer $C_0$. For a second sufficiently large split prime $l\ne q$ and $l^a\mid q-1$, let $P=C_{l^a}$, take the ratio projection $U\to P$, and write $w$ for the pushforward of $W$ (ordinary sum on fibers). All group ring products are convolution and $\#$ means inversion of group elements without conjugating coefficients. Let $I$ be the augmentation ideal. Write $s_d=2+\operatorname{corank}_{\mathbf Z_l}\Sha(E_d/\mathbf Q)[l^\infty]$ as in R28.

At both places above $l$ in the coefficient field one has
$$
 (ww^\#)^2\in I^{2(s_{137}+s_{219})}\mathcal O[P].                 \tag{1}
$$
The R28 finite elementary-divisor factors for both original curves, each counted twice, can be retained on the right. Unconditionally the two usual ranks give the eighth power of the augmentation ideal on the right. In particular, if both original $l$-primary groups are infinite, the sixteenth power of $I$ contains the displayed element. Modulo $l$, for $l>16$, $w$ then belongs to $I^4$. The three ordinary integral moments of $\operatorname{ind}_P(c)$ of degrees 1 through 3, with the true coefficients $W_1(c)$, vanish modulo $l$, and $\sum_c W_1(c)=0$ exactly. Already from the unconditional rank-two baseline one has
$$
      l^{\lceil a/4\rceil}\ \Big|\ 
         \sum_{c\in U}\operatorname{ind}_P(c)\,W_1(c)
                      \quad\hbox{in }\mathbf Z[i].                  \tag{2}
$$
In (2) lifts of labels to integers are arbitrary. The genuinely stronger second and third depth estimates are proved below. This includes primes $l$ of study different from the original coefficient frame $q$, and full odd-primary tame characters. It is an additional constraint on the same first-level row at finite auxiliary $q$. It neither asserts that a readout is shallow nor proves the infinitude of the question.

**Exact norm in the whole finite quotient.** Keep the R36 primitive signed old vector of R38 for each $d$. In $\mathbf Z[U]$ set $Y_d=\sum_{c\in U}V_d(x_1(c))[c]$ using the old projected fixed Hamilton form; this $V_d(x)$ is notation of R36/R43 and is not R99's $V_{j,c}$. From (5) of the R43 supplement *The original stabilized toric series in every layer is the autocorrelation of the integral Jacobi factor*, before it takes the principal projection, one has
$$
    Y_d=e_d\bar\alpha\,m_d m_d^\#,\qquad
    W=C_0\bar\alpha\,m_{137}^\#m_{219},
$$
where $m_d=\sum_{u\in U}\mu_{P_d}(u+q\mathbf Z_q)[u]$. The first formula uses $V_d(x_0)=0$ and applies for every individual unit slope, including depth one. The second is R99 (1) with its same-parent term zero. Therefore $Y_d^\#=Y_d$ and
$$
             WW^\#=C_0^2 e_{137}e_{219}Y_{137}Y_{219}.             \tag{3}
$$
Although the proof uses the $q$-adic Jacobi frame, (3) is an equality of Gaussian-integer group rings: all three displayed finite vectors on its two sides are individually in $\mathbf Z[i][U]$. It therefore specializes unchanged at $l$.

For each $d$, use the original marked $f_d=D_E\log R_d$, $s_d^{\rm old}=\bar\lambda\sqrt d$, and $g_d=(f_d+f_d\circ[i])/(2s_d^{\rm old})$ of the R32 ring-class spectrum supplement. Use a primitive pair $P_+,P_-$ in the two $q$-torsion axes in its convention. Define the unweighted raw vector on the quotient
$$
    A_d=\sum_{c,t\in U}g_d([t]([c]P_++P_-))[\operatorname{pr}(c)]^{-1}.
$$
Changing the orientation of the group in this formula replaces $A_d$ by its involution. Changing the two $q$-generators multiplies $A_d$ by a group translation. Neither operation changes $A_dA_d^\#$. Directly, $(t,c)\mapsto(tc,t)$ lists every pair of units exactly once. Inserting $[i]$ in $f_d$ multiplies the ratio by $-1$, whose image in $P$ is trivial. Thus $A_d$ is the raw, complete R28 Robert angular sum up to its fixed normalization by $1/s_d^{\rm old}$, generator translation, and orientation. All its old marks are those in $f_d$; none of the final two ordinary Euler operators has been applied. These scalar changes are $l$-units after fixed exclusions, so R28 (1) gives $A_d\in I^{s_d}\prod_e(I,l^e)\mathcal O[P]$, with $e$ the original nontrivial finite elementary-divisor exponents.

Let $Y'_d$ be the ordinary pushforward of $Y_d$ to $P$. The following identity involves no division by $|P|$ in an integral group ring:
$$
           Y'_d(Y'_d)^\#=\frac{k_d}{4q}\,A_d A_d^\#.             \tag{4}
$$
Here $k_d$ is exactly the fixed constant in R36 (4), with the signed primitive R38 choice. In particular it is nonzero rational, since R36 proves $16 B_d^2/k_d\in\mathbf Q_{>0}$; a fixed rational rescaling of the signed vector scales $k_d$ by its square. To check (4), take any nontrivial character $\chi$ of $P$, including those of lower $l$-power order. As a character of the $q$-unit torus it has conductor exactly $q$, is even, and kills $\mu_4$. Formula (1) of the R32 ring-class spectrum supplement gives
$$
       (A_d A_d^\#)(\chi)=16q^2 J_d(\chi)J_d(\chi^{-1}),\quad
       J_d(\chi)=L(1,\bar\psi_d\bar\chi_{\rm ac})/\Omega_d.
$$
The $\chi(H_1)$ phase cancels against its inverse, and both moving Euler factors are ramified. The R36 class sum (3) before taking the principal projection, evaluated at this $\chi$, is $\tfrac12 Y'_d(\chi)$: it uses the same old compact sum and the quotient by the two global units acting effectively on the ratio. Their ratio labels have trivial $\chi$; there is no projection average by $q-1$. The local proof of R36 (4) still applies here, although its stated Iwasawa character is principal at the study prime. At the moving prime the computation uses a ramified character of *conductor exponent one*: the unit shells outside $1+q\mathbf Z_q$ have distance two, nonzero valuation shells have constant matrix coefficient on their entire unit translates and contribute zero, and the normalized factor is $q/(q-1)^2$ as computed explicitly in R16. At the split old prime 137 or 73, its ramified quadratic unit type remains unchanged and the same shell cancellation removes the varying unramified value. At the old inert prime 3 in row 219 the toric unramified part is trivial on the rational uniformizer. At the ramified dyadic place the ratio of $1+i$ and its conjugate lies in $\mu_4$, so the entire old type remains unchanged. Other places have the original unramified factor one or the fixed archimedean factor. The class average and the old inner products are those of R36. Thus $(Y'_d(Y'_d)^\#)(\chi)=4k_d q J_d(\chi)J_d(\chi^{-1})$. At $\chi=1$, both sides vanish: $Y'_d(1)=0$ is R43's exact unit mass and $A_d(1)=0$ is R32's original imprimitive central value. Fourier inversion in characteristic zero gives (4) as an actual identity including every component; all its multipliers are $l$-units after fixed exclusions.

Squaring the pushforward of (3) and applying (4) twice gives precisely
$$
      (ww^\#)^2=\frac{C_0^4 k_{137}k_{219}}{16q^2}
            A_{137}A_{137}^\#A_{219}A_{219}^\#.
$$
This proves (1), including the stated finite factors. For a primitive $l^a$-th root $\zeta$, the valuations of $w(\zeta)$ and $w(\zeta^{-1})$ at a chosen $l$-place are equal: the coefficients are Gaussian integral and $\zeta\mapsto\zeta^{-1}$ is an automorphism of the totally ramified cyclotomic extension over either split completion. Thus $\operatorname{ord}_{\zeta-1}w(\zeta)\ge\lceil(s_{137}+s_{219})/2\rceil$. Equivalently, for the mod-$l$ power assertion use $\mathbf F_l[P]=\mathbf F_l[T]/T^{l^a}$, in which inversion preserves the first $T$-degree. If that degree were $0,1,2,3$, its quadruple would be less than 16 and less than $l^a$. Finally in $(\mathcal O/l^a)[T]/T^5$ the relation $(1+T)^{l^a}-1$ vanishes when $l>5$. Since $w(1)=0$, the degree-four coefficient of $(w w^\#)^2$ is $([T]w)^4$. Its vanishing yields (2) at each split place, hence in $\mathbf Z[i]$.

**Degrees that distinguish simultaneous infinitude.** The inclusion $I^8$ holds already from the two rank-two lower bounds. Thus (2) and the vanishing of the ordinary first residue are unconditional. A nontrivial first Kummer class at squarefree eligible $l$ cannot supply the theorem. In contrast double infinitude gives
$$
 l^{\lceil a/6\rceil}\mid\sum_c\operatorname{ind}_P(c)^2 W_1(c),\qquad
 l^{\lceil a/12\rceil}\mid\sum_c\operatorname{ind}_P(c)^3 W_1(c).
$$
Indeed put $w(1+T)=T b(T)$ for the integral polynomial representative with augmentation zero. Inversion replaces $T$ by $T'=-T/(1+T)$. All positive coefficients through degree 15 of $(1+T)^{l^a}-1$ are divisible by $l^a$ for $l>16$. In $(\mathcal O/l^a)[[T]]/(T^{16})$, (1) under simultaneous infinitude therefore makes the coefficients through degree 11 of $(b(T)b(T'))^2$ zero (the factor discarded is $T^4$ times a unit). At Gauss radius $l^{-a/12}$, the product has valuation at least $a$ since all higher coefficients are integral. The substitution $T\leftrightarrow T'$ is an isometric involution on this disk and its Gauss norm is multiplicative. Thus $v([T^k]w)\ge\lceil a/4-(k-1)a/12\rceil$ for $1\le k\le3$. Passing from binomial to ordinary powers preserves these stated exponent bounds.
