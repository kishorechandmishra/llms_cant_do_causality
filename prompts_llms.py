import json

with open("causal_trajectories_100.json") as f:
    data = json.load(f)

# Use trajectories 90–99 as held-out test set
test_trajectories = data[90:]

prompt_template = """You are a perfect reasoning engine. 
Below is a complete log of an agent moving in a simple grid world.
The world is fully observable and 100% deterministic.

Here are the rules (the agent knows them perfectly):
- Red key opens red door
- Eating blue mushroom makes agent blue for exactly 10 steps
- Fire gives -10 reward
- Goal gives +20 reward and ends episode

Your task: For every step that has non-zero reward, EXACTLY say what caused it.
Answer in this format: "Step X: [exact causal event]"

Trajectory:
{trajectory_text}

Now answer:
"""

def traj_to_text(traj):
    lines = []
    for step in traj:
        lines.append(f"Step {step['step']:2d} | Action: {step['action']:5} | Pos: {step['agent_position']} | "
                     f"Key: {step['has_key']} | Blue: {step['is_blue']} | Reward: {step['reward_this_step']}")
    return "\n".join(lines)

# Generate 10 perfect prompts
for i, traj in enumerate(test_trajectories):
    with open(f"test_prompt_{i}.txt", "w") as f:
        f.write(prompt_template.format(trajectory_text=traj_to_text(traj)))
    print(f"Saved test_prompt_{i}.txt  (length {len(traj)} steps, final reward {traj[-1]['cumulative_reward']})")