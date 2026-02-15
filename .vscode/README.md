# VS Code Configuration

This directory contains VS Code workspace configuration for the n8n WhatsApp Automation project.

## Files

### launch.json
Debug configurations for running n8n:
- **Start n8n**: Launch n8n on localhost:5678
- **Start n8n (with tunnel)**: Launch n8n with a public webhook URL

To use: Press `F5` or go to Run and Debug panel.

### tasks.json
Pre-configured tasks accessible via `Ctrl+Shift+P` > "Run Task":
- **Start n8n**: Start the n8n server
- **Start n8n with tunnel**: Start with webhook tunnel
- **Export workflows**: Export all workflows to ./workflows directory
- **Import workflows**: Import workflows from ./workflows directory

### settings.json
Workspace-specific settings:
- Format on save enabled
- Prettier as default formatter
- ESLint auto-fix on save
- Excludes node_modules and .n8n from search/explorer

### extensions.json
Recommended extensions that will be suggested when you open the project:
- Prettier - Code formatter
- ESLint - JavaScript/TypeScript linting
- TypeScript - Enhanced TypeScript support
- YAML - YAML language support
- Markdown All in One - Markdown tools

## Quick Start

1. Open this folder in VS Code
2. Install recommended extensions when prompted
3. Press `F5` to start n8n
4. Open http://localhost:5678 in your browser

## Customization

You can customize these settings by:
1. Opening VS Code settings (`Ctrl+,`)
2. Switching to "Workspace" tab
3. Making your changes

User-specific settings won't be committed to the repository.
