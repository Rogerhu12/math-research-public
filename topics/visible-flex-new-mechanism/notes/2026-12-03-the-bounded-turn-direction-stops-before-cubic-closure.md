# The first physical cubic direction of the bounded-turn material stops at its curvature gate

The official return of run **46996977084**, job **143878924615**, records a new direction and two finite material trials on the restored seven-piece bounded-turn material. The cubic functional decreases, but the larger trial fails its sampled necessary curvature condition before the cubic functional crosses zero. Neither the twofold correction nor the fifth obstruction was evaluated. This direction has not produced a common-metric closed family.

## What was actually restored and varied

The parent is the previously returned bounded-turn material, summary SHA-256 `29cad9530d5746b271ab69c001c25bc8a73dff8e685ccbbb74b1b23a59a1122c`, with its fine saved state `04e0f88b4c00b2d2aac8e2218df819a54e68ce18a3fb20f1270350728ad82388`. Its existing first root was not searched again. The complete new entry is git blob `6e26bb17e8739eaec6977d8b3c812fa22fa74a88`, configuration `4e5d0bd258f35c3ead61c75953fcc637f3461dbd`, and workflow `ad3467dca9656f6d49865ed6279caa6817124720`; the actual checkout was `c2539c272baec714827e79fd035a42f855b7220a`.

Two independent adjoint reads choose the same compact window at center .125, width .12. With the canonical cone length eliminated to preserve the first polar condition, their cubic derivatives are 662897.7133136826 and 662897.7133641599 per unit amplitude. Their cone-length derivatives are −.08530340881717396 and −.08530340881371037. The restored fine parent cubic is 519809.6144518717. These derivatives are floating evaluations on the restored material; they are not interval certificates.

## Finite trials and the actual stop

| Read | Amplitude | Cone length | Cubic functional | Sampled diameter | Sampled curvature | Product κD/10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| First finite trial | −.0007841475448962917 | .21716437120386173 | 519290.0964853606 | 2.174402039995997 | 4.003158410512826 | .8704475814246223 |
| Independent finer read at that amplitude | −.0007841475448962917 | .21716437114354248 | 519290.0865009083 | 2.1744020424787847 | 4.003158418918184 | .8704475842461841 |
| Larger trial | −.3207841475448963 | .24708529692143216 | 346962.2564466012 | 2.2925595794021683 | 5.5558199641521915 | 1.2737048280250918 |

The measured first finite slope is 662525.7834351121, relative difference .0005610668456831814 from the predicted derivative. The other held read at the same small amplitude gives cubic 519290.0084003874 and first residual −7.361102092318106e−7; the finer read gives first residual 9.851543580907673e−9. This is a fixed-amplitude diagnostic with numerical reconstruction of the eliminated cone coefficient. It does not establish the README's final same-parameter convergence requirement.

For the larger trial the cubic remains positive, while the sampled curvature–diameter product exceeds one. Thus the sampled geometric screen stops this direction. A product below one on the smaller trial does not prove reach: all curvature locations and short normal chords are still needed. The geometric numbers are floating reads rather than directed whole-surface bounds. The old oval-label lower bound printed by the script is conditional on reaching the required full solution; it is not a new material-displacement certificate.

The receipt explicitly records zero original root searches and zero nonlinear twofold root searches. The cubic crossing is null; actual twofold data, conditional fifth functional and fifth Robin coefficient are null. No failed cap evaluation is relabeled as a successful zero.

## Saved states and reproducibility

The first trial is 43719 bytes, SHA-256 `488152f328b194273c0d2d2a9bcb35fba7a39fc74136a2caec95c251857a68a9`. The finer independent small-amplitude state is 43722 bytes, `973eb5ebd1bd5ecdaed4c64e0a9d8125f4fd071b466ec9e20d4f423089d66182`; the other held state is 43731 bytes, `e33ee8602dc8fed06a9455c46b3bbcfeafe11c5a16de07d8b8f1ed96f08fcd19`. The larger failed geometric state is 43722 bytes, `2bdd997dd67bb595f759942d4fdc38db6e2fac93ad9beb4c09f33d9d281ca52b`.

The actual source SHA-256 is `0309b50bf2d3cf2448c7c3eade368d66a04b06d32ac066c519df1133b018b6c5`. The 13053-byte summary has SHA-256 `c1515f461d75d8f804ca03df9d74da4192df2834959cdb3d2a369d03f7ee6509`. Artifact **15672120242**, 173766 bytes, has ZIP SHA-256 `80adeae2c8eec012ba962afcd09ee7613ed7899afd39d384f308d6c05c1ccb55`.

The actual outer scientific entry, imports and output took **3570390447 ns**. Its internal measured part took **2420643471 ns** and is contained in that outer time. Artifact retrieval and setup are excluded; the two times are not additive. Root read the official result line, receipt and artifact metadata. The checkpoints can be used for a genuinely different constrained direction; the original root and this completed direction should not be repeated.
