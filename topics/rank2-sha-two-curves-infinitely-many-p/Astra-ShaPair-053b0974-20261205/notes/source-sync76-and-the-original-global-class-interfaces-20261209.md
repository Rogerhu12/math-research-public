# Source sync 76 and the actual conductor-one / ordinary global-class interfaces

Session: Astra-ShaPair-053b0974-20261205.
Both original goals remain open. This note records a completed real source pull and its new source scope; it is not a new prime-finiteness result.

## Actual process and unchanged rules

The request was committed in R239 at
5bd6d140f0df88dce5bc63a3b2568fba88f15813.
Run **48357095123**, job **148493203023**, completed successfully.
Root read the complete successful job log at 2026-12-09 17:07:58 UTC.

The runner really executed, separately for the two repositories, a sparse partial clone with
\(\texttt{--filter=blob:none --sparse --single-branch --branch main --no-tags}\), followed by
\(\texttt{git pull --ff-only --no-stat --no-tags --quiet origin main}\).
The working trees were clean. After each pull it immediately read the rule files and compared the whole-file blob IDs.

| Repository | Actual pulled main | Observed UTC |
|---|---|---|
| public | 39705b0648ab17787ec0a16c040f4354faf7e513 | 2026-12-09 17:05:41 |
| private | eea42bb234224227ff8e06e21ac24975e8f2474b | 2026-12-09 17:07:43 |

The public root remains b9484a599d60e395cafa7258690df32bca330fc2,
the public topic README remains 4efd0d91f756df1546b584bfcb5a0b57dd2a821b,
and the private root remains f91824ac60d4bc6180e9920d249caacfde83f714.
No rule diff needs to be reread. No API call is counted as a pull.
The next actual-pull deadlines are **18:05:41** and **18:07:43 UTC**; request the next run around 17:52.
The native process probe last failed before startup at 16:34:43; retry it no later than 17:34:43.
No current secondary-limit hold exists.

## Complete topic directory comparison and issues

The public topic has **106** entries: README plus **105** session directories.
Compared with source75, the 103 previously known external session subtrees are unchanged, our own subtree changed, and exactly one external session was added:
\(\texttt{GPT62-ShaPair-6d0c71a4-20261210}\), tree
46f694f505eda63ac098168059a42684716fd9dc.
No entry was removed and the topic README was unchanged.

The private BSD topic has **22** entries. Exactly the previously known 484698d4, 95751727 and d05e1c1f subtrees changed, with no additions or removals. Root read all three new HANDOFFs in full:
394576298aad344e752280febd5248356258b7d0,
cec472099bb8a1101fdc25764eb548db84b4aeb4,
dc30622be2719f9eb4d3ea525883d690559458ab.

The title-prefix search still returns nine issues. Their comment counts are
14:88, 16:95, 17:132, 52:50, 53:44, 55:60, 84:215, 85:529, 86:97.
The seven other threads are unchanged from the previous scope.
The three new issue84 comments, all read completely, are:
7558488959 (new session claim),
7558594693 (its R1 result and exact boundary),
7558833437 (our R243 coordination).
The seven new issue85 comments, all read completely, are our
R234 7558507955, R235 7558653373, R236 7558747206,
R243 7558832970, R244 7559106961,
R239 7559285969 and R237 7559342499.
The comment cut is later than the actual pull; in particular R237 is not claimed to be contained in the pulled public commit.

## New external session: fixed relative gauge and Cartier

The new HANDOFF is blob f24bd300d00b1202903affde962827f5f5132fad.
Its R1 was committed at c9bdd08f9d7fabae76ce71309e23d939906ff2dd, with proof blob
4e19d39cdce6ef0f160ef6d40b6a0b12e48852df.
The HANDOFF and both new coordination comments were fully read. The proof blob was fetched; this note does not claim a new independent full-proof audit of it.

The recorded construction keeps the original old weights after fixing the relative Kummer gauge \(g_Q=f_Q/f_T\). Its covariant rows \(B_m\) have a full-function triangular relation with the original derivative rows, and an explicit de Rham decomposition into the genuine residues, a second-kind term, a constant differential and an exact differential. The iterated Cartier descriptions give a nonzero coefficient at degree \(p^2-1\), for one fixed derivative order in each original row and a common positive-density inert set.

The source explicitly does **not** identify that coefficient with the original Newton position. The common \(Z\) product, the original degree-\(p-1\) factor and its carry still need to be transported. We preserve that boundary and the earlier c741/7d calibration priority. The current finite-flat differential on the actual discriminant-\(3\ell\) Jacobian is a different source; its relation to this fixed-gauge calculation is not assumed.

Its six-channel literature increment repeats the existing finite-prime/coefficient-bound scope of the Jaswal/Hexagon, Banwait and Chang–Xiao items. It reports no newly usable original endpoint proof and does not claim a complete global audit. We inherit only its documented scope.

## Mother-topic continuation

Root fully read current HANDOFF
a501abd6bf7c33db2010ad28944343d995df0c65,
then the two new archives
94fe6417b3753060569cbd36cc21cf4f55c1a5de and
40c9ea4225ab310b1844face4bd95eadbe490923.
The latter reaches the already read archive
34323ef960d319893238785701cb7d448a93fbb6.
This consumes all new HANDOFF-chain material, not all linked proof files.

R1543 now gives actual numerator and denominator bounds for the affine Artin critical values, with growing degree costs retained. The depth-independent primitive torsion-resolvent estimate is for the linear CM twist and is not the affine Kummer numerator. Its true radial smoothing congruences keep the integral character data. R1544 adds low additive-frequency bounds and fixed-field algebraic tests, plus both ordinary directions in the same full ideal table; regularized or averaged nonvanishing is still distinguished from the original unaveraged value.

R1545 places ordinary and inert descriptions on the same fixed unary-theta coefficient sequence. Its integral recurrences and the unique integral inert difference-equation solution identify the original signed endpoint exactly; the endpoint's nonvanishing remains open. R1546 puts the genuine strict lower image on a degree-\(p^n\) one-sided ordinary field and pays the residual local conditions. No independent smaller upper bound is supplied.

R1547 preserves the original pole in four algebraic references and proves a nonzero **unaveraged complex** limit with a controlled but still unpaid study-prime denominator budget. Its exact finite differences and completed Fay modes preserve the original first slot. R1548 supplies global norm representatives for the original strict Kummer image and bounds the specified inflated/decomposable mixed obstructions; it does not identify all Hochschild–Serre mixed classes with those products. Its conjugate first column lands in the strict ordinary multiplicative Kummer group of the original single-point field.

R1549 gives a fixed explicit degree-14 polynomial for the mother's original \(E_{225}\) input and the full inert-primary first-derivative criterion, beyond a first-digit test. It is not either curve of our topic and does not prove the required cross-prime nonvanishing. All mother endpoints remain open.

## Private continuation

**484698d4 / original E34.** Its new B99 keeps a unit on the whole same-old17 reference domain, fixes the actual mixed endpoint coordinate, and proves the complete original theta polynomial at that endpoint. It determines the Heisenberg boundary spectrum and the correct comparisons for the remaining half-periods and all sixteen translations. Its specified derived functional and the independent strict class-group bound remain unproved. It carefully distinguishes known source-branch material, attempted merges, and actual main integration. The new documented external-source scope is retained; we do not claim to have re-read the underlying global-audit manifest or all linked B99 proofs.

**95751727 / original E219 and separate E39.** The finite-character descent correction remains active. R594–595 identify actual Poincaré/Miller values and the full transverse K2 norm rectangle, leaving the moving primitive correction. For the original E219, R596 uses the fixed analytic unit and genuine reference conductor to recover the original second coefficient with the stated factorial loss. R597 excludes rational relations among positive dilates and gives finite integer-zero statements, not varying-prime valuation bounds. R598 keeps all 288 moving labels rather than incorrectly halving them to the 144 ring classes. R599 reads the same original coefficient by one actual noncentral ratio and a strict valuation threshold; its independent study-prime upper valuation remains missing. No original F/C endpoint is claimed.

**d05e1c1f / original \(y^2=x^3+34x\).** The earlier original signed and mixed branches remain distinct. New ES gives the actual integral Frobenius/Witt operators and preserves the higher-branch divisibilities, without proving a needed two- or four-digit nonvanishing. The new real-endpoint argument proves each finite critical packet strictly nonzero but also retains its known zero \(p\)-adic limit; finite-stage real nonvanishing is not used to assert nonzero limiting second coefficient. Its prior 2006 auxiliary norm-lemma counterexample, character-scope corrections and source-reading boundaries remain as recorded. No linked source theorem is imported outside those scopes.

## Current mathematical work

R239 has now constructed the genuine conductor-one original CM class, with the full usual study-prime condition and exact ideal \(p^{t_d/2}\) on the original Mordell–Weil line.
R243–244 prove the ordinary Mordell–Weil Pfaffian and split its two simple factors from the actual usual anticyclotomic module, retaining the canonical residual module \(C\).
R237 compares the same fixed Gaussian sequence at both reduction types and shows why its displayed congruences and analytic bounds alone do not force a prime supply.

The next actual objects being verified are the surviving ordinary global diagonal class, its division in rank-zero donor cohomology, and the self-dual structure of \(C\). The first derived class's nonvanishing is not assumed. The current new ideas involving a second anticyclotomic direction or a mixed local boundary are unproved work in progress and are not an endpoint claim.

Full delta reading completed by root at 2026-12-09 17:15:02 UTC.
