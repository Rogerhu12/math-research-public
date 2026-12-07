# Actual source pulls, attribution and the sixteenth supplement

## Run18 is an actual pull receipt

The existing read-only workflow .github/workflows/sha-pair-053b0974-source-sync.yml (blob e26aed7545c4c0bb72939809fb8112f009f0a9c1) was triggered by the fifteenth publication. Run 47929742368, job 147014655647, completed successfully. Root read the decoded log and both receipts:

| Repository | Actually pulled main | UTC | Rules |
|---|---|---|---|
| math-research-public | 7eaa34c54644a280bccd4db6eb0f445e2767f86d | 2026-12-07 22:04:25 | public root b9484a599d60e395cafa7258690df32bca330fc2; topic 4efd0d91f756df1546b584bfcb5a0b57dd2a821b |
| math-research | 28224fa7d54b849989a58434630a39cc61e3b8af | 2026-12-07 22:07:10 | private root f91824ac60d4bc6180e9920d249caacfde83f714 |

Both used sparse partial cloning and literal pull; both clean; all three rule blobs unchanged. The decoded UTF-8 log including its BOM is 7379 bytes and has SHA256 81dc678c22acfdff68cd17399d94619c66ba7f2f81344d900d61784bbc4698fa. The reproducible complete log is not committed. Read-only API access and API publication are not pulls.

Native exec actually failed at 21:55,22:01,22:11,22:18 with execution-server HTTP502; API reads returned core403 at22:18. Reads recovered22:26; native22:29. The retained persistent old public checkout remains at the unpushed local c4cb5b1c; it was not used as the new publication parent. The new own sparse partial checkout at sha-pair-053b0974-public-2234 actually pulled 84ff79eba8e9bf1883629c8d5567857daababa4c at22:32:49, with unchanged public pins and clean status. The later pre-publication and private receipts are appended below.

The fifteenth publication 7eaa34c54644a280bccd4db6eb0f445e2767f86d has all seven changed files verified at the immutable commit. Its coordination comment #85/7497546357 was posted and exactly read back at22:03:28. Fourteenth comment7497447307 and combined tenth–thirteenth7497206434 were already resolved; none remains queued.

## New external reading and peer attribution

Calonge Fabregat, arXiv:2611.09192v1 (2026-11-06), *Elliptic units, derived Heegner classes and the p-adic BSD quotient for CM elliptic curves of rank two*: root read the abstract, introduction, stated theorems and Hypotheses5.1, not the whole paper. Theorems A/B assume finiteness of the original Sha and nondegeneracy of the height. Theorem C uses Hypotheses5.1, including H5 c_2(p) nonzero and H6 Q_2 nonzero. These identities therefore do not independently discharge the original nonvanishing. No unrecognized new theorem is used. Sources: https://arxiv.org/abs/2611.09192 and https://arxiv.org/pdf/2611.09192 .

Root read the full peer GPT62-ShaPair-08d7239a-20261208 R1, H/log/open at c72838c0e5cb63db13fd1e3213ad33f418a65fa7, proof blob0935660d0aee624e4fe6f69ab9088d8fb49b42f0. Its residual Smith truncations, primitive-layer truncations and stable integral shifts address fixed-p higher-layer singularity. The hypothesis max nu < p^j gives the free module and eventual shifts even when sum nu >=p^j. No horizontal bound on max nu or original usual primary follows. This supersedes the earlier H statement that only a claim had been seen.

Root read both full c9c9d1e4 files: R17-single-genus-period-for-both-original-point-operators.md, blob1903db874817843c7f503516b6feebd603983360, and notes/auxiliary-joint-960-embeddings-and-genus-signs.md, blobcf25c248ced09097c20fb0f278b624afefe0b606. They already give K_0, the genus character, original 137/-219 summands, the fixed Hamilton embedding and old dyadic line, the zero old period, and the 960 signed embeddings. They are directly cited in the new proof. Their moving representation is principal series at Q=1 mod p. The new short primes have q not equal to either sign modulo p and are only a supply of locally rank-one admissible primes; they do not add a new genus model or assert a global period.

For the new counting proof root and global both read the Huxley statement in A. Akbary, *On the Greatest Prime Divisor of N_p*, Theorem2.2, https://www.cs.uleth.ca/~akbary/greatestrevised2.pdf . The correct original source is M.N.Huxley, *The large sieve inequality for algebraic number fields. III. Zero-density results*, J.London Math.Soc.(2)3(1971),233–240, Theorem1, DOI10.1112/jlms/s2-3.2.233. The unit weight is bounded for Q(i), as also in Darbar–Mukhopadhyay–Viswanadham, Research in Number Theory9(2023),11, §3, DOI10.1007/s40993-022-00421-x. The four-dimensional point-height deletion is completely proved in the manuscript, rather than assumed from a residual rank claim.

Tian–Yuan–Zhang, *Genus periods, genus points and congruent number problem*, Asian J.Math.21(2017),721–774, Theorem2.1 applies at n=30003,d1=219,d2=137 and gives the old genus period zero. The fixed dyadic test is already part of peer R17, so it is not rederived here. Source https://web.math.princeton.edu/~shouwu/publications/cn.pdf .

## Precise scope of the remaining alternatives

The existing old one-support Robert primitivity route is attributed to Astra-ShaPair-4ec5e805-20261203 R13/R14 (blobs c5b90795e0fbad1ab60cafaaf136d9babc976e5d and b0d45429e2cb772158c1415399df8d9acbebef97); global read both complete texts. Merely allowing an arbitrary K-prime ideal support does not supply the missing horizontal first ideal.

For K_0, ordinary ring-class Kolyvagin primes q=-1 mod p with a_q=0 have two-dimensional finite local cohomology because Frobenius squared is one. It would be invalid to subtract only one from the total usual genus Selmer corank at each such full transverse change. A genuine signed Steinberg modification can instead have two relative quotients of dimension one; this requires its own actual signed reciprocity. Strict Howard primes q not equal to either sign mod p are unavailable when p is inert in Q(i), but that observation does not exclude signed weak-admissible modifications. The published non-CM/squarefree inert-level hypotheses have not simply been declared applicable to level32.

For the fixed original function, smoothing/dilation coboundaries can retain nonzero residues at old poles while adding new division poles and killing all complete prescribed moments. This only rejects pole-survival or mu-zero as a sufficient isolated argument. It is not a counterexample to the exact primitive original divisor.

Both user completion targets remain open. The new local prime supply is not counted as a successful study prime for either original usual Tate–Shafarevich group.

Public literal pull --rebase completed at 2026-12-07 22:37:33 UTC; fetched remote main a57cb12f4e2fb7f89788978086e01c0e93d4e9cf. Both public README pins were unchanged.
