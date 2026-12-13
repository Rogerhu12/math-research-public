# A compressed region needs no trace gap in the limiting sphere test

**Proved.** Keep the [fixed middle sphere, full jet graphs and strict geometric margins](./R940-on-a-sphere-the-two-peak-pressures-and-their-mixed-moment-can-vanish-only-with-oriented-cancellation.md), with the [mirror improvement](./R940-tangential-squares-through-a-mirror-remove-the-wall-exception-in-the-sphere-tests.md). On a graph at positive infimum write $X$ for the Lipschitz limiting position, $l=\sqrt{1-e_*}$, $u=\sqrt{1+e_*}$, $D$ for the closed set of feet carrying both signs. A peak test consists of a graph jet $A$, a unit material vector $v$, and sign $\sigma=1$ or $-1$ according as $|Av|=u$ or $l$.

The following conditions cannot hold on every graph. On each, cover $D$ by open sets of the following two types, allowing either type to be absent.

1. On one open invariant set $G$ use the hypotheses of the [material smoothing theorem](./R940-smoothing-the-material-test-allows-arbitrary-branching-of-spatial-peak-lines.md) on the upper alignment and symmetric part, including its trace gap, restricted to $G$. Squares will only be used with compact incidence inside $G$.
2. On any number of further patches there is a continuous matrix field $P:T_pM\to\mathbb R^3$ and a continuous symmetric form $H$ such that, in the sense of quadratic forms, almost everywhere,
$$
   \operatorname{sym}(P^*dX)=H .
$$
On every peak test in the patch require
$$
 b=\sigma\{\langle Pv,Av\rangle-H(v,v)\}\ge0
$$
with strict inequality for every test of one of the signs, chosen per patch. More generally one may use **two** continuous forms $H_-\le H_+$ bracketing $\operatorname{sym}(P^*dX)$ almost everywhere, using $H_\sigma$ in the test. No equivariance is needed on these patches.

In particular, assume near $D$ the continuous equivariant tangent isometry $R$ aligning just the upper tests, $Av=uRv$, and $S=\operatorname{sym}(R^*dX)\ge lI$ almost everywhere. The only remaining possibility for a positive infimum under these assumptions on all graphs is a point of $D$ on some graph with, in **every** neighborhood $B$ of that point small enough,
$$
 \operatorname*{ess\,inf}_B\operatorname{tr}S=2l,\qquad
 \operatorname*{ess\,sup}_B\lambda_{\max}(S)=u.                       \tag{1}
$$
Indeed at any other point either a strict local trace gap holds, or $\lambda_{\max}(S)\le u-\eta$ almost everywhere in a neighborhood for some $\eta>0$. In the latter case take $P=R$, $H_-=l I$, $H_+=(u-\eta) I$. A lower jet satisfies $\langle Rv,Av\rangle\le l$ regardless of its orientation. The compact remainder after removing the latter neighborhoods has a common trace gap on an invariant neighborhood by a finite subcover. In particular a $C^1$ limiting position with the stated alignment and lower bound is admissible even when it is a homothety of speed $l$ on an open region carrying both signs of graph tests. More generally, essential oscillation of $S$ in operator norm strictly below $u-l$ on a neighborhood of each point of $D$ suffices. This follows from (1) by comparing a value with trace close to $2l$ and a value with largest eigenvalue close to $u$.

## Why a second-type patch requires no normal squares

Use the original separation on the signed peak tests with all linear spatial and material fields, now allowing squares only on $G$ in the sense above, including the tangential mirror squares. Work with an invariant separating probability $\tau$ if strict negativity is impossible. In particular it annihilates the material tests of arbitrary smooth $V(p,z)\in T_pM$, by averaging, even for fields supported in a single noninvariant patch.

Choose any nonnegative smooth $\chi$ compactly supported in a second-type patch. Test with
$$
             V(p,z)=\chi(p)P_j(p)^*(z-X_\delta(p)),
$$
where $P_j$ are smooth approximations to $P$ on this compact region and $X_\delta$ are smoothings of the position. One may insert a spatial cutoff equal to one on a neighborhood of the image. First fix $j$, then take $\delta$ small so terms involving the derivative of $\chi P_j^*$ cost $o(1)$, and let $j$ grow on a diagonal. The remaining signed material expression before the factor $-2$ is
$$
 \chi\sigma\{\langle P_jv,Av\rangle-\langle P_jv,dX_\delta v\rangle\}.
$$
It is bounded below on **all** tested slots by $\chi b-o(1)$ uniformly. Indeed convolving $dX$ in charts with nonnegative smooth kernels preserves the two quadratic bounds up to uniform $o(1)$ on compact subsets by continuity of $P,H_\pm$ and boundedness of $dX$. Partition derivatives in the smoothing contribute $o(1)$ by uniform approximation of $X$. Thus $\int\chi b\,d\tau=0$, so the strictly tested sign has zero mass throughout the patch. A countable cover by cutoff interiors suffices. No passage through a pointwise derivative of $X$ at a peak has been made.

## Equilibrium and realization

On $G$ the projected signed spatial tensor $T$ is positive semidefinite by the mirror theorem. On each second-type patch it has a single weak sign by what was just proved. Outside $D$ a single sign holds locally by closedness. To discuss these statements in space use the homeomorphism onto the compact image and ambient open neighborhoods. Thus the positive and negative matrix parts of $T$ are separately in equilibrium locally and hence globally. Indeed each is locally either zero or $\pm T$, and summing against a partition of unity cancels the derivatives of the partition. The radial test annihilates each part. Consequently $T=0$, and the material equilibrium is trace free, hence zero by the sphere theorem. The mixed moment $\int\sigma Av\otimes v\,d\tau$ with its material base is zero by the material tests in that theorem. There is no mass on the single-sign patches since $T=0$. On $G$, conditional upper and lower masses are equal, but the contraction of the mixed moment with $R$ is at least $u-l$ times the upper mass. This contradicts total mass one.

There is therefore a finite strictly improving choice of the linear fields and squares. All its square incidences are compact in $G$. Choose the two nested neighborhoods of these incidences with closures inside $G$ for the material smoothing theorem. Its proof from formula (2) onward uses alignment and the trace gap only on these neighborhoods, including the support of the auxiliary material field. The fluctuation estimate and attenuation there give exactly the same strict improvement. Outside these neighborhoods only the finite linear fields are needed, and on the transition of the auxiliary cutoff the loss is arbitrarily small as in that proof. If no squares occur use only the linear fields. The two-pass lemma now contradicts positive infimum. This proves the assertion without any bound on the number of peak directions.
