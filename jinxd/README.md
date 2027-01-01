# jinxd.net site

From the repository root, run `python3 jinxd/build.py /path/to/empty-preview-directory` and open index.html. Relative paths support local review. For the Docker build, add `--web` to emit clean URLs and versioned assets. Docker copies those pages over a separate copy of the baked public files. The Nginx host map selects that root only for jinxd.net. All other hosts retain their shared root. The Recipes provider name follows the existing jinxd.net rendering of the marked field.

## Cover provenance

- tests.webp comes from ContainEye, screenshots/Code-Tab.png. The crop shows test results without server credentials or addresses.
- toast.webp comes from the second English iPhone screenshot on [Apple](https://apps.apple.com/us/app/id6745904570). The crop removes the promotional caption and frame, retaining the actual recipe screen.
- bets.webp comes from i-told-you-so, screenshots/final-real/en-US/iphone-6.9/01-home.png, with sample predictions.
- CSS supplies borders and flat background colors. The cat, other two icons and documentation screenshots are existing Public assets.

The listing for 6763559466 returned 404 during review. The original URL remains in the details with a note.

## Guide screenshots

- processes.webp is cropped from ContainEye screenshots/Servers-Detail.png between the hardware summary and process rows. No host or process identifiers are shown.
- add.webp and shopping.webp are UI crops from the third and fifth English iPhone screenshots of [The Recipes App](https://apps.apple.com/us/app/id6745904570).
- Controls checked against the iPhone app source in ServerDetailView, ServerTestView, ServerTestDetail, AddNewContent, AddingNewRecipeFromImageView, CreateRecipeButton, RecipeQuickActionRowView, AddingNewShoppingListView, ShoppingListView and ShoppingListItemView.
- create.webp and verdict.webp are cropped from 02-create.png and 04-settle.png in the same i-told-you-so screenshot set. Checked against HomeView, CreateFlow, BetDetailView and SettleFlow.
