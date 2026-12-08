# The four-colour product and the elliptic chord on two sets of the same size

Let $q=13\bmod24$ be on the common ray of [the four-mark factor](R57-one-hundred-twenty-sixth-supplement-a-four-mark-factor-of-the-complete-original-brandt-product.md) and [the two Lang grids](R57-one-hundred-twenty-eighth-supplement-one-fixed-chord-on-the-original-graph-and-the-opposite-lang-kernel.md). In particular $(73/q)=-1$. Put $k=\mathbf F_q$, $d=219$, $E:y^2=x^3-d^2x$, and retain the chosen Gaussian embedding $i\in k$. Write $\Phi$ for Frobenius, $G_-=\ker(1+\Phi)$ for the geometric anti-rational points and $8n=|G_-|=\#E_1(k)$. Exclude the fixed primes where a displayed nonzero constant or difference reduces to zero. We give two complete multiplicative formulas over $k$. One removes every pair of lines on which a specified colour is preserved. The other gives the elliptic product by evaluating one explicit polynomial of degree $n$ at three fixed arguments. The second polynomial has a membership test in terms of quadratic and quartic residues in $k$.

## Three tests on the original lines

Use the four oriented marks of the four-mark factor,
$$
 u=i-j-k,\quad v=i+j,\quad w=uv,\qquad
 m_0=u-6w,\quad m_k=u+6w,\quad m_i=7u+6v,\quad m_j=7u-6v.
$$
In this subsection $i,j,k$ in quaternion expressions denote Hamilton axes. For a cyclic line $C$ in the $q$-torsion of the original supersingular curve $S:y^2+y=x^3$ over $\mathbf F_4$, let $W_m(C)$ be the Weil pairing exponent using the same generator of $C$ for all $m$. The true colour $h(C)=\Sigma(C)$ is the sum of one abscissa per nonzero pair $\{\pm T\}\subset C$. The labels $0,i,j,k$ correspond to $0,1,\omega,\omega^2$ in $\mathbf F_4$. Put
$$
 Z_b(C)=W_{m_b}(C)/W_{m_0}(C)\quad (b=i,j,k).
$$
These are independent of the line generator and are nonzero on every rational line, since $-219$ is a nonsquare in $k$.

Write $A_i=(m_0-m_i)/6$, $A_j=(m_0-m_j)/6$, $A_k=u$. The first two are pure of norm 11, and $A_k$ is pure of norm 3. Each acts projectively as an involution. Conjugation by $A_i,A_j$ exchanges $m_0,m_b$ and negates both. Indeed $(m_0-m_b)m_0=-m_b(m_0-m_b)$ by equality of the squares. Conjugation by $u$ exchanges $m_0,m_k$. The Weil multiplier cancels in the ratio, giving
$$
                    Z_b(A_b C)=Z_b(C)^{-1}.                              \tag{1}
$$
For a fixed line of $A_b$, the value is $+1$ for $b=i,j$ and $-1$ for $b=k$. To see the absolute sign, if $A_b v_C=e v_C$, then $e^2=-\operatorname{Nrd} A_b$. The identity $W_{m_b}(A_bv_C)=\pm\operatorname{Nrd}(A_b)W_{m_0}(v_C)$ has minus sign at 11 and plus sign for $u$. Any such involution has zero or two fixed lines since $q$ is odd and prime to its norm. Thus $\prod_C Z_b(C)=1$ for all three $b$.

The exponent of each mark on a line in $D_q$ is $4{\bf1}_{h(C)=b}-1$ and the four exponents sum to zero. Applying (1) gives, already in $k^\times$,
$$
 D_q=\left(\prod_{b=i,j,k}\ 
          \prod_{\substack{h(C)=b\\h(A_b C)\ne b}} Z_b(C)\right)^4.      \tag{2}
$$
Indeed the terms with $h(C)=h(A_b C)=b$ cancel in pairs. The possible fixed $A_i,A_j$ insert one. The two $u$ eigenlines both have colour zero by the order-three rotation in the four-mark factor.

There is a formula for the particular root used in that factor. Choose $j_3^2=-3$ in $k$, put $\zeta=(-1+j_3)/2$ and use its coordinate $z$ on the lines off the two $u$ eigenlines. Define
$$
 f_0(z)=1-3z+6/z,\qquad f_k(z)=1+3z-6/z,\qquad
 f_i(z)=7-j_3(z+2/z),\quad f_j(z)=7+j_3(z+2/z).
$$
On the $k$-coloured lines let $t=6(z-2/z)+1$, and let $\mathcal T_q$ be the set of these $t$. Each is taken twice, at $z$ and $-2/z$. Write
$$
 R(t)=\frac{t+1}{3(3-t)}\,\frac{(t-22)^2+219}{t^2+219}.
$$
Set $A_{ki}=(m_k-m_i)/6=(-1,-1,3)$, $A_{kj}=(m_k-m_j)/6=(1,1,3)$ in pure coordinates. On the particular $k$-coloured line corresponding to $z$ put
$$
 e_k={\bf1}_{h(uC)\ne h(C)},\qquad
 e_i={\bf1}_{h(A_{ki}C)\ne h(C)},\qquad
 e_j={\bf1}_{h(A_{kj}C)\ne h(C)}.
$$
Then
$$
 \boxed{\displaystyle
 \prod_{t\in\mathcal T_q} R(t)=
 \prod_{t\in\mathcal T_q}
  \left(\frac{f_k(z)}{f_0(z)}\right)^{e_k}
  \left(\frac{f_i(\zeta^2z)}{f_0(\zeta^2z)}\right)^{e_i}
  \left(\frac{f_j(\zeta z)}{f_0(\zeta z)}\right)^{e_j}.}                \tag{3}
$$
The 96th power is $\mathcal B_q$. In particular a row with all three indicators zero contributes one to the right side.

For the proof, conjugation by $\eta=(1+u)/2$ acts by $(a,b,c)\mapsto(-c,-a,b)$ on pure coordinates, while $(z,h)\mapsto(\zeta^2z,\omega h)$ on lines. In the original $i,j$ tests conjugate $A_i$ by $\eta^{-1}$ and $A_j$ by $\eta$, giving precisely $A_{ki},A_{kj}$. Before deleting the three sets of preserved-colour factors, the product of the three displayed ratios is $R(t)$ by the four-mark formula. The half turn about $v$ takes $z$ to $-2/z$, interchanges the $i,j$ factors and their tests and fixes the $k$ factor and its test. On the quotient by this half turn the discarded $k$ factors still cancel by $u$. A fixed class either has $uC=C$, excluded by the colour, or $uC=vC$. In the latter case $v^{-1}u$ is projectively $w$, whence $W_w(C)=0$ and $Z_k(C)=1$. For the other two columns the quotient of the labelled pairs by $v$ is simply the $i$ column on all the $k$-coloured lines. Its discarded factors cancel under $A_{ki}$, with value one at its fixed lines by conjugation from $A_i$. This proves the equality of the specified roots in (3).

All three tests use a single fixed finite level. For $A=u,A_{ki},A_{kj}$ take $D_A=\ker A$ on $S$. The paired Vélu formula (5) in [the forty-eight embeddings](R57-one-hundred-twenty-fourth-supplement-velu-artin-characters-and-the-forty-eight-original-torus-embeddings.md) gives
$$
       h(AC)+h(C)=\Sigma(D_A)+\Sigma(\beta_CD_A),\qquad \beta_C=-\phi_C .
$$
Indeed all these $A$ have differential one. The abscissa translation after the normalized quotient disappears in the sum over $(q-1)/2$ pairs, an even number. Thus the two 11-tests use the same $\beta_C$ acting on two specified points of $\mathbf P(S[11])$. For a reproducible labelling take $\mathbf F_{2^{10}}=\mathbf F_2[t]/(t^{10}+t^3+1)$, encoded by binary coefficients with $t$ the bit 2 and $\omega$ the word 236. A basis of $S[11]$ is $(861,95),(860,1006)$. For slopes $(z,1)$ followed by infinity, the sums $\Sigma$ are
$$
  0,3,0,1,2,1,3,0,3,2,2,1,
$$
where $1,2,3$ denote $1,\omega,\omega^2$. The kernels of $(A_i,A_j,A_{ki},A_{kj})$ are respectively at slopes $(6,2,0,8)$. At 3 the basis $(0,1),(1,237)$ has sums $(1,2,3,0)$ and $D_u$ is at slope zero. These small tables can be recomputed by adding the first $(\ell-1)/2$ abscissas of $zP+Q$ or $P$ for infinity. To find the kernels apply the indicated pure linear combination of $\tau_1,\tau_\omega,\tau_1\tau_\omega$ at each slope, with $\tau_r(x,y)=(x+r,y+r^2x+\omega)$. The group law in the binary field uses slope $(y_2+y_1)/(x_2+x_1)$ or $x_1^2$ at doubling, and gives $x_3=\mathrm{slope}^2+x_1+x_2$, $y_3=\mathrm{slope}(x_1+x_3)+y_1+1$.

## A three-point evaluation of the full anti-rational chord

In this section $d_0=[i]P$, $P=(-144,1980)$, $Q=(507,10296)$ and $S_0=Q+d_0$. Write $a_R=x(R)$ for $R=Q,d_0,S_0$, put $v_R=a_R+d^2/a_R$ and $k_0=a_Qa_{d_0}/a_{S_0}$. If $y=mx+b$ is the secant of $Q,d_0$, the normalized chord of the two Lang grids is $c=-(y-mx-b)/(x-a_{S_0})$, with leading coefficient one at $O$ in $-x/y$. Let $A_-=\prod_{V\in G_-}\operatorname{lc}_V(c)$ with the same translated parameter. Define
$$
 \mathcal W_q=\{w\in(k^\times)^2\cup\{0\}:\
                  w-4d^2\in(k^\times)^2\setminus(k^\times)^4\},\qquad
 P_{\mathcal W}(X)=
 \gcd\!\left(X(X^{(q-1)/2}-1),(X-4d^2)^{(q-1)/4}+1\right),
$$
with monic gcd in $k[X]$. Its degree is $n$. Put
$$
 c_{\rm fin}=-\frac{b(b^2-m^2d^2)}{a_{S_0}(a_{S_0}^2-d^2)},\qquad
 g_0=k_0\,v_Qv_{d_0}/v_{S_0}.
$$
The full multiplicative formula is
$$
 \boxed{\displaystyle
 A_-=\frac{c_{\rm fin}}{g_0}\,k_0^{\,2n}\,
          \frac{P_{\mathcal W}(v_Q^2)P_{\mathcal W}(v_{d_0}^2)}
               {P_{\mathcal W}(v_{S_0}^2)}.}                            \tag{4}
$$

To prove it let $T_0=(0,0)$, $T_\pm=(\pm d,0)$, and let $g(V)=[i](V+T_0)$. It preserves $G_-$, has $g^2=-1$ and acts by $x\mapsto d^2/x$. Away from $x=0,\infty$ the quotient coordinate for its four-element action is $u=x+d^2/x$. The product of the numerator line at $V,-V$ is $-\prod_R(x-a_R)$ because the three intersections are $Q,d_0,-S_0$. Therefore its product over the four points above $u$ is $-\prod_R a_R(u-v_R)$, using $(x-a_R)(d^2/x-a_R)=-a_R(u-v_R)$. The denominator contributes $a_{S_0}^2(u-v_{S_0})^2$. The result on the orbit is
$$
              G(u)=-k_0 (u-v_Q)(u-v_{d_0})/(u-v_{S_0}).
$$

The points outside $E[2]$ in $G_-$ have $x\in k$ and $x(x^2-d^2)$ a nonsquare. Conversely these conditions give two anti-rational points per abscissa. Since $x(x^2-d^2)=x^2(x-d^2/x)$ and $(x-d^2/x)^2=u^2-4d^2$, their four-point orbits are in bijection with the $u$ for which $u^2-4d^2$ is a square and not a fourth power. Here $-1$ is a square so the two choices for the square root have the same quadratic character. There are $(8n-4)/4=2n-1$ such $u$. The value zero occurs: the quadratic character of a square root $2id$ of $-4d^2$ is $(-1)(-1)(-1)=-1$, from $q=5\bmod8$ and $(d/q)=-1$. Thus passage to $w=u^2$ gives exactly $n$ values. The displayed gcd picks each once since the first polynomial is squarefree and splits over $k$. None of $v_R^2$ lies in the set, since both $R$ and $[i]R$ are rational and non-two-torsion. The entire fibre of $v_R$ is the orbit of $R$, and the entire fibre of $-v_R$ the orbit of $[i]R$. Exclude the finite primes where these assertions degenerate.

At $E[2]$ only $O$ needs a leading coefficient. The other three values multiply to $c_{\rm fin}$ by direct substitution of $0,d,-d$ into $c$. The remaining unpaired orbit is at $u=0$ and contributes $g_0=G(0)$. At each nonzero $w$ the product is
$$
 G(u)G(-u)= k_0^2\, (v_Q^2-w)(v_{d_0}^2-w)/(v_{S_0}^2-w).
$$
At $w=0$ this last expression is $g_0^2$, so the common prefactor includes $1/g_0$. This proves (4), including both short contributions.

For the previously evaluated prime $q=157$, $i=28$, the tuple $(v_Q,v_{d_0},v_{S_0}; k_0,g_0,c_{\rm fin},n,A_-)$ is $(73,114,68;153,120,123,17,113)$. At $q=2293$, $i=600$, it is $(1280,907,1222;1105,586,1094,281,1573)$. The two marks on the rational axis also satisfy $v_Q+2d=12\cdot11^4/169$ and $v_{d_0}+2d=11^4/16$ in characteristic zero.

Equations (3) and (4) compare a complete product over $n$ genuine colour pairs with a complete product over $n$ elements selected by two powers in the base field. The Miller identity of the two Lang grids applies to the original $C_q$ on the $p$-primary projection for $p\nmid \#E(k)$. Relating the six evaluations of the physical characteristic polynomial of $\mathcal T_q$, or the three restricted factors in (3), to the three evaluations in (4) is the remaining arithmetic step. The common degree and the local norm at 11 leave this comparison open.

## Independent exact certificates

The executable [r130-independent-colour-and-quartic-check.mjs](../scripts/r130-independent-colour-and-quartic-check.mjs) reconstructs the binary field, checks every nonzero field element has its claimed inverse, and uses the elliptic group law to verify all 120 nonzero 11-torsion points and all eight nonzero 3-torsion points. It independently reproduces the two label tables and all five specified kernels. A separate BigInt computation enumerates both full Lang grids at $q=157$, derives the normalized chord values directly, constructs $\mathcal W_q$ by its two residue conditions, and checks (4) against the complete grid product, obtaining $113$ on both sides. These finite checks certify the stated tables and constants; the proofs of (1)–(4) above apply on the specified ray, and no infinitude conclusion is drawn from the finite computations.
