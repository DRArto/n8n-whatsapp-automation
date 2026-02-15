# n8n WhatsApp Automation

Automated WhatsApp messaging workflows using n8n.

## Prerequisites

- Node.js (v18.0.0 or higher)
- VS Code (recommended)
- npm or yarn

## Getting Started with VS Code

### 1. Install Dependencies

```bash
npm install
```

### 2. Configure Environment (Optional)

Copy the example environment file and configure your settings:

```bash
cp .env.example .env
```

Edit `.env` file with your configuration preferences.

### 3. Running n8n in VS Code

#### Option A: Using the Debug Menu
1. Open VS Code
2. Press `F5` or go to Run > Start Debugging
3. Select "Start n8n" or "Start n8n (with tunnel)"
4. n8n will start in the integrated terminal
5. Access n8n at http://localhost:5678

#### Option B: Using Tasks
1. Press `Ctrl+Shift+P` (Windows/Linux) or `Cmd+Shift+P` (Mac)
2. Type "Run Task" and select "Tasks: Run Task"
3. Select "Start n8n" or "Start n8n with tunnel"

#### Option C: Using npm Scripts
```bash
npm start
# or with tunnel for webhooks
npm run start:tunnel
```

### 4. Recommended VS Code Extensions

When you open this project in VS Code, you'll be prompted to install recommended extensions:
- Prettier (Code formatter)
- ESLint (JavaScript linter)
- TypeScript
- YAML Support
- Markdown All in One

## Project Structure

```
.
├── .vscode/              # VS Code configuration
│   ├── launch.json       # Debug configurations
│   ├── tasks.json        # Task definitions
│   ├── settings.json     # Project settings
│   └── extensions.json   # Recommended extensions
├── workflows/            # Store your n8n workflows here
├── .env.example         # Example environment variables
├── .gitignore           # Git ignore rules
├── package.json         # Project dependencies
└── README.md            # This file
```

## Working with Workflows

### Export Workflows
```bash
npm run export
```

This will export all your n8n workflows to the `workflows/` directory.

### Import Workflows
```bash
npm run import
```

This will import workflows from the `workflows/` directory into n8n.

## Creating WhatsApp Automations

1. Start n8n (see Running n8n above)
2. Open http://localhost:5678 in your browser
3. Create a new workflow
4. Add WhatsApp-related nodes (e.g., WhatsApp Business node)
5. Configure your automation
6. Activate the workflow
7. Export your workflow using `npm run export`

## Features

- ✅ Pre-configured VS Code workspace
- ✅ Debug configurations for n8n
- ✅ Quick tasks for common operations
- ✅ Workflow import/export scripts
- ✅ Environment variable templates

## Troubleshooting

### n8n doesn't start
- Make sure you've run `npm install`
- Check if port 5678 is available
- Try running with `npm start` in the terminal to see detailed logs

### Webhooks not working
- Use `npm run start:tunnel` to get a public URL for webhooks
- Or configure a reverse proxy/ngrok manually

## Resources

- [n8n Documentation](https://docs.n8n.io/)
- [n8n Community](https://community.n8n.io/)
- [WhatsApp Business API](https://developers.facebook.com/docs/whatsapp)

## License

ISC
