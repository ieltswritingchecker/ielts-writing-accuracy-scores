# IELTS Writing accuracy scores: four tools on 73 official responses

[简体中文](README.zh-CN.md)

This data set shows how closely four tools match official IELTS Writing scores. The tools are IELTS Writing Checker, ChatGPT, Engnovate and Writing9. It has one row for each of 73 responses with a published official score.

[IELTS Writing Checker](https://ieltswritingchecker.org/) publishes this data set, and it is one of the four tools tested. We share every score so you can check our results yourself. The full method is in our [accuracy study](https://ieltswritingchecker.org/blog/ielts-writing-checker-accuracy-study).

## Results

| Tool | Average error | Within 0.5 | Within 1 | Average gap |
| --- | --- | --- | --- | --- |
| IELTS Writing Checker | 0.49 | 79.0% (173 of 219) | 90.0% (197 of 219) | -0.14 |
| ChatGPT | 0.69 | 61.6% (45 of 73) | 84.9% (62 of 73) | -0.58 |
| Engnovate | 0.90 | 38.4% (28 of 73) | 78.1% (57 of 73) | -0.84 |
| Writing9 | 1.62 | 24.7% (18 of 73) | 41.1% (30 of 73) | -1.44 |

- **Average error** is the average distance from the official score, in bands. Lower is better.
- **Within 0.5** and **Within 1** show how many scores were that close to the official score.
- **Average gap** is the tool's score minus the official score. Below zero means the tool scored too low on average.
- IELTS Writing Checker scored each response three times, so it has 219 scores.

Results by task and by source are in [`results/results.md`](results/results.md).

## Check the results yourself

You need Python 3 and nothing else.

```bash
python3 scripts/compute_results.py
```

The script reads the score file and writes `results/results.md` again.

## Files

| File | What it is |
| --- | --- |
| `data/ielts-writing-checker-accuracy-scores-2026-12-16.csv` | One row per response, with all scores |
| `scripts/compute_results.py` | Works out every figure above |
| `results/results.md` | What the script writes |

## Columns in the score file

| Column | Meaning |
| --- | --- |
| `id` | Row number, from 1 to 73 |
| `source` | The publication with the response and its official score |
| `where_to_find` | Where the response is in that publication |
| `source_url` | Official download link, if there is one |
| `module` | Academic or General Training |
| `task` | Task 1 or Task 2 |
| `official_score` | The published official score for the response |
| `ielts_writing_checker_1`, `_2`, `_3` | The three scores from IELTS Writing Checker |
| `chatgpt`, `engnovate`, `writing9` | One score from each of these tools |
| `writing9_shown` | The Writing9 score as shown on its site |

## Where the 73 responses come from

| Source | Responses |
| --- | --- |
| IELTS website samples | 27 |
| Official IELTS Practice Materials 1 and 2 | 20 |
| Cambridge IELTS 18–20 | 26 |

The responses belong to their publishers, so they are not in this data set. Use `source` and `where_to_find` to find each one.

## How we tested

- Every tool got the same tasks and responses. No tool was given the official score.
- We added the chart to Academic Task 1 if the tool accepts images. Writing9 does not accept them.
- The IELTS Writing Checker and ChatGPT scores are from our December 2026 test. The Engnovate and Writing9 scores are from July 2026.
- “ChatGPT” means the default fast version that ordinary users had in December 2026.
- We recorded the Engnovate and Writing9 scores by hand, in the order of the source materials.
- The lowest score Writing9 shows is “<4”. We count it as 3.5.

## Limits

- We finished our new scoring method after we had seen test results on these 73 responses. So our figures may be a little better here than on new essays.
- 73 responses is a small set. Small differences between tools may be chance.
- ChatGPT, Engnovate and Writing9 scored each response only once. A second try can give a different score.
- The tools may have changed since we tested them.
- The four tools give estimates. Their scores are not official IELTS results.

## Updates

- **December 2026:** first version. A new test will get a new dated file, and this one will stay.

## Licence

You are free to use the data and this text under [CC BY 4.0](LICENSE-DATA). Please credit IELTS Writing Checker and link to the [accuracy study](https://ieltswritingchecker.org/blog/ielts-writing-checker-accuracy-study). The script is under the [MIT licence](LICENSE-CODE).

Found a mistake? Write to info@ieltswritingchecker.org.
