# Arbitrarily many one-step prime endpoints in prime reincarnation

[Paper](PAPER.md) · [Numerical appendix](EXAMPLE.md) · [Certificate](certificate.json) · [Verifier](verify.py) · [Checksums](SHA256SUMS)

**Project maintainer** · Ranbaixin  
**Manuscript dated 16 December 2026**

For every positive integer $M$, infinitely many starting primes each have at least $M$ distinct prime endpoints at distance one in the process of [OEIS A401163](https://oeis.org/A401163). Each also starts continuum many nonterminating trajectories. The paper proves a stronger statement about tuples of primes and shared endpoints using the Maynard–Tao theorem for affine forms.

The appendix exhibits **1,024 distinct one-step prime endpoints** for the prime **35333333333333333333333333333**. This count is a lower bound. Whether every prime with a legal first step has a terminating trajectory is a separate question left unanswered here.

## Verification

Keep the files together. Run the following command in their directory with Python 3.9 or later and its standard library. No network access or package installation is needed.

```sh
python3 -IB verify.py
```

The checker refuses optimized mode. It checks the SHA-256 digest of the original certificate bytes, parses exact integers, reconstructs the splits and verifies the complete recursive primality certificates. Preserve the original file bytes, including line endings. Many values exceed the exact integer range of ordinary floating-point JSON readers.

Success gives exit code zero and one JSON object with the following fields among others.

| Field | Expected value | Meaning |
|---|---:|---|
| `distinct_prime_endpoints` | 1024 | Different certified primes in the supplied list |
| `depth` | 1 | Number of steps to each listed endpoint |
| `nodes` | 8612 | Certified primes including the base case 2 |
| `next_choices` | 84 | Specified second steps after the first composite output |

To check the files against the supplied manifest on a system with GNU Coreutils, run `sha256sum -c SHA256SUMS`. The [appendix](EXAMPLE.md) defines the certificate format and proves why the checks suffice. The general theorem and the infinite trajectories are proved in the text. The software verifies finite data only.

## Contributions and AI use

Ranbaixin maintains the project. OpenAI Codex was used for mathematical development, computational experiments, preparation and checking of certificates, and drafting and revising the exposition. The maintainer credit identifies the project role. The paper makes no claim of priority or numerical records. The problem and the external theorem used in the proof are credited in the [references](PAPER.md#references).
