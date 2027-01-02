"""Public instructions for the web player and the iPhone app."""

def pod(page):
    page('podcatcher/guide','The Podcatcher guide',"""
<a href="/podcatcher/">The Podcatcher</a>
<h1>Listening with The Podcatcher</h1>
<p class="lead">To listen in a browser, open the <a href="https://podcasts.jinxd.net/">web player</a>. Search for a show, open an episode and press play. Tap the episode title in the mini player for chapters and the transcript.</p>
<p>The steps below are for iPhone. The gear on the <strong>Podcasts</strong> tab opens Settings.</p>
<nav class="topics" aria-label="On this page"><a href="#follow">Feeds</a><a href="#chapters">Skips</a><a href="#transcript">Transcripts</a><a href="#audio">Audio</a><a href="#offline">Offline</a><a href="#files">Files</a><a href="#sync">iCloud</a><a href="#clips">Clips</a><a href="#feedback">Feedback</a><a href="#install">Install</a></nav>
<h2 id="follow">Follow a show or a private feed</h2>
<ol><li>Tap <strong>Search</strong>. Enter a show name, an episode title or the RSS feed URL from your membership page. For a private show, use the feed link, not the page where you signed in.</li>
<li>Tap the add button beside the show. Choose <strong>New Episodes Only</strong> to start with the next release, <strong>Add Newest + New Episodes</strong> to get one now, or <strong>Add All Episodes</strong> for the back catalogue.</li>
<li>If a membership link expires, open the show’s menu in <strong>Podcasts</strong> and choose <strong>Replace Private Feed URL</strong>. Paste the replacement to keep your progress and transcripts.</li></ol>
<p>A private feed link can give someone access to your subscription. Keep it out of screenshots and feedback.</p>
<h2 id="chapters">Skip a recurring intro or an ad break</h2>
<p>Open the episode details and look under <strong>Chapters</strong>. Tap a chapter to jump to it. Automatic chapters can arrive after the episode itself.</p>
<p>If the same intro comes up every week, open <strong>Episode actions</strong> in Now Playing, then <strong>Chapter skip rules</strong> and <strong>Always Skip Current Chapter</strong>. The rule matches the title, so a broad title can match other episodes too.</p>
<ol><li>Open <strong>Settings</strong> and tap <strong>Chapter Skip Rules</strong>. Use the plus button to add an exact chapter title or a regular expression. Check the sample matches before saving.</li>
<li>For ads inserted into your particular download, choose <strong>Inserted Audio</strong>. This is separate from skipping named chapters.</li>
<li>Choose <strong>Ask Before Skipping</strong>, <strong>Always Skip</strong> or <strong>Never Skip</strong>. The inserted audio choice applies across shows. You can change it here later.</li></ol>
<p>Detection depends on matching your download to the reference recording. A sponsor read that’s part of the original conversation may have no separate break to skip.</p>
<h2 id="transcript">Find a sentence</h2>
<ol><li>Open the episode details and tap <strong>Show Transcript</strong>. Pull down to reveal <strong>Search transcript</strong> if the field is hidden.</li>
<li>Enter a few words. Tap a timed result to start listening there. To search across episodes instead, use the main Search tab. Some matches come from transcript text.</li>
<li>Purple inserted audio marks a gap in the reference transcript. Tap that row to hear the break, even if you normally skip it.</li></ol>
<h3>When the words and audio drift apart</h3>
<p>Two people can download the same episode with different ads. Alignment matches the transcript to your copy. You can still read available text while the timing is being checked. If alignment fails, finish downloading the episode, open its alignment status and tap <strong>Retry alignment</strong> when offered. Until the match succeeds, a time jump may land early or late.</p>
<h2 id="audio">Adjust playback</h2>
<p>Open <strong>Audio</strong> in Now Playing. Use plus or minus to adjust speed in steps of 0.1×. Tap <strong>Normal</strong> for 1×. Turn on <strong>Custom for this podcast</strong> before changing the speed for just one show.</p>
<p><strong>Voice Boost</strong> makes speech easier to hear. <strong>Smart Speed</strong> speeds up quiet stretches. If you want the original pauses, turn it off.</p>
<h2 id="offline">Before you go offline</h2>
<p>Open <strong>Episode actions</strong> and choose <strong>Download Episode</strong>. Wait for the download to finish. If you see <strong>Remove Download</strong>, the audio is already saved on this device.</p>
<figure><img src="/assets/playback.webp" alt="Audio sheet with speed presets, Voice Boost and Smart Speed."><figcaption>The custom speed switch applies to the current podcast.</figcaption></figure>
<p>For a regular show, use its <strong>Download Settings</strong> menu. In Settings, check <strong>Download Over Cellular</strong> and <strong>Low Data Mode Downloads</strong> if a transfer is waiting. <strong>Finished Downloads</strong> controls cleanup.</p>
<p>Start playback before locking your phone. The Lock Screen and Control Center let you pause, resume, scrub and skip. Set the intervals under <strong>Back Skip</strong> and <strong>Forward Skip</strong> in Settings.</p>
<h2 id="files">Listen to your own recordings</h2>
<p>Tap <strong>Podcasts</strong> to open Library. Find <strong>Local Files</strong>. Tap <strong>Add Audio Files</strong>, select your recordings in Files and open the imported list. Tap a title to play it. Use <strong>Sort</strong> to change the order.</p>
<figure><img src="/assets/library.webp" alt="Local Files above the Add Audio Files button in Library."><figcaption>Local recordings stay on this device.</figcaption></figure>
<p>Keep the original file. Local audio stays on this device. Sharing a local item sends the file itself.</p>
<h2 id="sync">Pick up on another device</h2>
<p>Use the same iCloud account on both devices. In <strong>Settings</strong>, open <strong>iCloud Sync</strong> to check its status, start a sync or review merges. Listening position can follow you across devices even when an ad changes the time on the clock. Download the episode on each device you’ll use offline.</p>
<h2 id="clips">Share a video clip</h2>
<ol><li>Download an eligible public episode. Open Now Playing and choose <strong>Episode actions</strong>, <strong>Share</strong>, then <strong>Share Video Clip</strong>.</li>
<li>Select 1 to 90 seconds. Listen through the selection. Only use audio and artwork you can share. Leave out protected music. The editor blocks ranges marked as music, but labels can miss things.</li>
<li>Confirm the selection and tap <strong>Share Video</strong>. The app creates a portrait MP4 on your device. Choose where to send it in the share sheet.</li></ol>
<figure><img src="/assets/clip.webp" alt="Video selection with two handles and the sharing confirmation."><figcaption>Drag the two handles to trim the selection.</figcaption></figure>
<p>This works offline without a transcript. Nothing is posted automatically. Private feeds don’t offer public clip links.</p>
<h2 id="feedback">Report a problem</h2>
<figure><img src="/assets/settings.webp" alt="Podcast settings with Send Feedback, Storage and iCloud Sync."><figcaption>Open Settings with the gear in Library.</figcaption></figure>
<p>Tap <strong>Send Feedback</strong> in Settings or shake the phone. Describe what happened. Tap <strong>Review Report</strong> and check the exact report before you tap <strong>Send Report</strong>. Keep the report ID for follow-up. If sending fails, use <strong>Retry Send</strong>.</p>
<h2 id="install">Install and version history</h2>
<p>Already registered for a test build? Open the <a href="https://podcasts.jinxd.net/ad-hoc/index.html">install page</a> in Safari on the registered device and tap <strong>Install on this device</strong>. Check <strong>Version</strong> in Settings to see which build you’re running.</p>
<p><strong>Version history</strong> lists earlier builds and their changes. Each one needs a valid profile that included your device when it was signed. Older versions can change or lose newer library data. Only try them on a test device with disposable data. Don’t delete your current app to force a downgrade.</p>""")
