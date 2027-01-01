"""Illustrated iPhone guides. Keep screenshots and instructions together."""

def guides(page):
    page('containeye/guide', 'ContainEye guide', """
<a href="/containeye/">ContainEye</a>
<h1>Check a server from your phone</h1>
<p class="lead">Start with a server you’ve already added. You can see what’s using its resources before you open a terminal.</p>
<h2>Find a busy process</h2>
<ol>
<li>Open <strong>Servers</strong> and tap the server you want to check.</li>
<li>Look at the CPU and RAM readings at the top. Below <strong>Open Terminal</strong>, find <strong>Processes</strong>.</li>
<li>Tap the <strong>CPU</strong> column to sort by processor use, or <strong>Memory</strong> to sort by memory use. Tap the same heading again to reverse the order.</li>
<li>Tap <strong>View All</strong> for the full list. The overview shows up to ten processes.</li>
</ol>
<figure><img src="/assets/processes.webp" alt="Server readings above Open Terminal, with View All on the right of Processes.">
<figcaption>The column headings below Processes are buttons.</figcaption></figure>
<h2>Run a saved check</h2>
<ol>
<li>Open <strong>Code</strong>. If there’s nothing under <strong>Active Tests</strong>, <a href="/containeye/adding-test-suggestion">start with a suggested test</a>.</li>
<li>Tap a test and choose <strong>Edit Test</strong>. Check the server, command and <strong>Expected Output</strong> under <strong>Configuration</strong> before you run it.</li>
<li>Tap <strong>Run Test</strong>. If the check fails, compare <strong>Last Output</strong> with the value you expected.</li>
</ol>
<figure><img src="/assets/tests.webp" alt="Code showing two passing checks, with Run All above the individual test cards.">
<figcaption>Use Run All only when you want to run every active check.</figcaption></figure>
<p><a href="/containeye/running-tests">Run checks from Shortcuts or a widget</a></p>
<p><a href="/containeye/support">ContainEye support</a></p>""")

    page('recipes/guide', 'Recipes guide', """
<a href="/recipes/">Recipes</a>
<h1>From a photo to a recipe</h1>
<p class="lead">If you’ve got a recipe in your camera roll, you can import the text instead of typing it out.</p>
<h2>Import the photo</h2>
<ol>
<li>Open <strong>Add New</strong>. Under <strong>New Recipe</strong>, tap <strong>Choose Photo</strong>.</li>
<li>Pick a photo with the ingredients and instructions in view. If the photo is cut off, tap <strong>Choose other photo</strong>.</li>
<li>Tap <strong>Create recipe</strong> and choose a collection when prompted. The saved recipe opens.</li>
<li>Compare quantities and units with the original. A small fraction is easy to misread.</li>
</ol>
<figure><img src="/assets/add.webp" alt="Choose Photo in the upper right of New Recipe, and New Shopping List below.">
<figcaption>Choose Photo is in the top row. Other options vary by version.</figcaption></figure>
<h2>Cook from a saved recipe</h2>
<p>Open your recipe and tap <strong>Make this!</strong> under the title. The instructions open full screen. If you see <strong>Save Recipe</strong> instead, save a copy to your own collection first.</p>
<figure><img src="/assets/toast.webp" alt="Toast Hawaii with Make this! on the left below the title.">
<figcaption>Make this! opens the cooking steps.</figcaption></figure>
<h2>Make a shopping list</h2>
<ol>
<li>Go back to <strong>Add New</strong> and tap <strong>New Shopping List</strong>. Give it a name and tap <strong>Create</strong>.</li>
<li>Tap the plus button. Tap <strong>New Item</strong> to enter the name. Use <strong>Add notes</strong> for the amount, like 500 g, and <strong>Section</strong> for the aisle.</li>
<li>To shop together, open the three-dot menu beside the list name and tap <strong>Invite</strong>. Share the invitation with the person you want to shop with.</li>
<li>Tap the circle beside an item when it’s in your basket. Tapped the wrong one? Tap the countdown to cancel.</li>
</ol>
<figure><img src="/assets/shopping.webp" alt="Cream under Dairy and Eggs, and strawberries under Fruit, with a circle at the right of each row.">
<figcaption>Tap the name to edit an item or the circle to check it off.</figcaption></figure>
<p><a href="/recipes/">Back to Recipes</a></p>""")

    page('i-told-you-so/guide', 'I Told You So guide', """
<a href="/i-told-you-so/">I Told You So</a>
<h1>Record a prediction</h1>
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
