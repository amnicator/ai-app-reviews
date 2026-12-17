# Why do users give AI assistant apps 1–2 stars, and what should the Claude app team fix first?

Anthony Martinez and Devang Aggarwal · MGMT 402 Data and Decisions · Fall 2026

**Decision.** The product team for the Claude consumer app (a hypothetical client) has one quarter to reduce 1–2 star reviews. The options: answer quality, speed and reliability, pricing and usage limits, or account access. We expected (H1) speed and cost complaints to hurt ratings more than answer-quality complaints, with a different mix by app.

**Data.** Every Google Play review of Claude, ChatGPT, Gemini, Perplexity and Meta AI from 1 Aug to 21 Nov 2026 (1.1 million). We drew at most 3,000 per app per week so every app covers the same weeks, and kept 63,982 English reviews of three or more words; 18.8% give 1–2 stars.

**Methods.** Keyword lists tag eight complaint types (57–80% correct on 240 checked reviews). A linear probability model with app and month fixed effects measures how much more often reviews that mention each complaint are 1–2 stars, in percentage points that compare directly across complaints (a logit agrees). Text models (TF-IDF with LASSO, trees, boosting, a neural network, sentence embeddings) test what the tags miss and score unrated feedback. Difference-in-differences tests ten model launches against apps without one; no threshold or instrument exists for RD or IV.

**1. H1 is not supported.** Reviews that mention a complaint are 28 to 52 points more likely to be 1–2 stars. Cost/limits is the weakest signal (+28), 13 points below answer quality (+41); speed is 4 below (Figure 1). Cost stays weakest in every robustness check except our discarded first dictionary, where it ties. The second part of H1 holds: the effects differ by app (Wald test, p < 0.001).

**2. Cost/limits still matters most, because it is common.** It is tied to 6.9% of all 1–2 star reviews, more than any other complaint. In Claude's reviews, cost/limits and account access together are tied to about 23%, against 3% for answer quality.

**3. Claude's problem is access, not answers.** Claude's unhappy reviewers mention usage limits 4.7 times as often as competitors', bans 6.2 times and login problems 3.2 times (Figure 2). An account complaint goes with a 1–2 star chance 9.8 points higher in Claude than in other apps. Claude replies to no reviews; Meta AI replies to 20%.

**4. Launches did not credibly move ratings.** Across ten launches, the only rating change that survives correction for 90 tests (Gemini 4 Argon) fails its placebo test: Gemini's share had spiked just before. Answer-quality complaints did not fall after any launch (Figure 3). Sentiment does not predict next week's review volume (our demand proxy), though more cost complaints precede faster growth, as when new users hit free-plan limits.

**Prediction.** TF-IDF with LASSO ranks a random 1–2 star review above a random 3–5 star one 93% of the time (AUC 0.934; Figure 4), and 0.932 on later reviews.

**Recommendation.**
1. Fix limits and accounts: a usage meter, a warning before a limit, and a clear appeal path for suspended accounts.
2. Reply to reviews the model flags. At a cutoff of 0.2 it flags 25% of reviews and catches 86% of 1–2 star ones.
3. A/B test the fix through the in-app rating prompt: a 2-point drop needs about 8,000 ratings per group.

**Limits.** Associations, not causes; people who choose to review are not all users. The tags miss 62% of 1–2 star reviews, and a second reader agreed with 75% of the check labels.

---
Figures (files in `writeup/figures/`):
1. `fig_strength_vs_size.png`: how much more often reviews with each complaint are 1–2 stars, and its share of all 1–2 star reviews
2. `fig_complaints_by_app.png`: what 1–2 star reviews complain about, by app
3. `fig_launch_timeline.png`: weekly 1–2 star share for all five apps with each launch marked
4. `fig_roc.png`: how well each model separates 1–2 star reviews (held out)
