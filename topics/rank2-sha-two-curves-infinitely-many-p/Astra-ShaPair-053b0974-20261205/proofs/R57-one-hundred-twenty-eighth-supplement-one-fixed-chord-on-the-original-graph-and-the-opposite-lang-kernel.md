# One fixed elliptic chord on the original graph and the opposite Lang kernel

Let $E=E_{219}:y^2=x^3-219^2x$, $P=(-144,1980)$, $Q=(507,10296)$, $D=[i]P=(144,1980i)$, and put $S=Q+D$. At the primes in the Frobenius packet of R57.127, write $\Phi=-\pi$ for geometric-coordinate Frobenius, $\pi=a+bi$, $N=q+1+2a$, $N_1=q+1-2a$. All the fixed marked points used below stay distinct where required outside a fixed finite set. This follows either from the coordinates or from the Gaussian independence of $P,Q$. Exclude the fixed bad primes throughout. A leading value $\operatorname{lc}_T f$ uses the translate to $T$ of the parameter $-x/y$ at $O$, whose first differential is the fixed Néron differential there. For a closed orbit a product of these values means the residue-field norm. These conventions are relevant at *all* the zeros and poles on a grid.

Take the fixed function
$$
 c(X)=-\frac{y(X)-m x(X)-b_0}{x(X)-x(S)},\quad
 m=\frac{y(D)-y(Q)}{x(D)-x(Q)},\quad b_0=y(Q)-mx(Q).
$$
It has divisor $[Q]+[D]-[S]-[O]$ and leading coefficient one at $O$. A convenient second expression and its actual fixed slope are
$$
 c(X)=-\frac{(x(X)-x(Q))(x(X)-x(D))}{y(X)+mx(X)+b_0},
 \qquad \kappa=\operatorname{lc}_{D}c=x(Q)-x(D)=363.               \tag{1}
$$
Indeed the equation of the three abscissas of the line is $x^3-219^2x-(mx+b_0)^2=(x-x(Q))(x-x(D))(x-x(S))$, and $dx/dz=2y$ along an invariant parameter. The common frame, including the initial value at the pole, is fixed over $\mathbf Q(i)$.

## The original full angular contribution on this chord

Define on the complete $E_u$ the rational function
$$
 f(u)=\frac{\mathcal M_q(u,P+i(u-Q))}
             {\mathcal M_q(u,P+i\Phi(u-Q))},
$$
using the actual nine-sheet and degree-sixteen norms of R57.121. At $u=Q$ the separable and Frobenius readings give $f(Q)=L_q^{-8}$ with no change of test function. At $O$, both graph points are $(O,P-iQ)$, which is a surface unit on the R57.125 packet. At $S=Q+D$ both have $X=P+iD=O$. At $D$ both have $X=P+i(D-Q)=-iQ$. At the former point the $X=O$ fibre of R57.127 is regular in every original row; at the latter its $X=-iQ$ Frobenius-trace test applies to the fixed nontorsion centre $D$. In both cases equality is for the actual values. Consequently $f(O)=f(S)=f(D)=1$ and the divisors of $f$ and $c$ are disjoint. Ordinary Weil reciprocity on $E$ gives
$$
             c(\operatorname{div}f)=L_q^{-8},
       \qquad c(\operatorname{div}f)^3=\mathcal B_q^{-64}V^{96a}.    \tag{2}
$$
Here $L_q^3=\mathcal B_q^8 V^{-12a}$ is the original R57.121 normalization. Every intersection on both complete graphs contributes. The exponent of the test in (2) is independent of $N$.

## The full two Lang grids

Set $G_+=\ker(1-\Phi)=E(k)$ and $G_-=\ker(1+\Phi)$ for $k=\mathbf F_q$. Their orders are $N,N_1$ and both isogenies are separable with derivative one. All of $G_-$ lies over $k_2$ and its Frobenius acts by $-1$. Define
$$
 A_\pm=\prod_{T\in G_\pm}\operatorname{lc}_T c,\qquad
 K_*=-\frac{2y(Q)y(D)}{y(S)}
     =\frac{-54267744960\,i}{3011112+8898840\,i}.                   \tag{3}
$$
For example $m=(312-60i)/11$ and $y(S)=(3011112+8898840i)/1331$, yielding (3). Both products belong to $k^\times$. We prove the full-field identities
$$
 A_+=h(-D),\qquad h(D)h(-D)=\kappa^N,\qquad
                      (A_+A_-/K_*)^N=1,                            \tag{4}
$$
where $\operatorname{div}h=N([Q]-[O])$ and $\operatorname{lc}_O h=1$. In the orientations of R57.107 one has, with $Y=h(D)/h(-D)$,
$$
 C_q^N=Y^{2b},\qquad
 Y^N=\kappa^{N^2}(A_-/K_*)^{2N}.                                   \tag{5}
$$
Thus at each $p\nmid N$ the projection of $Y$ to the $p$-primary subgroup of $k^\times$ equals that of $\kappa^N(A_-/K_*)^2$. The full-field statement retains its possible $N$-torsion; inversion of $N$ is used only on the stated primary part.

For the proof, let $F_\pm$ be the functions with respective divisors $\sum_{G_\pm}[T]-|G_\pm|[O]$, normalized by $\operatorname{lc}_O=1$. The divisors are principal: each group contains the full $E[2]$, and its point-sum is zero by inversion and the sum of the four two-torsion points. Their monic functions are rational over $k$. Write $\rho_T=\operatorname{lc}_T F_+$ at $T\in G_+\setminus\{O\}$. Since $N$ is even, $F_+$ is odd and $\rho_{-T}=\rho_T$. Translation of its kernel divisor gives
$$
 h(X)=\rho_Q\frac{F_+(X)}{F_+(X-Q)}.
$$
This includes the normalization at $O$, and gives $h(-D)=\rho_Q\rho_D/\rho_S$. Using the common parameter in the tame symbol formula for $c,F_+$ gives the same expression for $A_+$. Indeed the sum of products of valuations at $Q,D,S,O$ is $1+1-1+(N-1)=N$, which is even. For $F_-$ only the origin is shared, because a rational point of $G_-$ is two-torsion. The parity there is $N_1-1$, odd. Therefore
$$
              A_-=-F_-(Q)F_-(D)/F_-(S).                             \tag{6}
$$
The leading product on the reflected copy of the kernel does not omit the origin. The divisor and the initial value at $O$ also give
$$
 h(X)/h(X-D)=c(X)^N/h(-D).
$$
Its leading value at $D$ proves the middle equation in (4).

For commuting separable isogenies in this calculation the two function products below have identical divisors by pullback of the kernel divisors. Comparison of the coefficients at $O$ now fixes the constant:
$$
 \begin{split}
 F_+^{N_1}\big(F_-\circ(1-\Phi)\big)&=F_-^N\big(F_+\circ(1+\Phi)\big),\\
 F_+^4\big(F_2\circ(1-\Phi)\big)&=2^{N-1}F_2^N\big(F_+\circ[2]\big),
       \qquad F_2=-y.
 \end{split}                                                       \tag{7}
$$
Here $F_2$ has divisor $\sum_{E[2]}[T]-4[O]$ and leading coefficient one. The scalar in the second identity comes from the derivative two in $F_+\circ[2]$, or directly from the order $1-N$ of $F_+$ at $O$. Evaluate first coefficients at $T=Q,D,S$, for which $2T$ is nonzero. Since $(1+\Phi)T=2T$, this gives
$$
 \rho_T^{N_1}=F_-(T)^N\rho_{2T},\qquad
 \rho_T^4=(2F_2(T))^N\rho_{2T}.
$$
Take the products for $Q$ and $D$ divided by the product for $S$. Substitute (6), $A_+=\rho_Q\rho_D/\rho_S$, and $K_*=2F_2(Q)F_2(D)/F_2(S)$. This gives $A_+^{N_1-4}=(A_-/K_*)^N$ (the sign disappears because $N$ is even). Finally $N+N_1-4=2(q-1)$ and $A_+\in k^\times$. This proves (4), and R57.107 supplies the first equation in (5) at the original evaluations. The unknown scalar of a rank-two Selmer comparison has not been used.

## The opposite grid compressed by a fixed Gaussian isogeny

There is also a fixed eight-to-one compression with every original grid point accounted for. Put $\gamma=2(1+i)$ and $W=E[\gamma]$. The congruence $\pi=3+2i\bmod8$ on this packet gives $\gamma\mid 1-\pi$ and $q+1-2a=8\bmod16$. Hence $W$ is precisely the two-primary subgroup of $G_-=\ker(1-\pi)$, and $G_-^{\mathrm{odd}}=[\gamma]G_-$ is its subgroup of odd order $N_1/8$.

For a pair $A,B$ of the fixed points in use let $c_{A,B}$ denote the same common-leading chord as $c$ with $Q,D$ replaced by $A,B$. Put $c_\gamma=c_{\gamma Q,\gamma D}$. Define the fixed algebraic factor
$$
 C_\gamma=\gamma\frac{y(Q)y(D)}{y(S)}
              \frac{(x(Q)^2+219^2)(x(D)^2+219^2)}{x(S)^2+219^2}.
$$
Then the exact full-field compression is
$$
       A_-=\gamma^{-1} C_\gamma^{\,N_1/8}
                    \prod_{T\in G_-^{\mathrm{odd}}}
                                     \operatorname{lc}_T c_\gamma . \tag{8}
$$
In fact $\prod_{U\in W}c(X+U)=C_\gamma c_\gamma(\gamma X)$, by the divisors and the coefficient at $O$. The derivative of $[\gamma]$ is $\gamma$, so $C_\gamma=\gamma\prod_{U\in W-\{O\}}c(U)$. The product over the three nonzero two-torsion points is $y(Q)y(D)/y(S)$ by the same tame calculation with $F_2=-y$. On the four remaining points one has $[2]U=(0,0)$, so their two abscissas are $\pm219i$ by the duplication formula. The two signs over each abscissa contribute
$$
             c(U)c(-U)=-\frac{(x(U)-x(Q))(x(U)-x(D))}{x(U)-x(S)}.
$$
This evaluates $C_\gamma$ as displayed. In (8) the zero coset contributes $C_\gamma/\gamma$, because the product there uses the separate initial values in the original grid. Every other coset contributes its value $C_\gamma c_\gamma(\gamma X)$. The fixed rational points $\gamma Q,\gamma D,\gamma S$ lie outside $G_-^{\mathrm{odd}}$ for sufficiently large $q$. No root was extracted in the compression.

Since $219$ is a nonsquare on the auxiliary ray, the quadratic twist isomorphism $(x,y)\mapsto(219x,219\sqrt{219}\,y)$ takes the rational points of $E_1$ isomorphically onto $G_-$. Its two possible signs permute the same grid. The product in (8) is therefore on the actual odd-order subgroup of $E_1(k)$, with all entries of one fixed function on a fixed elliptic curve after the fixed quadratic identification. Its number of entries is exactly the number of the true colour parameters in R57.126. The chord in (2) is on the same original $P,Q$ and has the same normalization as in (3) and (8). An identification of the two complete selected products, or an independent unbounded-order argument for the original $\mathcal B_q$, remains open.

## Independent finite check of the grid identities

The executable [r128-independent-dual-lang-grid-check.mjs](../scripts/r128-independent-dual-lang-grid-check.mjs) independently constructs both entire grids at $q=157$, $i=28$, using only field arithmetic and the elliptic group law. It includes the origin and all three nonzero two-torsion points, evaluates the four common-parameter chord values separately, and constructs the normalized Miller values from the full kernel polynomial. It verifies (3)–(8), including the minus sign in (6) and the factor $\gamma^{-1}$ in (8), and obtains
$$
 (N,N_1,|E[\gamma]|,|G_-^{\mathrm{odd}}|)=(180,136,8,17),\qquad
 (A_+,A_-,K_*,C_\gamma,\text{odd-grid product})=(130,113,68,116,6).
$$
This finite check certifies the formulas and their implementation at one good prime; it does not assert the separate Frobenius-packet conditions used for (2), and supplies no infinitude or nonvanishing conclusion.
