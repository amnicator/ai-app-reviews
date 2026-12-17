# Appendix

Every number here is produced by `final_project.ipynb`; section numbers refer to the notebook.

## A1. Data and sampling (Sections 2–4)

We collected every Google Play review of the five apps from 1 Aug to 21 Nov 2026 with the `google-play-scraper` package, dropping usernames at collection: 1,117,961 reviews. Claude, Perplexity and Meta AI were collected on 22 Nov; ChatGPT and Gemini, which receive thousands of reviews a day, on 3 Dec.

The analysis uses at most 3,000 reviews per app per week (153,756), so every app covers the same 17 weeks and no app or week dominates. Within an app-week the kept reviews are those with the smallest hash of their review ID, a random draw that is identical on any computer. Claude, Perplexity and Meta AI never reach the cap, so all their reviews are kept.

We kept English reviews of three or more words: 63,982 reviews, 18.8% of them 1–2 stars. The word filter removes short reviews such as "good app", which raises the 1–2 star share from 12.4% to 18.8%, so results describe reviews with some content.

## A2. Measuring complaints (Sections 5–6)

Each review gets a 0/1 flag for eight complaint types, from keyword lists matched as whole words. The lists went through three versions:
- v1 contained words that mostly appear in praise ("accurate", "understand").
- v2 replaced them with negated phrases ("not accurate") and added three categories suggested by the text models.
- v3, the main version, drops general insults ("useless", "stupid") from answer quality, because they measure how angry a review is rather than its topic.

**Precision.** To see how often a flag is right, 240 flagged reviews (30 per category) were labelled. Precision ranges from 57% (update regression) to 80% (answer quality, device assistant). With 30 labels per category, each 95% interval is about ±15 points wide, so the categories cannot be ranked by precision. An AI model (Claude) drafted the labels, and a team member then reviewed every row and corrected the ones judged wrong.

**Second reader.** The other team member labelled 48 of these reviews blind and agrees with the reviewed labels on 75% of them (Cohen's kappa 0.29). Six of those labels were corrected after the blind pass because the cost/limits rule had been read as price only (62% before). The labels are noisy, which is why the findings are also checked with label-free text models and on new reviews.

**Errors are not random.** Wrong cost/limits flags are mostly praise ("no limits", "worth the price"): only 12% of them are 1–2 star, against 62% for speed. Part of the gap between cost/limits and answer quality therefore comes from how cost words are used. Recall is not measured: 62% of 1–2 star reviews match no category.

## A3. What is associated with 1–2 star reviews (Section 9)

A linear probability model regresses the 1–2 star indicator on the eight flags, with app and month fixed effects and robust (HC1) standard errors. Each coefficient is the change in the probability of a 1–2 star review when a complaint is mentioned (Figure A1).

| Complaint | Change in P(1–2 stars) | Share of all 1–2 star reviews tied to it |
|---|---|---|
| Device assistant | +52.1 pp | 2.0% |
| Account access | +46.6 pp | 3.9% |
| Answer quality | +40.6 pp | 3.6% |
| Refusals | +37.8 pp | 0.9% |
| Speed/reliability | +36.4 pp | 5.7% |
| Update regression | +33.5 pp | 2.7% |
| Privacy | +30.6 pp | 0.5% |
| Cost/limits | +27.7 pp | 6.9% |

**H1 tests.** Cost/limits minus answer quality = −13.0 pp (p < 0.001); speed minus answer quality = −4.2 pp (p = 0.03). H1 predicted both differences would be positive.

**Robustness (Table A1 in the notebook).** Cost/limits is the weakest of the three H1 categories in every v2 and v3 specification:
- app-equal weights and helpful-vote weights;
- logit;
- standard errors clustered by app × week;
- duplicates removed;
- a review-length control;
- every review without the weekly cap (401,629 reviews);
- the 1–5 star outcome.

Speed is never significantly stronger than answer quality in a v2 or v3 specification, and the gap is not significant once tone or length is controlled; only v1, whose answer-quality words were mostly praise, puts speed ahead. The tone and length controls lower every coefficient by 3–11 points; they may be partly outcomes of the complaint, so we report them as checks, not as the main model.

**Do effects differ by app?** A robust Wald test rejects equal effects across apps (χ² = 184.4, p < 0.001; Figure A2). Interacting each complaint with a Claude indicator shows that an account complaint raises the 1–2 star probability 9.8 points more in Claude (p = 0.001). The cost/limits effect is no different in Claude (+0.3 pp, p = 0.88).

## A4. Claude compared with competitors (Section 9)

Share of 1–2 star reviews that mention each sub-topic, over the same weeks for every app:

| Sub-topic | Claude | Competitors | Ratio |
|---|---|---|---|
| Price, subscription, refund | 18.2% | 7.2% | 2.5 |
| Usage limits | 12.2% | 2.6% | 4.7 |
| Ban or suspension | 7.1% | 1.2% | 6.2 |
| Login or sign-in | 3.2% | 1.0% | 3.2 |

Developer reply rates: Claude 0%, ChatGPT 0%, Gemini 8.8%, Perplexity 8.9%, Meta AI 20.2%. ChatGPT also never replies and has the lowest 1–2 star share, so missing replies alone cannot explain Claude's ratings.

## A5. Predicting 1–2 star reviews (Sections 7–8)

Models were trained on 75% of reviews and scored on the held-out 25% (ROC curves: Figure 4 of the summary).

| Model | Held-out AUC |
|---|---|
| Keyword flags (logit) | 0.668 |
| Classification tree (flags + app) | 0.723 |
| Boosted trees (flags + app + length) | 0.763 |
| GloVe + LASSO | 0.879 |
| Neural network on GloVe | 0.898 |
| Random forest (TF-IDF) | 0.923 |
| TF-IDF + LASSO | 0.934 |
| Boosted trees (TF-IDF) | 0.937 |
| MiniLM sentence embeddings + LASSO | 0.939 |

MiniLM beats TF-IDF by 0.005 (bootstrap interval +0.002 to +0.009). We keep TF-IDF + LASSO because the gain is small, its weights are words a reader can check, and it runs in seconds. Removing rating words such as "stars" and "five" leaves the AUC at 0.934, so the model is not just reading back the star rating. SHAP values for the boosted trees rank review length as the strongest input, then the ChatGPT indicator, then speed and cost/limits (Figure A3).

**Using the predictor.** If a missed unhappy reviewer costs about three times a wasted reply, the cheapest cutoff is 0.2. At that cutoff the model flags 25.2% of reviews, 64% of flagged reviews are 1–2 star, and it catches 86% of all 1–2 star reviews.

## A6. Did model launches change ratings? (Sections 10–11)

For each of ten launches we compare the launching app with apps that had no launch within 14 days, two weeks before and after (difference-in-differences with app and day fixed effects). Dates come from Anthropic's, OpenAI's and Google's announcements, Perplexity's changelog and press coverage of Fable 5.1.

| Launch | Change in 1–2 star share | p | BH q |
|---|---|---|---|
| Claude Fable 5.1 (1 Sep) | −3.8 pp | 0.055 | 0.55 |
| Claude Opus 5.5 + higher limits (22 Sep) | −3.8 pp | 0.046 | 0.52 |
| Claude Fable 5.2 (9 Nov) | +3.7 pp | 0.079 | 0.69 |
| Perplexity Grok 4.6 (24 Aug) | +0.6 pp | 0.82 | 0.97 |
| Perplexity GPT-6.1 Sol + Opus 5.5 (5 Oct) | −3.2 pp | 0.29 | 0.85 |
| ChatGPT GPT-5.6 Luna default (6 Aug) | −0.3 pp | 0.87 | 0.97 |
| ChatGPT GPT-6 in Chat (7 Oct) | −2.2 pp | 0.13 | 0.72 |
| Gemini 4 Argon (13 Oct) | −6.6 pp | < 0.001 | 0.003 |
| Gemini Tasks (17 Nov) | +0.1 pp | 0.96 | 0.97 |
| ChatGPT GPT-6.2, Work/Codex only (17 Nov, falsification) | −1.6 pp | 0.45 | 0.92 |

The q-values correct for all 90 launch-and-outcome tests. Among the rating changes only Gemini 4 Argon passes (two device-assistant changes also pass; Figure A4), and its placebo, a fake launch 14 days earlier, gives +7.4 pp (p < 0.001): Gemini's share spiked in the weeks before and then fell back (Figure 3 of the summary), so we do not read it as a launch effect. ChatGPT's GPT-6 shows the same pattern. Answer-quality complaints did not fall after any launch (Figure A4). Few reviews name the new model (about 1%), and those that do mostly complain about access and limits.

Review volume, our demand proxy (A7), counted over every review, also moved after some launches. Relative to the control apps, Claude's rose about 33% after Opus 5.5 with higher limits, while ChatGPT's after GPT-6 and Gemini's after Gemini 4 Argon fell about 11% (all p < 0.001). Who chose to review changed, so the rating changes around these launches mix sentiment with a different set of reviewers.

The first design (Section 10) compared Claude with the four other apps over the whole window around 22 Sep and found −5.9 pp. But a placebo date four weeks earlier already gives −2.9 pp, and with a Claude-specific trend the block-bootstrap interval runs from −13.9 to +3.9 pp. Claude was improving before the launch, so the data cannot separate the launch from that trend (Figures A5 and A6).

## A7. Sentiment and demand (Section 11b)

The demand proxy is an app's weekly number of reviews, counted over every review. Across 70 app-weeks with app and week fixed effects, this week's 1–2 star share does not predict next week's review growth (coefficient 0.01, p = 0.99; bootstrap interval −1.6 to +2.3). Weeks with more cost/limits complaints are followed by faster growth (+3.0, p = 0.01), consistent with new users hitting free-plan limits.

Leaving a review is itself a choice. Unhappy users review more, and volume can fall because fewer people are angry rather than because fewer people use the app. So volume mixes demand with the urge to complain, and we read these results as correlations.

## A8. Check on new reviews (Section 12)

We collected reviews posted 22–30 Nov (accessed 1 Dec 2026), applied the same weekly cap, and scored the 8,579 that remain with nothing re-tuned. Every coefficient falls inside the new 95% intervals. Cost/limits is again below answer quality (−8.7 pp, p = 0.09) and speed again not above it (−7.4 pp, p = 0.17): the same direction, not significant on a sample one seventh the size. The TF-IDF model scores AUC 0.932.

## A9. Testing the recommendation (Section 9)

Claude's 1–2 star share is 28.4% in the reviews we analyse and 23.0% across all its ratings. Simulation gives 80% power at these sizes per group: 2,000 ratings for a 5-point drop, 8,000 for 2 points, 40,000 for 1 point. Claude receives about 95 English Play Store reviews a day, so waiting for public reviews would take 168 days for a 2-point effect. The in-app rating prompt, shown to both groups, collects ratings much faster.

## A10. Limits

- Associations, not causes. Unhappy users choose what to write about, and a complaint can follow from a low rating as much as cause it.
- The flags are noisy and miss many complaints. Noise pulls coefficients toward zero, but because the errors differ by category, the bias is not equal across them.
- Regression discontinuity and instrumental variables do not apply: the data have no threshold and no variable that moves complaints without moving ratings directly.
- Play Store reviewers are not a random sample of users, and Claude has far fewer reviews than ChatGPT or Gemini.

---
Figures (files in `writeup/figures/`):
- A1 `fig_coefficients.png`: change in P(1–2 stars) by complaint, with 95% intervals
- A2 `fig_effects_by_app.png`: the same effects estimated within each app
- A3 `fig_shap.png`: what drives the boosted-tree predictions
- A4 `fig_launch_heatmap.png`: change after each launch, by complaint
- A5 `fig_weekly_did.png`: weekly 1–2 star share, Claude vs control apps
- A6 `fig_event_study.png`: event study around 22 Sep, with 95% intervals
