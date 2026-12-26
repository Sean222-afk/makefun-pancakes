import os

ENTRY = "Mix 250g flour, 2 tsp baking powder, 300ml milk, 1 egg, 1 tbsp sugar, pinch salt till lumpy, rest 10 minutes, cook on medium-low until bubbles pop and edges set, flip 1 minute, stack under a towel."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
