# One small quadratic direction controls all dense simultaneous contacts

**Proved.** Let $p$ be an actual sufficiently large exceptional prime, $q\ge5$ a prime different from $p$ with $v_q(J)\ge0$. Work after good reduction of the original curve. Consider all norm-minus-one surface graphs with either parity of separating trace as in [the adjacent-graphs test](R2119-the-even-trace-test-on-two-adjacent-graphs-for-every-fourfold-decomposition.md), and count distinct slopes. The same bounds apply to the number of fourfold classes meeting their decomposable loci. There is at most one distinguished rational line of traceless endomorphisms needed in the following bounds, common to both parities.

* At most $O_\varepsilon(p^{1+\varepsilon}/\sqrt q)$ slopes have contacts off that line. For ordinary reduction every contact lies on the line. This last assertion also holds for supersingular reduction when the Frobenius chosen below acts through the Cartan.
* On the distinguished line let $g$ be a primitive integral generator and $m=\deg g$. At most $O_\varepsilon(p^{1+\varepsilon}/\sqrt m)$ slopes have contacts there. Whenever the line supports a contact, $g$ acts modulo $p$ in $\mathbf F_p^\times\eta$, $p$ is inert in $\mathbf Q(g)$ and the full order on this line has discriminant $-m$ or $-4m$.
* In particular along any sequence $q\ge p^\delta$ with fixed $\delta>0$ supporting $p^{1-o(1)}$ different slopes, one has $m=p^{o(1)}$. All but $O_\varepsilon(p^{1-\delta/2+\varepsilon})$ slopes with contacts use this one order.

A contact here is geometric splitting of the marked polarized surface. We count a slope only once even if both choices of complementary projector occur. No assumption of good reduction over $\mathbf Q_q$ or of unramifiedness of the Cartan character at $q$ is required.

## 1. A rational residue field and an exact sign

Write a short minimal equation with coefficients $A,B$ over $\mathbf Z_q$ and minimal discriminant of valuation $n$. The integrality of $J$ and $J-1728$ gives $3v_q(A),2v_q(B)\ge n$. Adjoining $u=q^{n/12}$ and scaling by $u$ gives a good equation with coefficients $A/u^4,B/u^6$. This is a totally ramified extension $L$ with residue field $\mathbf F_q$ (in lowest terms one adjoins the corresponding root of $q$). Thus we have an elliptic curve over $\mathbf F_q$ and can choose an arithmetic Frobenius of $L$ with action $\pi$ on torsion. Write $R$ for the geometric endomorphism ring, $-$ on an endomorphism for additive negation, and $\eta$ for the fixed trace-zero Cartan generator on $E[p]$. Write $s=\pm1$ for the Cartan quotient sign of this Frobenius.

For any splitting, take $k,F$ as in the adjacent-graphs test without imposing parity. Put
$$
 t=\operatorname{Tr}F,\qquad h=2F-t,\qquad
 (p-2k)^2+t^2+\deg h=p^2.                                           \tag{1}
$$
Then $h$ is pure, nonzero, $h\bmod p\in\mathbf F_p^\times\eta$, and $h\bmod 2R$ is scalar. In particular $\|h\|=\sqrt{\deg h}<p$. Conjugation by $\pi$ preserves $R$ since it induces residue-field Frobenius on endomorphisms. We have
$$
                       \pi h\pi^{-1}=s h.                            \tag{2}
$$
Indeed the difference belongs to $pR$ by its action on the prime-to-$q$ torsion $E[p]$ and to $2R$ by scalar reduction there at two. Its norm length is less than $2p$ in the positive definite degree metric. Every nonzero element of $2pR$ has length at least $2p$. This proves (2) for odd trace as well as even trace.

## 2. The plane and the line

For ordinary reduction the pure elements form a rational line. In supersingular reduction $\operatorname{Tr}\pi=0$ since the trace is divisible by $q$ and $2\sqrt q<q$. Inside the definite quaternion algebra the pure centralizer of $\pi$ is $\mathbf Q\pi$. This handles $s=1$. For $s=-1$ the pure solutions of (2) form the plane perpendicular to $\pi$. Intersect this plane with $R$ and impose $h\bmod p\in\mathbf F_p\eta$, obtaining a rank-two lattice $\Lambda$. For independent elements $v,w\in\Lambda$, the commutator $[v,w]$ is a nonzero pure multiple of $\pi$ and lies in $pR$ because their reductions commute. Since $\pi$ has prime degree $q$, it is primitive in $R$. Hence
$$
              [v,w]\in p\mathbf Z\pi,\qquad
              \operatorname{area}(v,w)=\tfrac12\|[v,w]\|
                         \ge p\sqrt q/2 .                            \tag{3}
$$
The area identity follows from the pure quaternion product or by squaring and using $vw+wv=-2\langle v,w\rangle$.

Choose a shortest nonzero $g\in\Lambda$, of length $\lambda$, and its rational line. If any contacts occur then $\lambda<p$. Thus $g$ is primitive even in $R$, since any divisor of $g$ in the additive lattice has size less than $p$ and division by it preserves the congruence direction. Complete $g$ to a lattice basis. The rows parallel to $g$ have spacing $\operatorname{covol}(\Lambda)/\lambda$. In the disk of radius $p$ the number of noncentral rows is at most $2p\lambda/\operatorname{covol}(\Lambda)$ and each row contains at most $1+2p/\lambda$ elements. By (3) this gives $O(p/\sqrt q)$ elements off the chosen line, even when the disk meets only the central row. In each of the rank-one cases take the primitive generator of the pure line directly.

## 3. From vectors to labels

On the line there are at most $2p/\sqrt m$ nonzero possibilities for $h$. A contact there implies that $g$ has the asserted nonzero action, since the multiplier relating $h$ to $g$ has absolute value less than $p$. Thus $-m$ is a nonsquare modulo $p$. For the order $R\cap\mathbf Q(g)$ the trace-zero subgroup is $\mathbf Zg$ and the trace image contains $2\mathbf Z$. Hence its index over $\mathbf Z[g]$ is one or two, giving the discriminants claimed.

For each $h$ the number of pairs $(k,t)$ in (1) is bounded by $r_2(p^2-\deg h)\ll_\varepsilon p^\varepsilon$, by the two-square formula and the divisor bound. These data determine $F=(h+t)/2$ and the slope $F|_{E[p]}/k$ uniquely. The adjacent-graph formulas recover the fourfold class from either slope by solving for $a,b$ using the coefficients of $1,\eta$. Multiplying the vector counts by the divisor bound proves all the estimates. Finally choose $\varepsilon$ arbitrarily small compared with $\delta$ in the off-line estimate and then in the line estimate to obtain the asserted subpower bound on $m$.
