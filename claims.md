---
kind: check
---

# Claim scopes

| Statement | Capacity and population | Values and strategy space | Evidence |
|---|---|---|---|
| Every genuine user's inclusion probability is zero almost surely. | One slot, one mechanism for every finite number of users | Unbounded support in the GTW setting, randomized plaintext mechanisms allowed, single bid per user. All three simplicity requirements. | [Application of Lin's bound](proof.md) |
| Each user's inclusion probability is at most $K/N$. | Fixed finite capacity $K$, mechanism simple for populations up to $N$ | Unbounded values, plaintext, single bid. This is an upper bound even at a smaller population. | [Lin's abstract](https://api.crossref.org/works/10.2139/ssrn.7812458) |
| With multiple submissions allowed per user, only empty allocation survives. | Finite capacity, arbitrary finite population | Bounded or unbounded values, plaintext. The user may deviate to several bids. | [Lin's preprint](https://doi.org/10.2139/ssrn.7812458) |
| GTW give a randomized bounded-support position auction. | One slot, arbitrary finite population | Bounded smooth regular prior, position-auction construction and user payment identity in GTW §6.3 | [Theorem 6.13 and Example 6.14](https://arxiv.org/html/2512.02354v1#S6.SS3) |
| With encrypted bids, a reserve-price second-price auction can be simple to participate in. | One slot, arbitrary finite population | Regular i.i.d. prior with a monopoly reserve, including unbounded examples. Miner decides on submissions before decryption. | [GTW, Theorem 5.6](https://arxiv.org/pdf/2410.07566v1.pdf#page=23) |

All value-domain claims above concern the stated distributions. No row is inferred from a finite set of value levels. The arbitrary-population impossibility implies zero expected inclusion welfare on instances with finite, positive expected optimal welfare. No optimal allocation rule for a bounded population is claimed.
