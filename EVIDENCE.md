# The high-wavenumber signs in a lensing response | Evidence and limits

[Reviewed preprint 1711.07467v3](https://arxiv.org/abs/1711.07467v3) · [Journal record](https://doi.org/10.1088/1475-7516/2018/06/015) · [Source versions, input URLs and checksums](SOURCES.json)

Write n = d ln P / d ln k. The response limits require B₁ = n/3 and B_K = n. The positive constants 0.75 and 2.2 require positive slopes near 2.2. The sign issue is conditional on a declining P, distinct from dimensionless power. At multipole 637 and sky fraction 0.35 a reading of the plotted kernels gave 1.1115 to 1.1131 versus 1.1120. No initial proxy passed the nine-point comparison. In a subsequent reconstruction with an unshifted long mode and opposite constants, 56 of 57 ratios agreed within 0.01. At multipole 1921 and the same fraction, the printed signs increased the spherical diagonal term by 18.32 percent in our approximation. The unshifted flat term increased by 26.07 percent and their ratio fell by 6.14 percent. These comparisons do not identify the authors’ code or a change to the full covariance.

## Technical finding — not externally confirmed

For a negative logarithmic slope of the power spectrum, the printed positive constants cannot give the stated response limits.

## What the code checks

Check the limiting identities and compare the stored spherical and flat covariance terms at one multipole. Run `python3 reproduce.py` from the extracted directory. The script verifies [values.json](values.json) before use. Its success covers these calculations only. The saved summaries are derived from the review, so this is not an independent analysis of raw observations. Other comparisons are reported from the saved evidence.

[Decision rules](PROTOCOL.md) · [Recorded review resources](PROVENANCE.json)

The DOI identifies the journal article. Version equivalence and absence of corrections are not assumed. Original response simulations, final survey covariance and parameter inference remain outside the checked scope.
