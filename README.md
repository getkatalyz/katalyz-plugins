# Katalyz plugins

This repository contains the public source for Katalyz's Claude and ChatGPT plugins. Both connect to the Katalyz MCP server at https://mcp.katalyz.co/mcp. Sellers authorize access to their own Katalyz tenant through OAuth.

- [Claude](claude/README.md) bundles the MCP connector with workflow skills. For the Claude directory, use this repository's main branch and set the plugin path to claude.
- [ChatGPT](chatgpt/plugin.json) bundles six seller workflows for the OpenAI plugin package. Upload a ZIP of this folder through the OpenAI plugin dashboard.

The MCP server and application code are maintained separately. Generated ZIPs and reviewer materials stay out of this public repository.

### Private ChatGPT Work beta

1. A customer’s ChatGPT Business, Enterprise, or Edu admin creates an app named **Katalyz** for `https://mcp.katalyz.co/mcp`, selects OAuth with Client ID Metadata Document (CIMD), and publishes it to the intended workspace members. [OpenAI’s workspace setup guide](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)
2. Build the beta ZIP with that workspace’s app ID. For an app link ending in `/plugins/plugin_asdk_app_…`, copy the `asdk_app_…` portion into `WORKSPACE_APP_ID`. Each seller authorizes their own Katalyz account.

   ```sh
   python3 package-workspace-beta.py dist/katalyz-chatgpt-1.1.6.zip "$WORKSPACE_APP_ID"
   ```

3. The admin uploads the generated ZIP in **Plugins** and shares **Katalyz (Beta)** with the same members. A seller opens the beta, checks that **Apps** lists **Katalyz**, and selects **Connect** if prompted. In Work, test with “Use the Katalyz app to call get_profile and tell me which seller account is connected.” A returned profile confirms the connection.
