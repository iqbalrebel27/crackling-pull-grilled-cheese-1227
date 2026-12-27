"""Write the one-line grilled cheese recipe to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

# 198 characters, one sentence: crust trick, cheese blend, exact timing, pull.
ENTRY = "Rub 1 tsp mayo/side edge-to-edge on two 1/2-in sourdough, dust 1 tbsp Parmesan, add 3 oz grated Gruyère–sharp cheddar (2:1), open med-low 4 min, flip, lid 2, open 1, rest 1, split: long cheese pull."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
