"""Illustrated iPhone guides. Keep screenshots and instructions together."""

def guides(page):
    page('recipes/guide', 'Recipes guide', """
<a href="/recipes/">Recipes</a>
<h1>Using Recipes</h1>
<p class="lead">If you’ve got a recipe in your camera roll, you can import the text instead of typing it out.</p>
<nav class="topics" aria-label="On this page"><a href="#photo">Photos</a><a href="#web">Web import</a><a href="#sharing">Share a recipe</a><a href="#lists">Cook together</a><a href="#shopping">Shopping</a></nav>
<h2 id="photo">Import a photo</h2>
<ol>
<li>Open <strong>Add New</strong>. Under <strong>New Recipe</strong>, tap <strong>Choose Photo</strong>.</li>
<li>Pick a photo with the ingredients and instructions in view. If the photo is cut off, tap <strong>Choose other photo</strong>.</li>
<li>Tap <strong>Create recipe</strong> and choose a collection when prompted. The saved recipe opens.</li>
<li>Compare quantities and units with the original. A small fraction is easy to misread.</li>
</ol>
<figure><img src="/assets/add.webp" alt="Choose Photo in the upper right of New Recipe, and New Shopping List below.">
<figcaption>Choose Photo is in the top row. New Shopping List is just below the recipe options.</figcaption></figure>
<h2>Cook from a saved recipe</h2>
<p>Open your recipe and tap <strong>Make this!</strong> under the title. The instructions open full screen. If you see <strong>Save Recipe</strong> instead, save a copy to your own collection first.</p>
<figure><img src="/assets/toast.webp" alt="Toast Hawaii with Make this! on the left below the title.">
<figcaption>Make this! opens the cooking steps.</figcaption></figure>
<h2 id="web">Import a recipe from Safari</h2>
<p>Open the page with the full recipe. Tap <strong>Share</strong> in Safari and choose Recipes. If it’s missing, check <strong>More</strong> in the app row. Recipes opens the import screen. Choose an image or <strong>No Image</strong>, select a collection when prompted and check the saved steps against the page.</p>
<p>For a Recipe Keeper export, open Settings and choose <strong>Import recipes</strong>, then <strong>Select ZIP File</strong>. Choose the exported ZIP itself.</p>
<h2 id="sharing">Send someone one recipe</h2>
<ol><li>Open your saved recipe. Tap <strong>Tap to share</strong> or the collection name under <strong>Shared with</strong>.</li>
<li>Under <strong>Share link to view this recipe</strong>, change <strong>Visibility</strong> to <strong>Public</strong>. Wait for the link to appear, then use the share sheet to send it. Anyone with the link can view it.</li>
<li>The recipient can read it in a browser. In the app, open the public recipe and tap <strong>Save Recipe</strong>. Pick a collection. That makes a separate copy, so edits won’t change the sender’s recipe.</li></ol>
<figure><img src="/assets/share.webp" alt="Share Recipe with the Visibility picker and Someone new under Cook Together."><figcaption>Visibility controls the public link. Cook Together moves the recipe into a shared collection.</figcaption></figure>
<p>To stop sharing the original, set visibility back to <strong>Private</strong>. Copies someone already saved stay in their collection.</p>
<h2 id="lists">Edit the same collection together</h2>
<ol><li>Open the recipe’s sharing sheet. Under <strong>Cook Together</strong>, pick an existing list or tap <strong>Someone new</strong> and enter a name.</li>
<li>This moves the recipe into the shared list. If the recipe was public, the old link stops working. A new list opens an invitation you can send to the people you want to cook with.</li>
<li>The recipient opens the invitation and taps <strong>Open in App</strong>, then <strong>Join this shared recipe list</strong>. In a browser, choose <strong>Login to Join List</strong> if prompted, then <strong>Join List</strong>.</li>
<li>Open the shared collection after it syncs. Work on the entry there to see each other’s changes. If an invitation has expired, ask the sender for a new one.</li></ol>
<figure><img src="/assets/join.webp" alt="Recipe invitation with Join this shared recipe list and Decline Invitation."><figcaption>The recipient chooses whether to join.</figcaption></figure>
<h2 id="shopping">Make a shopping list</h2>
<ol>
<li>Go back to <strong>Add New</strong> and tap <strong>New Shopping List</strong>. Give it a name and tap <strong>Create</strong>.</li>
<li>Tap the plus button. Tap <strong>New Item</strong> to enter the name. Use <strong>Add notes</strong> for the amount, like 500 g, and <strong>Section</strong> for the aisle.</li>
<li>To shop together, open the three-dot menu beside the list name and tap <strong>Invite</strong>. Share the invitation with the person you want to shop with. They open it and tap <strong>Join this shared shopping list</strong>.</li>
<li>Tap the circle beside an item when it’s in your basket. Tapped the wrong one? Tap the countdown to cancel.</li>
</ol>
<figure><img src="/assets/shopping.webp" alt="Cream under Dairy and Eggs, and strawberries under Fruit, with a circle at the right of each row.">
<figcaption>Tap the name to edit an item or the circle to check it off.</figcaption></figure>
<p><a href="/recipes/">Back to Recipes</a></p>""")

    page('i-told-you-so/guide', 'I Told You So guide', """
<a href="/i-told-you-so/">I Told You So</a>
<h1>Archived guide for I Told You So</h1>
<p class="lead">If you already have the app, here’s how to save a prediction and settle it later.</p>
<ol>
<li>Tap the plus button on the home screen. Write something you can check later, like “The launch ships by Friday.” Tap <strong>Continue</strong>.</li>
<li>Enter the other person’s name and pick a category. They don’t need the app.</li>
<li>Choose a date to check the result. Add a stake if you want one.</li>
<li>Set your confidence, check the receipt and tap <strong>Call it</strong>.</li>
</ol>
<figure><img src="/assets/create.webp" alt="The first step with the prediction The launch ships by Friday.">
<figcaption>You can write your own prediction or tap a suggestion.</figcaption></figure>
<h2>Settle it later</h2>
<p>Open the prediction and tap <strong>Settle now</strong>. Choose <strong>I called it</strong> or <strong>I was wrong</strong>. Check the verdict on the <strong>Seal it</strong> button before you tap it.</p>
<figure><img src="/assets/verdict.webp" alt="A sample prediction with I called it selected and the option to postpone underneath.">
<figcaption>The selected verdict is highlighted.</figcaption></figure>
<p>Still too early to tell? Choose <strong>Inconclusive</strong> below the two verdicts, then <strong>Push the deadline</strong> to move the date by one month.</p>""")
