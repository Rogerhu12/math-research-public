# The binary root number is determined by the odd true poles, and the explicit norm-$p$ class survives at every original point

**Proved.** Let $E/\mathbf Q$ be non-CM and let $p>37,\ p\equiv5\bmod8$ be an actual nonsplit-normalizer prime. Put $J=j(E)$, let $K$ be the Cartan quadratic field, and let $d$ be the fundamental discriminant of the original binary sign field $\mathbf Q(\sqrt{J-1728})$. Write $D=pd$, and let $g$ be the distinguished signed level-$4p$ system. Define $P$ to be the product of odd primes $q$ with $v_q(J)<0$ odd, allowing $P=1$. Then
$$
 W(g\otimes\chi_{pd})=-\left(\frac{-1}{P}\right).                \tag{1}
$$
In particular all integral invariants, and all invariants whose odd poles have even order, have negative sign. Every positive-sign input has an odd number of distinct odd-order poles congruent to $3\bmod4$; its denominator is nontrivial and the [nonintegral signed original projection theorem](R2119-a-binary-cusp-or-gaussian-specialization-forces-a-steinberg-system-of-level-4p.md) applies.

For every such original input without any restriction on $J$, let $S$ be the product of the odd factors of $d$ which are not poles and put $\eta=v_2(d)\bmod2$. In the distinguished full two-Selmer space of this same $g\otimes\chi_{pd}$ over the Shapiro field $F=\mathbf Q(\sqrt p)$, the two elements
$$
       \epsilon D,\qquad \alpha_K=\epsilon\sqrt p\,2^\eta S      \tag{2}
$$
are independent. Here $\epsilon$ is the norm-$-1$ fundamental unit under the chosen positive embedding. Their squareclass norms are respectively $-1,p$. In particular every positive-sign original twist has full two-Selmer dimension at least three. All assertions concern the true quadratic pair and require neither a class number condition nor positive rank as a preliminary hypothesis.

## The dyadic input from the original linear representation

The [original Cartan and binary discriminant identities](R2119-the-distinguished-cassels-row-on-the-actual-cartan-and-binary-discriminants.md) give the squareclasses $K=-2^\eta S$, $d=s2^\eta SP$, where $s=\operatorname{sgn}(d)$. Here every odd pole of odd order occurs in $P$, since at a pole $v_q(J-1728)=v_q(J)$. Each odd factor $r$ of $S$ satisfies $(r/p)=(-1/r)$, and $K$ is inert at $p$. Evaluation of the Cartan squareclass at $p$ gives
$$
 S\equiv3\bmod4\quad(\eta=0),\qquad S\equiv1\bmod4\quad(\eta=1).
                                                                    \tag{3}
$$
When $\eta=0$, the dyadic class of $D$ is a unit. When $\eta=1$, apply [R2097, §§1.1, 2 and 3](R2097-the-ramified-dyadic-cartan-field-and-the-original-trace-zero-frobenius.md) to its squarefree radicand $2S$. This radicand is $2\bmod8$ by (3), the Cartan field really ramifies at two, and the allowed coefficient classes of the cited cyclic inertia result are $5,7\bmod8$, including our $p$. Its original linear inertia calculation gives
$$
                         v_2(J)=6,\qquad J/64\equiv5\bmod8.
$$
It is valid for arbitrary numerator, denominator and binary sign. Since $1728/64=27$, it follows that $v_2(J-1728)=7$ and $(J-1728)/128\equiv1\bmod4$. Thus the original dyadic squareclass of $d$, and also that of $D=pd$, is either $2$ or $10$. Equivalently
$$
                        sSP\equiv1\bmod4\qquad(\eta=1).            \tag{4}
$$
In particular the local classes $6,14$ are absent on the original locus. This absence also follows explicitly from the binary sign conclusion in §3 of R2097.

## The global sign and the class

For any fundamental discriminant in the full descent with $(d/p)=-1$, [the dyadic descent theorem](R2119-strict-dyadic-descent-and-the-full-local-kummer-planes-for-every-binary-twist.md) gives $W=s$ for odd $d$ and $W=-s$ for even $d$. The actual pair meets the inertness hypothesis at $p$. If $\eta=0$, the fundamental discriminant is odd exactly when $sSP\equiv1\bmod4$, so $W=s\chi_{-4}(sSP)=\chi_{-4}(SP)$, where $\chi_{-4}$ on an odd signed integer means $+1$ on $1\bmod4$ and $-1$ on $3\bmod4$. By (3) this is $-(-1/P)$. If $\eta=1$, $d$ is even and (3)–(4) give $s=(-1/P)$, with the same answer $W=-s$. This proves (1). The proof of the explicit class in the original discriminant identities applies in all unit classes at two and in classes $2,10$. We have just exhausted all possibilities for original inputs, proving (2). The proven full Selmer parity in the dyadic descent theorem is odd in positive sign; (2) then gives the lower bound three.

The [pole matrix](R2119-an-absolute-wild-cassels-matrix-and-simultaneous-quartic-exclusion-for-any-even-number-of-true-poles.md) and the [shifted matrix](R2119-a-necessary-singular-residue-matrix-on-the-shifted-primes-of-a-positive-sign-integral-point.md) do not give further exclusions on this locus. The abstract dyadic Kummer planes for $6,14$ and their Selmer matrices remain calculations for the modular quadratic twist family, including the case $d=-8\prod q_i$ with evenly many $3\bmod4$ pole parameters. The original dyadic congruence already rules out that whole proposed arithmetic configuration. Likewise $d=-8RU$ with no odd-order odd pole, $R$ an even product of $3\bmod4$ shifted primes and $U$ a product of $1\bmod4$ shifted primes, cannot occur as an original binary discriminant: it contradicts (4), independently of any residue matrix or signed projection theorem.

For example, for the actual $K=\mathbf Q(\sqrt{-2})$ with all odd poles of even order one has $S=P=1$ and $\eta=1$. Formula (4) forces $d=8$ and $J>1728$, also for integral $J$. Its modular coefficient Selmer dimension is precisely two by the inert-only negative-sign calculation with empty odd support. The existence of a rational point of infinite order in the signed modular factor on that integral case would require an additional input. The exclusion of the opposite real sign uses only the original local representation.
