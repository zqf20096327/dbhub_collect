# Organization-wide Renovate configuration

The shared Renovate rule pins GitHub Actions to full commit SHAs and keeps version comments for tagged releases. Each repository retains its dependency settings for Docker images, Helm charts, and other packages.

## Set the organization defaults

1. In GitHub organization settings, open **Third-party Access → GitHub Apps → Mend Renovate → Configure**. Confirm the app can access this `renovate-config` repository and the repositories it should manage. [GitHub App repository access](https://docs.github.com/en/apps/using-github-apps/reviewing-and-modifying-installed-github-apps#modifying-repository-access)
2. Merge [`org-inherited-config.json`](org-inherited-config.json) into this repository's default branch. Mend detects commits to this file to enable organization inheritance. [Mend inherited configuration](https://docs.renovatebot.com/mend-hosted/hosted-apps-config/#inherited-config)
3. In the Mend Developer Portal, open the organization's **Dependencies → Renovate** settings. Turn **Require config file** and **Create onboarding PRs** off. Repositories that inherit these settings can run without a config file. Existing repository configuration files continue to apply. [Mend settings inheritance](https://docs.mend.io/integrations/latest/configure-github-cloud-for-sca#hierarchy-and-inheritance) · [Renovate onboarding rules](https://docs.renovatebot.com/self-hosted-configuration/#requireconfig)

## Enable update PRs

Repositories in **Interactive** mode can open dependency update PRs. If a repository is **Off** or **Silent**, change its mode in Mend when it is ready to receive PRs. A repository can inherit the shared rule without adding a config file or being listed in this repository. [Mend modes](https://docs.renovatebot.com/mend-hosted/hosted-apps-config/#onboarding-behavior)

To verify inheritance, open a completed job in **Recent jobs** and look for `Inherited config` in the debug log. In an Actions update PR, check that each updated action reference uses a full commit SHA and preserves the version comment where applicable. [Action SHA updates](https://docs.renovatebot.com/modules/manager/github-actions/#digest-pinning-and-updating)
