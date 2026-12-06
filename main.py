#!/usr/bin/env python3
"""Entry for 'One Perfect Dish: The Indonesian Recipe Bounty'.

Writes one concrete Indonesian recipe (Soto Ayam Lamongan, East Java's
golden chicken soup) to /output/entry.txt. The text is kept under the
competition's 1000-character gate.
"""

import os

RECIPE = """Soto Ayam Lamongan — East Java's golden chicken soup. Serves 4.

Broth: 1.2 L water, 500 g chicken thighs, 2 lemongrass stalks, 3 cm galangal, 2 bay leaves, 1 tsp turmeric.
Paste (blended): 6 shallots, 3 garlic cloves, 2 cm ginger, 1 tsp coriander, 1/2 tsp white pepper, 2 candlenuts.
Bowls: 100 g rice vermicelli, 100 g bean sprouts, 2 boiled eggs, 2 spring onions, 1 lime, fried shallots, sambal, koya (crushed shrimp crackers).

1. Simmer chicken with lemongrass, galangal and bay, medium heat, 25 min, until cooked through. Lift out, shred, keep broth.
2. Fry paste in 2 tbsp oil, medium heat, 4-5 min, until fragrant and oil separates.
3. Stir in paste and turmeric; simmer 15 min. Add 1 tsp salt, 1/2 tsp sugar — bright and savoury.
4. Divide vermicelli, sprouts and chicken into bowls; ladle hot broth over.
5. Top with egg, spring onion, fried shallots and koya. Squeeze lime over; sambal to taste.

The koya's nutty crunch is what makes this Lamongan."""

def main():
    os.makedirs("/output", exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} characters)")

if __name__ == "__main__":
    main()
