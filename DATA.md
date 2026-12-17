# The data

Every file here is built from the data behind the final submission. Two changes make it safe to publish:

- **Scrambled IDs.** Each Google Play review ID is replaced by `review_key`, a random 12-character key. The same review has the same key in every file, so the files still join. The table that maps keys back to Google's IDs was never saved.
- **No review text.** The text of each review is left out. The keyword tags and word counts computed from it are kept.

Reviewer names and pictures were never collected.

**What the licenses cover.** The complaint tags, word counts, cleaning flags and hand labels are our work, shared under [CC BY 4.0](LICENSE-CC-BY-4.0). The fields that come from Google Play (`stars`, `date`, `app`, `version`, `thumbs_up` and `dev_replied`) are not ours to license and stay under Google Play's terms. Dates are calendar days (YYYY-MM-DD).

## `data/reviews.csv.gz`

Every Google Play review of ChatGPT, Claude, Gemini, Meta AI and Perplexity posted from August 1 to November 21, 2026. 1,117,961 rows, one per review, gzip-compressed.

| Column | Meaning |
|---|---|
| `review_key` | Scrambled review ID |
| `app` | ChatGPT, Claude, Gemini, Meta AI or Perplexity |
| `stars` | Star rating, 1 to 5 |
| `date` | Day the review was posted |
| `version` | App version the reviewer was using, when Google shows one |
| `thumbs_up` | How many people marked the review helpful |
| `dev_replied` | Whether the app maker replied |
| `n_words` | Number of words in the review (blank when the review has no text) |
| `cleaning` | What happened to the review: `kept`, or the first step that dropped it (`over weekly cap`, `no text`, `other alphabet`, `Hindi in Latin letters`, `under 3 words`) |
| `in_weekly_sample` | 1 if it is among the at most 3,000 reviews kept per app per week (153,756 reviews) |
| `in_analysis` | 1 if it survived cleaning (64,052 reviews). The models also drop 70 reviews that contain no word the GloVe word vectors know, so every model and regression uses 63,982 |
| `speed_reliability` … `device_assistant` | The eight complaint tags used in the analysis (1 if the review matches that keyword list): speed and reliability, cost and usage limits, privacy, wrong or poor answers, refusals, account access, a feature broken by an update, and the app's role as the phone's built-in assistant |
| `v2_…` | The same tags from the second keyword lists, used as a robustness check. The final lists differ only for `answer_quality`, which drops insults on their own |
| `v1_…` | The first keyword lists, five categories, kept to show how the lists changed |
| `generic_negative` | 1 if the review uses a generic negative word ("worst", "terrible", an insult). A control in the robustness checks, not a complaint type |

The weekly cap keeps the reviews with the lowest hash of their original ID in each app-week, so the sample is random but fixed.

## `data/fresh_reviews.csv`

63,400 reviews collected on December 1, 2026, after the analysis, almost all posted from November 22 to 30. They test every finding on reviews no model had seen. Same columns as above, without `in_weekly_sample` and `in_analysis`, plus:

| Column | Meaning |
|---|---|
| `already_in_main_window` | 1 for the 497 reviews that also appear in `reviews.csv.gz` |

## `data/validation_labeled.csv`

The 240 tagged reviews (30 per category) read by hand to check how often each keyword tag is right.

| Column | Meaning |
|---|---|
| `review_key` | Scrambled review ID |
| `category` | The tag being checked |
| `app`, `stars` | As above |
| `is_complaint` | 1 if the review really complains about that category, 0 otherwise |
| `labeled_by` | Who labeled it: drafted by Claude (Anthropic), each review read in full, then reviewed and corrected row by row by Devang Aggarwal |
| `matches_v3_term` | 1 if the review still matches the final keyword list (only differs for `answer_quality`) |

## `data/hand_labels/`

A blind second reading of 48 of the 240 validation reviews (6 per category), to measure how often two readers agree. Anthony labeled them without seeing the existing labels or the star ratings, and his labels were compared with the reviewed labels in `validation_labeled.csv`: they agree on 75% of reviews (Cohen's kappa 0.29).

- `hand_label_anthony.csv`: `review_key`, `row`, `category`, `app`, `is_complaint` and an optional `note`. Six labels were corrected after the blind pass because the cost and limits rule had been misread; the `note` column marks them.
- `disagreements_to_resolve.csv`: the 12 rows where the blind label (`anthony`) and the reviewed label (`devang_reviewed`) still differ.
