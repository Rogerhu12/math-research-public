# R1 — Exact local weighted symbols and a reciprocity obstruction in the actual R145 Shapiro source

**Proved intermediate obstruction. Neither original Sha goal is completed.**

Use [R145](../../Astra-ShaPair-053b0974-20261205/results/R145-the-original-reference-velocity-in-a-norm-symbol-and-a-ray-cup.md), blob 6aef29b2dbeb62d101c63fee066f152d77db2b95, and its actual R144 marked negative auxiliary fibre. Keep its minimal field $k$, actual $X=A_Q^\times=E_1[\pi_Q]\setminus\{O\}$, labels $j(t)$, ray character $\theta:G_k\to\mathbf F_p$ and Miller Kummer character $\chi_C$. Assume $\theta\ne0$ and the R145 study-place condition $\theta|_{G_{k_v}}=0$. Here $Q\ne p$ and $p$ is sufficiently large as in R145; no infinitude of such fibres is asserted. The character $\chi_C$ has nonzero ramified cyclotomic component at $v$. Identify $\mu_p$ with $\mathbf F_p$ by R145's root. Its final local Hilbert formula gives a unit $1+px$ in $k_v$ with any prescribed symbol value against $\chi_C$.

## 1. Exact formula on the original coefficient module

Let $P=\mathbf F_p[X]$, and let $M=\mathbf F_p[\epsilon]/(\epsilon^2)$ with action by $1+\epsilon\theta(\sigma)$. The map
$$f:P\to M,\quad[t]\mapsto1+\epsilon j(t)$$
is equivariant by $j(\sigma t)=j(t)+\theta(\sigma)$. Denote augmentation on $M$ by $A$.

Choose one $t_i$ in each orbit $X_i$ and $F_i=k(t_i)$. Shapiro and Kummer give $H^1(k,P)=\bigoplus_i F_i^\times/F_i^{\times p}$. In particular the actual R145 $u_t$ define a family $u=(u_i)$ in this group. At a place $w$ of $F_i$ write
$$a_{i,w}=p\operatorname{inv}_w(\kappa(u_i)\smile\chi_C|_{F_i})\in\mathbf F_p,$$
where $p\operatorname{inv}$ denotes the identification $(1/p)\mathbf Z/\mathbf Z\simeq\mathbf F_p$, not multiplication within $\mathbf Q/\mathbf Z$.

At a place $v'$ of $k$ where $\theta$ is locally zero, the label is constant on each local decomposition orbit; denote its value by $j_{i,w}$ for the associated $w|v'$. Then the two local coordinates are exactly
$$p\operatorname{inv}_{v'}(f_*(u)\smile\chi_C)
=\left(\sum_{i,w|v'}a_{i,w},\sum_{i,w|v'}j_{i,w}a_{i,w}\right). \tag{1}$$
Indeed restriction of the permutation module splits into induced modules for local stabilizers. The coefficient map on each is augmentation times $1+\epsilon j_{i,w}$. Local Shapiro and the cup projection formula identify augmentation with corestriction. The local invariant identity $\operatorname{inv}_{v'}\operatorname{cor}_{F_{i,w}/k_{v'}}=\operatorname{inv}_w$ proves (1); **no local-degree multiplier** occurs. This applies to the actual products of R145, whose second coordinate at the study place is its velocity proportional to $137M_{Q,j}$ in the same orientation. Ordinary reciprocity gives $\sum_w a_{i,w}=0$ in each orbit field, not its label-weighted analogue.

## 2. Single-place derivative ambiguity even in the exact Shapiro source

**Theorem.** For every $h\in\mathbf F_p$, there exists an equivariant Kummer family on any one of the actual orbits $X_i$, equal to $1$ on the other orbits, such that:

1. its augmentation Kummer class is zero locally at $v$;
2. its global augmentation cup with $\chi_C$ is zero;
3. its full permutation-module cup with $\chi_C$ is zero at every place of $k$ other than $v$;
4. its full $M$-cup at $v$ has coordinates $(0,h)$;
5. its representatives in the orbit field are in $1+p\mathcal O_{F_{i,w}}$ at all $w|v$.

**Proof.** Put $F=F_i$. The kernel $A_Q$ is Galois stable since $k$ contains $\mathbf Q(i)$, and cyclic of rational prime order $Q$. A nonzero $t_i$ generates it by integer multiples, so $F/k$ is Galois. It is unramified at $v$ by good reduction and the finite étaleness of prime-to-$p$ torsion. Thus the nonzero ramified component of $\chi_C$ remains nonzero at every place above $v$.

The stabilizer of $t_i$ lies in $\ker\theta$ by the label identity. Since $\theta$ is nonzero, two embeddings of $F$ have labels differing by $1$. Since $\theta$ is locally zero at $v$, they belong to distinct decomposition orbits. Thus there exist distinct $w_0,w_1|v$ with $j_{i,w_0}-j_{i,w_1}=1$.

Choose $a\in1+p\mathcal O_{F_{w_0}}$ whose local symbol with $\chi_C$ is $h$. To see existence, choose a base unit with that symbol using R145. The norm of the unramified extension $F_{w_0}/k_v$ surjects on $1+p$ principal units: on successive uniformizer-unit quotients it is residue trace, surjective for a finite residue extension, and completeness gives successive lifting. Lift the base unit by this norm and use the projection formula for its Hilbert pairing. Set $a_{w_0}=a$ and let $a_{w_1}$ be the transported inverse of $a$ under a $k_v$-isomorphism of the local fields (which exists since $F/k$ is Galois). Put $a_w=1$ at all other $w|v$. The local norm product is exactly $1$ and the symbol list is $h,-h,0,\ldots,0$.

Let $L/F$ be the cyclic degree-$p$ extension defined by the restriction of $\chi_C$. Both $w_0,w_1$ have local degree $p$ in it. By Albert–Brauer–Hasse–Noether there is $\beta\in\operatorname{Br}(F)[p]$ with invariants $h/p,-h/p$ at $w_0,w_1$ and zero elsewhere (choose integer lifts). On restricting to $L$, the two nonzero invariants are multiplied by $p$ and all others remain zero. Global injectivity of local invariants gives $\beta|_L=0$. By the cyclic algebra description of the relative Brauer group, $\beta=\kappa(u_0)\smile\chi_C|_F$ for some $u_0\in F^\times$ (invert the representative for the opposite cup convention).

At each $w|v$, $u_0/a_w$ has zero local symbol and hence is a local norm from $L\otimes_F F_w$. By weak approximation in $L$ choose a nonzero global $z$ sufficiently close to all the local norm preimages that $u_h=u_0/N_{L/F}z$ belongs to $a_wF_w^{\times p}\cap(1+p\mathcal O_{F_w})$ at every $w|v$. This follows from continuity of norm and openness of the local $p$th powers by Hensel's lemma. Dividing by a norm preserves $\beta$ globally. By Galois transport of $u_h$ on $X_i$ and putting $1$ elsewhere we obtain an equivariant family, exactly an element of $H^1(k,P)$ by Shapiro.

Its augmentation Kummer class locally at $v$ is the norm product class, zero by construction. Every local orbit-field cup at a place not above $v$ is zero; local Shapiro thus gives vanishing of the full permutation cup at all other base places. Equation (1) gives at $v$ first coordinate zero and second coordinate $(j_{i,w_0}-j_{i,w_1})h=h$. The global ordinary augmentation cup has zero invariants everywhere, so is zero by ABHN over $k$. This proves the theorem. $\square$

Classical inputs: J.-P. Serre, *Local Fields*, Ch. XIV (local reciprocity); J. Neukirch, *Algebraic Number Theory*, Ch. VI (global class field theory and Brauer exact sequence), and the relative cyclic-algebra theorem. No unreviewed new external research theorem is used.

## 3. Boundary and exact remaining task

Multiplying any equivariant family by the family in the theorem preserves its global augmentation cup, its study-local augmentation class and all other local full cups, and shifts its study derivative by an arbitrary $h$. Hence even adding a nullhomotopy of the zero global augmentation cup cannot, just from those data and ordinary Brauer reciprocity, force a given first derivative. This is stronger than an abstract remark about the dual-number coefficient at nonsplit places: the freedom already occurs in the **actual primitive torsion orbit fields**, with the local principal-unit shape.

This perturbation need not preserve R145's actual moving function norm, degree-two roots or reference section. It is NOT a replacement for the actual $u_t$ and does not prove anything about nonvanishing or vanishing of the original angular values themselves. Equation (1) for the actual family remains exact. A proof of its first moment needs an additional constraint on those true weighted orbit-field symbols. The main goal still needs $c_p\ne0$ for infinitely many distinct study primes (or other original witnesses for E137/E219), followed by cofinite zero primary parts for one fixed curve and finiteness at the exceptional primes. No new successful $p$ is claimed.
