
import json
from pathlib import Path
from collections import defaultdict


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "recepten.json"
OUTPUT_FILE = PROJECT_ROOT / "output" / "receptenplan.md"


def load_recipes():
    """Load recipes from the JSON file."""
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        recipes = json.load(file)

    if not isinstance(recipes, list):
        raise ValueError("The JSON file should contain a list of recipes.")

    return recipes


def format_quantity(quantity):
    """Format quantities nicely, using a decimal comma."""
    if isinstance(quantity, float) and quantity.is_integer():
        quantity = int(quantity)

    return str(quantity).replace(".", ",")


def format_ingredient(ingredient):
    """Format a single ingredient for display."""
    quantity = ingredient["quantity"]
    unit = ingredient["unit"]
    item = ingredient["item"]

    if unit == "naar smaak":
        return f"{item} (naar smaak)"

    return f"{format_quantity(quantity)} {unit} {item}"


def generate_recipe_section(recipe):
    """Generate the Markdown section for one recipe."""
    lines = [
        f"## {recipe['name']}",
        "",
        f"- **Porties:** {recipe['portions']}",
        (
            f"- **Bereidingstijd:** "
            f"{recipe['prep_time_minutes']} min voorbereiding + "
            f"{recipe['cook_time_minutes']} min koken"
        ),
        "",
        "### Ingrediënten",
        "",
    ]

    for ingredient in recipe["ingredients"]:
        lines.append(f"- {format_ingredient(ingredient)}")

    lines.extend([
        "",
        "### Bereiding",
        "",
    ])

    for index, instruction in enumerate(recipe["instructions"], start=1):
        lines.append(f"{index}. {instruction}")

    lines.append("")
    return lines


def generate_shopping_list(recipes):
    """Combine identical ingredients and generate a shopping list."""
    combined = defaultdict(float)
    display_names = {}

    for recipe in recipes:
        for ingredient in recipe["ingredients"]:
            item = ingredient["item"]
            unit = ingredient["unit"]
            quantity = ingredient["quantity"]

            # Keep 'naar smaak' ingredients separate from quantities.
            if unit == "naar smaak":
                key = (item, unit)
                combined[key] = None
            else:
                key = (item, unit)
                if combined[key] is not None:
                    combined[key] += quantity

            display_names[key] = item

    lines = [
        "## Boodschappenlijst",
        "",
    ]

    for (item, unit), quantity in sorted(combined.items()):
        if unit == "naar smaak":
            lines.append(f"- [ ] {item} (naar smaak)")
        else:
            lines.append(
                f"- [ ] {format_quantity(quantity)} {unit} {item}"
            )

    lines.append("")
    return lines


def generate_markdown(recipes):
    """Generate the complete Markdown recipe plan."""
    lines = [
        "# Receptenplan",
        "",
        f"Aantal recepten: {len(recipes)}",
        "",
        "---",
        "",
    ]

    # Individual recipes
    for recipe in recipes:
        lines.extend(generate_recipe_section(recipe))
        lines.extend(["---", ""])

    # Combined shopping list
    lines.extend(generate_shopping_list(recipes))

    return "\n".join(lines)


def main():
    try:
        recipes = load_recipes()

        markdown = generate_markdown(recipes)

        OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

        with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
            file.write(markdown)

        print(f"Successfully generated recipe plan!")
        print(f"Recipes included: {len(recipes)}")
        print(f"Output: {OUTPUT_FILE}")

    except FileNotFoundError:
        print(f"Could not find the JSON file: {DATA_FILE}")

    except json.JSONDecodeError as error:
        print(f"Invalid JSON file: {error}")

    except (KeyError, TypeError, ValueError) as error:
        print(f"Error processing recipes: {error}")


if __name__ == "__main__":
    main()
