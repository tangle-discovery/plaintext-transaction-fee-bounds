This summary is conditional on the publisher’s abstract.

No nontrivial **plaintext** transaction-fee mechanism can be simple to participate in for one slot, unbounded user values and arbitrarily many users. Tingyi Lin reports this impossibility even when each user may submit only one bid. A known prior and randomized allocation are within the scope of the question. [Lin, *Simple-to-Participate Transaction Fee Mechanisms for Scarce Block Space Need Encrypted Bids*, SSRN 7812458](https://doi.org/10.2139/ssrn.7812458)

For the model allowing multiple bids per user, Lin reports that the only feasible inclusion rule selects nobody, regardless of whether values are bounded. For the single-bid model with unbounded values, Lin bounds each user's inclusion probability by block capacity divided by the maximum number of users for which the mechanism is simple to participate in. A one-slot mechanism satisfying the requirement for every population size must therefore give each user probability zero. [Publisher-deposited abstract, 11 December 2026](https://api.crossref.org/works/10.2139/ssrn.7812458)

The cited question requires truthful user bidding, compliant miner behavior on-chain, and resistance to off-chain auctions together. With encrypted bids, Ganesh, Thomas and Weinberg had already given a positive one-slot result. [Original question and model comparison](proof.md)

The source check verified Lin's result statement in the publisher-deposited abstract. The SSRN full text was unavailable for an independent proof audit. [Source record](sources.md)

The underlying proof has not been audited here.
