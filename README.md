# Updates for the SDS table, December 2026

From A. J. Johnson (Addison), with thanks for the table and for considering these rows.

Everything here is offered for you to use, change or leave out as you see fit. The table
is yours. These files are kept on this separate branch of our fork, so nothing is added to
your repository.

## What is where

| File | Where | What it is |
|---|---|---|
| `sds.json` | [pull request #1](https://github.com/dmgordo/signed-difference-sets/pull/1) | Your v2.0 file with the changes below. Every other row is byte for byte as in v2.0. |
| `first-public-sources.csv` | this branch | One line per changed row: the first public source we found, with its date and reference. |
| `combine.py` | this branch | An optional script for combining these rows with a newer version of the table (see below). |
| `README.md` | this branch | This page. |

Changes from v2.0:

| Change | Rows |
|---|---|
| Open to Yes | 701 |
| Open to All | 24 |
| Yes to All | 112 |
| Open to No | 20,776 (17,569 of them with Lean proofs) |

The results were found with AI tools and computer searches. No mathematician has checked
them yet, so corrections of any kind are very welcome.

## A few ways to use it

Any of these works, and you are of course free to do something else entirely.

1. **Take everything.** Merge the pull request as it is.
2. **Take the sets only, without the No rows.** The `sds.json` in the previous commit of the
   pull request has the Yes and All changes only:
   `git checkout 196d317 -- sds.json`, or download
   https://github.com/dolphin-droid/signed-difference-sets-ADDJ/raw/196d317/sds.json
3. **Add these rows to a newer copy of your table.** If you have already added results from
   others, `combine.py` copies your file and changes only the rows it can change safely.
   Here `sds.json` is the file from the pull request:

   ```
   python combine.py your-sds.json sds.json combined.json
   python combine.py your-sds.json sds.json combined.json --sets-only
   ```

   It never changes either input. It prints how many rows changed and lists anything it
   left alone for you to decide.
4. **Pick rows by hand.** The CSV lists every changed row, so any subset is easy to find.

## Reading the comments

Comments follow the style of your table, with our method first:

| Example row | Comment |
|---|---|
| SDS(45,37,1,[3,15]) | Orbit search; first public solverz 2026; A. J. Johnson |
| SDS(39,30,3,[39]) | Orbit search; A. J. Johnson 2026 |
| SDS(5,4,-1,[5]) | Paley; All: Character search, A. J. Johnson |
| SDS(27,25,16,[3,9]) | Quotient search; first public Arevalo 2026; A. J. Johnson; Lean |

- "first public ..." names the earliest public source we found for the row, with its year.
  When someone else was first, they are named first. The CSV gives one source per row.
- "All: ..." on a Yes row that became All says how the list of sets was shown to be complete.
- "Lean" means the row has a Lean proof in our dataset.
- "see CSV" means the method is best described by the source named in the CSV.

We tried to be generous with credit. The source list is surely not complete, and if you know
of an earlier source for any row, it should take precedence.

## How combine.py treats each case

These are only the choices the script makes, written down so its output is easy to check.
They are suggestions, and you may well prefer to handle some cases differently.

| Your table | This update | What the script does |
|---|---|---|
| Open | Yes, All or No | Takes the update (with `--sets-only`, No rows are skipped). |
| Yes | All | Takes the update, but only if every set already in your row is in it. |
| Yes, All or No | Open | Leaves your row. |
| All | Yes | Leaves your row. |
| Yes or All | No | Leaves your row and lists it. A set that passes your check would mean our No is wrong, and we would want to know. |
| No | Yes or All | Leaves your row and lists it for you to look at. |

## Checking a row

With your own code and the `sds.json` from the pull request:

```
from sds_code import get_status, get_comment, num_sets, print_set
D = "SDS(45,37,1,[3,15])"
print(get_status(D), get_comment(D), num_sets(D))
print_set(D, 0)
```

## File fingerprints (SHA-256)

- `sds.json` in the latest commit of the pull request (with the No rows):
  `0cef1dbbf27d9342fffc37e870577d76942d1447aebea73f9b5952c5805fe683`
- `sds.json` in commit 196d317 (sets only):
  `aae2d085bc31b52ab5ecf969434e38f6dba36a12f59085f35e91c43c168c7d37`

## Later results

If it would help, we are happy to send later results the same way: a small pull request
against whatever version you post next, changing only the rows decided since then, with
its own dated folder. Please say if you would prefer a different format, timing or
nothing at all; whatever is easiest for you is what we would like to do.
