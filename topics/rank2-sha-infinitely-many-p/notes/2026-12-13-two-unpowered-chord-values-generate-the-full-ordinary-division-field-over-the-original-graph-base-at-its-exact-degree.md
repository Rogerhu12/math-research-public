# Two unpowered chord values generate the full ordinary division field over the original graph base at its exact degree

Let $A=E_{225}$ over $K=\mathbf Q(\sqrt{-3})$, $N=p^b$ with $p$ a sufficiently large strong split prime, and $L=K((\psi_A/\bar\psi_A)\bmod N)$. Fix the old torsion translation $U$ of prime order $\ell\ge7$ and a fixed nontorsion $P_1\in A(\mathbf Q)$. Use the genuine graph point $X_b$ and the centered integral numerator
$$
 Y^0=2\sum_{a\in(\mathbf Z/N)^\times}[a]\,\sigma_{a^{-1}}X_b
                           -[N]\operatorname{Tr}_{L/K}X_b .
$$
Fix one character $\chi$ of $A[N]$ primitive on both CM lines with label $S$, and form the two actual [chord Fourier ratios](2026-12-13-one-moving-chord-recovers-the-exact-miller-radical-and-fixed-coordinate-derivatives-recover-arbitrarily-many-simultaneous-conductor-digits.md)
$$
       B_1=\beta_S(P),\qquad B_2=\beta_S(2P),\qquad P=Y^0+[N]P_1.
$$
Thus $\beta_S(P)=s_\chi(Q+U)/s_\chi(U)$ for any $[N]Q=P$. Each of the two quantities uses one full labeled division fiber and its common reference. Then
$$
 [L(U,B_1,B_2):L(U)]=\varphi(N)\,p^{\,b-\min(b,\nu_p)},                \tag{1}
$$
where $\nu_p$ is the original strict-class content, infinite when the usual primary is infinite. More precisely, $L(U,B_1,B_2)$ is the complete splitting field over $L(U)$ of $[N]^{-1}Y^0$. The starting field for the two generators has no added $p$-torsion marking. The multiplier $\varphi(N)$ and the extra power in (1) arise from separate parts of the field and are exact even when the extra power is one.

## A geometric bound compatible with the scalar graph group

Put $W_0=[N]U$. For now let $P$ be any nontorsion point of $A(L(U))$, even one depending on $N$. Take the function $f(O)=1$ of divisor
$$
          [W_0]+[W_0+2P]-2[R],\qquad R=W_0+P .
$$
By [Weil reciprocity for the doubling correction](2026-12-13-one-doubling-on-an-original-rational-line-forces-its-phase-free-miller-correction-to-generate-the-entire-torsion-label-field.md),
$$
                        B_2^N/B_1^{2N}=f(S)^N .                         \tag{2}
$$
The action on $A[N]$ over the graph base is scalar. To separate the label with scalars alone define
$$
            g(X)=\frac{f(-X)}{f(X)},\qquad
            h(X)=\frac{f(2X)}{f(X)^4}.
$$
The zeros of $g$ are $-W_0,-W_0-2P,R$ with respective orders $1,1,2$. Its poles are $W_0,W_0+2P,-R$ of orders $1,1,2$. There is no cancellation, since $W_0$ has odd order at least seven and $P$ is nontorsion. The degrees of $g,h$ are $4$ and at most $16$. At $R$ the factor $f(2R)$ is finite and nonzero and $h$ has a zero of order eight. At the other two zeros of $g$ both $f(X)$ and $f(2X)$ are finite and nonzero. At $-W_0$ this uses $[3]W_0\ne O$. Thus $R$ is the unique preimage of $(0,0)$ under the map $(g,h)$ to $\mathbf P^1\times\mathbf P^1$.

Over this fiber the degree from $A$ to the normalization of its image is a single ramification index, which divides the vanishing order two of $g$ at $R$. If the degree were two the deck involution would fix $R$. It would also fix the unique double pole $-R$ of $g$. Such an involution has the form $X\mapsto T-X$ and would force $[4]R=O$. Hence $A$ is the normalization of the image. The image has bidegrees at most $4,16$ up to order, so its arithmetic genus is at most $45$. Its geometric genus is one. Summing the local lower bounds $\delta\ge r-1$ at points with $r\ge2$ branches gives at most $88$ source points whose image has a different preimage. The bound holds over the algebraic closure independently of $N,P$.

If $f(S')=z f(S)$ for $S,S'\in A[N]\setminus\{O\}$ and $z\in\mu_N$, choose Galois elements acting on $A[N]$ by the scalars $-1,2$, respectively, fixing $L(U)$. Their Weil-pairing actions on $z$ are $z,z^4$. Therefore $(g(S'),h(S'))=(g(S),h(S))$. The exceptional set is defined over $L(U)$. If the orbit of $S$ has more than $88$ points then $S'=S$. At doubly primitive $S$ this gives
$$
                      L(U,f(S)^N)=L(U,S)=L(U,A[N]).                     \tag{3}
$$
Indeed $S$ is an $\mathcal O_K/N$-basis of $A[N]$ and all CM endomorphisms are defined over $K$. For all sufficiently large $p$, openness of the adelic CM image after passing to $K(U)$ gives all local unit actions at $p$ independently of the old field. The graph character is the ratio of the two unit coordinates. Over its kernel every scalar in $(\mathbf Z/N)^\times$ occurs and these are all the actions, so the orbit size and the last extension degree over $L(U)$ are exactly $\varphi(N)$. This supplies the two scalars for all $b$ and the bound $88$ as soon as $p$ is sufficiently large.

## Recovering the entire translation field

For the actual $P=Y^0+[N]P_1$, the graph involution $\sigma_{-1}$ sends $Y^0$ to $-Y^0$ by pairing the least representatives $a$ and $N-a$. It fixes $P_1$. Hence $P+\sigma_{-1}P=[2N]P_1$ is nontorsion and the argument just proved applies. Translation by $P_1$ identifies the $N$-division fibers of $Y^0$ and $P$ over $L(U)$. Write $F=L(U,A[N])$. Equations (2) and (3) include $F$ in $L(U,B_1,B_2)$. Since $B_2/(f(S)B_1^2)$ has $N$-th power one and $\mu_N\subset F$, we obtain
$$
                          L(U,B_1,B_2)=F(B_1).
$$

The [ordinary affine division-field theorem](2026-12-13-the-complete-affine-galois-group-of-the-usual-division-points-of-the-original-stickelberger-numerator-and-one-fixed-split-prime-selecting-its-smallest-field.md) gives, over the full torsion field, translations through the subgroup $p^{\min(b,\nu_p)}\mathbf Z/N$ of the connected CM line. Centering the numerator multiplies the Kummer class by $2$, a $p$-unit, and subtracts an $N$-multiple. The fixed field generated by $U$ has degree prime to every sufficiently large $p$, so adjoining it leaves the translation group unchanged. Over $F$ the action on $B_1$ is the restriction of $\chi^{-1}$ to this group. Its restriction is faithful because $\chi$ is primitive on that line. Thus $F(B_1)$ contains all division points and has relative degree $p^{b-\min(b,\nu_p)}$, proving (1) for any choices of division points in the two ratios.

The large scalar factor therefore persists even for infinite usual primary. Finiteness is equivalent to strict excess over this factor at some depth. The calculation proves the precise field generated by the two values and leaves open how often this excess occurs as $p$ varies.
