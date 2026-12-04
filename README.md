# The Recipe Generator 🍳

A tiny Python project that turns a JSON list of recipes into a Markdown recipe booklet.

No dependencies, no API keys, no setup drama.

## Run it

Make sure Python 3.9+ is installed, then run this from the project folder:

```bash
python src/generate_plan.py
```

The generated booklet will appear at:

```text
output/recipe_plan.md
```

## How it works

1. Add or edit recipes in `data/recipes.json`.
2. Run the Python script.
3. Find your formatted recipe plan and combined shopping list in `output/recipe_plan.md`.

Each recipe contains a name, description, serving count, preparation and cooking times, ingredients, and method steps.

## Project structure

```text
recipe-generator/
├── data/
│   └── recipes.json
├── src/
│   └── generate_plan.py
├── output/
│   └── recipe_plan.md
└── README.md
```

## Make it yours

The three starter recipes are just examples. Edit the JSON file to swap in your own favourites.
Keep the same field names and structure, and the generator will do the rest.

---

*Built with Python and a questionable amount of enthusiasm for dinner.*
