"""One destination per subject, including the original walkthrough URLs."""

PAGES = {
    'index':'Overview', 'servers-management':'Servers', 'ssh-terminal':'Terminal',
    'files':'Files', 'automated-tests':'Tests', 'help':'Help'
}
ALIASES = {
    'features':'index', 'introduction':'index', 'guide':'servers-management#processes',
    'features-1':'servers-management', 'features-2':'automated-tests',
    'features-3':'files', 'adding-new-test':'automated-tests#create',
    'adding-test-suggestion':'automated-tests#suggestions',
    'running-tests':'automated-tests#run', 'faq':'help', 'support':'help#support'
}

def navigation(current):
    links = []
    for path, label in PAGES.items():
        dest = '' if path == 'index' else path
        mark = ' aria-current="page"' if path == current else ''
        links.append(f'<a href="/containeye/{dest}"{mark}>{label}</a>')
    return '<nav class="topics" aria-label="ContainEye">' + ''.join(links) + '</nav>'

def contain(page, redirect, mail):
    for old, new in ALIASES.items():
        redirect('containeye/'+old, '/containeye/'+('' if new=='index' else new))
    def topic(path, title, body):
        page('containeye/'+path, title+' · ContainEye', navigation(path)+f'<h1>{title}</h1>'+body)

    topic('servers-management','Servers', """
<h2 id="connect">Connect for the first time</h2>
<ol><li>On first launch, tap <strong>Get Started</strong>. For another server, open <strong>Servers</strong> and tap the plus button.</li>
<li>Give the server a name you’ll recognise. Enter the hostname or IP address, SSH port and username. The display name is just for you.</li>
<li>Choose <strong>Password</strong>, <strong>SSH Key</strong> or <strong>SSH Key + Passphrase</strong>. Enter the details for that account.</li>
<li>Tap <strong>Connect Server</strong>. ContainEye checks the connection before saving it. If that fails, <a href="/containeye/help">check the connection details</a>.</li></ol>
<figure><img src="/assets/host.webp" alt="Step two of six asks for the server’s hostname or IP address."><figcaption>Use the address you connect to over SSH. The name from step one is only a label.</figcaption></figure>
<h2 id="processes">Find a busy process</h2>
<p>Open a server and look at CPU, RAM and disk space. Linux servers also show network traffic. The readings update while the screen is open.</p>
<figure><img src="/assets/processes.webp" alt="Server readings and the View All button beside Processes."><figcaption>Tap a column heading to sort. Tap it again to reverse the order.</figcaption></figure>
<p>Under <strong>Processes</strong>, tap <strong>CPU</strong> or <strong>Memory</strong>. The overview shows up to ten rows. Tap <strong>View All</strong> to search the full list. You can copy a process ID or command from the row menu.</p>
<h2 id="docker">Check a container</h2>
<p>Scroll down to <strong>Containers</strong>. Tap a container to see its status, resource use and logs. If a service has stopped, check the last few log lines before starting it again.</p>
<p>For a Compose project, open the stack to inspect its services and read the Compose file. Stack controls affect the project together. Use the individual container view when you only need one service.</p>
<p>For a shell on the same host, tap <a href="/containeye/ssh-terminal">Open Terminal</a>.</p>""")

    topic('ssh-terminal','SSH terminal', """
<p class="lead">Tap <strong>Open Terminal</strong> on a server, or open <strong>Terminal</strong> and pick a host.</p>
<h2>Switch sessions</h2>
<p>Tap the plus button to start another tab. Swipe across the tab strip to switch between sessions. Swipe up on the compact bar to see all tabs. Each tab can attach to a different tmux session.</p>
<h2 id="tmux">Read earlier output in tmux</h2>
<p>When you’re inside tmux, swiping in the terminal doesn’t reliably scroll the pane’s history. The terminal and tmux keep separate scrollback buffers.</p>
<ol><li>With the default tmux bindings, press <kbd>Ctrl</kbd> + <kbd>B</kbd>, release, then press <kbd>[</kbd> to enter copy mode. On the touch keyboard, tap the Ctrl chip before B.</li>
<li>Use the arrow keys or Page Up and Page Down to move through the pane’s history.</li><li>Press <kbd>q</kbd> to return to the prompt. If you changed your tmux prefix, use yours in the first step.</li></ol>
<p>Shell history recalls commands. It won’t recover the output of those commands.</p>
<h2>Select text and reuse commands</h2>
<p>Long-press output to select it and choose <strong>Copy</strong>. Use <strong>Insert Snippet</strong> to put a saved command on the input line. Check the current host and arguments before pressing Return.</p>
<p>Pinch to resize text. The gear opens terminal settings, including themes and optional volume-button shortcuts. The Ctrl chip applies to the next key, so Ctrl followed by C sends an interrupt.</p>
<p><a href="/thoughts/containeye-codex-update">How I rebuilt the terminal</a></p>""")

    topic('files','Files over SFTP', """
<ol><li>Open <strong>SFTP</strong> and select a saved server. The SSH account determines which files you can access.</li>
<li>Tap a folder to open it. If you already know the path, enter the full path and tap <strong>Go</strong>.</li>
<li>Open a file’s menu. Choose <strong>Export</strong> for a copy or <strong>Open as Text</strong> to edit it.</li>
<li>Check the path before tapping <strong>Save</strong>. This writes to the remote file. Export a copy first if you need the original.</li></ol>
<h2 id="assistant">Ask about a command</h2>
<p>Select text in the terminal and choose <strong>Ask AI</strong>. Check the selection for sensitive values first. When the assistant proposes a server command, read the host and the command before approving it. You can also use the assistant to <a href="/containeye/automated-tests#create">create a repeatable check</a>.</p>""")

    topic('automated-tests','Server tests', """
<p class="lead">A test runs a command or checks a URL and compares the result with what you expect.</p>
<h2 id="suggestions">Start with a suggested test</h2>
<ol><li>Open <strong>Code</strong> and find <strong>Suggested Tests</strong>. Pick a check, for example <strong>Check Disk Space Usage</strong>.</li>
<li>Tap <strong>Add Test</strong>, pick the server and confirm with <strong>Add Test to Server</strong>.</li>
<li>Under <strong>Active Tests</strong>, tap the card and choose <strong>Edit Test</strong>. Check the command and expected output against the server you picked.</li></ol>
<h2 id="create">Make your own check</h2>
<p>If you haven’t made a test yet, tap <strong>Create Your First Test</strong>. Otherwise use the plus button on <strong>Code</strong> and choose <strong>Create Test</strong>. In <strong>Agentic</strong>, describe the host, what to check and what counts as success. For example, ask to check that a particular service is running.</p>
<p>Answer any questions and review proposed commands. The assistant can run a command to inspect the output and runs the test when it creates it. You’ll find the result under <strong>Active Tests</strong>.</p>
<h2 id="run">Read the result</h2>
<figure><img src="/assets/tests.webp" alt="Code showing two passing checks and Run All above the test cards."><figcaption>Run All checks every active test. For one test, open its card menu and tap Run Test.</figcaption></figure>
<p>If a test fails, open <strong>Edit Test</strong> and compare <strong>Last Output</strong> with <strong>Expected Output</strong>. Check the selected server first. A regular expression lets you match the part that stays the same when dates or counts change.</p>
<p>Choose <strong>Do not execute</strong> in the server picker to pause a test. Select a server again to enable it. For a URL check without SSH, choose <strong>Local (URLs only)</strong>.</p>
<h2 id="shortcuts">Shortcuts and widgets</h2>
<p>In Shortcuts, search for ContainEye and choose <strong>Test Servers</strong> or <strong>Run a single Test</strong>. Pick the test if needed, then run the shortcut. You can also add the <strong>Test Widget</strong> to your Home Screen and rerun the displayed check there.</p>
<p>iOS decides when background checks run. Don’t rely on a fixed interval.</p>""")

    topic('help','ContainEye help', f"""
<h2>Why won’t my server connect?</h2>
<p>Check the hostname, port and username against a working SSH connection. Port 22 is common, but your server may use another. If the host is on a private network, connect to that network or its VPN first.</p>
<p>If the server refuses authentication, check whether the account expects a password or key. An encrypted private key also needs its passphrase.</p>
<h2>Where are my credentials?</h2>
<p>ContainEye stores credentials in Keychain. See the <a href="/containeye/privacy">privacy policy</a> for details about sync and the assistant.</p>
<h2 id="support">Report a problem</h2>
<p>Open the app’s feedback sheet, choose a category and tap <strong>Submit Feedback</strong>. You can also <a href="{mail}">email me</a> or <a href="https://github.com/jinxd/ContainEye/issues">open an issue</a>. Include the app version and the last step that worked. Leave out passwords, keys and private logs.</p>""")
