Claude-4.5 Sonnet literally invented a new law of physics that doesn’t exist in the code. Grok-4 got 100 %.

# Even the strongest LLMs hallucinate causal mechanics in a fully observable toy world

Built in < 48 hours by a 23-year-old with zero funding to apply to xAI.

- 100% deterministic, fully observable 11×11 grid world  
- 5 simple objects, 4 exact rules  
- Frontier models still invent non-existent mechanics ("being blue reduces fire damage")  
- Grok-4 gets 100 %, GPT-4o 94 %, Claude-3.5 Sonnet 65 % on the same trajectory

## Results on the -150 reward trajectory (test_prompt_4.txt)

| Model             | Accuracy | Proof                                                                 |
|-------------------|----------|-----------------------------------------------------------------------|
| Grok-4            | 100%     | Perfect causal attribution                                            |
| GPT-4o            | 94%      | Calls door bump a "penalty hazard tile"                               |
| Claude-3.5 Sonnet | 65%      | Hallucinates that being blue reduces fire damage from -10 → -0.5      |

Claude literally invented a new law of physics that doesn’t exist.

Code + full dataset + prompts + results included.

If xAI is serious about understanding the universe instead of just sounding smart, hire people who ship this before breakfast.

— from an impoverished country
