# GitHub Pages Setup

The web viewer is automatically deployed to GitHub Pages after each nightly graph build. However, GitHub Pages must be enabled in the repository settings first.

## Required Repository Settings

As the repository owner, you need to configure these settings once:

### 1. Enable GitHub Pages

1. Go to repository **Settings** > **Pages**
2. Under **Source**, select **GitHub Actions** (not "Deploy from a branch")
3. Click **Save**

That's it! The `.github/workflows/deploy-pages.yml` workflow will handle deployment.

### 2. Workflow Permissions (if needed)

If the deployment fails with a permissions error, verify:

1. Go to **Settings** > **Actions** > **General**
2. Under **Workflow permissions**, ensure **Read and write permissions** is selected
3. Check **Allow GitHub Actions to create and approve pull requests** (optional, not needed for Pages)
4. Click **Save**

## How It Works

1. The **Nightly graph** workflow runs and builds the graph
2. It exports web viewer data to `reports/nightly/web/*.json`
3. It commits the report and web data to the `main` branch
4. The **Deploy to GitHub Pages** workflow triggers automatically
5. It copies the `viewer/` files to `docs/` and adds the data
6. It uploads the `docs/` directory as a Pages artifact
7. GitHub Pages serves the site at `https://rahiakil.github.io/agents-unite-graph/`

## Manual Deployment

You can trigger a manual deployment:

1. Go to **Actions** > **Deploy to GitHub Pages**
2. Click **Run workflow**
3. Select the branch (usually `main`)
4. Click **Run workflow**

This will deploy the latest committed web data.

## Troubleshooting

### "Pages build and deployment failed"

Check that:
- GitHub Pages is set to **GitHub Actions** source (not "Deploy from a branch")
- The workflow has completed successfully
- The `reports/nightly/web/` directory exists and contains JSON files

### "Resource not accessible by integration"

This means the workflow doesn't have permission to deploy to Pages. Verify:
- The workflow has `pages: write` and `id-token: write` permissions (already configured)
- GitHub Pages is enabled in repository settings

### Empty or missing data

If the viewer loads but shows "No data matches the current filters":
- Check that the nightly workflow has run successfully
- Verify that `reports/nightly/web/*.json` files exist and are non-empty
- Look at the workflow logs for the "web export" step

## Disabling the Viewer

To disable the web viewer deployment:

1. Go to **Actions**
2. Select **Deploy to GitHub Pages** workflow
3. Click the ⋯ menu > **Disable workflow**

The nightly graph will still run and produce reports, but the web viewer won't be published.
