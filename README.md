# Complete super-sample lensing covariance in the response approach

[1711.07467v3](https://arxiv.org/abs/1711.07467v3) · Review 0.1.0-rc1

**Partly reproduced.** The response equations require negative limiting growth terms for a falling spectrum. The text gives positive values.

**Limit:** The original implementation and its effect on the published covariance remain unknown. Our model comparison is illustrative.

## Checked scope

- The high-wavenumber signs in a lensing response · Asymptotic response identities and conditional comparisons of selected covariance terms
- Technical finding — not externally confirmed · review-2 · Equations 2.5 to 2.7 and following text

Not checked: Original response simulations, final survey covariance and parameter inference

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| review-1: Section 5 and Figure 2 — A reconstruction using the plotted kernels recovers a curved-to-flat ratio above one at a sky fraction of 0.35. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-2: Equations 2.5 to 2.7 and following text — For a negative logarithmic slope of the power spectrum, the printed positive constants cannot give the stated response limits. | source\_check | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-3: Numerical reconstruction — The original spectra and response interpolation are unavailable to this check. Different approximations change the ratio. | independent\_implementation | unresolved / inconclusive | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude carried out the first check. Codex checked the selected results separately before comparison. Recorded model settings and usage appear in PROVENANCE.json.

Tools: Claude (first review); Codex (independent check and critique); Python. Human involvement: The project owner selected the scope and reviewed the scientific outcome.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later, standard library only. Check the limiting identities and compare the stored spherical and flat covariance terms at one multipole. The full analysis and documentary observations are outside this replay.
