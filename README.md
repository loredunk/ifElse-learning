# ifElse learning

I've solved NLU.

It only took **15,090,671** `if` and `elif` branches.

One Python file. 3.36GB. I’m still figuring out how to upload it.

**No LLM hallucinations. No GPU. CPU only. μs-level latency.**

![Smart home command accuracy. IfElse Learning ranked first on MiCU at 68.35% and third on HomeBench at 67.36%.](accuracy.png)

## How to read the chart

Each bar shows how often a system got the **entire command right**. For example, if you ask to dim the kitchen lights to 30% and then close the bedroom curtains, both actions, their targets, the brightness and the order all have to match. Missing or truncated answers count as errors.

- **MiCU (Chinese, blue).** IfElse Learning ranked first at **68.35%**, 17.67 percentage points ahead of the highest-scoring Qwen model, Qwen3.8-27B (50.68%).
- **HomeBench (English, green).** IfElse Learning ranked third at **67.36%**, behind Qwen3.8-27B (77.34%) and Qwen4-35B-A3B (71.09%). It led Qwen3.5-4B (43.75%) by 23.61 percentage points.

I used validation results to choose rule variants. The Qwen models had no task-specific fine-tuning.

*In a separate timing run on an Intel Core i5-12600KF, the rule engine’s median latency after warm-up was **49.42 μs** for MiCU and **0.68 μs** for HomeBench, including misses. I didn’t time the Python sample below.*

## Try the sample

[ifelse.py](ifelse.py) is a 3,833-line sample from the first 16 pages of the full file. It covers 812 Chinese and 1,054 English commands.

```sh
python3 ifelse.py "请帮我关闭厨房窗帘"
# [{"intent": "CURTAIN_CLOSE", "room": "厨房"}]

python3 ifelse.py "Set the brightness to 63 in the garage for the light."
# [{"intent": "LIGHT_SET_BRIGHTNESS", "room": "garage", "value": 63}]
```

The full file has 131,072 pages. A checksum selects a page, then each branch checks the entire input for an exact match. If the page or phrase is missing, the sample returns `"UNKNOWN"`.

Try adding an exclamation mark.

## How I got here

I split [MiCU](https://github.com/xiaomi-research/iot_spec_llm) and [HomeBench](https://github.com/BITHLP/HomeBench) into training, validation and test sets. I gave 12 GPT-6 Luna agents only the training examples and asked them to group commands by intent, then find as many ways as possible to say the same thing.

Luna wrote and checked the generators. Python filled in rooms, devices, values and sequences of actions.

The whole run took **10 hours and 57 minutes**, including scheduled waits and checks.

| Language | Generated commands | After deduplication |
| --- | ---: | ---: |
| Chinese | 7,137,008 | 6,610,212 |
| English | 8,635,165 | 8,480,459 |
| **Total** | **15,772,173** | **15,090,671** |

I removed duplicates and any wording already in the training sets, then generated one branch for each remaining string. Capitalization, spacing and punctuation count.

The generators disagreed on 1,148 English commands. Those branches return `"CONFLICT"`.

## License

[MIT](LICENSE) for the project code. The upstream datasets retain their own terms.
