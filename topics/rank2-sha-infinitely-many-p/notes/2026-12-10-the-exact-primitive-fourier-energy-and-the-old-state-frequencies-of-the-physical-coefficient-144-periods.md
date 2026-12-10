# The exact primitive Fourier energy and the old-state frequencies of the physical coefficient-144 periods

Let $\phi$ be either of the two fixed oriented vectors of [the toric calculation for $E_{144}$](2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md). Work on $V=\mathbf C[H\backslash G]$, $G=(\mathcal R/180)^\times$ and $H=\mathcal R^\times$, with its uniform probability inner product. Both vectors have $\phi(1)=0$, take values in the fixed coefficient field $K=\mathbf Q(\sqrt{-3})$, are nonzero on the norm-one fiber, and generate components of the same weight-two Brandt system. For an inert good study prime $p$ put $r=p+1$ and let $\mathscr T_p=\{x\in K_p:Nx=-1\}$ with its norm-one group acting by multiplication. At depth $2h$ the $(p+1)p^{2h-1}$ residue classes of this torsor are represented by the primitive norm-$p^{2h}$ quaternions $M$ modulo left $H$, using their kernels in the conic chart. Define the algebraic function on this finite torsor by
$$
   X_h(x)=\phi(p^{-h}M\bmod180),\qquad X_0=\phi(1)=0,
   \qquad D_h=(p+1)p^{2h-1}\quad(h\ge1).
$$
The actual depth-$2h$ boundary mass is $(-p)^{-h}X_h(x)$. In what follows the Fourier transform of $X_h$ itself uses probability normalization and a fixed complex embedding. All estimates have constants independent of the study prime and of the depth.

## Frequencies of individual old residues

For an arbitrary fixed function $B$ on $H\backslash G$ and any old state $s$, write $B_{\rm av}(s)$ for the average of $B$ on its full norm fiber $N^{-1}(Ns)$ modulo left $H$. Then
$$
 \left|\frac1{D_h}\sum_{M\bmod H} B(p^{-h}Ms)-B_{\rm av}(s)\right|
 \ \le\ C_G\|B-B_{\rm av}\|_2\,
           \frac{(2h+1)p^h+(2h-1)p^{h-1}}{D_h}.                    \tag{1}
$$
All matrices in this display are primitive of norm $p^{2h}$. The constant can be taken as $\sqrt{|H\backslash G|}$ for the stated probability norm.

Indeed let $[p]B(s)=B(ps)$ and let $A_p$ be the unnormalized single-step Brandt operator, with each direction counted once. Write $T_0=1,T_1=A_p$ and $T_j=A_pT_{j-1}-p[p]T_{j-2}$ for $j\ge2$. The primitive sphere is $T_j-[p]T_{j-2}$ for $j\ge2$, by the nonbacktracking recurrence (the first return has $p+1$ choices). Multiplication by $[p]^{-h}$ gives the operator in (1) before division by $D_h$. The norm characters are constant on each fiber and their span is exactly the space of fiber functions. On this space the normalized operator is the identity, term by term. These are all one-dimensional automorphic representations on the Brandt space: they factor through reduced norm, and at this class-number-one principal level their finite character factors through the old norm reduction. Equivalently they are the adelic norm characters trivial on the principal old units; the norm of those local units is $1$ modulo the level, with surjectivity on principal units at the ramified old place obtained from the unramified quadratic maximal subfield. The global rational norm ideles give the resulting Dirichlet characters. The orthogonal complement consists of cuspidal systems by Jacquet–Langlands. At $p$ their two unnormalized Satake eigenvalues both have complex absolute value $\sqrt p$, by the weight-two Ramanujan bound (Eichler–Shimura and the Weil bound). This holds with their finite central characters and old-vector multiplicities. On each such system $T_j$ is the sum of the $j+1$ monomials of degree $j$ in the two roots; $[p]$ acts by a unitary scalar. The commuting normal Brandt operators thus give the asserted operator-norm bound before evaluation at a state. Bounding evaluation by $C_G$ times the probability $L^2$ norm proves (1).

In particular each individual old state on the norm-one fiber occurs on the physical sphere with frequency its fixed positive uniform proportion plus $O_G(h/p^h)$. This holds simultaneously at every $h\ge1$ for all sufficiently large inert $p$. Put
$$
                  A=\operatorname{avg}_{Ns=1}|\phi(s)|^2>0 .
$$
The positivity follows from the nonzero original vector and the norm-one detection in the toric calculation. In the $p$-adic application the nonzero values of $\phi$ form a finite set of fixed algebraic numbers. Outside its finitely many denominator and numerator primes they are all $p$-units. Consequently a fixed positive proportion, up to $O_G(h/p^h)$, of the true depth-$2h$ cylinder masses has *exact* valuation $-h$. In particular the order-$1/2$ growth on individual cylinders is attained at every such depth and prime. These are also the annular residues of the [physical Cauchy differential](2026-12-10-the-away-prime-hecke-equations-for-the-full-boundary-cauchy-kernel-and-its-fixed-cm-pole-divisors.md). It could not be the pullback of an invariant scalar differential for any cocompact finite-quotient tree action, since the edge residues of such a pullback would have only finitely many possibilities up to orientation. This conclusion concerns the whole differential, not the value of its one marked endpoint integral.

## Removing all imprimitive wild Fourier components

Fix a Teichmüller base $x_0\in\mathscr T_p$. The torsor modulo $p^{2h}$ is a product of $\mu_{p+1}$ with $\mathbf Z/p^{2h-1}$, via its tame coordinate relative to $x_0$ and $j(x)=-\log_p(x)/\log_p((1+p\delta)/(1-p\delta))$. For characters $\eta,\chi$ of these groups let $I_h(\eta,\chi)$ be the probability sum of $X_h$ multiplied by these characters; using the conjugate Fourier convention would replace both by their inverses. For every $h\ge1$,
$$
 \sum_{\substack{\eta,\chi\\ \operatorname{ord}\chi=p^{2h-1}}}
              |I_h(\eta,\chi)|^2
       =\operatorname{avg}|X_h|^2-\frac1{p^2}\operatorname{avg}|X_{h-1}|^2.
                                                                    \tag{2}
$$
Here the final average means the single root value at $h=1$. In fact the conditional expectation on classes modulo $p^{2h-1}$ is precisely $-X_{h-1}/p$ pulled back to those classes. Each fiber has $p$ children of the same odd vertex. The left single-step identity $A_p\phi=0$ says their sum plus the grandparent value vanishes, exactly as in the boundary construction. Parseval applied to the orthogonal complement of this conditional expectation proves (2). For $h\ge2$ it also shows directly that there are no contributions from wild characters of exact order $p^{2h-2}$, even if a nontrivial tame character is retained. At $h=1$ every imprimitive wild term vanishes.

For $h=1$ the left side of (2) is $A+O_\phi(p^{-1})$. For $h\ge2$ it is
$$
                  (1-p^{-2})A+O_\phi(hp^{-h}).                     \tag{3}
$$
This follows by using (1) at $h$ and $h-1$. Thus the whole primitive energy stays uniformly positive as $p$ and $h$ vary on the indicated range.

The tame characters can be confined to the quotient by the six rational rotations. Indeed for a global unit $u\in\mu_6$ the transformation $x\mapsto(u/\bar u)x$ preserves $X_h$: it corresponds to the integral quaternion $D_u$ fixing the old evaluation and section in the rotation formula, or directly to the identification of the corresponding even vertex and the right toric unit character, which is trivial on global roots of unity. These transformations give $\mu_3$. Negation of $x$ is the action of $D_\delta$ on the conic. Conjugating $M$ by $D_\delta$ gives a matrix of the same norm whose kernel has been negated. The fixed physical vector is invariant under this conjugation, as proved in the full local analysis of the prime $3$ in the toric calculation. This gives the remaining order-two invariance. Hence in (2) and (3) one can impose $\eta|_{\mu_6}=1$ with no change in their values.

For such an $\eta$ the local character at $p$ of $t\in\mathcal O_{K,p}^\times$ specified by $\eta$ on the Teichmüller part of $t/\bar t$ and by $\chi$ on its marked principal part extends to the finite-order anticyclotomic idele-class character trivial on the units outside $p$. This follows by class number one and triviality on the global six units; $\eta(-1)=1$ is also consistent with the uniformizer test at $3$. Combining it with the correct old character $\xi_{10}$ or $\xi_{10}^{-1}$ gives exactly the physical compact torus integral in (8) of the toric calculation before multiplication by its displayed factor. Haar probability on the old units cancels their actual toric character, and on the study units gives precisely the finite probability sum above.

It follows that for every sufficiently large inert $p$ and every $h\ge1$ there exists a tame character $\eta$, trivial on $\mu_6$, for which **every** wild character of exact order $p^{2h-1}$ gives a nonzero global torus integral at that same $\eta$. To pass from one wild character in (3) to all of them, note that the coefficients before the wild sum are in $K(\mu_{p+1})$, unramified at $p$. The $p$-power cyclotomic field is totally ramified there, so its full Galois group acts on the primitive wild characters fixing this coefficient field. The character $\eta$ may depend on $p$ and on $h$. The native projection in the original derivative problem is specifically $\eta=1$, and (2) leaves its share of this energy undetermined.
