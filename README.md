# What 64,000 reviews say the Claude app team should fix first

**Anthony Martinez and Devang Aggarwal** · Data and Decisions (MGMT 402), UCLA Anderson, Fall 2026

Imagine you lead product for Anthropic's Claude mobile app, with one quarter to improve how its users rate it. We analyzed 63,982 written Google Play reviews of five AI assistant apps (ChatGPT, Claude, Gemini, Meta AI and Perplexity), posted from August 1 to November 21, 2026, to find what drives 1–2 star ratings and what to fix first.

**Interactive version:** [anthonyjmartinez.com/work/app-reviews](https://anthonyjmartinez.com/work/app-reviews/), where you can rerun the main model under other settings, compare any app with the rest, step through each model launch and set your own cutoff for replying to reviews.

## What we found

1. **A wrong answer hurts a rating more than a price complaint does, but price complaints are far more common.** A review that mentions cost or usage limits is 28 percentage points more likely to be 1–2 stars; one that mentions wrong answers, 41 points. Yet cost and limits come up so often that they are tied to more 1–2 star reviews than any other complaint.
2. **Claude's problem is access, not answers.** Claude's unhappy reviewers mention usage limits about five times as often as other apps' reviewers, and bans about six times as often. Claude replied to none of its reviews in this period.
3. **No model launch clearly moved ratings.** Across ten launches, the one change that passed a correction for running 90 tests failed its placebo check.
4. **A text model can pick which reviews to answer.** It scores 0.934 AUC on reviews it never saw while being built, and 0.932 on reviews posted afterward.

**What we recommend:** make limits and plan terms clear before people hit them, give banned users a working way back, reply to account complaints, and A/B test the limits change before rolling it out (a 2-point drop needs about 8,000 ratings per group).

![How strongly each complaint is tied to a 1–2 star rating, and how common it is](images/strength.png)

![What Claude's 1–2 star reviewers mention, against the other four apps](images/mix.png)

These are associations, not proof of cause, and people who write reviews are not all users. The full limits are in the write-up.

<details>
<summary><b>The data, and how we cleaned it</b></summary>

We collected every Google Play review of the five apps posted from August 1 to November 21, 2026: 1,117,961 reviews. So that ChatGPT and Gemini, which get the most reviews, would not drown out the rest, we kept at most 3,000 reviews per app each week (153,756). We then dropped reviews written in other alphabets, reviews in Hindi typed in the Latin alphabet, and reviews under three words, which left 64,052. The models drop 70 more reviews that contain no word the text models know, so every model and regression uses the same 63,982.

Very short reviews are mostly praise, so the reviews we kept are more negative than the store as a whole: 18.8% give 1–2 stars.

![How many reviews each cleaning step kept](images/funnel.png)

</details>

<details>
<summary><b>How we measured each complaint</b></summary>

We tagged eight kinds of complaint by searching each review for a list of keywords: speed and reliability, cost and usage limits, privacy, wrong or poor answers, refusals, account access, a feature broken by an update, and the app's role as the phone's built-in assistant. To see how often the tags were right, we read 240 tagged reviews by hand (57–80% correct, depending on the tag). A second reader then labeled 48 of them blind and agreed on 75%, so the tags are useful but noisy, which is why every finding is also checked with text models that use no tags.

We then used a linear probability model, a regression whose coefficients read directly as percentage-point changes, with app and month fixed effects, which means each review is compared only with reviews of the same app in the same month. A logit model, robust and clustered standard errors and a review-length control all keep cost and limits as the weakest of the eight signals.

</details>

<details>
<summary><b>Inside Claude's cost and account complaints</b></summary>

Splitting the two complaint types Claude stands out on shows where the gap comes from. "Times as common" divides Claude's share by the other apps' share.

![Bans, usage limits, login and price complaints in Claude's 1–2 star reviews, against the other four apps](images/sub.png)

</details>

<details>
<summary><b>Did model launches move ratings?</b></summary>

For ten launches, we compared each app's share of 1–2 star reviews in the 14 days before and after, minus the change in apps that had no launch of their own over the same days (a difference-in-differences comparison). With 90 comparisons, a few will look real by luck, so we corrected for multiple testing and ran a placebo check at a fake launch date. Only one change survived the correction, and it failed the placebo check.

![Change in the 1–2 star share after each launch, with likely range](images/forest.png)

![Weekly share of written reviews rated 1–2 stars, by app](images/time.png)

</details>

<details>
<summary><b>Predicting unhappy reviewers from the text</b></summary>

The best model counts the words in each review, gives more weight to words that are rare overall (TF-IDF, short for term frequency–inverse document frequency) and fits a LASSO regression, which keeps only the words that help. We also tried classification trees, random forests, boosted trees, a neural network, GloVe word vectors and MiniLM sentence embeddings; none beat it by more than 0.005 AUC.

AUC, short for area under the curve, is the chance that the model scores a random unhappy reviewer above a random happy one: 0.5 is a coin flip and 1 is perfect. The model scores 0.934 on held-out reviews (also known as out-of-sample data) and 0.932 on 63,400 reviews posted after we finished, with every model frozen. At a cutoff of 0.2 it flags 25% of reviews and catches 86% of the 1–2 star ones.

![ROC curve of the text model](images/roc.png)

</details>

<details>
<summary><b>How big a test the fix needs</b></summary>

We simulated an A/B test 4,000 times at each sample size, starting from Claude's 28.4% share of 1–2 star reviews. Detecting a 2-point drop with 80% power takes about 8,000 ratings per group.

![Chance of detecting a change, by number of ratings per group](images/power.png)

</details>

<details>
<summary><b>What's in this repo</b></summary>

| Path | What it is |
|---|---|
| `analysis/final_project.ipynb` | The full analysis as submitted, with its outputs, from raw reviews to every number in the write-up |
| `writeup/DD_final_project_writeup.pdf` | The executive summary and appendix with figures, as submitted |
| `writeup/` | The two drafts in Markdown, their figures, and the script that builds the PDF |
| `data/` | The review data with scrambled IDs and no review text. See [DATA.md](DATA.md) |
| `images/` | The charts in this README, drawn from the interactive page |

</details>

<details>
<summary><b>Privacy, and why the notebook won't rerun from this repo</b></summary>

Google Play shows each reviewer's name and picture next to their review. We never kept names or pictures, and this public version goes further: each Google review ID is replaced by a random 12-character key, and the review text is left out. The same review has the same key in every file, so the files still join. The table of original IDs was never saved.

The notebook reads the review text, so it can't be rerun from these files. Its saved outputs show every result. Reviews quoted in the original notebook's outputs were removed, and one quote in its notes was paraphrased. To rebuild the data, the notebook's first sections show how the reviews were collected with [`google-play-scraper`](https://github.com/JoMingyu/google-play-scraper); new downloads return newer reviews, so counts will differ.

</details>

<details>
<summary><b>Credits</b></summary>

Anthony Martinez and Devang Aggarwal designed and wrote the analysis together. Independent work, as part of UCLA Anderson's MBA curriculum. Claude (Anthropic) drafted the first pass of the 240 validation labels, which Devang Aggarwal reviewed and corrected row by row, and helped build the interactive page. The client is hypothetical: this work is not affiliated with or endorsed by Anthropic, Google or any app maker.

</details>

<details>
<summary><b>License</b></summary>

- **Code** (the code in `analysis/final_project.ipynb` and `writeup/build_pdf.py`): [MIT](LICENSE).
- **Everything else** we made (the write-up, README, data guide, charts, notebook text and figures, and the complaint tags and hand labels in `data/`): [CC BY 4.0](LICENSE-CC-BY-4.0). You can share and adapt it if you credit Anthony Martinez and Devang Aggarwal.
- **Not covered:** the fields that come from Google Play (star ratings, dates, app names and versions, helpful votes, and whether the developer replied) stay under Google Play's terms. See [DATA.md](DATA.md).

</details>
