# Quick Start Guide for VS Code

This guide will help you get started with the n8n WhatsApp Automation project in VS Code.

## Step 1: Open in VS Code

1. Open VS Code
2. Go to File > Open Folder
3. Select the `n8n-whatsapp-automation` folder

## Step 2: Install Recommended Extensions

When you first open the project, VS Code will prompt you to install recommended extensions. Click **Install All** to get:
- Prettier (code formatting)
- ESLint (JavaScript linting)
- TypeScript support
- YAML support
- Markdown tools

You can also install them manually:
1. Press `Ctrl+Shift+X` (Windows/Linux) or `Cmd+Shift+X` (Mac)
2. Type `@recommended`
3. Install the workspace recommendations

## Step 3: Install Dependencies

Open the integrated terminal in VS Code:
- Press `` Ctrl+` `` (Windows/Linux) or `` Cmd+` `` (Mac)

Then run:
```bash
npm install
```

## Step 4: Start n8n

Choose one of these methods:

### Method 1: Using the Debug Panel (Recommended)
1. Click the Run and Debug icon in the sidebar (or press `Ctrl+Shift+D`)
2. Select "Start n8n" from the dropdown at the top
3. Click the green play button (or press `F5`)
4. n8n will start in the integrated terminal

### Method 2: Using Tasks
1. Press `Ctrl+Shift+P` (Windows/Linux) or `Cmd+Shift+P` (Mac)
2. Type "Run Task" and press Enter
3. Select "Start n8n"

### Method 3: Using npm Scripts
In the terminal:
```bash
npm start
```

## Step 5: Access n8n

Once n8n is running:
1. Open your browser
2. Go to http://localhost:5678
3. Follow the n8n setup wizard

## Step 6: Create Your First WhatsApp Workflow

1. In n8n, click **Create New Workflow**
2. Add a trigger node (e.g., Webhook, Schedule)
3. Add action nodes for your automation
4. Configure WhatsApp integration:
   - Add a WhatsApp Business node
   - Configure your WhatsApp Business API credentials
5. Test your workflow
6. Activate it

## Step 7: Save Your Workflows

To export your workflows to version control:
```bash
npm run export
```

This saves all workflows to the `workflows/` directory.

## Useful Keyboard Shortcuts

- `F5` - Start debugging (runs n8n)
- `Ctrl+Shift+P` - Command palette
- `Ctrl+`` - Toggle terminal
- `Ctrl+Shift+D` - Open debug panel
- `Ctrl+,` - Open settings

## Next Steps

- Read the full [README.md](README.md) for more details
- Check out [n8n documentation](https://docs.n8n.io/)
- Explore [WhatsApp Business API docs](https://developers.facebook.com/docs/whatsapp)

## Troubleshooting

**Can't start n8n?**
- Make sure you ran `npm install`
- Check that port 5678 is not in use
- Look at the terminal output for error messages

**Need webhooks for WhatsApp?**
- Use "Start n8n (with tunnel)" debug configuration
- Or run: `npm run start:tunnel`
- This creates a public URL for testing webhooks

**Extensions not showing up?**
- Go to Extensions panel (`Ctrl+Shift+X`)
- Type `@recommended` in the search box
- Install workspace recommendations

## Getting Help

- [n8n Community Forum](https://community.n8n.io/)
- [n8n Discord](https://discord.gg/n8n)
- [GitHub Issues](https://github.com/n8n-io/n8n/issues)
