"""Turn the recipes in data/recipes.json into a Markdown recipe booklet."""

import json
from collections import defaultdict
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RECIPES_FILE = PROJECT_ROOT / "data" / "recipes.json"
OUTPUT_FILE = PROJECT_ROOT / "output" / "recipe_plan.md"


def load_recipes():
    with RECIPES_FILE.open(encoding="utf-8") as file:
        return json.load(file)


def format_quantity(quantity):
    """Avoid displaying unnecessary decimal places."""
    return str(int(quantity)) if float(quantity).is_integer() else str(quantity)


def build_markdown(recipes):
    lines = [
        "# The Recipe Collection",
        "",
        "*Three easy meals. One very small Python project.*",
        "",
        f"Here are {len(recipes)} recipes to add to your cooking rotation.",
        "",
        "---",
        "",
    ]

    shopping_list = defaultdict(float)
    shopping_units = {}

    for index, recipe in enumerate(recipes, start=1):
        total_time = recipe["prep_time_minutes"] + recipe["cook_time_minutes"]
        lines.extend([
            f"## {index}. {recipe['name']}",
            "",
            recipe["description"],
            "",
            f"**Servings:** {recipe['servings']} · "
            f"**Time:** {total_time} minutes "
            f"({recipe['prep_time_minutes']} min prep, "
            f"{recipe['cook_time_minutes']} min cooking)",
            "",
            "### Ingredients",
            "",
        ])

        for ingredient in recipe["ingredients"]:
            quantity = ingredient["quantity"]
            unit = ingredient["unit"]
            item = ingredient["item"]
            lines.append(f"- {format_quantity(quantity)} {unit} {item}")
            key = item.lower()
            # Combine only when the ingredient uses the same unit.
            shopping_key = (key, unit)
            shopping_list[shopping_key] += quantity
            shopping_units[shopping_key] = item

        lines.extend(["", "### Method", ""])
        for step_number, instruction in enumerate(recipe["instructions"], start=1):
            lines.append(f"{step_number}. {instruction}")

        lines.extend(["", "---", ""])

    lines.extend(["## Combined Shopping List", "", "Ingredients for all three recipes:", ""])
    for (item_key, unit), quantity in sorted(shopping_list.items()):
        item = shopping_units[(item_key, unit)]
        lines.append(f"- [ ] {format_quantity(quantity)} {unit} {item}")

    lines.extend([
        "",
        "---",
        "",
        "*Generated with Python. Happy cooking!*",
        "",
    ])
    return "\n".join(lines)


def main():
    recipes = load_recipes()
    markdown = build_markdown(recipes)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(markdown, encoding="utf-8")
    print(f"Generated recipe plan: {OUTPUT_FILE.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    main()
