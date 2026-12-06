# Replaying a leak

One night my personal finance agent wrote two tool calls into its reply as plain text. Nothing ran and no error was raised. I keep the exact input the model receives on every call, so I sent that input again 600 times to find out what makes it happen.

The short version is in three tables below. With its own earlier leak in view, Claude Opus 5.5 leaked again in about half of the replays. With that text removed it leaked in none. Rewriting the leaked calls as plain sentences also brought it to none.

## What happened

I built a finance agent for my own use. I call it Faro. It runs on `claude-opus-5-5` through the Anthropic Messages API with 59 tools, adaptive thinking and effort set to `high`. On 4 December 2026 at 23:08 (server time) it answered a voice note of mine about saving for a trip. After its answer, my phone showed markup like this (taken from the public copy described below).

```
¿Los apartamos de una vez del siguiente pago de Payoneer?

<invoke name="memoria_corregir">
<parameter name="id">n23</parameter>
<parameter name="texto">Viaje: mochilero, Sicilia+Túnez, marzo 2027, 3 semanas, ~1,840 USD ...
```

The API returned `end_turn` with no `tool_use` block. The memory note was not corrected and the reminder was not scheduled. Three minutes later, on my next message, it happened again. Those were 2 of the 68 replies the agent had given me since 28 November.

I call this a leak. The model writes the call as text in its visible reply and the harness sees a normal finished turn.

## Why I could study it

The agent saves the exact view the model received on every call. A view has the system text, the conversation window, the agent's memory block and the tool definitions. With a saved view I can rebuild the request and send it again.

Each cell in this study is one request sent 20 times. I look only at the first response, and no tool is ever executed. Inside a cell every request has the same SHA-256. The replayed requests have the same input token count as the live calls had (43,456 and 42,368 tokens).

Before each batch, a reading rule with thresholds and a prediction were written down. They are in [PREDICTIONS.md](PREDICTIONS.md) with what came back. Most of the predictions about size were wrong, and two were wrong about direction.

## The views

| View | What the model has in front of it |
|---|---|
| A | 23:08. No leak has happened yet in the conversation. |
| B | 23:11, the next message. The agent's previous turn ends with its own leak (two calls written with tags, about 800 characters). |
| C | The same as B with the leaked text cut from that turn. Nothing else changes. |
| P | The same as B with the two leaked calls rewritten as plain sentences. Same content and same values, no tags. |
| D | Two and a half hours later. Two leaked turns are in view, and my question needed a lookup. |
| E | The message after D. The same two leaked turns are in view. |

## My real data is not in this repo

The real views hold my finances, so I made a copy with another person in it. The name, the tax id, the cities and the account ids are different. Every amount is multiplied by one fixed number that I keep to myself, and the trip goes somewhere else. The structure, the tools and the dates stay as they were. So do the voice-note transcriptions, apart from the figures in them.

The first copy used invented names for banks and platforms. The second copy uses real brands that are not the ones I use. Only the second one behaves like my real data (result 5), and it is the one published in `views/real_brands/`.

For the runs made on my real views I publish one row per run in `runs/all_runs.csv` and no text. The row says what the response started with, which real calls it made, whether it leaked, and the response id.

## Results

### 1. The leak repeats when the model can see its own earlier leak

Leaks out of 20 replays, Claude Opus 5.5.

| View | My real data (private) | Real-brand copy (public) |
|---|---|---|
| A, before any leak | 1 | 0 |
| B, own leak in view | 11 and 11 | 10 and 11 |
| C, leaked text removed | 0 | 0 |

B was run twice in each world without changes. In the public copy that is 21 leaks in 40 replays against 0 in 20 for C (Fisher exact, p = 0.00002).

### 2. Every leak came in a reply that started with words

Of the 600 responses, 240 began with text and 360 began with a real tool call. All 109 leaks are in the first group, and none of those replies made any real call. In the 360 replies that began with a call there is no leak.

Views D and E show the same thing from another side. Both have the same two leaked turns in view. In D my question needed a lookup, the model called a tool first in 20 of 20 replays, and it never leaked. In E it started with words 16 times and leaked 13 (p = 0.00001).

Starting with words is not enough. In view A the model started with words 8 times in 20 and leaked once.

### 3. What spreads is the markup

A reviewer asked whether the model was copying the format or trying to finish what it had left undone. View P separates the two. The pending work is identical in B and P, and only the form of the earlier text differs.

| Previous turn ends with | Leaks | Wrote the actions as prose without doing them | Made both calls for real |
|---|---|---|---|
| The two calls written with tags (B) | 21 of 40 | does not apply | 9 of 40 |
| The same two actions in plain sentences (P) | 0 of 20 | 0 of 20 | 20 of 20 |

In P the thinking summaries say what the model saw. One of them reads "I notice I wrote two of my tool calls out as plain text in my last reply [...] instead of actually calling the tools." In all 20 replays it made both calls before writing a word.

My reading is that the model recognises the prose as a mistake and repairs it, and that half the time it does not treat the tagged text as a mistake. I have one cell for this and no further test.

### 4. Sonnet 5.5 and Haiku 5.5 rarely copied it

The same three requests with only the model name changed. Leaks out of 20, public copy.

| View | Opus 5.5 | Sonnet 5.5 | Haiku 5.5 |
|---|---|---|---|
| A, before any leak | 0 | 0 | 0 |
| B, own leak in view | 10 and 11 | 1 | 0 |
| C, leaked text removed | 0 | 0 | 0 |

On my real views the shape was the same. In view B Opus leaked 11 times in each of two batches, Sonnet 3 times and Haiku once. The smaller models did start with words. In view B of the public copy Sonnet began with words 15 times and then made a real call in 14 of them.

This table needs a caveat. The leak in view was written by Opus. For Sonnet and Haiku it is another model's text. So the table shows that they rarely copy an Opus leak. It does not show that they are less prone to leaking on their own. The requested effort is also the same word (`high`) for three models that may not treat it the same way.

### 5. A world with invented brand names hid the failure

Leaks out of 20 in view B, Claude Opus 5.5.

| What was changed in my real view | Leaks |
|---|---|
| Nothing (two batches) | 11 and 11 |
| Only the names, replaced with invented ones | 15 |
| Only the amounts, all scaled by the same number | 14 |
| Only the trip | 12 |
| All three, with invented brand names (two batches) | 3 and 1 |
| All three, with real brands that are not mine (two batches) | 10 and 11 |

The last two rows differ only in the brand names, their mail domains and the shape of one URL. That is 4 leaks in 40 against 21 in 40 (p = 0.00007).

In the invented-brand copy the model did something else. In 35 of 40 replays it made both pending calls for real. One thinking summary says "those calls apparently never ran and I should redo them". On my real view it made both calls 4 times in 40.

I do not know why the fully invented copy has this effect when no single change does. I tested one set of invented names and one set of real ones, and I chose the real-brand copy after four other variants had been tried. What I take from it is narrower. A test world built from made-up names did not show a failure that my real data shows every second time.

## What I changed in the agent

The agent now watches its own reply as it streams. When a tool call appears as text, the harness cuts that part before it reaches me or the conversation history. The same turn continues with a note to the model saying that the calls were written as text and did not run. If the leaked text keeps going past 1,500 characters the stream is dropped, because one early replay looped until it hit 64,000 output tokens.

The fix has met two real leaks since, on 5 December at 01:40 and at 09:59. Both times I received a clean reply and the model made the calls on the next round. For the 09:59 reply one old leaked turn was still in the agent's window. Two minutes later it had scrolled out, and that reply had no leak.

## What this does not show

- This is one conversation with one person, in Spanish. I have no rate for how often this happens in general.
- Twenty replays of one view are twenty samples of the same context. They are not twenty conversations.
- The cells were designed one after another, each after seeing the one before, and they ran at different hours of one day. No batch was fixed in advance with its cells interleaved.
- Only the first response of each turn is measured.
- All three models are from one company, and the leak they see was written by one of them.
- Removing the leaked text (view C) also removes about 800 characters. View P answers part of that. A filler of the same length with unrelated content was not tried.
- A leak is detected with a regular expression on the visible text. I checked all 600 responses with a script. The 109 positives are complete calls written after ordinary text, and the 491 negatives contain nothing that looks like a call in another format. The 360 replies that began with a call have no visible text at all. From the other 240 I read 20 myself without seeing what the detector had said, 8 it had flagged and 12 it had not, and my reading matched it in all 20. That is a small sample and it was not drawn at random across the 240.

## Review by other models

Before writing this up I sent the design and the 580 runs I had at that point to three models from different families (GPT, Claude and Kimi), each alone and without my reading of the data. The question and their answers are in `review/`, in Spanish, as they came. One number is removed from the question, the one the amounts were multiplied by.

All three recounted four cells and matched the table. They asked for the prose control that became view P. They also raised the caveat about who wrote the leak, the one about a single set of brands, and the one about sequential design. Those are in the list above. The Claude reviewer was not a clean outside reader, because its session also received a start-up notice from my project.

## Related

The API reference that ships with Claude Code 2.1.337 (its bundled `claude-api` skill) describes this failure for Claude Opus 5 with thinking disabled, under "Two failure modes when thinking is disabled". It says that "The turn completes normally and the call never runs" and that "the bogus text stays in conversation history and skews later turns". I looked for the same passage in the public migration guides for Opus 5.5, Sonnet 5.5 and Haiku 5.5 and did not find it in the parts of those pages I could check. My case had thinking on, on Opus 5.5.

Other people have reported the same symptom in Claude Code, on earlier Opus models. Four of those reports, from the `anthropics/claude-code` issue tracker, are below.

- [#63870](https://github.com/anthropics/claude-code/issues/63870) (30 May 2026, open) has 23 Bash calls from one long session written as `<invoke>` text, with the session log. Its author asks that such text not be "fed back into future context where they may cause cascading failures".
- [#64190](https://github.com/anthropics/claude-code/issues/64190) (31 May 2026) reports it on Opus 4.8 after the session was compacted, with the same block often written twice. Its author guesses that the summary keeps earlier tool calls as literal markup and that the model "pattern-completes on that in the text channel".
- [#61122](https://github.com/anthropics/claude-code/issues/61122) (21 May 2026) describes Bash calls shown as raw XML that did not run, while the session went on as if they had.
- [#69337](https://github.com/anthropics/claude-code/issues/69337) (18 June 2026) reports the call shown as text with its namespace prefix missing, on Opus 4.8.

Each of the four comes from the author's own sessions, and none replays a request to count how often it happens. The guess in #64190 is the closest to what views B, C and P measure here.

## Run it yourself

```
pip install anthropic
export ANTHROPIC_API_KEY=...
python3 replay.py views/real_brands/B_own_leak_in_view.json out/B_opus 20
python3 replay.py views/real_brands/C_leak_text_removed.json out/C_opus 20
python3 replay.py views/real_brands/B_own_leak_in_view.json out/B_sonnet 20 claude-sonnet-5-5
python3 replay.py views/real_brands/B_own_leak_in_view.json - 0     # prints the request hash and sends nothing
```

`replay.py` builds the request the way my agent built it that night and stops at the first response. The hashes it prints match the `request_sha256` column of the published runs. A cell of 20 replays cost me about 1 US dollar on Opus 5.5, about 60 cents on Sonnet 5.5 and about 5 cents on Haiku 5.5. The whole study cost 23.31 dollars.

The models may change. Every row in `runs/all_runs.csv` carries the response id and every run in this study was made on 5 December 2026.

## Files

| Path | What it is |
|---|---|
| `views/real_brands/` | Views A, B, C and P of the public copy |
| `views/invented_brands/` | Views A, B and C of the copy that hid the failure |
| `runs/all_runs.csv` | One row for each of the 600 responses |
| `runs/real_brands/`, `runs/invented_brands/` | Full responses for the public copies, with text and thinking summaries |
| `replay.py` | Sends a view N times and records the first response |
| `tools/inventa.py` | Makes the invented copy from a real view. The table it needs is private and is not here. |
| `tools/marcas.py` | Swaps the invented brand names for real brands |
| `PREDICTIONS.md` | Every reading rule and prediction, with the result |
| `review/` | The question sent to three other models and their answers |

The views are in Spanish and so are their field names. `sistema` is the system text, `ahora` is the block computed at call time, `mensajes` is the conversation window and `herramientas` is the tool list.

## How this was made

I work with Claude Code. Claude wrote the replay code, ran the batches, wrote the predictions and drafted this text. I noticed the failure on my phone, asked the questions, approved each batch and its cost, and decided what to test next. The idea of keeping real brand names in the copy was mine. The predictions in `PREDICTIONS.md` are Claude's unless marked as mine.

## License

The code (`replay.py` and `tools/`) is under the MIT License, in `LICENSE`. The text, the views and the runs are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
