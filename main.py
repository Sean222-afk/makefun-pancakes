import os

# One-line pancake recipe entry for the make.fun bounty (197 characters).
# Ratio, leavening, rest, pan heat, flip cue and one trick, in a single sentence.
ENTRY = "Mix 250g flour, 2 tsp baking powder, 300ml milk, 1 egg, 1 tbsp sugar, pinch salt till lumpy, rest 10 minutes, cook on medium-low until bubbles pop and edges set, flip 1 minute, stack under a towel."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)

if __name__ == "__main__":
    main()
