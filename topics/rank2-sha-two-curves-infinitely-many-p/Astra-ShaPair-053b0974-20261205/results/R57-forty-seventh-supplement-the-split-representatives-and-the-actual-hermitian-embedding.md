# Two split representatives and the original Hermitian embedding

Use the fields $K,k,F,M$, involution $c$, and characters of *The original genus character on the equal-similitude torus*. All four moving primes differ from the fixed places in the following calculation.

## The two ideal operators

Both $13$ and $17$ split completely in $M$. Each is $1\bmod4$, and $-30003$ is respectively $1$ and $2$ modulo these primes, both squares. The value of $\chi_0$ on a prime of norm $13$ is $-1$, while its value on a prime of norm $17$ is $+1$. Choose the prime above $17$ with reduced form $[17,11,443]$ of discriminant $-30003$, up to the common inverse convention. Its exact powers give
$$
\begin{array}{c|ccccc}
 n&1&4&5&10&20\\ \hline
 [\mathfrak p_{17}]^n&
 [17,11,443]&[61,-3,123]&[11,-7,683]&[73,73,121]&[1,1,7501].
\end{array}
$$
For reproduction put $b_1=11$. From $b_n$ choose the unique $b_{n+1}=b_n+2\cdot17^n u$, $0\le u<17$, with $4\cdot17^{n+1}\mid b_{n+1}^2+30003$. Reduce $[17^n,b_n,(b_n^2+30003)/(4\cdot17^n)]$ by the proper binary quadratic substitutions. At $n=4,5,10,20$ the intermediate middle coefficients are $162531,2167035,1116841805237,2800205102770335376370561$. The nonprincipal forms at powers four and ten show that $\mathfrak p_{17}$ has order twenty. Since the class number is forty and $\chi_0$ is nontrivial, this cyclic subgroup is its kernel. Either prime above $13$ represents the other coset.

Write $R_l$ for translation by the chosen split idèle of $k$ at $l$ in the fixed original embedding, and $z_l$ for its moving angular weight in the chosen period convention. The raw toric evaluation is
$$
 \left[(1-z_{13}R_{13})\sum_{j=0}^{19}z_{17}^jR_{17}^{\,j} f\right](x_k).       \tag{1}
$$
The $z_l$ are values on these actual representatives. They need not factor through the ordinary ideal class group. When changing representative by a rational element of $k$ times local units, the rational element preserves the automorphic value. At the moving places the new unit factor acting on the toric vector cancels the change in its weight. At the remaining places the maximal toric units fix the marked vector. This gives (1) for the original raw representatives with their dyadic vector and the same four local signs.

At $l=13,17$ put the two split coordinates of $K_l$ and of $k_l$ in their chosen orders. Take $x_l=(l,1)\in K_l^\times$, $y_l=(l,1)\in k_l^\times$, and $1$ elsewhere. Norms match exactly. The element $x_l/y_l$ in $M^1$ has, in the four tensor-product coordinates $11,12,21,22$, entries $(1,l,l^{-1},1)$. Thus each operator in (1) lifts to one split diagonal translation at one place of $F$ and the identity at the other place. Its fixed half-genus sign is respectively $-1,+1$. All forty representatives lift without a rational norm correction or a dyadic translation.

## The actual trace Hermitian space

Put $D=\prod_{q\in S}q$ and $B=K+Kj$ with $j^2=-D$, $ji=-ij$. Set $h(v,w)=\operatorname{pr}_K(v\bar w)$, with quaternionic conjugation in the second argument. Fix the actual rational embedding of $k$ into $B$ and write $J=\iota(\sqrt{-30003})=a i+\gamma j$, where $a\in\mathbf Q$, $\gamma\in K$ and $a^2+D\gamma\bar\gamma=30003$. Left $K$ and right $k$ multiplication define an action of $M$ on $B$; evaluation on $1$ is a left $K$-linear isomorphism $r:M\to B$. The adjoint of this action is $c$. For $s=\sqrt{30003}$ one has
$$
 h(rz,rz')=\operatorname{Tr}_{M/K}(\lambda z c(z')),\qquad
        \lambda=\tfrac12(1+a/s).                                                \tag{2}
$$
Indeed $z\mapsto h(rz,1)$ takes $1,s$ to $1,a$ since $r(s)=-iJ$. This determines the entire trace functional and proves (2). Since $\gamma\ne0$ in the global division algebra, $|a|<\sqrt{30003}$; both real embeddings of $\lambda$ are positive.

At an odd moving $q$ use the original maximal-order frame, transporting the embedding locally when necessary. Write $J=a_q i+\gamma_q j$ integral in that frame. The two factors over the split $F_q$ have parameters $(1\pm a_q/s_q)/2$. They sum to one, and their product is $D N_{K_q/\mathbf Q_q}(\gamma_q)/(4\cdot30003)$. If $\gamma_q\ne0$ one parameter is a unit and the other has valuation $1+2v_q(\gamma_q)$; scaling a generator removes the even part. In the locally diagonal case $J=\pm s_q i$ with $\gamma_q=0$ the evaluation vector $1$ is no longer cyclic. Use $1,j$ on the two factors; the parameters are $1,D$ in the order specified by the embedding. This explicitly locates the defective place of the oscillator in R57.44.

## The unitary seesaw on this embedding

Let $\psi$ be the unitary Gaussian Hecke character of $E_1$; its restriction to the rational idèles is $\chi_{-4}$. Put $\mu=\psi^{-1}$. For the one-dimensional skew-Hermitian space over $K$ fix the trace-zero parameter $i$ up to simultaneous conjugation. For the unitary groups over $\mathbf Q$ use the two splitting characters $\chi_W=\mu$, $\chi_V=\mu^2$. For the two $M/F$ lines use $\mu\circ N_{M/K}$ for both splittings. It restricts to $\chi_{M/F}$ on $F$ and to $\mu^2$ on $K$. These are the exact compatibility conditions of Borade, Franzel, Girsch, Yao, Yu and Zelingher, *On tori periods of Weil representations of unitary groups*, Selecta Mathematica **31** (2025), article 49, §§3.2.1 and 4.2.1, https://doi.org/10.1007/s00029-025-01047-4 . In their notation the smaller base field is $\mathbf Q$, its quadratic extension is $K$, and the degree-two étale algebra is $F$.

Take $\alpha=\Lambda_\pi|_{M^1}$ and $\beta=\eta|_{K^1}$. The matched-torus formula gives $\alpha|_{K^1}=\beta$. Section 4.2.2 gives the seesaw identity with the same Schwartz function on each side. The character in Theorem 5.6(3) is
$$
 (\mu^{-1}\circ N_{M/K})\,\alpha(z/cz)
      =((\psi\eta)\circ N_{M/K})\,((\chi_0\theta^{-1})\circ N_{M/k}).          \tag{3}
$$
Thus the actual trace torus (2) and these compatible splittings retain the original selected quartic character. On the corresponding unitary extension of an honest quaternionic function, $\widetilde f(x,g)=\eta(x)f(g)$ for $N_Kx=\operatorname{nrd}(g)$, integration against $\bar\alpha(x/y)$ leaves the original weight $\chi_0(y)\theta^{-1}(y)$ on $f(y)$.

The unitary identity here is for an actual $U(2)$ theta kernel. Comparing its particular integral realization with a primitive $B^\times$ form over the entire angular coefficient ring, and obtaining a nonzero signed evaluation in (1), remain separate arithmetic steps.

When comparing with the R57.22 convention $P_{\chi}(f)=\int f(y)\chi(y)\,dy$, take $\theta=\theta_{\rm old}^{-1}$ in (3). This preserves the original marked arm and its involution.
